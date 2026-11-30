"""Canonical JSON -> Markdown 导出器（Task 14）。

从 ``test-cases.json``（TestCase 列表）单向生成 XMind 风格 Markdown，
保留 case ID、优先级、source_refs、结构化断言。导出不调用模型，不反向修改 canonical。
"""

from __future__ import annotations

from pathlib import Path

from scripts.tc_engine.models import TestCase


def export_markdown(
    cases: list[TestCase], output_path: str | Path, title: str = "测试用例集", *, case_format: str = "fullcase"
) -> Path:
    """导出 XMind 风格 Markdown。"""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    # 按优先级分组
    by_pri: dict[str, list[TestCase]] = {"P0": [], "P1": [], "P2": [], "P3": []}
    for c in cases:
        by_pri.setdefault(c.priority, []).append(c)

    lines: list[str] = [f"# {title}", ""]
    section_names = {"P0": "一", "P1": "二", "P2": "三", "P3": "四"}
    for idx, pri in enumerate(["P0", "P1", "P2", "P3"], 1):
        group = by_pri.get(pri, [])
        if not group:
            continue
        lines.append(f"## {section_names.get(pri, idx)}、[{pri}] 用例")
        for c in group:
            if case_format == "testpoint":
                lines.append(f"- **[{pri}] {c.title}**")
                lines.append(f"  - 用例：{c.id}")
                for a in c.assertions:
                    lines.append(f"  - ✅ {a.target} {a.operator} {a.expected}")
                refs = c.source_refs + c.requirement_refs
                if refs:
                    lines.append(f"  - 证据：{', '.join(refs)}")
                continue
            lines.append(f"- {c.id}：{c.title}")
            lines.append(f"  - **模块**: {c.module}")
            lines.append(f"  - **优先级**: {c.priority}")
            lines.append(f"  - **用例类型**: {', '.join(c.case_types)}")
            if c.risk_tags:
                lines.append(f"  - **风险标签**: {', '.join(c.risk_tags)}")
            if c.preconditions:
                lines.append(f"  - **前置条件**: {'; '.join(c.preconditions)}")
            steps = "; ".join(f"{s.seq}. {s.action}" for s in c.steps)
            lines.append(f"  - **测试步骤**: {steps}")
            if c.test_data:
                lines.append(f"  - **测试数据**: {c.test_data}")
            for i, a in enumerate(c.assertions, 1):
                ref = f" (refs: {','.join(a.source_refs)})" if a.source_refs else ""
                lines.append(f"  - **断言{i}**: [{a.type}] {a.target} {a.operator} {a.expected}{ref}")
            if c.source_refs:
                lines.append(f"  - **来源引用**: {', '.join(c.source_refs)}")
            if c.requirement_refs:
                lines.append(f"  - **需求引用**: {', '.join(c.requirement_refs)}")
            lines.append(f"  - **生成器**: {c.generated_by}@{c.generator_version}")
            lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


__all__ = ["export_markdown"]
