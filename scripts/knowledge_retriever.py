#!/usr/bin/env python3
"""
知识库按需检索工具
根据关键词从 knowledgebase 中检索相关文件，避免全量加载

用法:
    # 按关键词检索
    python knowledge_retriever.py --query "订单 库存 同步"

    # 限定目录
    python knowledge_retriever.py --query "库存" --dir "01-业务实体"

    # 只检索核心知识（排除历史需求文档）
    python knowledge_retriever.py --query "订单状态机" --core-only

    # 输出文件内容摘要
    python knowledge_retriever.py --query "SKU格式" --show-content --max-lines 30

    # 列出核心知识文件清单
    python knowledge_retriever.py --list-core
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

KB_ROOT = Path(__file__).parent.parent / "knowledgebase"

# 核心知识目录（结构化知识，非历史需求）
CORE_DIRS = [
    "01-业务实体",
    "02-API模式",
    "03-数据样本",
    "04-平台规则",
    "05-缺陷根因",
    "06-测试方法",
    "07-工程实践",
    "08-需求文档",
    "09-技术方案",
    "10-测试资产",
    "11-业务知识",
    "12-问题复盘",
    "13-参考资料",
    "_indexes",
    "_templates",
]

# 历史需求文档目录（按需检索）
HISTORICAL_DIRS = [
    "01-UpSeller业务知识库",
    "01-UpSeller业务知识库-技术运营",
    "02-UpSeller技术运营知识库",
]


def normalize(text):
    """标准化文本用于匹配"""
    return text.lower().replace("_", "").replace("-", "").replace(" ", "")


def score_file(file_path, query_terms):
    """计算文件与查询词的相关性得分"""
    score = 0
    file_name = file_path.name.lower()
    file_stem = file_path.stem.lower()

    try:
        content = file_path.read_text(encoding="utf-8", errors="ignore").lower()
    except Exception:
        content = ""

    for term in query_terms:
        term_lower = term.lower()

        # 文件名匹配（权重最高）
        if term_lower in file_stem:
            score += 10
        if term_lower in file_name:
            score += 5

        # 内容匹配
        count = content.count(term_lower)
        score += min(count, 5)  # 最多计 5 次

        # YAML frontmatter 匹配（权重较高）
        if content.startswith("---"):
            fm_end = content.find("---", 3)
            if fm_end > 0:
                frontmatter = content[:fm_end]
                if term_lower in frontmatter:
                    score += 3

    return score


def list_core_files():
    """列出所有核心知识文件"""
    files = []
    for dir_name in CORE_DIRS:
        dir_path = KB_ROOT / dir_name
        if not dir_path.exists():
            continue
        for md_file in dir_path.rglob("*.md"):
            # 跳过 Obsidian/Dataview 的系统文件
            if md_file.name.startswith("."):
                continue
            files.append(md_file)
    return sorted(files)


def search_files(query, core_only=False, target_dir=None, top_k=10):
    """搜索相关文件"""
    query_terms = query.split()
    results = []

    # 确定搜索范围
    if target_dir:
        search_dirs = [KB_ROOT / target_dir]
    elif core_only:
        search_dirs = [KB_ROOT / d for d in CORE_DIRS]
    else:
        search_dirs = [KB_ROOT]

    for dir_path in search_dirs:
        if not dir_path.exists():
            continue
        for md_file in dir_path.rglob("*.md"):
            # 跳过 Obsidian 系统文件和导航索引页
            if md_file.name.startswith("."):
                continue
            if md_file.name == "知识库导航.md":
                continue

            score = score_file(md_file, query_terms)
            if score > 0:
                rel_path = md_file.relative_to(KB_ROOT)
                results.append({
                    "path": str(rel_path),
                    "full_path": str(md_file),
                    "score": score,
                })

    # 按得分排序
    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top_k]


def read_file_summary(file_path, max_lines=20):
    """读取文件摘要"""
    try:
        content = Path(file_path).read_text(encoding="utf-8", errors="ignore")
        lines = content.split("\n")

        # 提取 YAML frontmatter
        frontmatter = {}
        if lines and lines[0].strip() == "---":
            for i, line in enumerate(lines[1:], 1):
                if line.strip() == "---":
                    break
                if ":" in line:
                    k, v = line.split(":", 1)
                    frontmatter[k.strip()] = v.strip()

        # 提取正文前 N 行（跳过 frontmatter）
        body_start = 0
        if lines and lines[0].strip() == "---":
            for i, line in enumerate(lines[1:], 1):
                if line.strip() == "---":
                    body_start = i + 1
                    break

        body_lines = []
        for line in lines[body_start:]:
            stripped = line.strip()
            if stripped and not stripped.startswith("```"):
                body_lines.append(stripped)
            if len(body_lines) >= max_lines:
                break

        return {
            "frontmatter": frontmatter,
            "preview": "\n".join(body_lines),
            "total_lines": len(lines),
        }
    except Exception as e:
        return {"error": str(e)}


def format_output(results, show_content=False, max_lines=20):
    """格式化输出"""
    output = []
    output.append(f"找到 {len(results)} 个相关文件\n")
    output.append("=" * 60)

    for i, r in enumerate(results, 1):
        output.append(f"\n[{i}] 相关度: {r['score']} | {r['path']}")
        output.append("-" * 40)

        if show_content:
            summary = read_file_summary(r["full_path"], max_lines)
            if "error" in summary:
                output.append(f"  [读取失败] {summary['error']}")
            else:
                if summary["frontmatter"]:
                    output.append("  [元数据]")
                    for k, v in list(summary["frontmatter"].items())[:5]:
                        output.append(f"    {k}: {v}")
                output.append(f"  [预览 - 共 {summary['total_lines']} 行]")
                for line in summary["preview"].split("\n")[:max_lines]:
                    output.append(f"    {line}")
            output.append("")

    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="知识库按需检索")
    parser.add_argument("--query", "-q", help="搜索关键词（空格分隔）")
    parser.add_argument("--dir", help="限定搜索目录（如 01-业务实体）")
    parser.add_argument("--core-only", action="store_true", help="只搜索核心知识文件")
    parser.add_argument("--top-k", type=int, default=10, help="返回结果数量（默认10）")
    parser.add_argument("--show-content", action="store_true", help="显示文件内容摘要")
    parser.add_argument("--max-lines", type=int, default=20, help="预览行数")
    parser.add_argument("--list-core", action="store_true", help="列出所有核心知识文件")
    parser.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = parser.parse_args()

    if args.list_core:
        files = list_core_files()
        output = {
            "total": len(files),
            "files": [str(f.relative_to(KB_ROOT)) for f in files],
        }
        if args.json:
            print(json.dumps(output, ensure_ascii=False, indent=2))
        else:
            print(f"核心知识文件共 {len(files)} 个：\n")
            for f in files:
                rel = f.relative_to(KB_ROOT)
                lines = len(f.read_text(encoding="utf-8", errors="ignore").split("\n"))
                print(f"  [{lines:4d}行] {rel}")
        return

    if not args.query:
        print("[错误] 请指定 --query 或 --list-core", file=sys.stderr)
        sys.exit(1)

    results = search_files(
        args.query,
        core_only=args.core_only,
        target_dir=args.dir,
        top_k=args.top_k,
    )

    if args.json:
        if args.show_content:
            for r in results:
                r["summary"] = read_file_summary(r["full_path"], args.max_lines)
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(format_output(results, args.show_content, args.max_lines))


if __name__ == "__main__":
    main()
