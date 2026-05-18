#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书文档提取工具 v2 - 增强版
支持完整文档渲染、图片下载、结构化输出
"""

import json
import os
import sys
import re
import requests
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

TENANT_ACCESS_TOKEN = "t-g1044se97GERG7QCLENZDBUSJPAKHTILONZVCNNR"

HEADERS = {
    "Authorization": f"Bearer {TENANT_ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

def get_block_children(doc_token, block_id, page_size=500):
    """获取块的所有子块"""
    url = f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_token}/blocks/{block_id}/children"
    all_items = []
    page_token = None

    while True:
        params = {"page_size": page_size}
        if page_token:
            params["page_token"] = page_token

        resp = requests.get(url, headers=HEADERS, params=params, timeout=30)
        data = resp.json()

        if data.get('code') != 0:
            print(f"Error getting children: {data}", file=sys.stderr)
            return None, data

        items = data.get('data', {}).get('items', [])
        all_items.extend(items)

        if not data.get('data', {}).get('has_more', False):
            break
        page_token = data.get('data', {}).get('page_token')

    return all_items, None

def extract_text(elements):
    """从text elements中提取文本"""
    text = ""
    if not elements:
        return text
    for elem in elements:
        if 'text_run' in elem:
            content = elem['text_run'].get('content', '')
            # 处理样式
            style = elem['text_run'].get('text_element_style', {})
            if style.get('bold'):
                content = f"**{content}**"
            if style.get('italic'):
                content = f"*{content}*"
            if style.get('strikethrough'):
                content = f"~~{content}~~"
            if style.get('inline_code'):
                content = f"`{content}`"
            if style.get('underline'):
                content = f"<u>{content}</u>"
            text += content
        elif 'mention_doc' in elem:
            text += elem['mention_doc'].get('title', '')
        elif 'mention_user' in elem:
            text += elem['mention_user'].get('name', '@用户')
    return text

def render_block(block, doc_token, depth=0):
    """将块渲染为Markdown，返回 (md_lines, image_tokens)"""
    block_type = block.get('block_type')
    block_id = block.get('block_id')
    md_lines = []
    image_tokens = []

    # 获取子块（递归）
    children = []
    if block_type in [1, 19, 27]:  # Page, Table, Table cell
        child_items, _ = get_block_children(doc_token, block_id)
        if child_items:
            children = child_items

    if block_type == 1:  # Page
        for child in children:
            child_md, child_imgs = render_block(child, doc_token, depth)
            md_lines.extend(child_md)
            image_tokens.extend(child_imgs)

    elif block_type == 2:  # Text
        elements = block.get('text', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(text)

    elif block_type == 3:  # Heading1
        elements = block.get('heading1', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"# {text}")

    elif block_type == 4:  # Heading2
        elements = block.get('heading2', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"## {text}")

    elif block_type == 5:  # Heading3
        elements = block.get('heading3', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"### {text}")

    elif block_type == 6:  # Heading4
        elements = block.get('heading4', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"#### {text}")

    elif block_type == 7:  # Heading5
        elements = block.get('heading5', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"##### {text}")

    elif block_type == 8:  # Heading6
        elements = block.get('heading6', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"###### {text}")

    elif block_type == 9:  # Heading7
        elements = block.get('heading7', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"###### {text}")

    elif block_type == 11:  # Ordered list
        elements = block.get('ordered', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"1. {text}")
        # 子块作为列表项内容
        for child in children:
            child_md, child_imgs = render_block(child, doc_token, depth + 1)
            for line in child_md:
                if line.strip():
                    md_lines.append(f"   {line}")
            image_tokens.extend(child_imgs)

    elif block_type == 12:  # Unordered list
        elements = block.get('bullet', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"- {text}")
        for child in children:
            child_md, child_imgs = render_block(child, doc_token, depth + 1)
            for line in child_md:
                if line.strip():
                    md_lines.append(f"  {line}")
            image_tokens.extend(child_imgs)

    elif block_type == 14:  # Code block
        elements = block.get('code', {}).get('elements', [])
        language = block.get('code', {}).get('language', '')
        text = extract_text(elements)
        md_lines.append(f"```{language}")
        md_lines.append(text)
        md_lines.append("```")

    elif block_type == 15:  # Quote
        elements = block.get('quote', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"> {text}")

    elif block_type == 16:  # Todo
        elements = block.get('todo', {}).get('elements', [])
        checked = block.get('todo', {}).get('checked', False)
        text = extract_text(elements)
        check = "[x]" if checked else "[ ]"
        if text.strip():
            md_lines.append(f"- {check} {text}")

    elif block_type == 17:  # Divider
        md_lines.append("---")

    elif block_type == 18:  # Image
        image = block.get('image', {})
        file_token = image.get('token', '')
        width = image.get('width', 0)
        if file_token:
            image_tokens.append({
                'token': file_token,
                'width': width,
                'block_id': block_id
            })
        # 占位符，实际图片路径后续替换
        md_lines.append(f"![image](images/{file_token}.png)")

    elif block_type == 19:  # Table
        table = block.get('table', {})
        row_cnt = table.get('row_size', 0)
        col_cnt = table.get('column_size', 0)
        md_lines.append(f"<!-- Table: {row_cnt} rows x {col_cnt} columns -->")
        # 表格子块是table_cell，每个cell有子块
        table_data = []
        for i, cell in enumerate(children):
            cell_children, _ = get_block_children(doc_token, cell['block_id'])
            cell_text = ""
            for cc in cell_children:
                if cc.get('block_type') == 2:
                    cell_text += extract_text(cc.get('text', {}).get('elements', []))
            row_idx = i // col_cnt if col_cnt > 0 else 0
            col_idx = i % col_cnt if col_cnt > 0 else 0
            while len(table_data) <= row_idx:
                table_data.append([])
            while len(table_data[row_idx]) <= col_idx:
                table_data[row_idx].append("")
            table_data[row_idx][col_idx] = cell_text.strip()

        # 渲染表格
        for i, row in enumerate(table_data):
            md_lines.append("| " + " | ".join(row) + " |")
            if i == 0:
                md_lines.append("| " + " | ".join(["---"] * len(row)) + " |")

    elif block_type == 22:  # Callout
        elements = block.get('callout', {}).get('elements', [])
        text = extract_text(elements)
        if text.strip():
            md_lines.append(f"> **Note:** {text}")

    elif block_type == 23:  # Chat group mention (skip)
        pass

    elif block_type == 27:  # Table cell (handled by parent table)
        for child in children:
            child_md, child_imgs = render_block(child, doc_token, depth)
            md_lines.extend(child_md)
            image_tokens.extend(child_imgs)

    else:
        # Unknown block type, try to extract text
        for key in block:
            if isinstance(block[key], dict) and 'elements' in block[key]:
                text = extract_text(block[key].get('elements', []))
                if text.strip():
                    md_lines.append(text)

    return md_lines, image_tokens

def download_image(file_token, output_dir):
    """下载图片"""
    url = f"https://open.feishu.cn/open-apis/drive/v1/medias/{file_token}/download"
    headers = {"Authorization": f"Bearer {TENANT_ACCESS_TOKEN}"}

    resp = requests.get(url, headers=headers, timeout=60, stream=True)
    if resp.status_code == 200:
        # 获取文件名
        cd = resp.headers.get('Content-Disposition', '')
        m = re.search(r'filename="?([^"]+)"?', cd)
        if m:
            filename = m.group(1)
        else:
            ct = resp.headers.get('Content-Type', '')
            ext = 'png'
            if 'jpeg' in ct or 'jpg' in ct:
                ext = 'jpg'
            elif 'gif' in ct:
                ext = 'gif'
            filename = f"{file_token}.{ext}"

        filepath = output_dir / filename
        with open(filepath, 'wb') as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)
        return filename
    else:
        print(f"Download failed for {file_token}: {resp.status_code}", file=sys.stderr)
        return None

def extract_document(wiki_url, output_dir):
    """主提取函数"""
    match = re.search(r'/wiki/([a-zA-Z0-9]+)', wiki_url)
    if not match:
        return {"success": False, "error": "INVALID_URL"}

    wiki_token = match.group(1)

    # 1. 获取wiki节点
    resp = requests.get(
        "https://open.feishu.cn/open-apis/wiki/v2/spaces/get_node",
        headers=HEADERS,
        params={"token": wiki_token},
        timeout=30
    )
    node_data = resp.json()
    if node_data.get('code') != 0:
        return {"success": False, "error": "WIKI_ERROR", "detail": node_data}

    node = node_data['data']['node']
    obj_token = node['obj_token']
    obj_type = node['obj_type']
    title = node.get('title', 'Untitled')

    print(f"文档: {title}")
    print(f"类型: {obj_type}, Token: {obj_token}")

    if obj_type != 'docx':
        return {"success": False, "error": "NOT_DOCX", "type": obj_type}

    # 2. 创建输出目录
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    img_dir = out / "images"
    img_dir.mkdir(exist_ok=True)

    # 3. 获取根块的子块
    print("正在获取文档内容...")
    blocks, err = get_block_children(obj_token, obj_token)
    if blocks is None:
        return {"success": False, "error": "GET_BLOCKS_FAILED", "detail": err}

    print(f"获取到 {len(blocks)} 个顶级块")

    # 4. 渲染Markdown
    all_md = []
    all_images = []
    for block in blocks:
        md, imgs = render_block(block, obj_token)
        all_md.extend(md)
        all_images.extend(imgs)

    # 5. 下载图片
    print(f"发现 {len(all_images)} 张图片，开始下载...")
    downloaded = []
    for img_info in all_images:
        token = img_info['token']
        if token:
            fname = download_image(token, img_dir)
            if fname:
                downloaded.append(fname)
                print(f"  下载: {fname}")

    # 6. 保存Markdown
    md_content = "\n\n".join(all_md)
    md_file = out / "prd.md"
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(f"# {title}\n\n")
        f.write(md_content)

    # 7. 保存JSON
    json_file = out / "prd.json"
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
            "images_count": len(downloaded),
            "images": downloaded
        }, f, ensure_ascii=False, indent=2)

    return {
        "success": True,
        "title": title,
        "blocks_count": len(blocks),
        "images_count": len(downloaded),
        "output_dir": str(out),
        "markdown_file": str(md_file),
        "json_file": str(json_file)
    }

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_feishu_doc_v2.py <wiki_url> <output_dir>")
        sys.exit(1)
    result = extract_document(sys.argv[1], sys.argv[2])
    print(json.dumps(result, ensure_ascii=False, indent=2))
