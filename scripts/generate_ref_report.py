#!/usr/bin/env python3
"""
从 file-reference-counts.yaml 生成人类可读的 Markdown 报告
用法: python scripts/generate_ref_report.py [output.md]
"""

import sys
import yaml
from collections import defaultdict

COUNTER_PATH = "test-case-writer-skill/references/file-reference-counts.yaml"


def load_counter():
    with open(COUNTER_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def generate_report():
    data = load_counter()
    meta = data.get("meta", {})
    files = data.get("files", {})
    generations = data.get("generations", [])

    total_gen = meta.get("total_generations", 0)

    report = []
    report.append("# 文件引用次数统计报告")
    report.append("")
    report.append(f"> 最后更新: {meta.get('last_updated', 'N/A')}")
    report.append(f"> 总生成次数: {total_gen}")
    report.append(f"> 最后需求: {meta.get('last_requirement', 'N/A')}")
    report.append("")
    report.append("---")
    report.append("")

    # Summary
    loaded = sum(1 for v in files.values() if v.get("total_loads", 0) > 0)
    total = len(files)
    report.append("## 统计摘要")
    report.append("")
    report.append(f"- **总文件数**: {total}")
    report.append(f"- **已加载文件数**: {loaded}")
    report.append(f"- **从未加载**: {total - loaded}")
    report.append(f"- **整体加载率**: {loaded/total*100:.1f}%")
    report.append("")

    # By category
    categories = defaultdict(lambda: {"loaded": 0, "total": 0, "loads": 0})
    for path, info in files.items():
        cat = path.split("/")[0] if "/" in path else "other"
        categories[cat]["total"] += 1
        categories[cat]["loads"] += info.get("total_loads", 0)
        if info.get("total_loads", 0) > 0:
            categories[cat]["loaded"] += 1

    report.append("## 按目录分组统计")
    report.append("")
    report.append("| 目录 | 文件数 | 已加载 | 从未加载 | 总加载次数 | 平均加载率 |")
    report.append("|------|--------|--------|----------|------------|------------|")
    for cat in sorted(categories.keys()):
        s = categories[cat]
        never = s["total"] - s["loaded"]
        avg_rate = s["loads"] / (s["total"] * total_gen) * 100 if total_gen > 0 else 0
        report.append(f"| {cat}/ | {s['total']} | {s['loaded']} | {never} | {s['loads']} | {avg_rate:.1f}% |")
    report.append("")

    # Top loaded files
    report.append("## 高频文件 TOP 20")
    report.append("")
    report.append("| 排名 | 文件 | 加载次数 | 加载率 | 最后加载 | 涉及需求 |")
    report.append("|------|------|----------|--------|----------|----------|")
    sorted_files = sorted(files.items(), key=lambda x: x[1].get("total_loads", 0), reverse=True)
    rank = 1
    for path, info in sorted_files[:20]:
        if info.get("total_loads", 0) == 0:
            break
        reqs = ", ".join(info.get("requirements", [])[:3])
        if len(info.get("requirements", [])) > 3:
            reqs += "..."
        report.append(f"| {rank} | `{path}` | {info['total_loads']} | {info['load_rate']} | {info['last_loaded'] or '-'} | {reqs} |")
        rank += 1
    report.append("")

    # Never loaded files
    report.append("## 从未加载的文件（考虑删除/合并）")
    report.append("")
    never_loaded = [(p, i) for p, i in files.items() if i.get("total_loads", 0) == 0]
    if never_loaded:
        report.append(f"共 {len(never_loaded)} 个文件从未被加载：")
        report.append("")
        for path, info in sorted(never_loaded):
            report.append(f"- `{path}`")
    else:
        report.append("所有文件都至少被加载过一次。")
    report.append("")

    # Generation history
    report.append("## 生成历史")
    report.append("")
    report.append("| # | 需求 | 日期 | 模式 | 用例数 | 加载文件数 |")
    report.append("|---|------|------|------|--------|------------|")
    for i, gen in enumerate(generations, 1):
        loaded_count = len(gen.get("loaded_files", []))
        report.append(f"| {i} | {gen['requirement']} | {gen['date']} | {gen['mode']} | {gen['total_cases']} | {loaded_count} |")
    report.append("")

    report.append("---")
    report.append("")
    report.append(f"*报告生成时间: {meta.get('last_updated', 'N/A')}*")
    report.append("*数据源: test-case-writer-skill/references/file-reference-counts.yaml*")

    return "\n".join(report)


if __name__ == "__main__":
    output = sys.argv[1] if len(sys.argv) > 1 else "file-reference-report.md"
    report = generate_report()
    with open(output, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Report generated: {output}")
