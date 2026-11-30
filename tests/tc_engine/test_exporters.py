"""Task 14 验收：Canonical JSON 导出器。"""

from __future__ import annotations

import csv
import json
import zipfile
from pathlib import Path

import pytest

from scripts.tc_engine.exporters import export_csv, export_markdown, export_xmind
from scripts.tc_engine.models import Assertion, Step, TestCase


def _case(case_id="TC-1", priority="P0") -> TestCase:
    return TestCase(
        id=case_id, title="订单创建-金额边界", module="订单",
        priority=priority, case_types=["functional", "boundary"],
        risk_tags=["INV-001"],
        source_refs=["S-1"], requirement_refs=["BR-1"],
        preconditions=["存在未支付订单"],
        test_data={"amount": 0},
        steps=[Step(seq=1, action="调用创建订单接口"), Step(seq=2, action="提交")],
        assertions=[
            Assertion(type="state", target="Order.status", operator="equals", expected="created", source_refs=["BR-1"]),
            Assertion(type="db", target="orders.amount", operator="equals", expected="0", source_refs=["S-1"]),
        ],
        generated_by="functional", generator_version="1.0.0", semantic_signature="sig-1",
    )


# ---------------------------------------------------------------------------
# 一致性：同一 case 在不同格式中 ID/标题/优先级/断言一致
# ---------------------------------------------------------------------------
def test_consistency_across_formats(tmp_path: Path) -> None:
    cases = [_case("TC-001", "P0")]
    md_path = export_markdown(cases, tmp_path / "tc.md")
    csv_path = export_csv(cases, tmp_path / "tc.csv")
    xmind_path = export_xmind(cases, tmp_path / "tc.xmind")

    # Markdown
    md = md_path.read_text(encoding="utf-8")
    assert "TC-001" in md and "订单创建-金额边界" in md and "[P0]" in md
    assert "Order.status" in md and "orders.amount" in md  # 断言保留

    # CSV
    with csv_path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["id"] == "TC-001"
    assert rows[0]["title"] == "订单创建-金额边界"
    assert rows[0]["priority"] == "P0"
    assert "Order.status" in rows[0]["assertions"]

    # XMind（.xmind 是 zip）
    assert zipfile.is_zipfile(xmind_path)
    with zipfile.ZipFile(xmind_path) as z:
        content = json.loads(z.read("content.json"))
    text = json.dumps(content, ensure_ascii=False)
    assert "TC-001" in text and "Order.status" in text


# ---------------------------------------------------------------------------
# 导出不调用模型（纯函数；此处验证不依赖网络/Provider）
# ---------------------------------------------------------------------------
def test_export_does_not_invoke_provider(tmp_path: Path) -> None:
    # 导出函数签名只接受 cases，不涉及 Provider；能完成即说明未调用模型
    cases = [_case()]
    export_markdown(cases, tmp_path / "a.md")
    export_csv(cases, tmp_path / "a.csv")
    export_xmind(cases, tmp_path / "a.xmind")
    assert (tmp_path / "a.md").exists()
    assert (tmp_path / "a.csv").exists()
    assert (tmp_path / "a.xmind").exists()


# ---------------------------------------------------------------------------
# 导出后不反向修改 canonical JSON
# ---------------------------------------------------------------------------
def test_export_does_not_mutate_canonical(tmp_path: Path) -> None:
    cases = [_case()]
    original = cases[0].model_dump_json()
    export_markdown(cases, tmp_path / "x.md")
    export_csv(cases, tmp_path / "x.csv")
    export_xmind(cases, tmp_path / "x.xmind")
    assert cases[0].model_dump_json() == original  # 原对象未被修改


# ---------------------------------------------------------------------------
# 保留 source_refs / 结构化断言
# ---------------------------------------------------------------------------
def test_markdown_preserves_source_refs_and_assertions(tmp_path: Path) -> None:
    cases = [_case()]
    md = export_markdown(cases, tmp_path / "x.md").read_text(encoding="utf-8")
    assert "S-1" in md  # source_refs
    assert "BR-1" in md  # requirement_refs / 断言 refs
    assert "[state]" in md and "[db]" in md  # 断言类型


def test_csv_preserves_all_fields(tmp_path: Path) -> None:
    cases = [_case("TC-X", "P1")]
    with export_csv(cases, tmp_path / "x.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    row = rows[0]
    assert row["source_refs"] == "S-1"
    assert row["requirement_refs"] == "BR-1"
    assert "INV-001" in row["risk_tags"]
    assert "amount" in row["test_data"]


def test_xmind_preserves_assertions_and_refs(tmp_path: Path) -> None:
    cases = [_case()]
    export_xmind(cases, tmp_path / "x.xmind")
    with zipfile.ZipFile(tmp_path / "x.xmind") as z:
        text = json.dumps(json.loads(z.read("content.json")), ensure_ascii=False)
    assert "断言" in text  # 断言节点
    assert "来源引用" in text  # source_refs 节点
    assert "S-1" in text and "BR-1" in text


def test_multiple_cases_grouped_by_priority_in_markdown(tmp_path: Path) -> None:
    cases = [_case("TC-A", "P0"), _case("TC-B", "P1"), _case("TC-C", "P2")]
    md = export_markdown(cases, tmp_path / "x.md").read_text(encoding="utf-8")
    assert "[P0]" in md and "[P1]" in md and "[P2]" in md
