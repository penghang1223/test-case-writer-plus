"""Task 9 验收：语义签名去重与合并。"""

from __future__ import annotations

from scripts.tc_engine.deduplicate import compute_signature, deduplicate
from scripts.tc_engine.models import Assertion, Step, TestCase


def _case(
    *,
    case_id: str,
    module: str = "订单",
    action: str = "创建订单",
    preconditions: list[str] | None = None,
    test_data: dict | None = None,
    assertions: list[Assertion] | None = None,
    risk_tags: list[str] | None = None,
    case_types: list[str] | None = None,
    priority: str = "P1",
) -> TestCase:
    return TestCase(
        id=case_id,
        title=f"{module}-{action}",
        module=module,
        priority=priority,  # type: ignore[arg-type]
        case_types=case_types or ["functional"],
        risk_tags=risk_tags or [],
        source_refs=["S-1"],
        requirement_refs=["BR-1"],
        preconditions=preconditions or ["存在订单"],
        test_data=test_data,
        steps=[Step(seq=1, action=action)],
        assertions=assertions
        or [Assertion(type="state", target="Order.status", operator="equals", expected="created", source_refs=["BR-1"])],
        generated_by="functional",
        generator_version="1.0.0",
        semantic_signature="",
    )


# ---------------------------------------------------------------------------
# 删除完全重复
# ---------------------------------------------------------------------------
def test_exact_duplicates_removed() -> None:
    c1 = _case(case_id="TC-1")
    c2 = _case(case_id="TC-2")  # 与 c1 完全一致
    result, report = deduplicate([c1, c2])
    assert len(result) == 1
    assert result[0].id == "TC-1"
    assert "TC-2" in report.removed


# ---------------------------------------------------------------------------
# 互补断言合并
# ---------------------------------------------------------------------------
def test_complementary_assertions_merged() -> None:
    state = Assertion(type="state", target="Order.status", operator="equals", expected="created")
    db_check = Assertion(type="db", target="orders.count", operator="equals", expected="1")
    c1 = _case(case_id="TC-1", assertions=[state])
    c2 = _case(case_id="TC-2", assertions=[state, db_check])  # 同状态结果 + 互补 db 断言
    result, report = deduplicate([c1, c2])
    assert len(result) == 1
    assert len(result[0].assertions) == 2  # 断言并集
    assert any(m["from"] == "TC-2" for m in report.merged)


# ---------------------------------------------------------------------------
# 合并保留 source_refs / 风险标签
# ---------------------------------------------------------------------------
def test_merge_preserves_refs_and_risk_tags() -> None:
    state = Assertion(type="state", target="Order.status", operator="equals", expected="created")
    db_check = Assertion(type="db", target="x", operator="equals", expected="y")
    c1 = _case(case_id="TC-1", risk_tags=["INV-001"], case_types=["risk"], assertions=[state])
    c2 = _case(
        case_id="TC-2",
        risk_tags=["INV-001", "CONCURRENCY"],  # 同主风险标签，额外带 CONCURRENCY
        assertions=[state, db_check],
    )
    result, _ = deduplicate([c1, c2])
    assert len(result) == 1
    assert {"INV-001", "CONCURRENCY"}.issubset(set(result[0].risk_tags))


# ---------------------------------------------------------------------------
# 不误合并：合法边界 vs 非法边界（输入分区不同）
# ---------------------------------------------------------------------------
def test_legal_and_illegal_boundary_not_merged() -> None:
    legal = _case(
        case_id="TC-MIN",
        test_data={"amount": 0},  # 合法最小值
        case_types=["boundary"],
    )
    illegal = _case(
        case_id="TC-MIN1",
        test_data={"amount": -1},  # 非法（min-1）
        case_types=["boundary", "negative"],
    )
    result, report = deduplicate([legal, illegal])
    assert len(result) == 2
    assert report.removed == []
    assert compute_signature(legal) != compute_signature(illegal)


# ---------------------------------------------------------------------------
# 不同前置状态不合并
# ---------------------------------------------------------------------------
def test_different_precondition_not_merged() -> None:
    c1 = _case(case_id="TC-1", preconditions=["订单待支付"])
    c2 = _case(case_id="TC-2", preconditions=["订单已支付"])
    result, _ = deduplicate([c1, c2])
    assert len(result) == 2


# ---------------------------------------------------------------------------
# 不同预期状态不合并
# ---------------------------------------------------------------------------
def test_different_expected_state_not_merged() -> None:
    c1 = _case(
        case_id="TC-1",
        assertions=[Assertion(type="state", target="Order.status", operator="equals", expected="created")],
    )
    c2 = _case(
        case_id="TC-2",
        assertions=[Assertion(type="state", target="Order.status", operator="equals", expected="paid")],
    )
    result, _ = deduplicate([c1, c2])
    assert len(result) == 2


# ---------------------------------------------------------------------------
# 合并报告
# ---------------------------------------------------------------------------
def test_merge_report_shape() -> None:
    state = Assertion(type="state", target="Order.status", operator="equals", expected="created")
    db_check = Assertion(type="db", target="x", operator="equals", expected="y")
    c1 = _case(case_id="TC-1", assertions=[state])
    c2 = _case(case_id="TC-2", assertions=[state])  # 与 c1 完全一致 -> 删除
    c3 = _case(case_id="TC-3", assertions=[state, db_check])  # 互补 -> 合并
    _, report = deduplicate([c1, c2, c3])
    assert report.input_count == 3
    assert report.output_count == 1  # c1 保留，c2 删除，c3 合并入 c1
    assert set(report.kept) == {"TC-1"}
    assert "TC-2" in report.removed
    assert any(m["from"] == "TC-3" for m in report.merged)


def test_signature_written_back_to_case() -> None:
    c = _case(case_id="TC-1")
    sig = compute_signature(c)
    assert c.semantic_signature == sig
