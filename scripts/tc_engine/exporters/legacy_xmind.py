"""Canonical JSON -> XMind 导出器（Task 14）。

复用 ``scripts/output/xmind.py`` 的 ``generate_xmind_from_cases``，
从 TestCase 列表直接生成 .xmind，不反向解析 Markdown。
"""

from __future__ import annotations

from pathlib import Path

from scripts.tc_engine.models import TestCase


def export_xmind(cases: list[TestCase], output_path: str | Path, title: str = "测试用例集") -> Path:
    from scripts.output.xmind import generate_xmind_from_cases

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    case_dicts = [c.model_dump() for c in cases]
    generate_xmind_from_cases(case_dicts, str(out), title=title)
    return out


__all__ = ["export_xmind"]
