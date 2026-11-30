"""Task 10 验收：Coverage Ledger。"""

from __future__ import annotations

from scripts.tc_engine.coverage import (
    build_coverage_ledger,
    find_gaps,
    human_readable_summary,
)
from scripts.tc_engine.models import (
    Assertion,
    BusinessRule,
    FieldSpec,
    Interface,
    RequirementIR,
    Risk,
    Source,
    StateMachine,
    StateTransition,
    Step,
    TestCase,
    UIElement,
)


# ---------------------------------------------------------------------------
# 构造综合 IR + 用例集
# ---------------------------------------------------------------------------
def _ir() -> RequirementIR:
    return RequirementIR(
        requirement_id="REQ-COV",
        title="覆盖测试",
        input_hash="h",
        sources=[
            Source(source_id="S-1", source_type="prd", content_summary="需求"),
            Source(source_id="S-IMG", source_type="image", content_summary="订单列表页截图"),
        ],
        entities=["orders"],
        fields=[
            FieldSpec(
                field_id="F-amount",
                name="amount",
                entity="orders",
                type="decimal",
                required=True,
                min_value=0,
                max_value=100,
                source_refs=["S-1"],
            )
        ],
        business_rules=[
            BusinessRule(rule_id="BR-1", description="订单金额 0-100", source_refs=["S-1"]),
            BusinessRule(rule_id="BR-2", description="订单需绑定收件人", source_refs=["S-1"]),
        ],
        state_machines=[
            StateMachine(
                sm_id="SM-1",
                entity="Order",
                states=["pending", "paid", "cancelled"],
                transitions=[
                    StateTransition(from_state="pending", to_state="paid", is_legal=True),
                    StateTransition(from_state="paid", to_state="cancelled", is_legal=False),
                ],
                terminal_states=["cancelled"],
            )
        ],
        risks=[Risk(risk_id="R-CONC", category="concurrency", description="并发下单数据一致性", source_refs=["S-1"])],
    )


def _case(
    case_id: str,
    *,
    case_types: list[str],
    source_refs: list[str] | None = None,
    requirement_refs: list[str] | None = None,
    risk_tags: list[str] | None = None,
    test_data: dict | None = None,
    assertions: list[Assertion] | None = None,
    priority: str = "P1",
) -> TestCase:
    return TestCase(
        id=case_id,
        title=case_id,
        module="orders",
        priority=priority,  # type: ignore[arg-type]
        case_types=case_types,
        risk_tags=risk_tags or [],
        source_refs=source_refs or ["S-1"],
        requirement_refs=requirement_refs or [],
        preconditions=[],
        test_data=test_data,
        steps=[Step(seq=1, action="do")],
        assertions=assertions
        or [Assertion(type="db", target="orders.count", operator="equals", expected="1", source_refs=["S-1"])],
        generated_by="t",
        generator_version="1.0.0",
        semantic_signature=case_id,
    )


def _all_cases() -> list[TestCase]:
    return [
        # 字段边界 min
        _case("TC-FMIN", case_types=["boundary"], test_data={"amount": 0},
              assertions=[Assertion(type="db", target="orders.amount", operator="equals", expected=0)]),
        # 状态合法流转 pending->paid
        _case(
            "TC-SLEGAL",
            case_types=["state"],
            assertions=[Assertion(type="state", target="state:SM-1:pending->paid:legal", operator="equals", expected="paid", source_refs=["S-1"])],
        ),
        # 图片引用
        _case("TC-IMG", case_types=["ui"], source_refs=["S-IMG"]),
        # 并发风险
        _case("TC-RISK", case_types=["risk"], risk_tags=["R-CONC"]),
        # 业务规则 BR-1
        _case("TC-BR1", case_types=["functional"], requirement_refs=["BR-1"]),
    ]


# ---------------------------------------------------------------------------
# 删用例 -> 报出对应缺口
# ---------------------------------------------------------------------------
def test_remove_field_case_reports_field_gap() -> None:
    ir = _ir()
    full = build_coverage_ledger(ir, _all_cases())
    assert "field:orders.amount:min" not in [g.item_id for g in find_gaps(full)]

    without = _all_cases()
    without = [c for c in without if c.id != "TC-FMIN"]
    ledger = build_coverage_ledger(ir, without)
    gaps = find_gaps(ledger)
    gap_ids = [g.item_id for g in gaps]
    assert any("field:orders.amount:min" in g for g in gap_ids), gap_ids


def test_remove_state_case_reports_state_gap() -> None:
    ir = _ir()
    assert "state:SM-1:pending->paid:legal" not in [g.item_id for g in find_gaps(build_coverage_ledger(ir, _all_cases()))]
    without = [c for c in _all_cases() if c.id != "TC-SLEGAL"]
    ledger = build_coverage_ledger(ir, without)
    gaps = [g.item_id for g in find_gaps(ledger)]
    assert "state:SM-1:pending->paid:legal" in gaps, gaps


def test_remove_image_case_reports_image_gap() -> None:
    ir = _ir()
    without = [c for c in _all_cases() if c.id != "TC-IMG"]
    ledger = build_coverage_ledger(ir, without)
    gaps = [g.item_id for g in find_gaps(ledger)]
    assert "S-IMG" in gaps, gaps


