#!/usr/bin/env python3
"""
DOCX文档提取工具 - 提取Word文档内容为结构化Markdown和JSON

使用方法:
    python extract_docx.py <input.docx> <output_dir>

示例:
    python extract_docx.py input/prd/需求文档.docx requirements/REQ-001-订单功能/extracted
"""

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
import json
import os
import sys
import re
from pathlib import Path


def extract_docx_to_markdown(docx_path, output_md_path, output_json_path=None):
    """提取DOCX文档为Markdown和JSON"""

    doc = Document(docx_path)

    md_lines = []
    content_structure = {
        "metadata": {
            "source": os.path.basename(docx_path),
            "title": "",
            "version": "",
            "author": ""
        },
        "sections": [],
        "tables": [],
        "images": []
    }

    current_section = None
    current_text = []

    for element in doc.element.body:
        tag = element.tag.split('}')[-1] if '}' in element.tag else element.tag

        if tag == 'p':
            # 处理段落
            para = Paragraph(element, doc)
            text = para.text.strip()

            if not text:
                continue

            # 检测标题
            style_name = para.style.name if para.style else ""
            if style_name and style_name.startswith('Heading'):
                # 保存上一个section
                if current_section and current_text:
                    current_section["content"] = '\n'.join(current_text)
                    content_structure["sections"].append(current_section)

                level = 1
                try:
                    level = int(style_name.replace('Heading', ''))
                except:
                    pass

                current_section = {
                    "level": level,
                    "title": text,
                    "content": ""
                }
                md_lines.append('#' * level + ' ' + text)
                current_text = []

                # 提取文档标题（第一个Heading 1）
                if level == 1 and not content_structure["metadata"]["title"]:
                    content_structure["metadata"]["title"] = text
            else:
                # 普通段落
                md_lines.append(text)
                current_text.append(text)

        elif tag == 'tbl':
            # 处理表格
            table = Table(element, doc)
            table_md, table_data = extract_table(table)

            if table_md:
                md_lines.append('')
                md_lines.extend(table_md)
                md_lines.append('')
                content_structure["tables"].append(table_data)

    # 保存最后一个section
    if current_section and current_text:
        current_section["content"] = '\n'.join(current_text)
        content_structure["sections"].append(current_section)

    # 写入Markdown
    with open(output_md_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))

    print(f"[OK] Markdown saved: {output_md_path}")

    # 写入JSON
    if output_json_path:
        with open(output_json_path, 'w', encoding='utf-8') as f:
            json.dump(content_structure, f, ensure_ascii=False, indent=2)
        print(f"[OK] JSON saved: {output_json_path}")


def extract_table(table):
    """提取表格为Markdown格式"""
    rows = []
    for row in table.rows:
        row_data = []
        for cell in row.cells:
            cell_text = cell.text.strip().replace('\n', ' ')
            row_data.append(cell_text)
        if row_data:
            rows.append(row_data)

    if not rows:
        return None, None

    # 生成Markdown表格
    md = []
    md.append('| ' + ' | '.join(rows[0]) + ' |')
    md.append('|' + '|'.join(['---' for _ in rows[0]]) + '|')
    for row in rows[1:]:
        md.append('| ' + ' | '.join(row) + ' |')

    return md, {
        "headers": rows[0] if rows else [],
        "rows": rows[1:] if len(rows) > 1 else []
    }


def main():
    if len(sys.argv) < 3:
        print("用法: python extract_docx.py <input.docx> <output_dir>")
        print("示例: python extract_docx.py input/prd/需求.docx extracted/")
        sys.exit(1)

    docx_path = sys.argv[1]
    output_dir = sys.argv[2]

    if not os.path.exists(docx_path):
        print(f"[错误] 文件不存在: {docx_path}")
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    # 生成输出文件名
    base_name = Path(docx_path).stem
    output_md = os.path.join(output_dir, f"{base_name}.md")
    output_json = os.path.join(output_dir, f"{base_name}.json")

    print(f"[信息] 提取文档: {docx_path}")
    extract_docx_to_markdown(docx_path, output_md, output_json)
    print("[完成] 文档提取完成")


if __name__ == '__main__':
    main()
