"""Task 2 验收：核心模型与 Schema 校验。"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from scripts.tc_engine.models import (
    Assertion,
    BusinessRule,
    RequirementIR,
    Source,
    StateMachine,
    StateTransition,
    Step,
    TestCase,
    ValidationError as IRValidationError,
    generate_schemas,
    validate_cases_against_ir,
)

SCHEMAS_DIR = Path(__file__).resolve().parent.parent.parent / "schemas"


# ---------------------------------------------------------------------------
# 构造助手
# ---------------------------------------------------------------------------
def make_source(source_id: str = "S-1", *, source_type: str = "prd") -> Source:
    return Source(
        source_id=source_id,
        source_type=source_type,  # type: ignore[arg-type]
        location="3.1 节",
        content_summary="订单创建需求",
        content_hash="sha256:abc",
    )


def make_rule(rule_id: str = "BR-1", source_refs: list[str] | None = None) -> BusinessRule:
    return BusinessRule(
        rule_id=rule_id,
        description="订单金额必须大于 0",
        source_refs=source_refs if source_refs is not None else ["S-1"],
    )


def make_ir(
    *,
    sources: list[Source] | None = None,
    rules: list[BusinessRule] | None = None,
    state_machines: list[StateMachine] | None = None,
) -> RequirementIR:
    return RequirementIR(
        requirement_id="REQ-TEST",
        title="测试需求",
        input_hash="sha256:ir",
        sources=sources if sources is not None else [make_source()],
        business_rules=rules if rules is not None else [make_rule()],
        state_machines=state_machines or [],
    )


def make_case(
    *,
    case_id: str = "TC-1",
    priority: str = "P0",
    assertions: list[Assertion] | None = None,
    steps: list[Step] | None = None,
    source_refs: list[str] | None = None,
    requirement_refs: list[str] | None = None,
) -> TestCase:
    if assertions is None:
        assertions = [
            Assertion(
                type="state",
                target="Order.status",
                operator="equals",
                expected="paid",
                source_refs=["BR-1"],
            )
        ]
    return TestCase(
        id=case_id,
        title="订单支付后状态变更为已支付",
        module="订单",
        priority=priority,  # type: ignore[arg-type]
        case_types=["functional"],
        source_refs=source_refs or [],
        requirement_refs=requirement_refs if requirement_refs is not None else ["BR-1"],
        preconditions=["存在未支付订单"],
        steps=steps if steps is not None else [Step(seq=1, action="调用支付接口")],
        assertions=assertions,
        generated_by="functional",
        generator_version="1.0.0",
        semantic_signature="sig-1",
    )


# ---------------------------------------------------------------------------
# 验收：P0/P1 无结构化断言 -> 失败
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("priority", ["P0", "P1"])
def test_p0_p1_without_assertion_fails(priority: str) -> None:
    with pytest.raises(ValidationError):
        make_case(priority=priority, assertions=[])


def test_p2_without_assertion_passes() -> None:
    # P2/P3 不强制结构化断言
    case = make_case(priority="P2", assertions=[])
    assert case.priority == "P2"


# ---------------------------------------------------------------------------
# 验收：空步骤 -> 失败
# ---------------------------------------------------------------------------
def test_empty_steps_fails() -> None:
    with pytest.raises(ValidationError):
        make_case(steps=[])


# ---------------------------------------------------------------------------
# 验收：非法优先级 -> 失败
# ---------------------------------------------------------------------------
def test_invalid_priority_fails() -> None:
    with pytest.raises(ValidationError):
        make_case(priority="P5")


# ---------------------------------------------------------------------------
# 验收：业务规则缺失证据 -> 失败
# ---------------------------------------------------------------------------
def test_business_rule_without_source_ref_fails() -> None:
    with pytest.raises(ValidationError):
        make_ir(rules=[make_rule(source_refs=[])])


def test_business_rule_with_unknown_source_ref_fails() -> None:
    with pytest.raises(ValidationError):
        make_ir(
            sources=[make_source("S-1")],
            rules=[make_rule(source_refs=["S-999"])],  # S-999 不存在
        )


def test_inference_rule_with_inference_source_passes() -> None:
    # 模型推断必须可见且可筛选，但仍需指向一个 inference 来源
    ir = make_ir(
        sources=[
            make_source("S-1"),
            Source(
                source_id="S-INF",
                source_type="inference",
                content_summary="模型推断：订单取消应释放库存",
            ),
        ],
        rules=[
            BusinessRule(
                rule_id="BR-INF",
                description="取消订单释放库存",
                source_refs=["S-INF"],
                confidence=0.6,
                is_inference=True,
            )
        ],
    )
    inf_rule = next(r for r in ir.business_rules if r.rule_id == "BR-INF")
    assert inf_rule.is_inference is True
    assert inf_rule.confidence < 1.0


# ---------------------------------------------------------------------------
# 验收：非法状态流转 -> 失败
# ---------------------------------------------------------------------------
def test_state_transition_undeclared_state_fails() -> None:
    sm = StateMachine(
        sm_id="SM-1",
        entity="Order",
        states=["pending", "paid"],
        transitions=[StateTransition(from_state="pending", to_state="shipped")],  # shipped 未声明
    )
    with pytest.raises(ValidationError):
        make_ir(state_machines=[sm])


def test_terminal_state_not_declared_fails() -> None:
    sm = StateMachine(
        sm_id="SM-1",
        entity="Order",
        states=["pending", "paid"],
        transitions=[StateTransition(from_state="pending", to_state="paid")],
        terminal_states=["closed"],  # closed 未声明
    )
    with pytest.raises(ValidationError):
        make_ir(state_machines=[sm])


def test_illegal_transition_allowed_as_negative_case() -> None:
    # is_legal=False 的流转合法存在，用于生成负向用例
    sm = StateMachine(
        sm_id="SM-1",
        entity="Order",
        states=["pending", "paid", "cancelled"],
        transitions=[
            StateTransition(from_state="paid", to_state="cancelled", is_legal=False),
        ],
    )
    ir = make_ir(state_machines=[sm])
    assert ir.state_machines[0].transitions[0].is_legal is False


# ---------------------------------------------------------------------------
# 验收：跨文档引用校验
# ---------------------------------------------------------------------------
def test_valid_ir_and_case_pass() -> None:
    ir = make_ir()
    case = make_case()
    validate_cases_against_ir(ir, [case])  # 不抛异常即通过


def test_duplicate_case_ids_fail() -> None:
    ir = make_ir()
    c1 = make_case(case_id="TC-DUP")
    c2 = make_case(case_id="TC-DUP", priority="P1")
    with pytest.raises(IRValidationError, match="重复"):
        validate_cases_against_ir(ir, [c1, c2])


def test_case_source_ref_not_in_ir_fails() -> None:
    ir = make_ir()
    case = make_case(source_refs=["S-MISSING"])
    with pytest.raises(IRValidationError, match="S-MISSING"):
        validate_cases_against_ir(ir, [case])


def test_case_requirement_ref_not_in_ir_fails() -> None:
    ir = make_ir()
    case = make_case(requirement_refs=["BR-MISSING"])
    with pytest.raises(IRValidationError, match="BR-MISSING"):
        validate_cases_against_ir(ir, [case])


def test_p0_case_without_any_ref_fails() -> None:
    ir = make_ir()
    case = make_case(priority="P0", source_refs=[], requirement_refs=[])
    with pytest.raises(IRValidationError, match="必须至少引用"):
        validate_cases_against_ir(ir, [case])


# ---------------------------------------------------------------------------
# 验收：Schema 同步（磁盘 schema 必须与模型派生一致，避免漂移）
# ---------------------------------------------------------------------------
def test_schema_files_in_sync_with_models() -> None:
    fresh = generate_schemas()
    for name, expected in fresh.items():
        path = SCHEMAS_DIR / f"{name}.schema.json"
        assert path.exists(), f"schema 文件缺失: {path}"
        on_disk = json.loads(path.read_text(encoding="utf-8"))
        assert on_disk == expected, (
            f"schema {name} 与模型不同步，请运行 generate_schemas('schemas') 重新生成"
        )


def test_all_four_schema_files_exist() -> None:
    expected = {
        "requirement-ir.schema.json",
        "test-case.schema.json",
        "coverage-ledger.schema.json",
        "run-manifest.schema.json",
    }
    actual = {p.name for p in SCHEMAS_DIR.glob("*.schema.json")}
    assert actual == expected, f"schema 文件集不匹配: {actual ^ expected}"


def test_ir_roundtrip_json() -> None:
    ir = make_ir()
    data = json.loads(ir.model_dump_json())
    restored = RequirementIR.model_validate(data)
    assert restored == ir