def test_remove_risk_case_reports_risk_gap() -> None:
    ir = _ir()
    without = [c for c in _all_cases() if c.id != "TC-RISK"]
    ledger = build_coverage_ledger(ir, without)
    gaps = [g.item_id for g in find_gaps(ledger)]
    assert "R-CONC" in gaps, gaps


# ---------------------------------------------------------------------------
# 覆盖项列出 case IDs
# ---------------------------------------------------------------------------
def test_covered_by_lists_case_ids() -> None:
    ir = _ir()
    ledger = build_coverage_ledger(ir, _all_cases())
    br1 = next(it for it in ledger.items if it.item_id == "BR-1")
    assert "TC-BR1" in br1.covered_by
    assert br1.status == "covered"


# ---------------------------------------------------------------------------
# 反虚假覆盖：一条用例不能靠引用 BR-1 就覆盖 BR-2
# ---------------------------------------------------------------------------
def test_no_false_coverage_for_unrelated_rule() -> None:
    ir = _ir()
    # 只有用例 TC-BR1，引用 BR-1
    ledger = build_coverage_ledger(ir, [_case("TC-BR1", case_types=["functional"], requirement_refs=["BR-1"])])
    br2 = next(it for it in ledger.items if it.item_id == "BR-2")
    assert br2.status == "uncovered"
    assert br2.covered_by == []


# ---------------------------------------------------------------------------
# 摘要
# ---------------------------------------------------------------------------
def test_summary_has_dimensions() -> None:
    ir = _ir()
    ledger = build_coverage_ledger(ir, _all_cases())
    for dim in ("business_rule", "field", "state", "risk", "image", "overall"):
        assert dim in ledger.summary
    text = human_readable_summary(ledger)
    assert "覆盖率" in text
    assert "未覆盖缺口数" in text


def test_illegal_state_transition_gap_until_covered() -> None:
    ir = _ir()
    # 初始无人覆盖非法流转
    ledger = build_coverage_ledger(ir, _all_cases())
    illegal_id = "state:SM-1:paid->cancelled:illegal"
    assert illegal_id in [g.item_id for g in find_gaps(ledger)]

    # 加入一条断言"blocked"的状态负向用例后覆盖
    blocker = _case(
        "TC-ILL",
        case_types=["state", "negative"],
        assertions=[Assertion(type="state", target=illegal_id, operator="equals", expected="blocked", source_refs=["S-1"])],
    )
    ledger2 = build_coverage_ledger(ir, _all_cases() + [blocker])
    assert illegal_id not in [g.item_id for g in find_gaps(ledger2)]


def test_specific_ui_and_api_assertions_do_not_cover_other_targets() -> None:
    ir = _ir()
    ir.ui_elements = [UIElement(ui_id="UI-1", type="button", states=["enabled", "disabled"])]
    ir.interfaces = [Interface(interface_id="API-1", type="api", name="查询")]
    case = _case("TC-UI", case_types=["ui", "api"], assertions=[
        Assertion(type="ui", target="UI-1:enabled", operator="equals", expected=True),
    ])
    gaps = {g.item_id for g in find_gaps(build_coverage_ledger(ir, [case]))}
    assert "UI-1:enabled" not in gaps
    assert {"UI-1:disabled", "API-1"} <= gaps


def test_enum_values_and_single_sided_boundary_are_independent() -> None:
    ir = _ir()
    ir.fields = [
        FieldSpec(field_id="F-mode", entity="orders", name="mode", type="string", enum_values=["A", "B"]),
        FieldSpec(field_id="F-amount", entity="orders", name="amount", type="int", min_value=1),
    ]
    case = _case("TC-A", case_types=["boundary"], test_data={"mode": "A"}, assertions=[
        Assertion(type="response", target="F-mode", operator="equals", expected="accepted"),
    ])
    gaps = {g.item_id for g in find_gaps(build_coverage_ledger(ir, [case]))}
    assert "field:orders.mode:enum_valid=A" not in gaps
    assert {"field:orders.mode:enum_valid=B", "field:orders.amount:min_minus_1"} <= gaps


def test_decision_row_requires_matching_inputs_and_expected() -> None:
    ir = _ir()
    ir.business_rules[0] = BusinessRule(
        rule_id="BR-1", description="库存充足且已授权才可发货", source_refs=["S-1"],
        decision_rows=[{"row_id": "no-stock", "conditions": {"stock": False, "authorized": True},
                        "expected": "拒绝发货"}],
    )
    item_id = "decision:BR-1:no-stock"
    case = _case("TC-DECISION", case_types=["negative"], requirement_refs=["BR-1"],
                 test_data={"conditions": {"stock": False, "authorized": True}}, assertions=[
        Assertion(type="state", target=item_id, operator="equals", expected="拒绝发货"),
    ])
    assert item_id not in {g.item_id for g in find_gaps(build_coverage_ledger(ir, [case]))}
    case.assertions[0].expected = "允许发货"
    assert item_id in {g.item_id for g in find_gaps(build_coverage_ledger(ir, [case]))}
