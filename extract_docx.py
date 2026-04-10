#!/usr/bin/env python3
"""
DOCX文档提取工具 - 提取文本、表格、流程图为结构化Markdown
"""

import xml.etree.ElementTree as ET
import re
import sys

def extract_docx_content(xml_file, output_file):
    """提取DOCX文档内容为结构化Markdown"""

    # 注册命名空间
    namespaces = {
        'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
        'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
        'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
        'v': 'urn:schemas-microsoft-com:vml',
        'o': 'urn:schemas-microsoft-com:office:office',
        'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
        'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
        'w14': 'http://schemas.microsoft.com/office/word/2010/wordml'
    }

    tree = ET.parse(xml_file)
    root = tree.getroot()

    output_lines = []

    # 遍历所有段落和表格
    body = root.find('.//w:body', namespaces)
    if body is None:
        print("未找到body元素")
        return

    for element in body:
        tag = element.tag.split('}')[-1] if '}' in element.tag else element.tag

        if tag == 'p':
            # 处理段落
            para_text = extract_paragraph(element, namespaces)
            if para_text.strip():
                output_lines.append(para_text)

        elif tag == 'tbl':
            # 处理表格
            table_md = extract_table(element, namespaces)
            if table_md:
                output_lines.append('')
                output_lines.extend(table_md)
                output_lines.append('')

    # 写入输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(output_lines))

    print(f"已提取到: {output_file}")

def extract_paragraph(p_elem, namespaces):
    """提取段落文本，包括样式信息"""
    texts = []

    # 检查是否是标题
    pPr = p_elem.find('.//w:pPr', namespaces)
    is_heading = False
    heading_level = 0

    if pPr is not None:
        pStyle = pPr.find('.//w:pStyle', namespaces)
        if pStyle is not None:
            style_val = pStyle.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val', '')
            if style_val.startswith('Heading'):
                is_heading = True
                try:
                    heading_level = int(style_val.replace('Heading', ''))
                except:
                    heading_level = 1

    # 提取所有文本
    for t in p_elem.findall('.//w:t', namespaces):
        if t.text:
            texts.append(t.text)

    text = ''.join(texts)

    # 根据样式添加Markdown标记
    if is_heading and heading_level > 0:
        return '#' * heading_level + ' ' + text
    return text

def extract_table(tbl_elem, namespaces):
    """提取表格为Markdown格式"""
    rows = []

    for tr in tbl_elem.findall('.//w:tr', namespaces):
        row = []
        for tc in tr.findall('.//w:tc', namespaces):
            cell_texts = []
            for t in tc.findall('.//w:t', namespaces):
                if t.text:
                    cell_texts.append(t.text)
            row.append(''.join(cell_texts).strip())
        if row:
            rows.append(row)

    if not rows:
        return []

    # 生成Markdown表格
    md = []
    md.append('| ' + ' | '.join(rows[0]) + ' |')
    md.append('|' + '|'.join(['---' for _ in rows[0]]) + '|')
    for row in rows[1:]:
        md.append('| ' + ' | '.join(row) + ' |')

    return md

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("用法: python extract_docx.py <input.xml> <output.md>")
        sys.exit(1)

    extract_docx_content(sys.argv[1], sys.argv[2])
