"""Canonical JSON -> CSV 导出器（Task 14）。"""

from __future__ import annotations

import csv
from pathlib import Path

from scripts.tc_engine.models import TestCase

COLUMNS = [
    "id", "title", "module", "priority", "case_types", "risk_tags",
    "preconditions", "steps", "test_data", "assertions",
    "source_refs", "requirement_refs", "generated_by", "semantic_signature",
]


def export_csv(cases: list[TestCase], output_path: str | Path) -> Path:
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(COLUMNS)
        for c in cases:
            writer.writerow([
                c.id, c.title, c.module, c.priority,
                "|".join(c.case_types), "|".join(c.risk_tags),
                " ; ".join(c.preconditions),
                " | ".join(f"{s.seq}.{s.action}" for s in c.steps),
                _dump(c.test_data),
                _dump(c.assertions),
                "|".join(c.source_refs), "|".join(c.requirement_refs),
                c.generated_by, c.semantic_signature,
            ])
    return out


def _dump(obj) -> str:
    if obj is None:
        return ""
    import json
    try:
        return json.dumps(obj, ensure_ascii=False, default=str)
    except (TypeError, ValueError):
        return str(obj)


__all__ = ["export_csv", "COLUMNS"]
