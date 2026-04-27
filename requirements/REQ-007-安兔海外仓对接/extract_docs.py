#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import requests
import os

TOKEN = "t-g1044ogNNO5U3FIKU5FKHAID5Z4C4AQ7BBA7VY2R"

def get_doc_blocks(doc_token):
    url = f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_token}/blocks"
    headers = {"Authorization": f"Bearer {TOKEN}"}
    all_items = []
    page_token = None
    while True:
        params = {"page_size": 500}
        if page_token:
            params["page_token"] = page_token
        r = requests.get(url, headers=headers, params=params, timeout=30)
        data = r.json()
        if data.get('code') != 0:
            print(f"Error: {data}")
            break
        items = data.get('data', {}).get('items', [])
        all_items.extend(items)
        if not data.get('data', {}).get('has_more', False):
            break
        page_token = data.get('data', {}).get('page_token')
    return all_items

def block_to_text(block):
    btype = block.get('block_type')
    text = ""
    if btype == 1:  # page
        text = ""
    elif btype == 2:  # text
        elements = block.get('text', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += e['text_run']['content']
    elif btype == 3:  # heading1
        elements = block.get('heading1', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "# " + e['text_run']['content']
    elif btype == 4:  # heading2
        elements = block.get('heading2', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "## " + e['text_run']['content']
    elif btype == 5:  # heading3
        elements = block.get('heading3', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "### " + e['text_run']['content']
    elif btype == 6:  # heading4
        elements = block.get('heading4', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "#### " + e['text_run']['content']
    elif btype == 7:  # heading5
        elements = block.get('heading5', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "##### " + e['text_run']['content']
    elif btype == 8:  # heading6
        elements = block.get('heading6', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "###### " + e['text_run']['content']
    elif btype == 11:  # ordered list
        elements = block.get('ordered', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += e['text_run']['content']
    elif btype == 12:  # bullet list
        elements = block.get('bullet', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "- " + e['text_run']['content']
    elif btype == 14:  # code block
        elements = block.get('code', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += e['text_run']['content']
    elif btype == 15:  # quote
        elements = block.get('quote', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "> " + e['text_run']['content']
    elif btype == 16:  # todo
        elements = block.get('todo', {}).get('elements', [])
        for e in elements:
            if e.get('text_run', {}).get('content'):
                text += "- [ ] " + e['text_run']['content']
    elif btype == 22:  # table
        text = "[TABLE]"
    elif btype == 27:  # image
        text = "[IMAGE]"
    elif btype == 28:  # quote container
        text = "[QUOTE_CONTAINER]"
    return text

def extract_doc(doc_token, doc_title, output_path):
    print(f"Extracting: {doc_title} ({doc_token})")
    blocks = get_doc_blocks(doc_token)
    print(f"  Got {len(blocks)} blocks")
    lines = [f"# {doc_title}\n"]
    for block in blocks:
        text = block_to_text(block)
        if text:
            lines.append(text)
    content = "\n".join(lines)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  Saved to {output_path} ({len(content)} chars)")
    return blocks

docs = [
    ("UNeCdW0leoLEpXxQK9BcpZnQn2c", "三方仓对接测试SOP", "extracted/prd.md"),
    ("X0WBd9pFWoEtQ5xp1Bscv1Jrnqc", "antu接口文档", "extracted/tech-design.md"),
    ("DPL2df59roVAUOx5NfMcIsz9naf", "安兔对接问题沟通清单", "extracted/prd-antu.md"),
]

base = "C:/Users/admin/Desktop/test-case-writer-plus/requirements/REQ-007-安兔海外仓对接/"
for token, title, path in docs:
    blocks = extract_doc(token, title, os.path.join(base, path))
    # Save raw blocks
    raw_path = os.path.join(base, path.replace('.md', '.json'))
    with open(raw_path, 'w', encoding='utf-8') as f:
        json.dump(blocks, f, ensure_ascii=False, indent=2)
    print(f"  Raw blocks saved to {raw_path}")
