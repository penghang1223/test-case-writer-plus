"""Coverage Ledger（Task 10）。

用可计算矩阵判断"全不全"，而不是只统计用例数量。

覆盖维度：
    business_rule / operation / field(必填/类型/min/max/min-1/max+1/合法枚举/非法枚举)
    / state(合法流转/非法操作/终态) / actor(含跨租户) / risk(不变量)
    / ui / api / image / data(写入一致性) / integration(超时/重试/重复/乱序)

匹配原则（防止虚假覆盖）：
    - 用例必须**精确引用**规则/操作/UI/API 的 ID，或 test_data 精确命中字段分区，
      才算覆盖该维度项。
    - 不允许一条模糊用例靠标题相似虚假覆盖多个无关规则。
"""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from scripts.tc_engine.models import (
    CoverageItem,
    CoverageLedger,
    FieldSpec,
    RequirementIR,
    TestCase,
)

# 字段边界分区
PART_REQUIRED = "required"
PART_TYPE = "type"
PART_MIN = "min"
PART_MAX = "max"
PART_MIN_MINUS_1 = "min_minus_1"
PART_MAX_PLUS_1 = "max_plus_1"
PART_ENUM_VALID = "enum_valid"
PART_ENUM_INVALID = "enum_invalid"


# ---------------------------------------------------------------------------
# 必需覆盖项生成
# ---------------------------------------------------------------------------
def _required_field_partitions(field: FieldSpec) -> list[str]:
    parts: list[str] = [PART_TYPE]
    if field.required:
        parts.append(PART_REQUIRED)
    if field.min_value is not None or field.min_length is not None:
        parts.append(PART_MIN)
        if field.min_value is not None or field.min_length > 0:
            parts.append(PART_MIN_MINUS_1)
    if field.max_value is not None or field.max_length is not None:
        parts.extend([PART_MAX, PART_MAX_PLUS_1])
    if field.enum_values:
        parts.extend(f"{PART_ENUM_VALID}={quote(value, safe='')}" for value in dict.fromkeys(field.enum_values))
        parts.append(PART_ENUM_INVALID)
    return parts


def _build_required_items(ir: RequirementIR) -> list[CoverageItem]:
    items: list[CoverageItem] = []

    for r in ir.business_rules:
        if r.is_inference:
            continue
        items.append(CoverageItem(dimension="business_rule", item_id=r.rule_id, description=r.description))
        for row in r.decision_rows:
            items.append(CoverageItem(
                dimension="business_rule",
                item_id=f"decision:{r.rule_id}:{row.row_id}",
                description=f"{r.description} | {row.conditions} → {row.expected}",
            ))

    for op in ir.operations:
        items.append(CoverageItem(dimension="operation", item_id=op.operation_id, description=op.name))

    for f in ir.fields:
        for part in _required_field_partitions(f):
            items.append(
                CoverageItem(
                    dimension="field",
                    item_id=f"field:{f.entity or 'X'}.{f.name}:{part}",
                    description=f"字段 {f.entity}.{f.name} 分区 {part}",
                )
            )

    for sm in ir.state_machines:
        for t in sm.transitions:
            tag = "legal" if t.is_legal else "illegal"
            items.append(
                CoverageItem(
                    dimension="state",
                    item_id=f"state:{sm.sm_id}:{t.from_state}->{t.to_state}:{tag}",
                    description=f"{sm.entity} 流转 {t.from_state}->{t.to_state} ({tag})",
                )
            )
        for ts in sm.terminal_states:
            items.append(
                CoverageItem(
                    dimension="state",
                    item_id=f"state:{sm.sm_id}:terminal:{ts}",
                    description=f"{sm.entity} 终态 {ts}",
                )
            )

    for a in ir.actors:
        items.append(CoverageItem(dimension="actor", item_id=f"actor:{a.actor_id}", description=f"角色 {a.name}"))
        items.append(
            CoverageItem(
                dimension="actor",
                item_id=f"cross_tenant:{a.actor_id}",
                description=f"跨租户隔离 {a.name}",
            )
        )

    for r in ir.risks:
        items.append(CoverageItem(dimension="risk", item_id=r.risk_id, description=r.description))

    for u in ir.ui_elements:
        for state in dict.fromkeys(u.states or [""]):
            suffix = f":{quote(state, safe='')}" if state else ""
            items.append(CoverageItem(
                dimension="ui", item_id=f"{u.ui_id}{suffix}",
                description=f"{u.type}:{u.label}" + (f" · {state}" if state else ""),
            ))

    for i in ir.interfaces:
        if i.type == "api":
            items.append(CoverageItem(dimension="api", item_id=i.interface_id, description=i.name))

    for s in ir.sources:
        if s.source_type == "image":
            items.append(CoverageItem(dimension="image", item_id=s.source_id, description=s.content_summary))

    for ent in ir.entities:
        items.append(
            CoverageItem(
                dimension="data",
                item_id=f"data:write_consistency:{ent}",
                description=f"{ent} 写入一致性与回滚",
            )
        )

    for i in ir.interfaces:
        if i.type in ("external", "event"):
            items.append(
                CoverageItem(
                    dimension="integration",
                    item_id=f"integration:{i.interface_id}",
                    description=f"{i.name} 超时/重试/重复/乱序",
                )
            )
    return items


