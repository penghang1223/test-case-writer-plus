"""Export canonical JSON or legacy XMind Markdown test cases as XLSX."""

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))


def _rows(source):
    if source.suffix.lower() == ".json":
        from scripts.tc_engine.models import TestCase

        cases = [TestCase.model_validate(payload) for payload in json.loads(source.read_text(encoding="utf-8"))]
        yield from _canonical_rows(cases)
    else:
        from scripts.output.xmind import parse_test_cases_from_md

        for module, groups in parse_test_cases_from_md(str(source))["modules"].items():
            for group, cases in groups.items():
                for case in cases:
                    yield (module, group, case["id"], case["name"], case["priority"],
                           "\n".join(case["expectedResults"]))


def _canonical_rows(cases):
    for case in cases:
        yield (case.module, case.id, "、".join(case.case_types), case.title, case.priority,
               "\n".join(f"{a.target} {a.operator} {a.expected}" for a in case.assertions))


def _save(rows, output: Path):
    from openpyxl import Workbook

    rows = list(rows)
    if not rows:
        raise ValueError("输入没有可转换的测试用例")
    book = Workbook()
    sheet = book.active
    sheet.title = "测试用例"
    sheet.append(("模块", "功能点", "场景", "测试点", "优先级", "预期结果"))
    for row in rows:
        sheet.append(row)
        for cell in sheet[sheet.max_row]:
            if isinstance(cell.value, str):
                cell.data_type = "s"
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    output.parent.mkdir(parents=True, exist_ok=True)
    book.save(output)


def export_excel(source: Path, output: Path):
    _save(_rows(source), output)


def export_cases_excel(cases, output: Path):
    _save(_canonical_rows(cases), output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.source.suffix.lower() not in {".md", ".json"}:
        parser.error("输入必须是 .md 或 .json")
    try:
        export_excel(args.source, args.output or args.source.with_suffix(".xlsx"))
    except (OSError, ValueError, ImportError) as exc:
        parser.exit(1, f"Excel 转换失败：{exc}\n")


if __name__ == "__main__":
    main()
