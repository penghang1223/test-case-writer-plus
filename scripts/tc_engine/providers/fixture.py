"""Fixture Provider（Task 8/11）。

确定性 Provider，供测试与离线流水线使用。
不调用任何真实模型；同一 (task, ir) 输入恒得到同一输出。

当 ``task.target_gap`` 指定补洞目标时，定向生成能覆盖该缺口的用例，
使 Gap Filling Loop 在 fixture 下也能真正闭合覆盖缺口。
"""

from __future__ import annotations

from typing import Any

from scripts.tc_engine.models import RequirementIR, TestCase
from scripts.tc_engine.providers.base import GenerationTask

# 每类生成器默认产出的 fixture 用例数
_FIXTURE_COUNT: dict[str, int] = {
    "functional": 3,
    "boundary": 4,
    "state_machine": 3,
    "risk": 3,
    "ui": 2,
    "api": 2,
    "data": 2,
    "integration": 2,
    "security": 2,
    "performance": 2,
}


class FixtureProvider:
    """确定性 fixture 提供者。返回原始 dict 列表，交由框架校验。"""

    name = "fixture"

    def generate_cases(
        self,
        task: GenerationTask,
        requirement_ir: RequirementIR,
        existing_cases: list[TestCase],
    ) -> list[dict[str, Any]]:
        if task.target_gap is not None:
            targeted = self._generate_targeted(task, requirement_ir)
            if targeted is not None:
                return [targeted]
        return self._generate_default(task, requirement_ir)

    # ------------------------------------------------------------------
    def _generate_default(self, task: GenerationTask, ir: RequirementIR) -> list[dict[str, Any]]:
        src = ir.sources[0].source_id if ir.sources else "S-INF"
        rule = ir.business_rules[0].rule_id if ir.business_rules else None
        n = min(task.max_cases, _FIXTURE_COUNT.get(task.generator_name, 2))
        cases: list[dict[str, Any]] = []
        for i in range(n):
            case_id = f"TC-{task.generator_name}-{i + 1:03d}"
            req_refs = [rule] if rule else []
            assertion_refs = req_refs if req_refs else [src]
            cases.append(self._case_dict(task, case_id, src, req_refs, assertion_refs))
        return cases

    def _generate_targeted(self, task: GenerationTask, ir: RequirementIR) -> dict[str, Any] | None:
        gap = task.target_gap or {}
        dim = gap.get("dimension")
        item_id = gap.get("item_id", "")
        src = ir.sources[0].source_id if ir.sources else "S-INF"
        rule = ir.business_rules[0].rule_id if ir.business_rules else None
        case_id = f"TC-GAP-{dim}-{abs(hash(item_id)) % 10000:04d}"

        if dim == "field":
            field, partition = self._parse_field_item(item_id, ir)
            if field is None:
                return None
            test_data = self._field_test_data(field, partition)
            return self._case_dict(
                task, case_id, src, [], [rule or src],
                case_types=["boundary"], test_data=test_data,
                assertions=[{"type": "db", "target": f"{field.entity}.{field.name}",
                             "operator": "equals", "expected": "validated", "source_refs": [src]}],
            )
        if dim == "state":
            to_state, tag = self._parse_state_item(item_id)
            expected = to_state if tag in ("legal", "terminal") else "blocked"
            return self._case_dict(
                task, case_id, src, [], [src],
                case_types=["state"] if tag != "illegal" else ["state", "negative"],
                assertions=[{"type": "state", "target": item_id, "operator": "equals",
                             "expected": expected, "source_refs": [src]}],
            )
        if dim == "risk":
            return self._case_dict(
                task, case_id, src, [], [src],
                case_types=["risk"], risk_tags=[item_id],
                assertions=[{"type": "state", "target": "Entity.state", "operator": "equals",
                             "expected": "consistent", "source_refs": [src]}],
            )
        if dim == "business_rule":
            for br in ir.business_rules:
                for row in br.decision_rows:
                    if item_id == f"decision:{br.rule_id}:{row.row_id}":
                        return self._case_dict(
                            task, case_id, src, [br.rule_id], [br.rule_id],
                            case_types=["functional"], test_data={"conditions": row.conditions},
                            assertions=[{"type": "state", "target": item_id, "operator": "equals",
                                         "expected": row.expected, "source_refs": [br.rule_id]}],
                        )
            return self._case_dict(
                task, case_id, src, [item_id], [item_id], case_types=["functional"],
                assertions=[{"type": "state", "target": f"rule:{item_id}",
                             "operator": "equals", "expected": "satisfied", "source_refs": [item_id]}],
            )
        if dim == "image":
            return self._case_dict(
                task, case_id, item_id, [], [item_id], case_types=["ui"],
            )
        if dim in ("ui", "api", "data", "integration") or item_id.startswith("cross_tenant:"):
            assertion_type = {"ui": "ui", "api": "response", "data": "db",
                              "integration": "external", "actor": "state"}[dim]
            return self._case_dict(
                task, case_id, src, [], [src], case_types=[dim] if dim != "actor" else ["risk"],
                assertions=[{"type": assertion_type, "target": item_id, "operator": "equals",
                             "expected": "fixture-value", "source_refs": [src]}],
            )
        if dim in ("operation", "actor"):
            ref = item_id.split(":")[-1] if ":" in item_id else item_id
            return self._case_dict(
                task, case_id, src, [ref], [ref], case_types=[dim if dim in ("ui", "api") else "functional"],
            )
        return None

    # ------------------------------------------------------------------
    def _case_dict(
        self, task: GenerationTask, case_id: str, src: str, req_refs: list[str],
        assertion_refs: list[str], *, case_types: list[str] | None = None,
        test_data: dict | None = None, risk_tags: list[str] | None = None,
        assertions: list[dict] | None = None,
    ) -> dict[str, Any]:
        return {
            "id": case_id,
            "title": f"{task.generator_name} 定向用例 {case_id}",
            "module": task.generator_name,
            "priority": task.priority_hint,
            "case_types": case_types or task.case_types or ["functional"],
            "source_refs": [src],
            "requirement_refs": req_refs,
            "preconditions": [],
            "test_data": test_data,
            "steps": [{"seq": 1, "action": f"执行 {task.generator_name} 操作"}],
            "assertions": assertions or [
                {"type": "state", "target": f"{task.generator_name}.state",
                 "operator": "equals", "expected": "ok", "source_refs": assertion_refs}
            ],
            "risk_tags": risk_tags or [],
            "generated_by": task.generator_name,
            "generator_version": "1.0.0",
            "semantic_signature": case_id,
        }

    def _parse_field_item(self, item_id: str, ir: RequirementIR):
        # "field:orders.amount:min"
        try:
            _, rest, partition = item_id.split(":")
            entity, name = rest.split(".", 1)
        except ValueError:
            return None, None
        field = next((f for f in ir.fields if f.name == name and (f.entity or "X") == entity), None)
        return field, partition

    def _field_test_data(self, field, partition: str) -> dict[str, Any]:
        if partition in ("min", "min_minus_1", "max", "max_plus_1"):
            lower = partition.startswith("min")
            value = field.min_value if lower else field.max_value
            length = field.min_length if lower else field.max_length
            delta = -1 if partition == "min_minus_1" else 1 if partition == "max_plus_1" else 0
            if value is not None:
                return {field.name: value + delta}
            if length is not None:
                return {field.name: "x" * max(0, length + delta)}
        if partition.startswith("enum_valid="):
            from urllib.parse import unquote
            return {field.name: unquote(partition.split("=", 1)[1])}
        if partition == "enum_invalid":
            return {field.name: "__invalid__"}
        if partition == "required":
            return {}  # 缺失必填字段
        return {field.name: "x"}  # type

    def _parse_state_item(self, item_id: str):
        # state:SM-1:pending->paid:legal  /  state:SM-1:terminal:cancelled
        parts = item_id.split(":")
        if len(parts) < 4:
            return None, None
        transition, tag = parts[2], parts[3]
        if transition == "terminal":
            return tag, "terminal"
        if "->" in transition:
            return transition.split("->", 1)[1], tag
        return None, tag


__all__ = ["FixtureProvider"]
