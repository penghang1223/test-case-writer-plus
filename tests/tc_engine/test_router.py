"""Task 7 验收：自适应 Generator Router。"""

from __future__ import annotations

from scripts.tc_engine.generators import ALL_GENERATORS
from scripts.tc_engine.models import Interface, RequirementIR, Risk, Source, UIElement
from scripts.tc_engine.router import (
    CONDITIONAL_GENERATORS,
    FORCED_GENERATORS,
    route,
)


def _ir(**kwargs) -> RequirementIR:
    base = dict(
        requirement_id="REQ-R",
        title="r",
        input_hash="h",
        sources=[Source(source_id="S-1", source_type="prd", content_summary="x")],
    )
    base.update(kwargs)
    return RequirementIR(**base)


# ---------------------------------------------------------------------------
# 强制生成器恒启用
# ---------------------------------------------------------------------------
def test_forced_generators_always_enabled() -> None:
    ir = _ir()  # 最空 IR
    decision = route(ir)
    for g in FORCED_GENERATORS:
        assert g in decision.enabled, f"{g} 应强制启用"


# ---------------------------------------------------------------------------
# 纯 UI 需求：不启用 API/Data/Integration/Security/Performance
# ---------------------------------------------------------------------------
def test_pure_ui_does_not_enable_all_specialized() -> None:
    ir = _ir(ui_elements=[UIElement(ui_id="UI-1", type="button", label="提交")])
    decision = route(ir)
    assert "ui" in decision.enabled
    # 纯 UI 不应启用这些专项
    for g in ("api", "data", "integration", "security", "performance"):
        assert g in decision.disabled, f"纯 UI 不应启用 {g}"


# ---------------------------------------------------------------------------
# 库存/资金/订单 需求必须启用 Risk Generator
# ---------------------------------------------------------------------------
def test_order_requirement_enables_risk() -> None:
    ir = _ir(entities=["订单"], business_rules=[])
    # business_rules 至少需要一个带 source_ref 的规则才能通过 IR 校验
    from scripts.tc_engine.models import BusinessRule
    ir = _ir(
        entities=["订单"],
        business_rules=[BusinessRule(rule_id="BR-1", description="订单状态流转", source_refs=["S-1"])],
    )
    decision = route(ir)
    assert "risk" in decision.enabled


def test_inventory_payment_enables_risk_and_high_risk_flag() -> None:
    from scripts.tc_engine.generators.risk import RiskGenerator
    ir = _ir(entities=["库存", "资金"])
    assert "risk" in route(ir).enabled
    assert RiskGenerator().has_high_risk_entity(ir) is True


# ---------------------------------------------------------------------------
# 条件生成器按 IR 信号启用
# ---------------------------------------------------------------------------
def test_api_interface_enables_api_generator() -> None:
    ir = _ir(
        interfaces=[Interface(interface_id="IF-1", type="api", name="创建订单", method="POST", path="/orders")]
    )
    decision = route(ir)
    assert "api" in decision.enabled
    assert "ui" in decision.disabled  # 无 UI 元素


def test_fields_enable_data_generator() -> None:
    from scripts.tc_engine.models import FieldSpec
    ir = _ir(fields=[FieldSpec(field_id="F-1", name="amount", entity="orders", type="decimal", source_refs=["S-1"])])
    decision = route(ir)
    assert "data" in decision.enabled


def test_external_interface_enables_integration() -> None:
    ir = _ir(
        interfaces=[Interface(interface_id="IF-1", type="external", name="物流同步")]
    )
    assert "integration" in route(ir).enabled


def test_security_hint_enables_security_generator() -> None:
    from scripts.tc_engine.models import BusinessRule
    ir = _ir(
        business_rules=[BusinessRule(rule_id="BR-1", description="接口需要鉴权 token", source_refs=["S-1"])]
    )
    assert "security" in route(ir).enabled


def test_performance_hint_enables_performance_generator() -> None:
    from scripts.tc_engine.models import BusinessRule
    ir = _ir(
        business_rules=[BusinessRule(rule_id="BR-1", description="支持高并发下单", source_refs=["S-1"])]
    )
    assert "performance" in route(ir).enabled


def test_security_risk_enables_security_generator() -> None:
    ir = _ir(risks=[Risk(risk_id="R-1", category="security", description="越权访问", source_refs=["S-1"])])
    assert "security" in route(ir).enabled


# ---------------------------------------------------------------------------
# 决策可写入 manifest
# ---------------------------------------------------------------------------
def test_decision_manifest_entry_shape() -> None:
    ir = _ir(ui_elements=[UIElement(ui_id="UI-1", type="field", label="x")])
    entry = route(ir).as_manifest_entry()
    assert set(entry) == {"enabled", "disabled", "reasons"}
    assert "ui" in entry["enabled"]
    assert isinstance(entry["reasons"], dict)


def test_all_generators_covered_by_registry() -> None:
    names = {g.name for g in ALL_GENERATORS}
    assert FORCED_GENERATORS | CONDITIONAL_GENERATORS == names
