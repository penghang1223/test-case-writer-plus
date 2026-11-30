"""Task 15 验收：增量生成。"""

from __future__ import annotations

from scripts.tc_engine.incremental import (
    build_dependency_graph,
    compute_ir_hash,
    diff_ir,
    plan_incremental,
)
from scripts.tc_engine.models import (
    Assertion,
    BusinessRule,
    FieldSpec,
    RequirementIR,
    Source,
    Step,
    TestCase,
)


def _ir(*, max_amount=100, rules=None, fields=None, input_hash="h1") -> RequirementIR:
    return RequirementIR(
        requirement_id="REQ-INC",
        title="inc", input_hash=input_hash,
        sources=[Source(source_id="S-1", source_type="prd", content_summary="x")],
        entities=["orders"],
        fields=fields if fields is not None else [
            FieldSpec(field_id="F-amount", name="amount", entity="orders", type="decimal",
                      required=True, min_value=0, max_value=max_amount, source_refs=["S-1"])
        ],
        business_rules=rules if rules is not None else [
            BusinessRule(rule_id="BR-1", description="金额0-100", source_refs=["S-1"])
        ],
    )


def _case(case_id, *, test_data=None, requirement_refs=None, priority="P1") -> TestCase:
    return TestCase(
        id=case_id, title=case_id, module="orders", priority=priority,
        case_types=["boundary"] if test_data else ["functional"],
        source_refs=["S-1"],
        requirement_refs=requirement_refs or ["BR-1"],
        preconditions=[], test_data=test_data,
        steps=[Step(seq=1, action="do")],
        assertions=[Assertion(type="state", target="Order.status", operator="equals", expected="ok", source_refs=["S-1"])],
        generated_by="t", generator_version="1.0.0", semantic_signature=case_id,
    )


# ---------------------------------------------------------------------------
# 未变化输入 -> 跳过 Provider
# ---------------------------------------------------------------------------
def test_unchanged_input_skips_provider() -> None:
    ir = _ir()
    plan = plan_incremental(ir, ir, [_case("TC-1")])
    assert plan.skip_provider is True
    assert len(plan.reuse_cases) == 1
    assert plan.stale_case_ids == []


# ---------------------------------------------------------------------------
# 只改字段上限 -> 仅边界相关 case stale
# ---------------------------------------------------------------------------
def test_field_max_change_stales_only_boundary_cases() -> None:
    old_ir = _ir(max_amount=100)
    new_ir = _ir(max_amount=200, input_hash="h2")  # 字段上限变化
    cases = [
        _case("TC-BOUND-MAX", test_data={"amount": 100}),  # 边界，命中 amount
        _case("TC-FUNC", ),  # 功能用例，不命中 amount
    ]
    plan = plan_incremental(old_ir, new_ir, cases)
    assert "TC-BOUND-MAX" in plan.stale_case_ids
    assert "TC-FUNC" not in plan.stale_case_ids
    assert "TC-FUNC" in [c.id for c in plan.reuse_cases]


# ---------------------------------------------------------------------------
# 规则变化 -> 引用该规则的 case stale
# ---------------------------------------------------------------------------
def test_rule_change_stales_referencing_cases() -> None:
    old_ir = _ir(rules=[
        BusinessRule(rule_id="BR-1", description="金额0-100", source_refs=["S-1"]),
        BusinessRule(rule_id="BR-2", description="绑定收件人", source_refs=["S-1"]),
    ])
    new_ir = _ir(rules=[
        BusinessRule(rule_id="BR-1", description="金额0-200", source_refs=["S-1"]),  # 变化
        BusinessRule(rule_id="BR-2", description="绑定收件人", source_refs=["S-1"]),
    ], input_hash="h2")
    cases = [
        _case("TC-1", requirement_refs=["BR-1"]),  # 引用变化规则
        _case("TC-2", requirement_refs=["BR-2"]),  # 引用未变规则
    ]
    plan = plan_incremental(old_ir, new_ir, cases)
    assert "TC-1" in plan.stale_case_ids
    assert "TC-2" not in plan.stale_case_ids


# ---------------------------------------------------------------------------
# 删除规则 -> 关联 case 进 review，不静默删
# ---------------------------------------------------------------------------
def test_deleted_rule_cases_go_to_review() -> None:
    old_ir = _ir(rules=[
        BusinessRule(rule_id="BR-1", description="r1", source_refs=["S-1"]),
        BusinessRule(rule_id="BR-DEL", description="will be deleted", source_refs=["S-1"]),
    ])
    new_ir = _ir(rules=[
        BusinessRule(rule_id="BR-1", description="r1", source_refs=["S-1"]),
    ], input_hash="h2")
    cases = [
        _case("TC-KEEP", requirement_refs=["BR-1"]),
        _case("TC-ORPHAN", requirement_refs=["BR-DEL"]),
    ]
    plan = plan_incremental(old_ir, new_ir, cases)
    assert "TC-ORPHAN" in plan.review_case_ids  # 不静默删，进 review
    assert "TC-KEEP" in [c.id for c in plan.reuse_cases]


# ---------------------------------------------------------------------------
# 依赖图
# ---------------------------------------------------------------------------
def test_dependency_graph_links_rule_and_field() -> None:
    cases = [
        _case("TC-1", requirement_refs=["BR-1"]),
        _case("TC-2", test_data={"amount": 0}),
    ]
    deps = build_dependency_graph(cases)
    assert "BR-1" in deps and "TC-1" in deps["BR-1"]
    assert "field:amount" in deps and "TC-2" in deps["field:amount"]


def test_ir_hash_stable_for_same_ir() -> None:
    ir = _ir()
    assert compute_ir_hash(ir) == compute_ir_hash(ir)


def test_diff_detects_added_field() -> None:
    old_ir = _ir()
    new_ir = _ir(
        fields=[
            FieldSpec(field_id="F-amount", name="amount", entity="orders", type="decimal",
                      required=True, min_value=0, max_value=100, source_refs=["S-1"]),
            FieldSpec(field_id="F-status", name="status", entity="orders", type="varchar",
                      enum_values=["pending", "paid"], source_refs=["S-1"]),
        ],
        input_hash="h2",
    )
    diff = diff_ir(old_ir, new_ir)
    assert "F-status" in diff.changed_field_ids  # 新增字段视为需生成
