"""Task 5 验收：Evidence Index。"""

from __future__ import annotations

import pytest

from scripts.tc_engine.evidence import (
    assert_inferences_honest,
    build_evidence_index,
    find_dangling_refs,
    find_orphan_sources,
    list_inferences,
    stable_source_id,
    validate_evidence,
)
from scripts.tc_engine.models import (
    Assertion,
    BusinessRule,
    RequirementIR,
    Source,
    Step,
    TestCase,
    ValidationError,
)


# ---------------------------------------------------------------------------
# 构造助手
# ---------------------------------------------------------------------------
def make_ir(
    *,
    sources: list[Source] | None = None,
    rules: list[BusinessRule] | None = None,
) -> RequirementIR:
    if sources is None:
        sources = [Source(source_id="S-1", source_type="prd", content_summary="需求段落")]
    if rules is None:
        rules = [BusinessRule(rule_id="BR-1", description="r", source_refs=["S-1"])]
    return RequirementIR(
        requirement_id="REQ-T",
        title="t",
        input_hash="h",
        sources=sources,
        business_rules=rules,
    )


def make_case(
    *,
    case_id: str = "TC-1",
    priority: str = "P0",
    source_refs: list[str] | None = None,
    requirement_refs: list[str] | None = None,
    assertion_refs: list[str] | None = None,
) -> TestCase:
    return TestCase(
        id=case_id,
        title="t",
        module="m",
        priority=priority,  # type: ignore[arg-type]
        case_types=["functional"],
        source_refs=source_refs if source_refs is not None else ["S-1"],
        requirement_refs=requirement_refs if requirement_refs is not None else [],
        steps=[Step(seq=1, action="do")],
        assertions=[
            Assertion(
                type="state",
                target="Order.status",
                operator="equals",
                expected="paid",
                source_refs=assertion_refs if assertion_refs is not None else [],
            )
        ],
        generated_by="functional",
        generator_version="1.0.0",
        semantic_signature="sig",
    )


# ---------------------------------------------------------------------------
# 稳定 source ID
# ---------------------------------------------------------------------------
def test_stable_source_id_deterministic() -> None:
    a = stable_source_id("prd", "订单金额必须大于0", "3.1 节")
    b = stable_source_id("prd", "订单金额必须大于0", "3.1 节")
    assert a == b
    assert a.startswith("S-PRD-")


def test_stable_source_id_differs_on_content() -> None:
    a = stable_source_id("prd", "规则A", "3.1")
    b = stable_source_id("prd", "规则B", "3.1")
    assert a != b


def test_stable_source_id_differs_on_type() -> None:
    a = stable_source_id("prd", "同内容", "3.1")
    b = stable_source_id("image", "同内容", "3.1")
    assert a != b


# ---------------------------------------------------------------------------
# 引用追踪
# ---------------------------------------------------------------------------
def test_build_evidence_index_tracks_references() -> None:
    ir = make_ir()
    case = make_case(source_refs=["S-1"], assertion_refs=[])
    idx = build_evidence_index(ir, [case])
    # S-1 被 BR-1 和 TC-1 引用
    assert set(idx.entries["S-1"].referenced_by) == {"BR-1", "TC-1"}


def test_dangling_refs_detected() -> None:
    # 用例引用了一个不存在的 source
    ir = make_ir()
    case = make_case(source_refs=["S-MISSING"])
    # validate_cases_against_ir 会拦截，但 find_dangling_refs 直接报出
    dangling = find_dangling_refs(ir, [case])
    assert "S-MISSING" in dangling


def test_orphan_sources_detected() -> None:
    # S-2 存在但无人引用
    ir = make_ir(
        sources=[
            Source(source_id="S-1", source_type="prd", content_summary="a"),
            Source(source_id="S-2", source_type="image", content_summary="b"),
        ],
        rules=[BusinessRule(rule_id="BR-1", description="r", source_refs=["S-1"])],
    )
    case = make_case(source_refs=["S-1"])
    orphans = find_orphan_sources(ir, [case])
    assert "S-2" in orphans


# ---------------------------------------------------------------------------
# 推断可见性
# ---------------------------------------------------------------------------
def test_inferences_visible_and_filterable() -> None:
    ir = make_ir(
        sources=[
            Source(source_id="S-1", source_type="prd", content_summary="a"),
            Source(source_id="S-INF", source_type="inference", content_summary="推断"),
        ],
        rules=[
            BusinessRule(rule_id="BR-1", description="confirmed", source_refs=["S-1"]),
            BusinessRule(
                rule_id="BR-INF",
                description="推断规则",
                source_refs=["S-INF"],
                confidence=0.5,
                is_inference=True,
            ),
        ],
    )
    infs = list_inferences(ir)
    assert [r.rule_id for r in infs] == ["BR-INF"]


def test_inference_with_high_confidence_fails() -> None:
    ir = make_ir(
        sources=[Source(source_id="S-INF", source_type="inference", content_summary="i")],
        rules=[
            BusinessRule(
                rule_id="BR-INF",
                description="x",
                source_refs=["S-INF"],
                confidence=1.0,  # 伪装为已确认
                is_inference=True,
            )
        ],
    )
    with pytest.raises(ValidationError, match="不应 >= 1.0"):
        assert_inferences_honest(ir)


def test_inference_without_inference_source_fails() -> None:
    ir = make_ir(
        sources=[Source(source_id="S-1", source_type="prd", content_summary="a")],
        rules=[
            BusinessRule(
                rule_id="BR-INF",
                description="x",
                source_refs=["S-1"],  # 引用的是 prd source，不是 inference source
                confidence=0.5,
                is_inference=True,
            )
        ],
    )
    with pytest.raises(ValidationError, match="inference 类型"):
        assert_inferences_honest(ir)


def test_honest_inference_passes() -> None:
    ir = make_ir(
        sources=[
            Source(source_id="S-INF", source_type="inference", content_summary="i"),
        ],
        rules=[
            BusinessRule(
                rule_id="BR-INF",
                description="x",
                source_refs=["S-INF"],
                confidence=0.6,
                is_inference=True,
            )
        ],
    )
    assert_inferences_honest(ir)  # 不抛


# ---------------------------------------------------------------------------
# 综合校验
# ---------------------------------------------------------------------------
def test_validate_evidence_p0_case_without_ref_fails() -> None:
    ir = make_ir()
    case = make_case(priority="P0", source_refs=[], requirement_refs=[], assertion_refs=[])
    with pytest.raises(ValidationError, match="必须至少引用"):
        validate_evidence(ir, [case])


def test_validate_evidence_rule_without_ref_fails() -> None:
    # 直接构造一个 source_refs 为空的规则（绕过 IR 校验用 model_construct）
    rule = BusinessRule.model_construct(rule_id="BR-X", description="x", source_refs=[])
    ir = RequirementIR.model_construct(
        requirement_id="REQ-T",
        title="t",
        input_hash="h",
        sources=[Source(source_id="S-1", source_type="prd", content_summary="a")],
        business_rules=[rule],
    )
    with pytest.raises(ValidationError, match="必须至少有一个 source_ref"):
        validate_evidence(ir, [])


def test_validate_evidence_returns_index_with_diagnostics() -> None:
    ir = make_ir(
        sources=[
            Source(source_id="S-1", source_type="prd", content_summary="a"),
            Source(source_id="S-2", source_type="image", content_summary="orphan"),
        ],
    )
    case = make_case(source_refs=["S-1"])
    idx = validate_evidence(ir, [case])
    assert isinstance(idx.dangling_refs, list)
    assert "S-2" in idx.orphan_source_ids  # 孤立证据被报出
