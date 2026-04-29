#!/usr/bin/env python3
"""
知识库索引生成器
生成实体索引、API 索引、场景索引、关键词索引、双向链接图。

用法:
    python scripts/build_knowledge_index.py              # 生成全部
    python scripts/build_knowledge_index.py --backlinks  # 仅双向链接
    python scripts/build_knowledge_index.py --inject     # 生成并注入到 Wiki 文件
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "knowledgebase" / "_distillation"))

import _distill_lib as lib
from config import KB_ROOT, CORE_DIRS


def scan_all_files():
    """扫描所有 Wiki 文件"""
    files = []
    for d in CORE_DIRS:
        dir_path = KB_ROOT / d
        if dir_path.exists():
            for f in dir_path.rglob("*.md"):
                if not f.name.startswith("."):
                    files.append(f)
    return files


def build_entity_index():
    """生成实体索引"""
    entity_dir = KB_ROOT / "01-业务实体"
    if not entity_dir.exists():
        return []

    entities = []
    for f in sorted(entity_dir.glob("*.md")):
        if f.name.startswith("."):
            continue
        content = lib.read_file_safe(f)
        fm = lib.parse_frontmatter(content)
        sections = lib.extract_sections(content)

        entities.append({
            "name": f.stem,
            "file": str(f.relative_to(KB_ROOT)),
            "risk_level": fm.get("risk_level", ""),
            "platform": fm.get("platform", ""),
            "source_req": fm.get("source_req", ""),
            "updated_at": fm.get("updated_at", ""),
            "related": fm.get("related_entities", "[]"),
            "has_state_machine": "状态机" in sections or "状态流转" in sections,
            "has_rules": "核心规则" in sections or "业务规则" in sections,
        })

    return entities


def build_api_index():
    """生成 API 索引"""
    api_dir = KB_ROOT / "02-API模式"
    if not api_dir.exists():
        return []

    apis = []
    for f in sorted(api_dir.rglob("*.md")):
        if f.name.startswith("."):
            continue
        content = lib.read_file_safe(f)
        fm = lib.parse_frontmatter(content)

        # 提取 API 路径
        api_paths = re.findall(r'(GET|POST|PUT|DELETE)\s+(/\S+)', content)
        for method, path in api_paths:
            apis.append({
                "module": f.stem,
                "file": str(f.relative_to(KB_ROOT)),
                "method": method,
                "path": path,
                "platform": fm.get("platform", ""),
            })

    return apis


def build_keyword_index():
    """生成关键词 → 文件映射"""
    index = {}
    files = scan_all_files()

    for f in files:
        content = lib.read_file_safe(f).lower()
        rel = str(f.relative_to(KB_ROOT))

        # 从 YAML frontmatter 提取 tags
        fm = lib.parse_frontmatter(content)
        tags_raw = fm.get("tags", "")
        # Handle both list format "[entity]" and comma format
        if tags_raw.startswith("["):
            tags_raw = tags_raw.strip("[]")
        for tag in tags_raw.split(","):
            tag = tag.strip()
            if tag:
                index.setdefault(tag, []).append(rel)

        # 从实体名提取
        index.setdefault(f.stem.lower(), []).append(rel)

        # 从内容提取中文关键词（取前 50 个避免膨胀）
        keywords = lib.extract_keywords(content)
        for kw in keywords[:50]:
            if len(kw) >= 2:
                index.setdefault(kw, []).append(rel)

    # 去重排序
    for key in index:
        index[key] = sorted(set(index[key]))

    return index


def build_backlink_graph():
    """构建双向链接图"""
    graph = {}
    files = scan_all_files()

    for f in files:
        content = lib.read_file_safe(f)
        rel = str(f.relative_to(KB_ROOT))
        refs = lib.extract_backlinks(content)

        file_key = f.stem
        if file_key not in graph:
            graph[file_key] = {"sources": [], "targets": [], "file": rel}

        for ref in refs:
            ref = ref.strip()
            if ref not in graph:
                graph[ref] = {"sources": [], "targets": [], "file": ""}
            graph[ref]["sources"].append(rel)
            graph[file_key]["targets"].append(ref)

    # 去重
    for key in graph:
        graph[key]["sources"] = sorted(set(graph[key]["sources"]))
        graph[key]["targets"] = sorted(set(graph[key]["targets"]))

    return graph


def write_entity_index(entities):
    """写入实体索引文件"""
    idx_path = KB_ROOT / "_indexes" / "entity-index.md"
    idx_path.parent.mkdir(parents=True, exist_ok=True)

    lines = ["# 业务实体索引\n"]
    lines.append("| 实体 | 风险等级 | 平台 | 来源 | 状态机 | 规则 | 更新于 |")
    lines.append("|------|---------|------|------|--------|------|--------|")

    for e in entities:
        lines.append(
            f"| {e['name']} | {e['risk_level']} | {e['platform']} | {e['source_req']} | "
            f"{'✅' if e['has_state_machine'] else ''} | {'✅' if e['has_rules'] else ''} | {e['updated_at']} |"
        )

    idx_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"实体索引: {idx_path} ({len(entities)} 个实体)")


def write_api_index(apis):
    """写入 API 索引文件"""
    idx_path = KB_ROOT / "_indexes" / "api-index.md"
    idx_path.parent.mkdir(parents=True, exist_ok=True)

    lines = ["# API 模式索引\n"]
    lines.append("| 模块 | 方法 | 路径 | 平台 |")
    lines.append("|------|------|------|------|")

    for a in apis:
        lines.append(f"| {a['module']} | {a['method']} | `{a['path']}` | {a['platform']} |")

    idx_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"API 索引: {idx_path} ({len(apis)} 个接口)")


def write_keyword_index(index):
    """写入关键词索引"""
    idx_path = KB_ROOT / "_indexes" / "keyword-index.json"
    idx_path.parent.mkdir(parents=True, exist_ok=True)
    idx_path.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"关键词索引: {idx_path} ({len(index)} 个关键词)")


def write_backlink_graph(graph):
    """写入双向链接图"""
    idx_path = KB_ROOT / "_indexes" / "backlinks.json"
    idx_path.parent.mkdir(parents=True, exist_ok=True)
    idx_path.write_text(json.dumps(graph, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"双向链接图: {idx_path} ({len(graph)} 个节点)")


def write_backlinks_to_files(backlink_graph):
    """将反向链接注入到各 Wiki 文件"""
    updated_count = 0

    for entity_name, info in backlink_graph.items():
        if not info["file"]:
            continue

        file_path = KB_ROOT / info["file"]
        if not file_path.exists():
            continue

        content = lib.read_file_safe(file_path)

        # 生成 backlinks 块
        backlinks_md = []
        backlinks_md.append("## 关联引用")
        backlinks_md.append("")
        if info["sources"]:
            backlinks_md.append("### 被引用")
            backlinks_md.append("")
            for src in info["sources"]:
                backlinks_md.append(f"- {Path(src).stem} ({src})")
            backlinks_md.append("")

        if info["targets"]:
            backlinks_md.append("### 引用了")
            backlinks_md.append("")
            for tgt in info["targets"]:
                backlinks_md.append(f"- {tgt}")
            backlinks_md.append("")

        if not info["sources"] and not info["targets"]:
            backlinks_md.append("暂无关联引用")
            backlinks_md.append("")

        # 替换或追加 backlinks section
        backlinks_marker = "## 关联引用"
        if backlinks_marker in content:
            idx = content.rfind(backlinks_marker)
            # 找到下一个 ## 或文件尾
            next_section = content.find("\n## ", idx + 1)
            if next_section < 0:
                next_section = len(content)
            content = content[:idx] + "\n" + "\n".join(backlinks_md) + content[next_section:]
        else:
            content += "\n" + "\n".join(backlinks_md)

        file_path.write_text(content, encoding="utf-8")
        updated_count += 1

    print(f"双向链接注入: {updated_count} 个文件已更新")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="知识库索引生成器")
    parser.add_argument("--backlinks", action="store_true", help="仅生成双向链接")
    parser.add_argument("--inject", action="store_true", help="注入 backlinks 到 Wiki 文件")
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")

    print("生成知识库索引...\n")

    if not args.backlinks:
        entities = build_entity_index()
        write_entity_index(entities)

        apis = build_api_index()
        write_api_index(apis)

        keywords = build_keyword_index()
        write_keyword_index(keywords)

    backlinks = build_backlink_graph()
    write_backlink_graph(backlinks)

    if args.inject:
        write_backlinks_to_files(backlinks)

    print("\n索引生成完成")


if __name__ == "__main__":
    main()
