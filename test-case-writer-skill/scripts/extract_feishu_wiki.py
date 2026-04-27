#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书Wiki文档提取工具
"""

import json
import os
import sys
import re
import requests
from pathlib import Path
from datetime import datetime

# Windows编码配置
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

def load_token():
    """加载用户访问令牌"""
    token_file = Path(__file__).parent.parent / "feishu_user_token.json"
    if token_file.exists():
        with open(token_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('user_access_token')
    return None

def get_wiki_document(wiki_token, user_access_token):
    """获取Wiki文档内容"""
    url = f"https://open.feishu.cn/open-apis/wiki/v2/spaces/get_node"
    headers = {
        "Authorization": f"Bearer {user_access_token}",
        "Content-Type": "application/json"
    }
    params = {
        "token": wiki_token
    }

    response = requests.get(url, headers=headers, params=params, timeout=30)
    return response.json()

def get_doc_content(doc_token, user_access_token, doc_type="docx"):
    """获取文档内容"""
    if doc_type == "docx":
        # 使用 docx API 获取内容
        url = f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_token}/blocks"
        headers = {
            "Authorization": f"Bearer {user_access_token}",
            "Content-Type": "application/json"
        }
        params = {
            "page_size": 500
        }

        all_items = []
        response = requests.get(url, headers=headers, params=params, timeout=30)
        data = response.json()

        if data.get('code') != 0:
            print(f"Error getting doc content: {data}")
            return None

        items = data.get('data', {}).get('items', [])
        all_items.extend(items)

        # 处理分页
        while data.get('data', {}).get('has_more', False):
            page_token = data.get('data', {}).get('page_token')
            params['page_token'] = page_token
            response = requests.get(url, headers=headers, params=params, timeout=30)
            data = response.json()
            if data.get('code') == 0:
                items = data.get('data', {}).get('items', [])
                all_items.extend(items)

        return all_items
    return None

def get_block_children(doc_token, block_id, user_access_token):
    """获取块的所有子块"""
    url = f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_token}/blocks/{block_id}/children"
    headers = {
        "Authorization": f"Bearer {user_access_token}",
        "Content-Type": "application/json"
    }
    params = {
        "page_size": 500
    }

    all_items = []
    response = requests.get(url, headers=headers, params=params, timeout=30)
    data = response.json()

    if data.get('code') != 0:
        return None, data

    items = data.get('data', {}).get('items', [])
    all_items.extend(items)

    # 处理分页
    while data.get('data', {}).get('has_more', False):
        page_token = data.get('data', {}).get('page_token')
        params['page_token'] = page_token
        response = requests.get(url, headers=headers, params=params, timeout=30)
        data = response.json()
        if data.get('code') == 0:
            items = data.get('data', {}).get('items', [])
            all_items.extend(items)

    return all_items, None

def render_block_to_markdown(block, doc_token, user_access_token, depth=0):
    """将块渲染为Markdown"""
    block_type = block.get('block_type')
    block_id = block.get('block_id')

    if block_type == 1:  # Page
        # 获取子块
        children, error = get_block_children(doc_token, block_id, user_access_token)
        if children:
            return "\n".join([render_block_to_markdown(child, doc_token, user_access_token, depth) for child in children])
        return ""

    elif block_type == 2:  # Text
        elements = block.get('text', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return text

    elif block_type == 3:  # Heading1
        elements = block.get('heading1', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"# {text}"

    elif block_type == 4:  # Heading2
        elements = block.get('heading2', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"## {text}"

    elif block_type == 5:  # Heading3
        elements = block.get('heading3', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"### {text}"

    elif block_type == 6:  # Heading4
        elements = block.get('heading4', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"#### {text}"

    elif block_type == 7:  # Heading5
        elements = block.get('heading5', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"##### {text}"

    elif block_type == 8:  # Heading6
        elements = block.get('heading6', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"###### {text}"

    elif block_type == 9:  # Heading7
        elements = block.get('heading7', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"###### {text}"

    elif block_type == 11:  # Ordered list
        elements = block.get('ordered', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        indent = "  " * depth
        return f"{indent}1. {text}"

    elif block_type == 12:  # Unordered list
        elements = block.get('bullet', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        indent = "  " * depth
        return f"{indent}- {text}"

    elif block_type == 14:  # Code block
        elements = block.get('code', {}).get('elements', [])
        language = block.get('code', {}).get('language', '')
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"```{language}\n{text}\n```"

    elif block_type == 15:  # Quote
        elements = block.get('quote', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"> {text}"

    elif block_type == 16:  # Todo
        elements = block.get('todo', {}).get('elements', [])
        checked = block.get('todo', {}).get('checked', False)
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        check = "[x]" if checked else "[ ]"
        return f"- {check} {text}"

    elif block_type == 17:  # Divider
        return "---"

    elif block_type == 18:  # Image
        image = block.get('image', {})
        return "![image]"

    elif block_type == 19:  # Table
        # 表格需要特殊处理
        table = block.get('table', {})
        return "[Table]"

    elif block_type == 22:  # Callout
        elements = block.get('callout', {}).get('elements', [])
        text = ""
        for elem in elements:
            if 'text_run' in elem:
                text += elem['text_run'].get('content', '')
        return f"> **Note:** {text}"

    else:
        return f""

def download_image(file_token, user_access_token, output_path):
    """下载图片"""
    url = f"https://open.feishu.cn/open-apis/drive/v1/medias/{file_token}/download"
    headers = {
        "Authorization": f"Bearer {user_access_token}"
    }

    response = requests.get(url, headers=headers, timeout=60, stream=True)

    if response.status_code == 200:
        # 从Content-Disposition头获取文件名
        content_disposition = response.headers.get('Content-Disposition', '')
        filename_match = re.search(r'filename="?([^"]+)"?', content_disposition)
        if filename_match:
            filename = filename_match.group(1)
        else:
            # 从Content-Type推断扩展名
            content_type = response.headers.get('Content-Type', '')
            if 'png' in content_type:
                ext = 'png'
            elif 'jpeg' in content_type or 'jpg' in content_type:
                ext = 'jpg'
            elif 'gif' in content_type:
                ext = 'gif'
            else:
                ext = 'png'
            filename = f"{file_token}.{ext}"

        file_path = output_path / filename
        with open(file_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        return filename
    return None

def extract_document(wiki_url, output_dir):
    """提取飞书文档"""
    # 解析wiki token
    match = re.search(r'/wiki/([a-zA-Z0-9]+)', wiki_url)
    if not match:
        return {"success": False, "error": "INVALID_URL", "message": "无法解析wiki链接"}

    wiki_token = match.group(1)

    # 加载token
    user_access_token = load_token()
    if not user_access_token:
        return {"success": False, "error": "NO_TOKEN", "message": "未找到访问令牌，请先授权"}

    # 获取wiki节点信息
    print(f"正在获取Wiki节点信息: {wiki_token}...")
    node_info = get_wiki_document(wiki_token, user_access_token)
    print(f"Wiki节点响应: {json.dumps(node_info, ensure_ascii=False)[:500]}")

    if node_info.get('code') != 0:
        return {"success": False, "error": "API_ERROR", "message": f"获取Wiki节点失败: {node_info}"}

    node_data = node_info.get('data', {}).get('node', {})
    obj_type = node_data.get('obj_type', '')
    obj_token = node_data.get('obj_token', '')
    title = node_data.get('title', 'Unknown')

    print(f"文档类型: {obj_type}, 标题: {title}")

    if obj_type != 'docx':
        return {"success": False, "error": "NOT_DOCX", "message": f"Wiki节点类型为 {obj_type}，需要docx类型"}

    # 创建输出目录
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    images_path = output_path / "images"
    images_path.mkdir(exist_ok=True)

    # 获取文档内容
    print(f"正在获取文档内容: {obj_token}...")
    blocks = get_doc_content(obj_token, user_access_token, "docx")

    if blocks is None:
        return {"success": False, "error": "DOC_EMPTY", "message": "文档内容为空或获取失败"}

    print(f"获取到 {len(blocks)} 个顶级块")

    # 渲染Markdown
    print("正在渲染Markdown...")
    markdown_lines = []
    image_tokens = []

    for block in blocks:
        md = render_block_to_markdown(block, obj_token, user_access_token)
        if md:
            markdown_lines.append(md)

        # 检查是否有图片
        block_type = block.get('block_type')
        if block_type == 18:  # Image
            image = block.get('image', {})
            file_token = image.get('token', '')
            if file_token:
                image_tokens.append(file_token)

    # 下载图片
    print(f"发现 {len(image_tokens)} 张图片，开始下载...")
    downloaded_images = []
    for file_token in image_tokens:
        filename = download_image(file_token, user_access_token, images_path)
        if filename:
            downloaded_images.append(filename)
            print(f"  下载图片: {filename}")

    # 保存Markdown
    markdown_content = "\n\n".join(markdown_lines)
    md_file = output_path / "prd.md"
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(f"# {title}\n\n")
        f.write(markdown_content)

    # 保存JSON
    json_file = output_path / "prd.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump({
            "metadata": {
                "title": title,
                "source": wiki_url,
                "type": obj_type,
                "token": obj_token,
                "wiki_token": wiki_token,
                "extracted_at": datetime.now().isoformat()
            },
            "blocks_count": len(blocks),
            "images_count": len(downloaded_images),
            "images": downloaded_images
        }, f, ensure_ascii=False, indent=2)

    return {
        "success": True,
        "title": title,
        "blocks_count": len(blocks),
        "images_count": len(downloaded_images),
        "output_dir": str(output_path),
        "markdown_file": str(md_file),
        "json_file": str(json_file)
    }

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_feishu_wiki.py <wiki_url> <output_dir>")
        sys.exit(1)

    wiki_url = sys.argv[1]
    output_dir = sys.argv[2]

    result = extract_document(wiki_url, output_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
