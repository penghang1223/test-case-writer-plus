#!/usr/bin/env python3
"""解析 .xmind 文件，支持 XML 和 JSON 两种格式"""

import zipfile
import json
import xml.etree.ElementTree as ET
import sys
import os


def parse_xmind_json(data: str) -> list:
    """解析 XMind Zen 格式的 content.json"""
    root = json.loads(data)
    results = []

    def walk(node, depth=0):
        title = node.get('title', '')
        if title:
            results.append('  ' * depth + '- ' + title)

        children = node.get('children', {})
        attached = children.get('attached', [])
        for child in attached:
            walk(child, depth + 1)

    root_topic = root[0].get('rootTopic', {}) if root else {}
    walk(root_topic, 0)
    return results


def parse_xmind_xml(data: str) -> list:
    """解析旧版 XMind 的 content.xml"""
    root = ET.fromstring(data)

    namespaces = [
        {'xmap': 'urn:xmind:xmap:xmlns:content:2.0'},
        {'xmap': 'http://www.w3.org/2005/07/xmind'},
    ]

    results = []

    def extract_topic(elem, depth=0, ns=None):
        title = ''
        if ns:
            title_elem = elem.find('xmap:title', ns)
            if title_elem is not None and title_elem.text:
                title = title_elem.text
        else:
            title_elem = elem.find('title')
            if title_elem is not None and title_elem.text:
                title = title_elem.text

        if title:
            results.append('  ' * depth + '- ' + title)

        for children in elem:
            if children.tag.endswith('children'):
                for topic in children:
                    if topic.tag.endswith('topic'):
                        extract_topic(topic, depth + 1, ns)

    for ns in namespaces:
        sheet = root.find('.//xmap:sheet', ns)
        if sheet is not None:
            topic = sheet.find('.//xmap:topic', ns)
            if topic is not None:
                extract_topic(topic, 0, ns)
                break
    else:
        for sheet in root.iter('sheet'):
            for topic in sheet.iter('topic'):
                extract_topic(topic, 0, None)
                break
            break

    return results


def parse_xmind(filepath: str) -> str:
    """解析 xmind 文件，返回 Markdown 格式的文本大纲"""
    with zipfile.ZipFile(filepath, 'r') as zf:
        namelist = zf.namelist()

        if 'content.json' in namelist:
            with zf.open('content.json') as f:
                data = f.read().decode('utf-8')
            results = parse_xmind_json(data)
        elif 'content.xml' in namelist:
            with zf.open('content.xml') as f:
                data = f.read().decode('utf-8')
            results = parse_xmind_xml(data)
        else:
            raise ValueError(f"无法识别 xmind 格式，文件列表: {namelist}")

    return '\n'.join(results)


def parse_xmind_to_struct(filepath: str) -> dict:
    """解析 xmind 为结构化数据（保留层级关系）"""
    with zipfile.ZipFile(filepath, 'r') as zf:
        namelist = zf.namelist()

        if 'content.json' in namelist:
            with zf.open('content.json') as f:
                data = json.loads(f.read().decode('utf-8'))

            def build_tree(node):
                result = {
                    'title': node.get('title', ''),
                    'id': node.get('id', ''),
                }
                children = node.get('children', {})
                attached = children.get('attached', [])
                if attached:
                    result['children'] = [build_tree(c) for c in attached]
                return result

            root_topic = data[0].get('rootTopic', {}) if data else {}
            return build_tree(root_topic)

        elif 'content.xml' in namelist:
            # TODO: XML 结构化解析
            raise NotImplementedError("XML 结构化解析暂未实现，请使用 parse_xmind()")
        else:
            raise ValueError(f"无法识别 xmind 格式: {namelist}")


if __name__ == '__main__':
    filepath = sys.argv[1] if len(sys.argv) > 1 else 'sample-xmind-test.xmind'
    output_path = sys.argv[2] if len(sys.argv) > 2 else filepath.replace('.xmind', '-parsed.md')

    result = parse_xmind(filepath)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(result)

    print(f"已解析: {filepath}")
    print(f"输出到: {output_path}")
    print(f"共 {len(result.splitlines())} 行")