# ---------------------------------------------------------------------------
# 用例 -> 覆盖项 匹配
# ---------------------------------------------------------------------------
def _case_ref_set(case: TestCase) -> set[str]:
    refs = set(case.source_refs) | set(case.requirement_refs)
    for a in case.assertions:
        refs.update(a.source_refs)
    return refs


def _case_field_partitions(case: TestCase, field: FieldSpec) -> set[str]:
    """根据 case.test_data 与字段约束，返回该用例覆盖的字段分区。"""
    covered: set[str] = set()
    if case.test_data is None:
        return covered
    data = case.test_data
    has_field = field.name in data
    if not has_field:
        if field.required:
            covered.add(PART_REQUIRED)
        return covered
    covered.add(PART_TYPE)
    value = data.get(field.name)
    # 数值边界
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        measured, lower, upper = value, field.min_value, field.max_value
    elif isinstance(value, str):
        measured, lower, upper = len(value), field.min_length, field.max_length
    else:
        measured = lower = upper = None
    if lower is not None and measured == lower:
        covered.add(PART_MIN)
    if lower is not None and measured == lower - 1:
        covered.add(PART_MIN_MINUS_1)
    if upper is not None and measured == upper:
        covered.add(PART_MAX)
    if upper is not None and measured == upper + 1:
        covered.add(PART_MAX_PLUS_1)
    # 枚举
    if field.enum_values:
        if value in field.enum_values:
            covered.add(f"{PART_ENUM_VALID}={quote(value, safe='')}")
        else:
            covered.add(PART_ENUM_INVALID)
    return covered


def _covers(case: TestCase, item: CoverageItem, ir: RequirementIR) -> bool:
    dim = item.dimension
    refs = _case_ref_set(case)

    if dim == "business_rule":
        if item.item_id.startswith("decision:"):
            return any(
                rule.rule_id in case.requirement_refs
                and f"decision:{rule.rule_id}:{row.row_id}" == item.item_id
                and case.test_data is not None
                and case.test_data.get("conditions") == row.conditions
                and any(a.target == item.item_id and a.expected == row.expected
                        and a.operator == "equals" for a in case.assertions)
                for rule in ir.business_rules for row in rule.decision_rows
            )
        return item.item_id in refs
    if dim == "operation":
        return item.item_id in refs
    if dim == "field":
        # item_id: "field:{entity}.{name}:{partition}"
        try:
            _, rest, part = item.item_id.split(":")
            entity, name = rest.split(".", 1)
        except ValueError:
            return False
        field = next(
            (f for f in ir.fields if f.name == name and (f.entity or "X") == entity),
            None,
        )
        if field is None:
            return False
        if not ({"boundary", "negative"} & set(case.case_types)):
            return False
        targets = {field.field_id, f"{entity}.{name}", item.item_id}
        return any(a.target in targets for a in case.assertions) and part in _case_field_partitions(case, field)
    if dim == "state":
        # item_id: "state:{sm_id}:{from}->{to}:{tag}" 或 terminal
        if not ({"state", "business_rule"} & set(case.case_types)):
            return False
        return _case_asserts_transition(case, item.item_id)
    if dim == "actor":
        if item.item_id.startswith("cross_tenant:"):
            return any(a.target == item.item_id for a in case.assertions)
        return item.item_id.split(":", 1)[1] in refs
    if dim == "risk":
        return item.item_id in case.risk_tags or item.item_id in refs
    target_types = {
        "ui": {"ui"}, "api": {"response"}, "data": {"db", "state"},
        "integration": {"external", "event"},
    }
    if dim in target_types:
        return any(
            a.type in target_types[dim]
            and (a.target == item.item_id or a.target.startswith(f"{item.item_id}."))
            for a in case.assertions
        )
    if dim == "image":
        return item.item_id in case.source_refs
    return False


