#!/usr/bin/env python3
"""
飞书文档提取脚本 - 修复增强版 (v3)
基于实际 API 返回结构重新实现渲染逻辑

关键发现：
1. 新版 API blocks 是扁平列表，block_type_name 为空
2. 图片 type=27（不是19）
3. 表格 type=31/32（不是17/18）
4. divider type=22（不是16）
5. 需要通过 page.children 字段获取子 block 关系
"""

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

import urllib.request
import urllib.error

FEISHU_API_BASE = "https://open.feishu.cn/open-apis"
CC_CONNECT_CONFIG_PATH = os.path.expanduser("~/.cc-connect/config.toml")


def parse_config_toml(config_path):
    content = Path(config_path).read_text(encoding="utf-8")
    app_id = app_secret = None
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("app_id"):
            app_id = line.split("=", 1)[1].strip().strip('"')
        if line.startswith("app_secret"):
            app_secret = line.split("=", 1)[1].strip().strip('"')
    return app_id, app_secret


def get_tenant_access_token(app_id, app_secret, max_retries=3):
    url = f"{FEISHU_API_BASE}/auth/v3/tenant_access_token/internal"
    data = json.dumps({"app_id": app_id, "app_secret": app_secret}).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    for retry in range(max_retries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=30) as resp:
                result = json.loads(resp.read().decode("utf-8"))
            if result.get("code") != 0:
                raise RuntimeError(f"获取 tenant_access_token 失败: {result}")
            return result["tenant_access_token"]
        except Exception as e:
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
            raise


def feishu_get(url, token, max_retries=3):
    headers = {"Authorization": f"Bearer {token}"}
    for retry in range(max_retries):
        try:
            req = urllib.request.Request(url, headers=headers, method="GET")
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
            raise


def feishu_post(url, token, payload=None, max_retries=3):
    data = json.dumps(payload or {}).encode("utf-8") if payload else b"{}"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    for retry in range(max_retries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
            raise


def parse_feishu_url(url):
    parsed = url.split("?")[0]
    for prefix in ("docx/", "wiki/"):
        idx = parsed.find(prefix)
        if idx >= 0:
            token = parsed[idx + len(prefix):].strip("/").split("/")[0]
            if token:
                return prefix[:-1], token
    raise ValueError(f"无法解析飞书文档 URL: {url}")


def wiki_to_docx(token, wiki_token):
    result = feishu_get(f"{FEISHU_API_BASE}/wiki/v2/spaces/get_node?token={wiki_token}", token)
    if result.get("code") != 0:
        raise RuntimeError(f"获取 wiki 节点失败: {result}")
    node = result.get("data", {}).get("node", {})
    if node.get("obj_type") != "docx":
        raise ValueError(f"wiki 节点类型不是 docx，当前类型: {node.get('obj_type')}")
    return node.get("obj_token")


def get_all_blocks(token, document_id, page_size=500):
    """获取所有顶层 blocks（扁平列表）"""
    blocks = []
    page_token = None
    while True:
        url = f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}/blocks?page_size={page_size}"
        if page_token:
            url += f"&page_token={page_token}"
        result = feishu_get(url, token)
        if result.get("code") != 0:
            break
        data = result.get("data", {})
        items = data.get("items", [])
        if not items:
            break
        blocks.extend(items)
        if not data.get("has_more"):
            break
        page_token = data.get("page_token")
    return blocks


def get_block_children_ids(token, document_id, block_id):
    """获取某个 block 的子 block IDs"""
    url = f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}/blocks/{block_id}/children?page_size=500"
    result = feishu_get(url, token)
    if result.get("code") != 0:
        return []
    items = result.get("data", {}).get("items", [])
    return [item.get("block_id") for item in items]


def fetch_blocks_by_ids(token, document_id, ids, blocks_map):
    """批量获取不在 map 中的 blocks"""
    for block_id in ids:
        if block_id not in blocks_map:
            try:
                url = f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}/blocks/{block_id}"
                result = feishu_get(url, token)
                if result.get("code") == 0:
                    blocks_map[block_id] = result.get("data", {}).get("block", {})
                time.sleep(0.05)
            except:
                pass


def get_content_dict(block):
    """获取 block 的内容字典（第一个非结构性字段）"""
    skip_keys = {'block_id', 'block_type', 'block_type_name', 'parent_id', 'children'}
    for k, v in block.items():
        if k not in skip_keys:
            return v
    return {}


