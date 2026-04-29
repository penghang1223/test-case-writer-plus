#!/usr/bin/env python3
"""
知识蒸馏共享工具库
提供 Markdown 解析、表格提取、YAML 提取等通用功能。
"""

import hashlib
import json
import re
from pathlib import Path


def parse_frontmatter(text):
    """提取 YAML frontmatter 为 dict"""
    if not text.startswith("---"):
        return {}
    end = text.find("---", 3)
    if end < 0:
        return {}
    result = {}
    for line in text[3:end].strip().split("\n"):
        if ":" in line and not line.strip().startswith("-"):
            k, v = line.split(":", 1)
            result[k.strip()] = v.strip().strip('"')
    return result


def extract_tables(text, max_rows=30):
    """提取所有 Markdown 表格"""
    tables = []
    current_table = []
    in_table = False

    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("|") and "---" in stripped:
            in_table = True
            current_table = []
            continue
        if stripped.startswith("|"):
            if in_table:
                cells = [c.strip() for c in stripped.split("|")[1:-1]]
                if cells:
                    current_table.append(cells)
            else:
                in_table = True
                current_table = []
        else:
            if current_table:
                tables.append(current_table)
                current_table = []
            in_table = False

    if current_table:
        tables.append(current_table)

    return [t[:max_rows] for t in tables]


def extract_mermaid_blocks(text):
    """提取所有 mermaid 代码块"""
    return re.findall(r'```mermaid\n(.*?)```', text, re.DOTALL)


def extract_yaml_blocks(text):
    """提取所有 YAML 代码块"""
    blocks = []
    for m in re.finditer(r'```yaml\n(.*?)```', text, re.DOTALL):
        blocks.append(m.group(1).strip())
    return blocks


def extract_sections(text):
    """按 ## 标题分章节"""
    sections = {}
    current = None
    buffer = []
    for line in text.split("\n"):
        m = re.match(r'^##\s+(.+)$', line)
        if m:
            if current:
                sections[current] = "\n".join(buffer).strip()
            current = m.group(1).strip()
            buffer = []
        elif current:
            buffer.append(line)
    if current:
        sections[current] = "\n".join(buffer).strip()
    return sections


def extract_backlinks(text):
    """提取 [[Entity]] 形式的双向链接引用"""
    return re.findall(r'\[\[([^\]|]+)', text)


def extract_state_transitions(text):
    """从 mermaid 状态图提取状态流转"""
    transitions = []
    for block in extract_mermaid_blocks(text):
        for line in block.split("\n"):
            line = line.strip()
            if "-->" in line and not line.startswith("stateDiagram"):
                transitions.append(line)
    return transitions


def extract_test_scenarios(text):
    """提取测试场景列表"""
    scenarios = []
    in_section = False
    for line in text.split("\n"):
        if "测试场景" in line or "测试关注点" in line:
            in_section = True
            continue
        if in_section and line.strip().startswith("## "):
            break
        if in_section:
            m = re.match(r'^\d+\.\s+\*\*(.*?)\*\*', line.strip())
            if m:
                rest = re.match(r'^\d+\.\s+\*\*(.*?)\*\*\s*-?\s*(.*)', line.strip())
                if rest:
                    scenarios.append(f"{rest.group(1)}: {rest.group(2)}")
                else:
                    scenarios.append(line.strip().lstrip("1234567890. "))
            elif line.strip().startswith("-"):
                scenarios.append(line.strip().lstrip("- "))
    return scenarios[:15]


def extract_keywords(text):
    """从文本中提取中文关键词"""
    chinese_words = re.findall(r'[一-鿿]{2,}', text.lower())
    english_words = re.findall(r'[a-z]{3,}', text.lower())
    return list(set(chinese_words + english_words))


def compute_file_hash(path):
    """计算文件 hash 用于变化检测"""
    h = hashlib.md5()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def normalize_entity_name(name):
    """标准化实体名称用于去重"""
    name = name.strip().lower()
    for prefix in ["t_", "tb_", "entity_"]:
        if name.startswith(prefix):
            name = name[len(prefix):]
    name = name.replace("_", "").replace("-", "").replace(" ", "")
    return name


def read_file_safe(path, default=""):
    """安全读取文件"""
    p = Path(path)
    if not p.exists():
        return default
    return p.read_text(encoding="utf-8", errors="ignore")
