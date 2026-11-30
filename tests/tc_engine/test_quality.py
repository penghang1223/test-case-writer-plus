"""Task 12 验收：质量评分与最终门禁。"""

from __future__ import annotations

import pytest

from scripts.tc_engine.models import (
    Assertion,
    BusinessRule,
    CoverageLedger,
    FieldSpec,
    RequirementIR,
    Risk,
    Source,
    StateMachine,
    StateTransition,
    Step,
    TestCase,
)
from scripts.tc_engine.quality import is_fuzzy_assertion, score


def _ir() -> RequirementIR:
    return RequirementIR(
        requirement_id="REQ-Q",
        title="q", input_hash="h",
        sources=[Source(source_id="S-1", source_type="prd", content_summary="x")],
        entities=["orders"],
        fields=[FieldSpec(field_id="F-1", name="amount", entity="orders", type="decimal",
                          required=True, min_value=0, max_value=100, source_refs=["S-1"])],
        business_rules=[BusinessRule(rule_id="BR-1", description="r", source_refs=["S-1"])],
        state_machines=[StateMachine(sm_id="SM-1", entity="Order",
                                     states=["pending", "paid"],
                                     transitions=[StateTransition(from_state="pending", to_state="paid")],
                                     terminal_states=["paid"])],
        risks=[Risk(risk_id="R-1", category="concurrency", description="c", source_refs=["S-1"])],
    )


def _case(case_id, *, priority="P1", assertions=None, test_data=None, preconditions=None, source_refs=None, requirement_refs=None, case_types=None):
    return TestCase(
        id=case_id, title=case_id, module="orders", priority=priority,
        case_types=case_types or ["functional"], source_refs=source_refs or ["S-1"],
        requirement_refs=requirement_refs or ["BR-1"],
        preconditions=["存在订单"] if preconditions is None else preconditions, test_data=test_data,
        steps=[Step(seq=1, action="do")],
        assertions=assertions or [Assertion(type="state", target="Order.status", operator="equals", expected="paid", source_refs=["BR-1"])],
        generated_by="t", generator_version="1.0.0", semantic_signature=case_id,
    )


# ---------------------------------------------------------------------------
# 模糊断言检测
# ---------------------------------------------------------------------------
def test_fuzzy_target_detected() -> None:
    a = Assertion(type="response", target="结果正确", operator="equals", expected="成功")
    assert is_fuzzy_assertion(a)


def test_fuzzy_expected_detected() -> None:
    a = Assertion(type="response", target="code", operator="equals", expected="操作成功")
    assert is_fuzzy_assertion(a)


def test_concrete_assertion_not_fuzzy() -> None:
    a = Assertion(type="state", target="Order.status", operator="equals", expected="paid")
    assert not is_fuzzy_assertion(a)


# ---------------------------------------------------------------------------
# 模糊断言导致门禁失败 / 降级
# ---------------------------------------------------------------------------
def test_fuzzy_assertion_fails_gate_and_lowers_score() -> None:
    ir = _ir()
    fuzzy_case = _case("TC-FUZ", assertions=[
        Assertion(type="response", target="结果正确", operator="equals", expected="成功", source_refs=["BR-1"])
    ])
    report = score(ir, [fuzzy_case])
    assert len(report.fuzzy_assertions) == 1
    # 断言可执行性应降级
    assert report.dimension_scores["assertion_executability"] < 100
    # 对应硬门禁失败
    assert any(g.name == "p0p1_structured_assertion_100" and not g.passed for g in report.gates)


# ---------------------------------------------------------------------------
# 缺测试数据 -> warning
# ---------------------------------------------------------------------------
def test_missing_test_data_warning() -> None:
    ir = _ir()
    c = _case("TC-NODATA", test_data=None, preconditions=[])  # 无数据准备
    report = score(ir, [c])
    assert any("测试数据准备" in w for w in report.warnings)


# ---------------------------------------------------------------------------
# 硬门禁：字段未覆盖 -> 失败
# ---------------------------------------------------------------------------
def test_hard_gate_fails_when_field_uncovered() -> None:
    ir = _ir()
    c = _case("TC-1")  # 不覆盖字段边界
    report = score(ir, [c])
    field_gate = next(g for g in report.gates if g.name == "field_boundary_100")
    assert not field_gate.passed
    assert not report.hard_pass


# ---------------------------------------------------------------------------
# 硬门禁：全覆盖 -> 通过
# ---------------------------------------------------------------------------
def test_hard_gate_passes_with_full_coverage() -> None:
    from scripts.tc_engine.gap_filling import fill_gaps
    from scripts.tc_engine.providers import FixtureProvider
    ir = _ir()
    result = fill_gaps(ir, [], provider=FixtureProvider())
    report = score(ir, result.cases)
    assert report.hard_pass, [(g.name, g.reason) for g in report.failed_gates()]


# ---------------------------------------------------------------------------
# 重复率门禁
# ---------------------------------------------------------------------------
def test_duplicate_rate_gate() -> None:
    ir = _ir()
    c1 = _case("TC-1")
    c2 = _case("TC-2")  # 与 c1 完全一致
    c3 = _case("TC-3")
    report = score(ir, [c1, c2, c3])
    dup_gate = next(g for g in report.gates if g.name == "duplicate_rate_lt_5pct")
    assert not dup_gate.passed  # 1/3 重复 >= 5%


# ---------------------------------------------------------------------------
# 报告含逐项得分与失败原因
# ---------------------------------------------------------------------------
def test_report_contains_scores_and_reasons() -> None:
    ir = _ir()
    report = score(ir, [_case("TC-1")])
    assert 0 <= report.total_score <= 100
    assert set(report.dimension_scores) == {
        "requirement_traceability", "business_rule", "state_boundary_exception",
        "high_risk", "assertion_executability", "test_data_readiness", "non_duplicate",
    }
    for g in report.gates:
        assert g.name and isinstance(g.passed, bool)
        assert g.reason  # 每个门禁都有原因说明
