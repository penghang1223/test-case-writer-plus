#!/usr/bin/env python3
"""
飞书知识库批量提取脚本 - 遍历整个 Wiki 空间，提取所有 docx 文档

用法:
    python extract_feishu_wiki.py <wiki_url_or_token> <output_dir>

示例:
    python extract_feishu_wiki.py https://upseller.feishu.cn/wiki/Ctb3whQq7iW2bZkfoh5cIVf0nUg ./wiki-export
    python extract_feishu_wiki.py Ctb3whQq7iW2bZkfoh5cIVf0nUg ./wiki-export
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

FEISHU_API_BASE = "https://open.feishu.cn/open-apis"
CC_CONNECT_CONFIG_PATH = os.path.expanduser("~/.cc-connect/config.toml")

# ---------------------------------------------------------------------------
# 知识库按需检索（集成）
# ---------------------------------------------------------------------------

KB_ROOT = Path(__file__).parent.parent / "knowledgebase"

KB_CORE_DIRS = [
    "01-业务实体", "02-API模式", "03-数据样本", "04-平台规则",
    "05-缺陷根因", "06-测试方法", "07-工程实践",
    "08-需求文档", "09-技术方案", "10-测试资产",
    "11-业务知识", "12-问题复盘", "13-参考资料",
    "_indexes", "_templates",
]

KB_KEYWORDS = {
    "order": ["订单", "Order", "order"],
    "inventory": ["库存", "Inventory", "inventory", "同步", "sync"],
    "product": ["产品", "Product", "product", "SKU", "sku", "商品"],
    "promotion": ["促销", "Promotion", "promotion", "活动", "coupon", "优惠券"],
    "procurement": ["采购", "Procurement", "procurement", "采购单", "供应商"],
    "vip": ["VIP", "vip", "套餐", "订阅", "会员"],
    "tax": ["税务", "Tax", "tax", "NF-e", "CFDI", "发票"],
    "logistics": ["物流", "Logistics", "logistics", "发货", "快递", "面单"],
    "warehouse": ["仓库", "Warehouse", "warehouse", "海外仓", "WMS"],
    "payment": ["支付", "Payment", "payment", "收款", "资金"],
    "report": ["报表", "Report", "report", "统计", "数据"],
    "platform": ["平台", "Platform", "platform", "Shopee", "Mercado", "TikTok", "Temu", "Shein", "Shopify", "Lazada", "Amazon"],
}


def extract_keywords_from_content(title, content):
    """从文档标题和内容中提取关键词"""
    keywords = set()
    text = (title or "") + " " + (content or "")[:5000]  # 只取前5000字符
    for domain, terms in KB_KEYWORDS.items():
        for term in terms:
            if term.lower() in text.lower():
                keywords.add(domain)
                break
    return list(keywords)


def retrieve_knowledge(keywords, top_k=5):
    """根据关键词检索核心知识库文件"""
    results = []
    query_text = " ".join(keywords)
    query_terms = query_text.split()

    scored = []
    for dir_name in KB_CORE_DIRS:
        dir_path = KB_ROOT / dir_name
        if not dir_path.exists():
            continue
        for md_file in dir_path.rglob("*.md"):
            if md_file.name.startswith(".") or md_file.name == "知识库导航.md":
                continue

            score = 0
            file_stem = md_file.stem.lower()
            try:
                content = md_file.read_text(encoding="utf-8", errors="ignore").lower()
            except Exception:
                continue

            for term in query_terms:
                term_lower = term.lower()
                if term_lower in file_stem:
                    score += 10
                score += min(content.count(term_lower), 5)

            if score > 0:
                scored.append((score, md_file))

    scored.sort(key=lambda x: x[0], reverse=True)

    for score, md_file in scored[:top_k]:
        try:
            content = md_file.read_text(encoding="utf-8", errors="ignore")
            rel_path = md_file.relative_to(KB_ROOT)
            results.append({"path": str(rel_path), "score": score, "content": content})
        except Exception:
            continue

    return results


def build_knowledge_context(keywords, retrieved):
    """构建知识库上下文 Markdown"""
    lines = [
        "# 知识库上下文（自动检索）",
        "",
        f"> 检索关键词: {', '.join(keywords)}",
        f"> 匹配文件数: {len(retrieved)}",
        f"> 生成时间: {datetime.now().isoformat()}",
        "",
        "---",
        "",
    ]
    for item in retrieved:
        lines.append(f"## [{item['score']}分] {item['path']}")
        lines.append("")
        lines.append(item["content"])
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)


def http_request(method, url, headers=None, data=None, timeout=60, max_retries=3):
    headers = headers or {}
    req_data = data.encode("utf-8") if data else None
    for retry in range(max_retries):
        try:
            req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            try:
                body = e.read().decode("utf-8")
                return json.loads(body)
            except Exception:
                return {"code": e.code, "msg": str(e)}
        except Exception as e:
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
            return {"code": -1, "msg": str(e)}
    return {"code": -1, "msg": "max retries exceeded"}


def parse_config_toml(config_path):
    try:
        content = Path(config_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None, None
    app_id = app_secret = None
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("app_id"):
            parts = line.split("=", 1)
            if len(parts) == 2:
                app_id = parts[1].strip().strip('"').strip("'")
        if line.startswith("app_secret"):
            parts = line.split("=", 1)
            if len(parts) == 2:
                app_secret = parts[1].strip().strip('"').strip("'")
    return app_id, app_secret


def get_tenant_access_token(app_id, app_secret):
    url = f"{FEISHU_API_BASE}/auth/v3/tenant_access_token/internal"
    data = json.dumps({"app_id": app_id, "app_secret": app_secret})
    result = http_request("POST", url, headers={"Content-Type": "application/json"}, data=data, timeout=30)
    if result.get("code") != 0:
        print(f"[错误] 获取 token 失败: {result}", file=sys.stderr)
        return None
    return result["tenant_access_token"]


def feishu_get(url, token):
    return http_request("GET", url, headers={"Authorization": f"Bearer {token}"})


def parse_wiki_token(url_or_token):
    """从 URL 或 token 中提取 wiki token"""
    url_or_token = url_or_token.strip()
    if "/wiki/" in url_or_token:
        parsed = url_or_token.split("?")[0]
        idx = parsed.find("/wiki/")
        token = parsed[idx + 6:].strip("/").split("/")[0]
        return token
    return url_or_token


def get_wiki_node(token, wiki_token):
    """获取 wiki 节点信息，包含 space_id"""
    result = feishu_get(f"{FEISHU_API_BASE}/wiki/v2/spaces/get_node?token={wiki_token}", token)
    if result.get("code") != 0:
        print(f"[错误] 获取 wiki 节点失败: {result}", file=sys.stderr)
        return None
    return result.get("data", {}).get("node", {})


def get_wiki_space_info(token, space_id):
    """获取 wiki 空间信息"""
    result = feishu_get(f"{FEISHU_API_BASE}/wiki/v2/spaces/{space_id}", token)
    if result.get("code") != 0:
        return None
    return result.get("data", {}).get("space", {})


def list_wiki_nodes(token, space_id, parent_node_token=None, page_size=50):
    """获取 wiki 空间下的节点列表（支持分页）"""
    all_nodes = []
    page_token = None
    while True:
        url = f"{FEISHU_API_BASE}/wiki/v2/spaces/{space_id}/nodes?page_size={page_size}"
        if parent_node_token:
            url += f"&parent_node_token={parent_node_token}"
        if page_token:
            url += f"&page_token={page_token}"

        result = feishu_get(url, token)
        if result.get("code") != 0:
            print(f"[错误] 获取节点列表失败: {result}", file=sys.stderr)
            break

        items = result.get("data", {}).get("items", [])
        all_nodes.extend(items)

        if not result.get("data", {}).get("has_more"):
            break
        page_token = result.get("data", {}).get("page_token")
        time.sleep(0.1)

    return all_nodes


def get_all_blocks(token, document_id, page_size=500):
    """获取 docx 文档的所有 blocks"""
    blocks = []
    page_token = None
    while True:
        url = f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}/blocks?page_size={page_size}"
        if page_token:
            url += f"&page_token={page_token}"
        result = feishu_get(url, token)
        if result.get("code") != 0:
            break
        items = result.get("data", {}).get("items", [])
        if not items:
            break
        blocks.extend(items)
        if not result.get("data", {}).get("has_more"):
            break
        page_token = result.get("data", {}).get("page_token")
    return blocks


def get_content_dict(block):
    skip = {"block_id", "block_type", "block_type_name", "parent_id", "children"}
    for k, v in block.items():
        if k not in skip:
            return v
    return {}


def extract_text_runs(content):
    if not content or isinstance(content, list):
        return ""
    elements = content.get("elements", [])
    parts = []
    for elem in elements:
        if isinstance(elem, dict):
            if "text_run" in elem:
                tr = elem["text_run"]
                parts.append(tr.get("content", "") if isinstance(tr, dict) else str(tr))
            elif "text" in elem:
                t = elem["text"]
                parts.append(t.get("content", "") if isinstance(t, dict) else str(t))
        elif isinstance(elem, str):
            parts.append(elem)
    return "".join(parts)


def render_docx_to_markdown(token, document_id, title):
    """将 docx 文档渲染为 Markdown"""
    all_blocks = get_all_blocks(token, document_id)
    blocks_map = {b["block_id"]: b for b in all_blocks}
    page_block = blocks_map.get(document_id)
    if not page_block:
        return None

    md_parts = []
    image_records = []

    def render_block(block_id, depth=0):
        if depth > 6:
            return
        block = blocks_map.get(block_id)
        if not block:
            return
        bt = block.get("block_type")
        content = get_content_dict(block)

        if bt == 31:  # table_row
            cell_ids = block.get("children", [])
            cells_text = []
            for cell_id in cell_ids:
                cell = blocks_map.get(cell_id)
                if not cell:
                    continue
                cell_text = ""
                for tc_id in cell.get("children", []):
                    tc = blocks_map.get(tc_id)
                    if tc:
                        cell_text += extract_text_runs(get_content_dict(tc))
                cells_text.append(cell_text.strip())
            if cells_text:
                md_parts.append("| " + " | ".join(cells_text) + " |\n")

        elif bt in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11):
            text = extract_text_runs(content)
            if bt >= 3:
                level = bt - 2
                md_parts.append(f"{'#' * level} {text}\n\n")
            else:
                if text.strip():
                    md_parts.append(f"{text}\n\n")

        elif bt == 12:
            text = extract_text_runs(content)
            md_parts.append(f"- {text}\n")
        elif bt == 13:
            text = extract_text_runs(content)
            md_parts.append(f"1. {text}\n")

        elif bt in (19, 27):
            image_content = block.get("image")
            if image_content:
                file_token = image_content.get("token", "")
                if file_token:
                    ext = image_content.get("ext", "png") or "png"
                    filename = f"{block_id[:12]}.{ext}"
                    image_records.append({"filename": filename, "token": file_token})
                    md_parts.append(f"![{filename}](images/{filename})\n\n")

        elif bt == 16 or bt == 22:
            md_parts.append("---\n\n")
        elif bt == 25:
            text = extract_text_runs(content)
            if text:
                md_parts.append(f"> [提示] {text}\n\n")
        elif bt == 30:
            md_parts.append("[嵌入表格]\n\n")
        elif bt == 43:
            md_parts.append("[画板/思维导图]\n\n")
        elif bt == 23:
            name = content.get("name", "")
            if name:
                md_parts.append(f"[附件: {name}]\n\n")

        for cc_id in block.get("children", [])[:50]:
            render_block(cc_id, depth + 1)

    for child_id in page_block.get("children", []):
        render_block(child_id)

    return "".join(md_parts), image_records


def safe_filename(title):
    """生成安全的文件名"""
    import re
    name = re.sub(r'[\\/:*?"<>|]', "_", title)
    name = name.strip()
    if not name:
        name = "untitled"
    return name[:100]


def extract_wiki_document(token, node, output_dir):
    """提取单个 wiki 文档"""
    title = node.get("title", "untitled")
    wiki_token = node.get("node_token", "")
    obj_type = node.get("obj_type", "")
    obj_token = node.get("obj_token", "")

    if obj_type != "docx" or not obj_token:
        return {"success": False, "skipped": True, "reason": f"类型: {obj_type}"}

    safe_title = title.encode(sys.stdout.encoding or 'utf-8', errors='replace').decode(sys.stdout.encoding or 'utf-8')
    print(f"  [文档] 提取: {safe_title}")

    render_result = render_docx_to_markdown(token, obj_token, title)
    if render_result is None:
        return {"success": False, "skipped": True, "reason": "无法渲染文档内容"}
    md_content, image_records = render_result

    # 保存 Markdown
    safe_name = safe_filename(title)
    md_path = output_dir / f"{safe_name}.md"
    md_path.write_text(md_content, encoding="utf-8")

    # 保存元数据
    meta = {
        "title": title,
        "wiki_token": wiki_token,
        "obj_token": obj_token,
        "obj_type": obj_type,
        "url": f"https://upseller.feishu.cn/wiki/{wiki_token}",
        "extracted_at": datetime.now().isoformat(),
        "image_count": len(image_records),
        "content_length": len(md_content),
    }

    # 加载知识库精华版
    kb_source = KB_ROOT / "_distilled" / "knowledge-core.md"
    if kb_source.exists():
        kb_path = output_dir / f"{safe_name}_knowledge-context.md"
        kb_path.write_text(kb_source.read_text(encoding="utf-8"), encoding="utf-8")
        meta["knowledge_context"] = str(kb_path)

    meta_path = output_dir / f"{safe_name}.json"
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "success": True,
        "title": title,
        "md_file": str(md_path),
        "meta_file": str(meta_path),
        "image_count": len(image_records),
    }


def build_node_tree(nodes, parent_token=None, depth=0):
    """构建节点树结构"""
    tree = []
    for node in nodes:
        if node.get("parent_node_token") == parent_token:
            children = build_node_tree(nodes, node.get("node_token"), depth + 1)
            tree.append({
                "node": node,
                "depth": depth,
                "children": children,
            })
    return tree


def get_user_token():
    """从 OAuth 授权结果读取 user_access_token"""
    # 先检查当前目录，再检查脚本所在目录的父目录
    paths = [
        Path("feishu_user_token.json"),
        Path(__file__).parent.parent / "feishu_user_token.json",
    ]
    token_file = None
    for p in paths:
        if p.exists():
            token_file = p
            break
    if not token_file:
        return None, None
    try:
        data = json.loads(token_file.read_text(encoding="utf-8"))
        token = data.get("user_access_token")
        expires_at = data.get("expires_at", 0)
        if time.time() > expires_at - 300:
            print("[警告] user_access_token 即将过期或已过期", file=sys.stderr)
        return token, token_file
    except Exception:
        return None, None


def get_all_nodes_recursive(token, space_id, parent_token=None, depth=0):
    """递归获取所有节点"""
    nodes = list_wiki_nodes(token, space_id, parent_node_token=parent_token)
    all_nodes = []
    for node in nodes:
        node["_depth"] = depth
        node["_parent_token"] = parent_token
        all_nodes.append(node)
        if node.get("has_child"):
            children = get_all_nodes_recursive(token, space_id, node.get("node_token"), depth + 1)
            all_nodes.extend(children)
    return all_nodes


def extract_wiki_space(wiki_url_or_token, output_dir, config_path=None, use_user_token=True, filter_nodes=None):
    """主函数：提取整个知识库空间

    Args:
        filter_nodes: 可选，指定要提取的节点 token 列表，只提取这些节点及其子树
    """
    token = None

    # 优先使用用户 token
    if use_user_token:
        token, token_file = get_user_token()
        if token:
            print(f"[信息] 使用 user_access_token（用户权限）来自: {token_file}")

    # 回退到应用 token
    if not token:
        config_path = config_path or CC_CONNECT_CONFIG_PATH
        app_id, app_secret = parse_config_toml(config_path)
        if not app_id or not app_secret:
            print("[错误] 无法读取飞书配置，请检查 ~/.cc-connect/config.toml", file=sys.stderr)
            return False
        print("[信息] 使用 tenant_access_token（应用权限）")
        token = get_tenant_access_token(app_id, app_secret)
        if not token:
            return False

    # 3. 解析 wiki token
    wiki_token = parse_wiki_token(wiki_url_or_token)
    print(f"[信息] Wiki Token: {wiki_token}")

    # 4. 获取节点信息，提取 space_id
    node_info = get_wiki_node(token, wiki_token)
    if not node_info:
        print("[错误] 无法获取 wiki 节点信息", file=sys.stderr)
        return False

    space_id = node_info.get("space_id")
    if not space_id:
        print("[错误] 无法获取 space_id", file=sys.stderr)
        return False

    # 获取空间详细信息
    space_info = get_wiki_space_info(token, space_id)
    space_name = space_info.get("name") if space_info else (node_info.get("space_name") or "Unknown")
    print(f"[信息] 知识库: {space_name}")
    print(f"[信息] Space ID: {space_id}")

    # 5. 递归获取所有节点
    print("[信息] 正在递归获取所有节点...")

    if filter_nodes:
        # 只提取指定节点及其子树
        all_nodes = []
        for node_token in filter_nodes:
            # 获取该节点信息
            node = get_wiki_node(token, node_token)
            if node:
                node["_depth"] = 0
                node["_parent_token"] = None
                all_nodes.append(node)
                if node.get("has_child"):
                    children = get_all_nodes_recursive(token, space_id, node_token, depth=1)
                    all_nodes.extend(children)
            else:
                print(f"[警告] 无法获取节点: {node_token}")
        print(f"[信息] 过滤模式 - 共找到 {len(all_nodes)} 个节点（含子节点）")
    else:
        all_nodes = get_all_nodes_recursive(token, space_id)
        print(f"[信息] 共找到 {len(all_nodes)} 个节点（含子节点）")

    # 6. 分类统计
    docx_nodes = [n for n in all_nodes if n.get("obj_type") == "docx"]
    folder_nodes = [n for n in all_nodes if n.get("obj_type") in ("wiki", "folder")]
    other_nodes = [n for n in all_nodes if n.get("obj_type") not in ("docx", "wiki", "folder")]
    print(f"[信息]  - docx 文档: {len(docx_nodes)}")
    print(f"[信息]  - 文件夹: {len(folder_nodes)}")
    print(f"[信息]  - 其他类型: {len(other_nodes)}")

    # 7. 创建输出目录
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    print(f"[信息] 输出目录: {output_path}")

    # 8. 提取每个 docx 文档
    results = []
    success_count = 0
    skip_count = 0
    error_count = 0

    for i, node in enumerate(docx_nodes, 1):
        depth = node.get("_depth", 0)
        title = node.get("title", "untitled") or "untitled"
        # 过滤终端无法显示的字符
        safe_title = title.encode(sys.stdout.encoding or 'utf-8', errors='replace').decode(sys.stdout.encoding or 'utf-8')
        indent = "  " * depth
            # 检查是否已存在
        safe_name = safe_filename(title)
        md_path = output_path / f"{safe_name}.md"
        if md_path.exists() and md_path.stat().st_size > 0:
            print(f"  [跳过] 已存在: {safe_title}")
            results.append({"success": True, "skipped": True, "title": title, "reason": "已存在"})
            success_count += 1
            continue

        print(f"\n[{i}/{len(docx_nodes)}] {indent}{safe_title}")
        result = extract_wiki_document(token, node, output_path)
        results.append(result)
        if result.get("success"):
            success_count += 1
        elif result.get("skipped"):
            skip_count += 1
        else:
            error_count += 1
        time.sleep(0.2)  # 避免频率限制

    # 9. 保存汇总报告
    report = {
        "space_id": space_id,
        "space_name": space_name,
        "wiki_token": wiki_token,
        "extracted_at": datetime.now().isoformat(),
        "total_nodes": len(all_nodes),
        "docx_nodes": len(docx_nodes),
        "other_nodes": len(other_nodes),
        "success": success_count,
        "skipped": skip_count,
        "error": error_count,
        "results": results,
    }
    report_path = output_path / "_wiki_extraction_report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    # 10. 打印汇总
    print(f"\n{'='*50}")
    print(f"提取完成!")
    print(f"  总计节点: {len(all_nodes)}")
    print(f"  docx 文档: {len(docx_nodes)}")
    print(f"  成功提取: {success_count}")
    print(f"  跳过: {skip_count}")
    print(f"  失败: {error_count}")
    print(f"  报告: {report_path}")
    print(f"{'='*50}")

    return True


def main():
    parser = argparse.ArgumentParser(description="飞书知识库批量提取")
    parser.add_argument("wiki_url_or_token", help="飞书 wiki 链接或 token")
    parser.add_argument("output_dir", help="输出目录")
    parser.add_argument("--config", default=CC_CONNECT_CONFIG_PATH, help="配置文件路径")
    parser.add_argument("--filter-nodes", nargs="+", help="只提取指定节点 token 及其子树（可多个）")
    args = parser.parse_args()

    success = extract_wiki_space(args.wiki_url_or_token, args.output_dir, args.config, filter_nodes=args.filter_nodes)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