def extract_text_runs(content):
    """从 content 的 elements 中提取文本"""
    if not content:
        return ""
    if isinstance(content, list):
        return ""
    elements = content.get("elements", [])
    parts = []
    for elem in elements:
        if isinstance(elem, dict):
            if "text_run" in elem:
                tr = elem["text_run"]
                if isinstance(tr, dict):
                    parts.append(tr.get("content", ""))
                else:
                    parts.append(str(tr))
            elif "text" in elem:
                t = elem["text"]
                if isinstance(t, dict):
                    parts.append(t.get("content", ""))
                else:
                    parts.append(str(t))
        elif isinstance(elem, str):
            parts.append(elem)
    return "".join(parts)


def download_media(token, file_token, output_path, max_retries=3):
    url = f"{FEISHU_API_BASE}/drive/v1/medias/{file_token}/download"
    headers = {"Authorization": f"Bearer {token}"}
    for retry in range(max_retries):
        try:
            req = urllib.request.Request(url, headers=headers, method="GET")
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
            Path(output_path).write_bytes(body)
            return True
        except:
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
    return False


def render_blocks_v3(token, document_id, blocks_map, page_block, image_dir, image_prefix):
    """
    新版渲染逻辑：基于 page.children 顺序遍历
    """
    children_ids = page_block.get("children", [])
    # 预加载所有 children
    fetch_blocks_by_ids(token, document_id, children_ids, blocks_map)

    md_parts = []
    image_records = []

    def render_child(child_id, depth=0):
        """递归渲染一个 child"""
        if depth > 6:
            return
        child = blocks_map.get(child_id)
        if not child:
            return

        bt = child.get("block_type")
        content = get_content_dict(child)

        # 1. 处理表格（type 31 = table_row 的父容器）
        if bt == 31:  # table_row
            cell_ids = child.get("children", [])
            if not cell_ids:
                return
            # 获取表格属性（列数）
            col_count = 0
            # 找相邻的 table block 获取列数
            for i, cid in enumerate(children_ids):
                c = blocks_map.get(cid)
                if c and c.get("block_type") == 31 and c.get("block_id") == child_id:
                    # 查找表格的 property - 可能在第一个 table_row 中
                    break

            # 简单处理：获取所有 cell 文本
            cells_text = []
            for cell_id in cell_ids:
                cell = blocks_map.get(cell_id)
                if not cell:
                    continue
                cell_child_ids = cell.get("children", [])
                cell_text = ""
                for tc_id in cell_child_ids:
                    tc = blocks_map.get(tc_id)
                    if tc:
                        cell_text += extract_text_runs(get_content_dict(tc))
                cells_text.append(cell_text.strip())

            if cells_text:
                # 尝试检测列数
                # 简单用 len 作为行
                md_parts.append("| " + " | ".join(cells_text) + " |\n")

        # 2. 文本和标题
        elif bt in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11):
            text = extract_text_runs(content)
            if bt >= 3:
                level = bt - 2
                md_parts.append(f"{'#' * level} {text}\n\n")
            else:
                if text.strip():
                    md_parts.append(f"{text}\n\n")

        # 3. 列表
        elif bt == 12:
            text = extract_text_runs(content)
            md_parts.append(f"- {text}\n")
        elif bt == 13:
            text = extract_text_runs(content)
            md_parts.append(f"1. {text}\n")

        # 4. 图片 (type 27 = 新版图片, type 19 = 旧版)
        elif bt in (19, 27):
            image_content = child.get("image")
            if image_content:
                file_token = image_content.get("token", "")
                if file_token:
                    ext = image_content.get("ext", "png") or "png"
                    filename = f"{image_prefix}{child_id[:12]}.{ext}"
                    filepath = os.path.join(image_dir, filename)
                    if not os.path.exists(filepath):
                        success = download_media(token, file_token, filepath)
                        if success:
                            time.sleep(0.1)
                    if os.path.exists(filepath):
                        image_records.append({"filename": filename, "token": file_token, "path": f"images/feishu/{filename}"})
                        md_parts.append(f"![{filename}](images/feishu/{filename})\n\n")

        # 5. 特殊块
        elif bt == 16 or bt == 22:  # divider
            md_parts.append("---\n\n")
        elif bt == 25:  # callout
            text = extract_text_runs(content)
            if text:
                md_parts.append(f"> 💡 {text}\n\n")
        elif bt == 30:  # embedded_page/sheet
            md_parts.append("[嵌入表格]\n\n")
        elif bt == 43:  # board
            md_parts.append("[画板/思维导图]\n\n")
        elif bt == 23:  # file attachment
            name = content.get("name", "")
            if name:
                md_parts.append(f"[附件: {name}]\n\n")

        # 6. 递归处理 children
        child_children = child.get("children", [])
        if child_children and child_children != []:
            for cc_id in child_children[:50]:
                render_child(cc_id, depth + 1)

    # 处理所有顶层 children
    for child_id in children_ids:
        render_child(child_id)

    return "".join(md_parts), image_records


