#!/usr/bin/env python3
"""提取所有PRD的关键摘要，用于知识库更新"""
import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

output = []

req_dirs = [d for d in os.listdir('requirements')
            if d.startswith('REQ') and os.path.isdir(f'requirements/{d}')]
req_dirs.sort()

for req_dir in req_dirs:
    path = f'requirements/{req_dir}/extracted/prd.md'
    if not os.path.exists(path):
        continue

    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')

    # Extract title (first heading or first line)
    title = req_dir
    for l in lines[:5]:
        if l.strip() and not l.startswith('|'):
            title = l.strip().lstrip('#').strip()
            break

    # Extract all headers
    headers = []
    for l in lines:
        if l.strip().startswith('#'):
            headers.append(l.strip().lstrip('#').strip())

    # Extract key paragraphs (containing keywords)
    keywords = ['规则', '约束', '校验', '限制', '必须', '禁止', '只能', '触发', '条件',
                '状态', '流程', '逻辑', '接口', 'API', '字段', '异常', '错误']
    key_paragraphs = []
    for l in lines:
        stripped = l.strip()
        if len(stripped) > 10 and len(stripped) < 200:
            if any(k in stripped for k in keywords):
                key_paragraphs.append(stripped)

    # Extract tables with business logic
    tables = []
    i = 0
    while i < len(lines):
        if '|' in lines[i] and i + 1 < len(lines) and '---' in lines[i+1]:
            header = [c.strip() for c in lines[i].split('|') if c.strip()]
            i += 2
            rows = []
            while i < len(lines) and '|' in lines[i]:
                cells = [c.strip() for c in lines[i].split('|') if c.strip()]
                if cells and cells != header:
                    rows.append(cells)
                i += 1
            # Only keep tables with business content
            if header and rows and len(rows) <= 20:
                h_str = ' | '.join(header)
                tables.append(f'  [{h_str}] ({len(rows)} rows)')
        else:
            i += 1

    output.append(f"\n{'='*60}")
    output.append(f"需求: {req_dir}")
    output.append(f"标题: {title}")
    output.append(f"长度: {len(lines)} 行")
    output.append(f"\n标题结构:")
    for h in headers[:15]:
        output.append(f"  - {h}")
    if len(headers) > 15:
        output.append(f"  ... ({len(headers)-15} more)")

    if tables:
        output.append(f"\n关键表格:")
        for t in tables[:10]:
            output.append(t)

    if key_paragraphs:
        output.append(f"\n关键规则/逻辑段落:")
        for p in key_paragraphs[:15]:
            output.append(f"  - {p}")

with open('knowledgebase/99-知识提取报告/prd-summaries.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output))

print(f"Summaries saved to knowledgebase/99-知识提取报告/prd-summaries.md")
print(f"Processed {len(req_dirs)} requirements")
