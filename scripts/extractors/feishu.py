#!/usr/bin/env python3
"""
飞书文档提取脚本 - v4（结构化错误处理版）

变更：
1. 所有错误返回结构化结果（含 error_code / error_message / suggestion）
2. 区分飞书 API 错误码，给出针对性提示
3. 命令行输出 JSON，便于 Claude 解析
4. 库调用时返回统一格式字典

错误码体系：
  CONFIG_*    → 配置问题（config.toml）
  INVALID_URL → URL 格式不对
  AUTH_*      → 认证失败
  DOC_*       → 文档不存在/无权限/为空
  WIKI_*      → Wiki 节点问题
  API_*       → 飞书 API 返回错误
  NETWORK_*   → 网络/超时问题
  PAGE_*      → 文档内容结构异常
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

if __package__ in (None, ""):
    sys.path[0] = str(Path(__file__).resolve().parents[2])

from scripts.common.paths import KNOWLEDGE_DIR as KB_ROOT, REQUIREMENTS_DIR
from scripts.config import get, resolve_path

# 图片分析闸门
from scripts.extractors._image_gate import check_image_analysis_gate
from scripts.extractors._artifact_contract import (
    add_artifact_type_arg,
    make_meta,
    resolve_output_paths,
)

FEISHU_API_BASE = "https://open.feishu.cn/open-apis"
CC_CONNECT_CONFIG_PATH = str(resolve_path("FEISHU_CONFIG_PATH", "~/.cc-connect/config.toml"))

# ---------------------------------------------------------------------------
# 知识库按需检索（集成）
# ---------------------------------------------------------------------------

# 核心知识目录（L2 knowledge/ 下的子目录，用于 retrieve_knowledge）
KB_CORE_DIRS = [
    "business-entities", "api-patterns", "data-samples",
    "defect-root-causes", "test-methods", "engineering",
    "business", "postmortems", "extraction-reports",
    "platforms", "state-machines",
    "_distilled", "_indexes", "_templates",
]

# 业务关键词映射（用于从PRD标题自动匹配知识库文件）
KB_KEYWORDS = {
    "order": ["订单", "Order", "order"],
    "inventory": ["库存", "Inventory", "inventory", "同步", "sync"],
    "product": ["产品", "Product", "product", "SKU", "sku", "商品"],
    "promotion": ["促销", "Promotion", "promotion", "活动", "coupon", "优惠券"],
    "procurement": ["采购", "Procurement", "procurement", "采购单", "供应商"],
    "vip": ["VIP", "vip", "套餐", "订阅", "会员"],
    "tax": ["税务", "Tax", "tax", "票据类型 A", "票据类型 B", "发票"],
    "logistics": ["物流", "Logistics", "logistics", "发货", "快递", "面单"],
    "warehouse": ["仓库", "Warehouse", "warehouse", "海外仓", "WMS"],
    "payment": ["支付", "Payment", "payment", "收款", "资金"],
    "report": ["报表", "Report", "report", "统计", "数据"],
    "platform": ["平台", "platform", "外部渠道", "集成", "integration"],
}


def extract_keywords_from_prd(title, sections):
    """从PRD标题和章节中提取关键词"""
    keywords = set()

    # 从标题提取
    text = title or ""
    for domain, terms in KB_KEYWORDS.items():
        for term in terms:
            if term.lower() in text.lower():
                keywords.add(domain)
                break

    # 从章节标题提取
    for section in sections[:20]:  # 只取前20个章节
        heading = section.get("title", "")
        for domain, terms in KB_KEYWORDS.items():
            for term in terms:
                if term.lower() in heading.lower():
                    keywords.add(domain)
                    break

    return list(keywords)


def retrieve_knowledge(keywords, top_k=5):
    """根据关键词检索核心知识库文件，返回 (path, content) 列表"""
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
            results.append({
                "path": str(rel_path),
                "score": score,
                "content": content,
            })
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


# ---------------------------------------------------------------------------
# 错误定义
# ---------------------------------------------------------------------------

FEISHU_ERRORS = {
    # 配置
    "CONFIG_NOT_FOUND": {
        "message": "未找到 cc-connect 配置文件",
        "suggestion": "请确认 ~/.cc-connect/config.toml 存在，且包含 app_id 和 app_secret",
    },
    "CONFIG_READ_ERROR": {
        "message": "读取配置文件失败",
        "suggestion": "请检查 ~/.cc-connect/config.toml 的权限和格式",
    },
    "CONFIG_MISSING_APP_ID": {
        "message": "配置文件中缺少 app_id",
        "suggestion": "请在 ~/.cc-connect/config.toml 中配置 app_id",
    },
    "CONFIG_MISSING_APP_SECRET": {
        "message": "配置文件中缺少 app_secret",
        "suggestion": "请在 ~/.cc-connect/config.toml 中配置 app_secret",
    },
    # URL
    "INVALID_URL": {
        "message": "链接格式不正确，不是有效的飞书文档链接",
        "suggestion": "请发送飞书 docx 或 wiki 链接，格式如 https://xxx.feishu.cn/docx/xxx",
    },
    # 认证
    "AUTH_FAILED": {
        "message": "飞书认证失败，无法获取访问令牌",
        "suggestion": "请检查 app_id 和 app_secret 是否正确，或确认飞书应用未被停用",
    },
    # 文档
    "DOC_NOT_FOUND": {
        "message": "文档不存在或已被删除",
        "suggestion": "请检查文档链接是否正确，确认文档是否被删除、移动或取消了分享",
    },
    "DOC_NO_PERMISSION": {
        "message": "没有权限访问此文档",
        "suggestion": "请在飞书文档中把机器人（或对应应用）添加为协作者：分享 → 添加协作者",
    },
    "DOC_EMPTY": {
        "message": "文档内容为空",
        "suggestion": "文档尚未编辑内容，请确认文档中有实际内容后再试",
    },
    # Wiki
    "WIKI_NODE_NOT_FOUND": {
        "message": "Wiki 节点不存在",
        "suggestion": "请检查 wiki 链接是否正确，确认页面是否被删除",
    },
    "WIKI_NOT_DOCX": {
        "message": "Wiki 节点类型不是 docx，暂不支持",
        "suggestion": "当前仅支持 docx 类型的文档，wiki 表格或其他类型请转成 docx 后再试",
    },
    # API
    "API_RATE_LIMIT": {
        "message": "飞书 API 调用频率超限",
        "suggestion": "请求过于频繁，请稍等几秒后重试",
    },
    "API_ERROR": {
        "message": "飞书 API 返回未知错误",
        "suggestion": "请稍后重试，或检查飞书开放平台状态",
    },
    # 网络
    "NETWORK_ERROR": {
        "message": "网络连接失败，无法访问飞书 API",
        "suggestion": "请检查本地网络连接，或确认是否能访问 open.feishu.cn",
    },
    "TIMEOUT": {
        "message": "请求飞书 API 超时",
        "suggestion": "飞书 API 响应缓慢，请稍后重试",
    },
    # 内容结构
    "PAGE_BLOCK_NOT_FOUND": {
        "message": "文档结构异常，未找到页面内容",
        "suggestion": "文档可能已损坏，请尝试在飞书中重新创建或复制文档",
    },
}


def make_error(error_code, url=None, extra=None):
    """构造统一错误结果"""
    err = FEISHU_ERRORS.get(error_code, FEISHU_ERRORS["API_ERROR"]).copy()
    result = {
        "success": False,
        "error_code": error_code,
        "error_message": err["message"],
        "suggestion": err["suggestion"],
    }
    if url:
        result["url"] = url
    if extra:
        result["extra"] = extra
    return result


def make_success(data):
    """构造统一成功结果"""
    data["success"] = True
    return data


# ---------------------------------------------------------------------------
# 飞书 API 错误码映射
# ---------------------------------------------------------------------------

def map_feishu_error_code(code, msg=""):
    """把飞书 API 返回的 code 映射到内部错误码"""
    # 常见错误码对照
    # 99991400 = 应用无权限
    # 230001 = 文档不存在
    # 230002 = 文档无权限
    # 230003 = 文档被删除
    # 230101 = 访问令牌无效
    # 230104 = 访问令牌过期
    # 40001 = tenant_access_token 无效
    # 40002 = app_access_token 无效
    # 40003 = 应用未激活
    # 40005 = app_id/app_secret 错误
    # 40006 = IP 不在白名单
    # 99991401 = 请求过于频繁
    # 230201 = wiki 节点不存在
    # 230202 = wiki 节点无权限
    # 230203 = wiki 空间不存在
    code_str = str(code)
    mapping = {
        "99991400": "AUTH_FAILED",
        "99991401": "API_RATE_LIMIT",
        "230001": "DOC_NOT_FOUND",
        "230002": "DOC_NO_PERMISSION",
        "230003": "DOC_NOT_FOUND",
        "230101": "AUTH_FAILED",
        "230104": "AUTH_FAILED",
        "40001": "AUTH_FAILED",
        "40002": "AUTH_FAILED",
        "40003": "AUTH_FAILED",
        "40005": "AUTH_FAILED",
        "40006": "AUTH_FAILED",
        "230201": "WIKI_NODE_NOT_FOUND",
        "230202": "DOC_NO_PERMISSION",
        "230203": "WIKI_NODE_NOT_FOUND",
    }
    return mapping.get(code_str, "API_ERROR")


# ---------------------------------------------------------------------------
# HTTP 请求（返回 result 或 error dict）
# ---------------------------------------------------------------------------

def http_request(method, url, headers=None, data=None, timeout=60, max_retries=3):
    """
    统一 HTTP 请求封装。
    成功 → 返回解析后的 JSON dict
    失败 → 返回 error dict（含 error_code）
    """
    headers = headers or {}
    req_data = data.encode("utf-8") if data else None

    last_exception = None
    for retry in range(max_retries):
        try:
            req = urllib.request.Request(
                url, data=req_data, headers=headers, method=method
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read().decode("utf-8")
                try:
                    return json.loads(body)
                except json.JSONDecodeError:
                    return make_error("API_ERROR", extra=f"返回非 JSON: {body[:200]}")
        except urllib.error.HTTPError as e:
            # HTTP 错误（4xx/5xx）
            try:
                body = e.read().decode("utf-8")
                err_data = json.loads(body)
                feishu_code = err_data.get("code", "")
                feishu_msg = err_data.get("msg", "")
                error_code = map_feishu_error_code(feishu_code, feishu_msg)
                return make_error(error_code, extra=f"飞书错误码 {feishu_code}: {feishu_msg}")
            except Exception:
                if e.code == 401:
                    return make_error("AUTH_FAILED", extra=f"HTTP {e.code}")
                elif e.code == 403:
                    return make_error("DOC_NO_PERMISSION", extra=f"HTTP {e.code}")
                elif e.code == 404:
                    return make_error("DOC_NOT_FOUND", extra=f"HTTP {e.code}")
                elif e.code == 429:
                    return make_error("API_RATE_LIMIT", extra=f"HTTP {e.code}")
                elif e.code >= 500:
                    return make_error("API_ERROR", extra=f"HTTP {e.code}")
                else:
                    return make_error("API_ERROR", extra=f"HTTP {e.code}")
        except urllib.error.URLError as e:
            last_exception = e
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
            # 重试耗尽
            reason = str(e.reason) if hasattr(e, "reason") else str(e)
            if "timed out" in reason.lower() or "timeout" in reason.lower():
                return make_error("TIMEOUT", extra=reason)
            return make_error("NETWORK_ERROR", extra=reason)
        except Exception as e:
            last_exception = e
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
            return make_error("NETWORK_ERROR", extra=str(e))

    # 不应该到达这里，但为了保险
    return make_error("NETWORK_ERROR", extra=str(last_exception))


# ---------------------------------------------------------------------------
# 配置解析
# ---------------------------------------------------------------------------

def parse_config_toml(config_path):
    """
    解析 cc-connect 配置文件。
    成功 → 返回 (app_id, app_secret)
    失败 → 返回 error dict
    """
    try:
        content = Path(config_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return make_error("CONFIG_NOT_FOUND", extra=f"路径: {config_path}")
    except PermissionError:
        return make_error("CONFIG_READ_ERROR", extra=f"无读取权限: {config_path}")
    except Exception as e:
        return make_error("CONFIG_READ_ERROR", extra=str(e))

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

    if not app_id:
        return make_error("CONFIG_MISSING_APP_ID")
    if not app_secret:
        return make_error("CONFIG_MISSING_APP_SECRET")

    return app_id, app_secret


# ---------------------------------------------------------------------------
# 飞书 API 封装（返回 result 或 error dict）
# ---------------------------------------------------------------------------

def get_tenant_access_token(app_id, app_secret):
    url = f"{FEISHU_API_BASE}/auth/v3/tenant_access_token/internal"
    data = json.dumps({"app_id": app_id, "app_secret": app_secret})
    result = http_request("POST", url, headers={"Content-Type": "application/json"}, data=data, timeout=30)
    if "success" in result and result["success"] is False:
        return result  # 错误 dict
    if result.get("code") != 0:
        error_code = map_feishu_error_code(result.get("code"), result.get("msg", ""))
        return make_error(error_code, extra=f"code={result.get('code')}, msg={result.get('msg', '')}")
    return result["tenant_access_token"]


def feishu_get(url, token):
    result = http_request("GET", url, headers={"Authorization": f"Bearer {token}"})
    if "success" in result and result["success"] is False:
        return result
    return result


def feishu_post(url, token, payload=None):
    data = json.dumps(payload or {})
    result = http_request("POST", url, headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }, data=data)
    if "success" in result and result["success"] is False:
        return result
    return result


# ---------------------------------------------------------------------------
# URL 解析
# ---------------------------------------------------------------------------

def parse_feishu_url(url):
    """
    解析飞书文档 URL。
    成功 → 返回 (doc_type, doc_token)
    失败 → 返回 error dict
    """
    parsed = url.split("?")[0]
    for prefix in ("docx/", "wiki/"):
        idx = parsed.find(prefix)
        if idx >= 0:
            token = parsed[idx + len(prefix):].strip("/").split("/")[0]
            if token:
                return prefix[:-1], token
    return make_error("INVALID_URL", url=url)


# ---------------------------------------------------------------------------
# Wiki → docx 转换
# ---------------------------------------------------------------------------

def wiki_to_docx(token, wiki_token):
    result = feishu_get(
        f"{FEISHU_API_BASE}/wiki/v2/spaces/get_node?token={wiki_token}", token
    )
    if "success" in result and result["success"] is False:
        return result
    if result.get("code") != 0:
        error_code = map_feishu_error_code(result.get("code"), result.get("msg", ""))
        return make_error(error_code, extra=f"wiki 节点查询失败: code={result.get('code')}, msg={result.get('msg', '')}")
    node = result.get("data", {}).get("node", {})
    if node.get("obj_type") != "docx":
        return make_error("WIKI_NOT_DOCX", extra=f"当前类型: {node.get('obj_type')}")
    return node.get("obj_token")


# ---------------------------------------------------------------------------
# Blocks 处理
# ---------------------------------------------------------------------------

def get_all_blocks(token, document_id, page_size=500):
    blocks = []
    page_token = None
    while True:
        url = f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}/blocks?page_size={page_size}"
        if page_token:
            url += f"&page_token={page_token}"
        result = feishu_get(url, token)
        if "success" in result and result["success"] is False:
            # API 错误时返回已获取的部分 blocks，不中断
            break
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
    url = f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}/blocks/{block_id}/children?page_size=500"
    result = feishu_get(url, token)
    if "success" in result and result["success"] is False:
        return []
    if result.get("code") != 0:
        return []
    items = result.get("data", {}).get("items", [])
    return [item.get("block_id") for item in items]


def fetch_blocks_by_ids(token, document_id, ids, blocks_map):
    for block_id in ids:
        if block_id not in blocks_map:
            try:
                url = f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}/blocks/{block_id}"
                result = feishu_get(url, token)
                if "success" in result and result["success"] is False:
                    continue
                if result.get("code") == 0:
                    blocks_map[block_id] = result.get("data", {}).get("block", {})
                time.sleep(0.05)
            except Exception:
                pass


# ---------------------------------------------------------------------------
# 内容渲染
# ---------------------------------------------------------------------------

def get_content_dict(block):
    skip_keys = {"block_id", "block_type", "block_type_name", "parent_id", "children"}
    for k, v in block.items():
        if k not in skip_keys:
            return v
    return {}


def extract_text_runs(content):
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
        except Exception:
            if retry < max_retries - 1:
                time.sleep(2 ** retry)
                continue
    return False


def render_blocks_v3(token, document_id, blocks_map, page_block, image_dir, image_prefix):
    children_ids = page_block.get("children", [])
    fetch_blocks_by_ids(token, document_id, children_ids, blocks_map)

    md_parts = []
    image_records = []

    def render_child(child_id, depth=0):
        if depth > 6:
            return
        child = blocks_map.get(child_id)
        if not child:
            return

        bt = child.get("block_type")
        content = get_content_dict(child)

        if bt == 31:  # table_row
            cell_ids = child.get("children", [])
            if not cell_ids:
                return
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
                        image_records.append({
                            "filename": filename,
                            "token": file_token,
                            "path": f"images/feishu/{filename}",
                        })
                        md_parts.append(f"![{filename}](images/feishu/{filename})\n\n")

        elif bt == 16 or bt == 22:
            md_parts.append("---\n\n")
        elif bt == 25:
            text = extract_text_runs(content)
            if text:
                md_parts.append(f"> 💡 {text}\n\n")
        elif bt == 30:
            md_parts.append("[嵌入表格]\n\n")
        elif bt == 43:
            md_parts.append("[画板/思维导图]\n\n")
        elif bt == 23:
            name = content.get("name", "")
            if name:
                md_parts.append(f"[附件: {name}]\n\n")

        child_children = child.get("children", [])
        if child_children and child_children != []:
            for cc_id in child_children[:50]:
                render_child(cc_id, depth + 1)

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


# ---------------------------------------------------------------------------
# 主提取函数（返回结构化结果）
# ---------------------------------------------------------------------------

def extract_feishu_document(url, output_dir=None, config_path=None, artifact_type=None):
    """
    提取飞书文档内容。

    artifact_type: "prd" 或 "tech-design"，决定固定产物文件名；None 时默认 prd。

    返回格式：
      成功 → {"success": True, "metadata": {...}, "sections": [...], ...}
      失败 → {"success": False, "error_code": "...", "error_message": "...", "suggestion": "..."}
    """
    config_path = config_path or CC_CONNECT_CONFIG_PATH

    # Step 1: 读取配置
    app_id, app_secret = get("FEISHU_APP_ID"), get("FEISHU_APP_SECRET")
    config_result = (app_id, app_secret) if app_id and app_secret else parse_config_toml(config_path)
    if isinstance(config_result, dict) and config_result.get("success") is False:
        config_result["url"] = url
        return config_result
    app_id, app_secret = config_result

    # Step 2: 解析 URL
    url_result = parse_feishu_url(url)
    if isinstance(url_result, dict) and url_result.get("success") is False:
        return url_result
    doc_type, doc_token = url_result

    # Step 3: 获取 token
    token_result = get_tenant_access_token(app_id, app_secret)
    if isinstance(token_result, dict) and token_result.get("success") is False:
        token_result["url"] = url
        return token_result
    token = token_result

    # Step 4: Wiki 转 docx
    document_id = doc_token
    if doc_type == "wiki":
        wiki_result = wiki_to_docx(token, doc_token)
        if isinstance(wiki_result, dict) and wiki_result.get("success") is False:
            wiki_result["url"] = url
            return wiki_result
        document_id = wiki_result

    # Step 5: 创建输出目录
    if output_dir:
        req_dir = Path(output_dir)
        extracted_dir = req_dir / "extracted"
        images_dir = extracted_dir / "images" / "feishu"
        output_images_dir = req_dir / "output" / "images" / "feishu"
        for d in [extracted_dir, images_dir, output_images_dir]:
            d.mkdir(parents=True, exist_ok=True)

    # Step 6: 获取文档信息
    doc_info_result = feishu_get(
        f"{FEISHU_API_BASE}/docx/v1/documents/{document_id}", token
    )
    if isinstance(doc_info_result, dict) and doc_info_result.get("success") is False:
        doc_info_result["url"] = url
        return doc_info_result
    if doc_info_result.get("code") != 0:
        error_code = map_feishu_error_code(doc_info_result.get("code"), doc_info_result.get("msg", ""))
        return make_error(error_code, url=url, extra=f"获取文档信息失败: code={doc_info_result.get('code')}, msg={doc_info_result.get('msg', '')}")
    title = doc_info_result.get("data", {}).get("document", {}).get("title", "飞书文档")

    # Step 7: 获取 blocks
    all_blocks = get_all_blocks(token, document_id)
    blocks_map = {b["block_id"]: b for b in all_blocks}

    # Step 8: 获取 page block
    page_block = blocks_map.get(document_id)
    if not page_block:
        return make_error("PAGE_BLOCK_NOT_FOUND", url=url)

    # Step 9: 渲染内容
    md_content, image_records = render_blocks_v3(
        token, document_id, blocks_map, page_block,
        str(images_dir) if output_dir else "/tmp", "feishu_"
    )

    if not md_content.strip():
        return make_error("DOC_EMPTY", url=url)

    # Step 10: 同步图片
    if output_dir:
        req_dir = Path(output_dir)
        output_images_dir = req_dir / "output" / "images" / "feishu"
        for img in image_records:
            src = images_dir / img["filename"]
            dst = output_images_dir / img["filename"]
            if src.exists():
                dst.write_bytes(src.read_bytes())

    # Step 11: 组装结果
    sections = split_sections_from_markdown(md_content)
    result = {
        "metadata": {
            "source": url,
            "title": title,
            "version": "1.0",
            "author": "feishu-doc-extractor-v4",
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
        # 统一产物契约：artifact_type 决定固定文件名；默认 prd。
        eff_artifact = artifact_type or "prd"
        paths = resolve_output_paths(extracted_dir, eff_artifact, "feishu")
        prd_md_path = Path(paths["md"]) if paths["md"] else extracted_dir / "prd.md"
        prd_json_path = Path(paths["json"])
        prd_md_path.write_text(md_content, encoding="utf-8")
        result["_meta"] = make_meta(url, eff_artifact, "prd")
        prd_json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        result["files"] = {"prd_md": str(prd_md_path), "prd_json": str(prd_json_path)}

        # Step 12: 加载知识库精华版
        kb_source = KB_ROOT / "_distilled" / "knowledge-core.md"
        if kb_source.exists():
            kb_path = extracted_dir / "knowledge-context.md"
            kb_path.write_text(kb_source.read_text(encoding="utf-8"), encoding="utf-8")
            result["files"]["knowledge_context"] = str(kb_path)

        # Step 0.6: 图片分析闸门检查（将结果附加到返回值，由调用方决定是否阻断）
        gate_result = check_image_analysis_gate(req_dir)
        result["image_analysis_gate"] = gate_result
        if not gate_result["passed"]:
            # 飞书提取不直接 exit，而是把失败信息带给调用方
            # 调用方（如 Claude Code）应读取此字段并拒绝继续生成用例
            result["warning"] = "IMAGE_ANALYSIS_REQUIRED"
            print(gate_result["message"], file=sys.stderr)

    return make_success(result)


# ---------------------------------------------------------------------------
# 命令行入口
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="飞书文档提取 v4 - 结构化错误处理")
    parser.add_argument("url", help="飞书文档链接")
    parser.add_argument("requirements_dir", nargs="?", help="需求目录")
    parser.add_argument("--config", default=CC_CONNECT_CONFIG_PATH)
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式（默认）")
    add_artifact_type_arg(parser)
    args = parser.parse_args()

    result = extract_feishu_document(
        args.url, args.requirements_dir, args.config, args.artifact_type
    )

    if result.get("success"):
        # 检查图片分析闸门
        gate = result.get("image_analysis_gate", {})
        if gate and not gate.get("passed"):
            # 图片存在但分析缺失 → 返回 success=True + warning，由 Claude Code 触发降级分析链
            # 不再 exit(1) 阻断，避免 cc-connect 场景下 Claude Code 无机会做分析
            output = {
                "success": True,
                "warning": "IMAGE_ANALYSIS_REQUIRED",
                "message": f"文档提取成功，发现 {gate.get('images_found', 0)} 张图片待分析"
                           f"（已分析 {gate.get('analyzed_count', 0)}，缺失 {len(gate.get('missing_ids', []))}）",
                "suggestion": "Claude Code 应使用 Read Tool 逐张分析图片，生成结构化 image-analysis.json"
                              "（含 image_id/file_hash/type/content_summary/analysis_status；UI 图含 ui_elements）",
                "gate_result": gate,
                "title": result.get("metadata", {}).get("title", "未知"),
                "image_count": len(result.get("images", [])),
                "images_dir": gate.get("images_dir", ""),
                "content_md": gate.get("content_md", ""),
                "image_analysis_json": gate.get("image_analysis_json", ""),
                "missing_ids": gate.get("missing_ids", []),
            }
            # 必须立即输出并退出，避免被下方普通 success 分支覆盖（Task 13 修复）
            print(json.dumps(output, ensure_ascii=False, indent=2))
            sys.exit(0)

        # 成功：输出简洁信息 + 文件路径（仅在无 warning 时执行）
        output = {
            "success": True,
            "title": result.get("metadata", {}).get("title", "未知"),
            "image_count": len(result.get("images", [])),
        }
        if "files" in result:
            output["files"] = result["files"]
        if "knowledge" in result:
            output["knowledge"] = result["knowledge"]
        print(json.dumps(output, ensure_ascii=False, indent=2))
        sys.exit(0)
    else:
        # 失败：输出完整错误信息（供 Claude 解析）
        print(json.dumps(result, ensure_ascii=False, indent=2), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