def split_sections_from_markdown(md_content):
    sections = []
    lines = md_content.splitlines()
    current_title = "文档内容"
    current_lines = []
    for line in lines:
        if line.startswith("# "):
            if current_lines:
                sections.append({"level": 1, "title": current_title, "content": "\n".join(current_lines).strip()})
            current_title = line[2:].strip()
            current_lines = []
        elif line.startswith("## "):
            if current_lines:
                sections.append({"level": 2, "title": current_title, "content": "\n".join(current_lines).strip()})
            current_title = line[3:].strip()
            current_lines = []
        else:
            current_lines.append(line)
    if current_lines or current_title:
        sections.append({"level": 1, "title": current_title, "content": "\n".join(current_lines).strip()})
    return sections


def extract_feishu_document(url, output_dir=None, config_path=None):
    config_path = config_path or CC_CONNECT_CONFIG_PATH
    app_id, app_secret = parse_config_toml(config_path)
    if not app_id or not app_secret:
        raise RuntimeError("未在 config.toml 中找到 app_id 或 app_secret")

    doc_type, doc_token = parse_feishu_url(url)
    token = get_tenant_access_token(app_id, app_secret)

    document_id = doc_token
    if doc_type == "wiki":
        document_id = wiki_to_docx(token, doc_token)

    # 设置输出目录
    if output_dir:
        req_dir = Path(output_dir)
        extracted_dir = req_dir / "extracted"
        images_dir = extracted_dir / "images" / "feishu"
        output_images_dir = req_dir / "output" / "images" / "feishu"
        for d in [extracted_dir, images_dir, output_images_dir]:
            d.mkdir(parents=True, exist_ok=True)

    # 获取文档信息
    doc_info_result = feishu_get(f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}", token)
    title = doc_info_result.get("data", {}).get("document", {}).get("title", "飞书文档")

    # 获取所有 blocks
    all_blocks = get_all_blocks(token, document_id)
    blocks_map = {b["block_id"]: b for b in all_blocks}

    print(f"  获取 {len(all_blocks)} 个 blocks")

    # 获取 page block
    page_block = blocks_map.get(document_id)
    if not page_block:
        raise RuntimeError("未找到文档 page block")

    # 渲染
    md_content, image_records = render_blocks_v3(
        token, document_id, blocks_map, page_block,
        str(images_dir) if output_dir else "/tmp", "feishu_"
    )

    if not md_content.strip():
        # 兜底
        md_content = "# 文档内容提取失败\n\n请尝试其他方式访问此文档。"

    # 同步图片
    if output_dir:
        req_dir = Path(output_dir)
        output_images_dir = req_dir / "output" / "images" / "feishu"
        for img in image_records:
            src = images_dir / img["filename"]
            dst = output_images_dir / img["filename"]
            if src.exists():
                dst.write_bytes(src.read_bytes())

    sections = split_sections_from_markdown(md_content)

    result = {
        "metadata": {
            "source": url,
            "title": title,
            "version": "1.0",
            "author": "feishu-doc-extractor-v3",
            "doc_type": "prd",
            "extracted_at": datetime.now().isoformat(),
            "platform": "feishu",
        },
        "sections": sections,
        "tables": [],
        "code_blocks": [],
        "api_definitions": [],
        "sql_definitions": [],
        "business_rules": [],
        "images": image_records,
    }

    if output_dir:
        req_dir = Path(output_dir)
        extracted_dir = req_dir / "extracted"
        prd_md_path = extracted_dir / "prd.md"
        prd_json_path = extracted_dir / "prd.json"
        prd_md_path.write_text(md_content, encoding="utf-8")
        prd_json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        result["files"] = {"prd_md": str(prd_md_path), "prd_json": str(prd_json_path)}

    return result


def main():
    parser = argparse.ArgumentParser(description="飞书文档提取 v3")
    parser.add_argument("url", help="飞书文档链接")
    parser.add_argument("requirements_dir", nargs="?", help="需求目录")
    parser.add_argument("--config", default=CC_CONNECT_CONFIG_PATH)
    args = parser.parse_args()

    print(f"[Step 1] 提取飞书文档: {args.url}")
    try:
        result = extract_feishu_document(args.url, args.requirements_dir, args.config)
        print(f"\n[完成] 提取成功!")
        print(f"  标题: {result.get('metadata', {}).get('title', '未知')}")
        print(f"  图片数量: {len(result.get('images', []))}")
        if "files" in result:
            print(f"  输出: {result['files']['prd_md']}")
            print(f"  输出: {result['files']['prd_json']}")
    except Exception as e:
        print(f"\n[错误] {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
