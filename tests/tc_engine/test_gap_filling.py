"""Task 11 验收：Gap Filling Loop。"""

from __future__ import annotations

from scripts.tc_engine.gap_filling import fill_gaps
from scripts.tc_engine.models import (
    Actor,
    BusinessRule,
    FieldSpec,
    RequirementIR,
    Risk,
    Source,
    StateMachine,
    StateTransition,
)


def _ir(*, with_actor: bool = False) -> RequirementIR:
    return RequirementIR(
        requirement_id="REQ-GAP",
        title="补洞",
        input_hash="h",
        sources=[Source(source_id="S-1", source_type="prd", content_summary="x")],
        entities=["orders"],
        fields=[
            FieldSpec(
                field_id="F-1", name="amount", entity="orders", type="decimal",
                required=True, min_value=0, max_value=100, source_refs=["S-1"],
            )
        ],
        business_rules=[
            BusinessRule(rule_id="BR-1", description="金额0-100", source_refs=["S-1"]),
            BusinessRule(rule_id="BR-2", description="绑定收件人", source_refs=["S-1"]),
        ],
        state_machines=[
            StateMachine(
                sm_id="SM-1", entity="Order",
                states=["pending", "paid", "cancelled"],
                transitions=[
                    StateTransition(from_state="pending", to_state="paid", is_legal=True),
                    StateTransition(from_state="paid", to_state="cancelled", is_legal=False),
                ],
                terminal_states=["cancelled"],
            )
        ],
        risks=[Risk(risk_id="R-CONC", category="concurrency", description="并发一致", source_refs=["S-1"])],
        actors=[Actor(actor_id="A-1", name="卖家")] if with_actor else [],
    )


# ---------------------------------------------------------------------------
# 补洞闭合缺口
# ---------------------------------------------------------------------------
def test_fill_gaps_closes_field_state_risk_gaps() -> None:
    ir = _ir()
    result = fill_gaps(ir, [], provider=__import__("scripts.tc_engine.providers", fromlist=["FixtureProvider"]).FixtureProvider())
    assert len(result.final_gaps) == 0, [g.item_id for g in result.final_gaps]
    assert result.coverage_history[-1] == 1.0
    assert "达标" in result.stopped_reason


def test_fill_gaps_coverage_monotonic_non_decreasing() -> None:
    from scripts.tc_engine.providers import FixtureProvider
    ir = _ir()
    result = fill_gaps(ir, [], provider=FixtureProvider())
    hist = result.coverage_history
    for prev, cur in zip(hist, hist[1:]):
        assert cur >= prev, f"覆盖率下降: {prev} -> {cur}"


def test_fill_gaps_adds_cases_for_concurrency_and_state() -> None:
    from scripts.tc_engine.providers import FixtureProvider
    ir = _ir()
    result = fill_gaps(ir, [], provider=FixtureProvider())
    ids = [c.id for c in result.cases]
    # 应有针对 risk 和 state 的补洞用例
    assert any("GAP-risk" in i for i in ids)
    assert any("GAP-state" in i for i in ids)


# ---------------------------------------------------------------------------
# 未解决缺口明确列出（blocker）
# ---------------------------------------------------------------------------
def test_fill_gaps_reports_unresolved_blockers() -> None:
    """供应方缺少跨租户用例时，缺口必须仍然可见。"""
    from scripts.tc_engine.providers import FixtureProvider
    class MissingTenantCases(FixtureProvider):
        def generate_cases(self, task, requirement_ir, existing_cases):
            if (task.target_gap or {}).get("item_id", "").startswith("cross_tenant:"):
                return []
            return super().generate_cases(task, requirement_ir, existing_cases)

    ir = _ir(with_actor=True)
    result = fill_gaps(ir, [], provider=MissingTenantCases(), max_iterations=2)
    assert any("cross_tenant" in b for b in result.blockers), result.blockers
    # stopped_reason 应说明停止原因
    assert result.stopped_reason


# ---------------------------------------------------------------------------
# 最大迭代次数
# ---------------------------------------------------------------------------
def test_fill_gaps_respects_max_iterations() -> None:
    from scripts.tc_engine.providers import FixtureProvider
    ir = _ir(with_actor=True)
    result = fill_gaps(ir, [], provider=FixtureProvider(), max_iterations=1)
    assert len(result.iterations) <= 1


# ---------------------------------------------------------------------------
# 达标后不额外生成低价值用例
# ---------------------------------------------------------------------------
def test_fill_gaps_stops_immediately_when_already_covered() -> None:
    from scripts.tc_engine.providers import FixtureProvider
    ir = _ir()
    # 先把缺口补满
    pre = fill_gaps(ir, [], provider=FixtureProvider())
    # 再次跑：已无缺口，应立即停止，不新增用例
    again = fill_gaps(ir, pre.cases, provider=FixtureProvider())
    assert len(again.cases) == len(pre.cases)
    assert "达标" in again.stopped_reason
