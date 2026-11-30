"""增量生成（Task 15）。

规则：
    - 计算输入文件、IR 哈希。
    - 建立 rule/field -> case 依赖关系。
    - 未变化 IR 直接复用，不调用 Provider。
    - 规则/字段变化时标记关联 case 为 stale，只重做关联生成任务。
    - 删除的规则对应 case 进入 review，不直接静默删除。

验收：
    - 只修改一个字段上限时，仅边界相关 case 需要重生成。
    - 未变化输入二次运行不调用 Provider。
    - 增量结果重新经过全量覆盖审计（由 pipeline 调用 coverage 保证）。
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path

from scripts.tc_engine.models import RequirementIR, TestCase


@dataclass
class IrDiff:
    input_changed: bool
    changed_rule_ids: set[str] = field(default_factory=set)
    added_rule_ids: set[str] = field(default_factory=set)
    removed_rule_ids: set[str] = field(default_factory=set)
    changed_field_ids: set[str] = field(default_factory=set)

    def has_changes(self) -> bool:
        return (
            self.input_changed
            or bool(self.changed_rule_ids)
            or bool(self.added_rule_ids)
            or bool(self.removed_rule_ids)
            or bool(self.changed_field_ids)
        )


@dataclass
class IncrementalPlan:
    reuse_cases: list[TestCase] = field(default_factory=list)
    stale_case_ids: list[str] = field(default_factory=list)
    review_case_ids: list[str] = field(default_factory=list)
    skip_provider: bool = False
    diff: IrDiff | None = None


# ---------------------------------------------------------------------------
# 哈希
# ---------------------------------------------------------------------------
def compute_files_hash(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(str(p).encode("utf-8"))
        h.update(b"\x00")
        if p.exists():
            h.update(p.read_bytes())
    return f"sha256:{h.hexdigest()[:16]}"


def compute_ir_hash(ir: RequirementIR) -> str:
    return hashlib.sha256(ir.model_dump_json().encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------------------
# 依赖图
# ---------------------------------------------------------------------------
def build_dependency_graph(cases: list[TestCase]) -> dict[str, list[str]]:
    """rule_id/field_name -> [case_ids] 依赖映射。"""
    deps: dict[str, list[str]] = {}
    for c in cases:
        for ref in c.requirement_refs:
            deps.setdefault(ref, []).append(c.id)
        if c.test_data:
            for key in c.test_data:
                deps.setdefault(f"field:{key}", []).append(c.id)
    return deps


# ---------------------------------------------------------------------------
# IR diff
# ---------------------------------------------------------------------------
def _rule_sig(rule) -> tuple:
    return (rule.description, tuple(rule.source_refs), rule.confidence, rule.is_inference)


def _field_sig(f) -> tuple:
    return (f.type, f.required, f.min_value, f.max_value, f.min_length, f.max_length, tuple(f.enum_values))


def diff_ir(old_ir: RequirementIR, new_ir: RequirementIR) -> IrDiff:
    input_changed = old_ir.input_hash != new_ir.input_hash

    old_rules = {r.rule_id: r for r in old_ir.business_rules}
    new_rules = {r.rule_id: r for r in new_ir.business_rules}
    changed_rules = {
        rid for rid in (old_rules.keys() & new_rules.keys())
        if _rule_sig(old_rules[rid]) != _rule_sig(new_rules[rid])
    }
    added_rules = set(new_rules.keys() - old_rules.keys())
    removed_rules = set(old_rules.keys() - new_rules.keys())

    old_fields = {f.field_id: f for f in old_ir.fields}
    new_fields = {f.field_id: f for f in new_ir.fields}
    changed_fields = {
        fid for fid in (old_fields.keys() & new_fields.keys())
        if _field_sig(old_fields[fid]) != _field_sig(new_fields[fid])
    }
    # 新增字段也视为需要生成相关用例
    added_field_ids = set(new_fields.keys() - old_fields.keys())
    changed_fields |= added_field_ids

    return IrDiff(
        input_changed=input_changed,
        changed_rule_ids=changed_rules,
        added_rule_ids=added_rules,
        removed_rule_ids=removed_rules,
        changed_field_ids=changed_fields,
    )


# ---------------------------------------------------------------------------
# 增量计划
# ---------------------------------------------------------------------------
def plan_incremental(
    old_ir: RequirementIR,
    new_ir: RequirementIR,
    old_cases: list[TestCase],
) -> IncrementalPlan:
    """根据 IR 变化决定哪些用例复用、哪些 stale、哪些 review。"""
    diff = diff_ir(old_ir, new_ir)

    # 未变化 -> 全部复用，跳过 Provider
    if not diff.has_changes():
        return IncrementalPlan(
            reuse_cases=list(old_cases),
            skip_provider=True,
            diff=diff,
        )

    # 变化字段名集合（用于匹配 test_data 中的字段名）
    changed_field_names: set[str] = set()
    for fid in diff.changed_field_ids:
        f = next((x for x in new_ir.fields if x.field_id == fid), None) or next(
            (x for x in old_ir.fields if x.field_id == fid), None
        )
        if f:
            changed_field_names.add(f.name)

    stale_ids: set[str] = set()
    review_ids: set[str] = set()

    for c in old_cases:
        refs = set(c.requirement_refs)
        # 引用已删除规则 -> review（不静默删）
        if refs & diff.removed_rule_ids:
            review_ids.add(c.id)
        # 引用变化/新增规则 -> stale
        if refs & diff.changed_rule_ids or refs & diff.added_rule_ids:
            stale_ids.add(c.id)
        # test_data 命中变化字段 -> stale（边界相关）
        if c.test_data and changed_field_names & set(c.test_data):
            stale_ids.add(c.id)
        # requirement_refs 命中变化字段 id -> stale
        if refs & diff.changed_field_ids:
            stale_ids.add(c.id)

    reuse = [c for c in old_cases if c.id not in stale_ids and c.id not in review_ids]
    return IncrementalPlan(
        reuse_cases=reuse,
        stale_case_ids=sorted(stale_ids),
        review_case_ids=sorted(review_ids),
        skip_provider=False,
        diff=diff,
    )


__all__ = [
    "IrDiff",
    "IncrementalPlan",
    "compute_files_hash",
    "compute_ir_hash",
    "build_dependency_graph",
    "diff_ir",
    "plan_incremental",
]