def _case_asserts_transition(case: TestCase, item_id: str) -> bool:
    """状态用例通过断言覆盖流转项。

    item_id 形如:
        state:SM-1:pending->paid:legal     -> 期望断言 expected == to_state
        state:SM-1:paid->cancelled:illegal -> 期望断言 expected 为 blocked/rejected/error 类
        state:SM-1:terminal:cancelled      -> 期望断言 expected == 终态
    """
    parts = item_id.split(":")
    if len(parts) < 4:
        return False
    transition = parts[2]
    tag = parts[3]

    if transition == "terminal":
        ts = tag
        return any(a.type == "state" and a.target == item_id and a.expected == ts for a in case.assertions)

    if "->" not in transition:
        return False
    _from, to = transition.split("->", 1)
    blocked_set = {"blocked", "rejected", "error", "forbidden", "denied", "fail"}
    for a in case.assertions:
        if a.type != "state" or a.target != item_id:
            continue
        if tag == "legal" and str(a.expected) == to:
            return True
        if tag == "illegal" and str(a.expected).lower() in blocked_set:
            return True
    return False


# ---------------------------------------------------------------------------
# 主入口
# ---------------------------------------------------------------------------
def build_coverage_ledger(ir: RequirementIR, cases: list[TestCase]) -> CoverageLedger:
    items = _build_required_items(ir)
    for item in items:
        item.covered_by = [c.id for c in cases if _covers(c, item, ir)]
        item.status = "covered" if item.covered_by else "uncovered"
    summary = _compute_summary(items)
    return CoverageLedger(requirement_id=ir.requirement_id, items=items, summary=summary)


def _compute_summary(items: list[CoverageItem]) -> dict[str, float]:
    by_dim: dict[str, list[CoverageItem]] = {}
    for it in items:
        by_dim.setdefault(it.dimension, []).append(it)
    summary: dict[str, float] = {}
    for dim, group in by_dim.items():
        covered = sum(1 for g in group if g.status == "covered")
        summary[dim] = round(covered / len(group), 4) if group else 1.0
    summary["overall"] = round(
        sum(1 for it in items if it.status == "covered") / len(items), 4
    ) if items else 1.0
    return summary


def find_gaps(ledger: CoverageLedger) -> list[CoverageItem]:
    """返回所有 required 且未覆盖的覆盖项。"""
    return [it for it in ledger.items if it.required and it.status != "covered"]


def human_readable_summary(ledger: CoverageLedger) -> str:
    lines = [f"覆盖率摘要 (requirement={ledger.requirement_id}):"]
    for dim, ratio in sorted(ledger.summary.items()):
        lines.append(f"  {dim}: {ratio * 100:.1f}%")
    gaps = find_gaps(ledger)
    lines.append(f"未覆盖缺口数: {len(gaps)}")
    return "\n".join(lines)


__all__ = [
    "build_coverage_ledger",
    "find_gaps",
    "human_readable_summary",
    "PART_REQUIRED",
    "PART_MIN",
    "PART_MAX",
    "PART_MIN_MINUS_1",
    "PART_MAX_PLUS_1",
    "PART_ENUM_VALID",
    "PART_ENUM_INVALID",
]
