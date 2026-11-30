"""Evidence Index（Task 5）。

职责：
    1. 为段落、表格、图片、API、知识规则生成**稳定** source ID。
    2. 建立 ``evidence-index.json``：source_id -> 证据条目 + 被谁引用。
    3. 模型推断必须标记 ``is_inference`` 与置信度，禁止伪装为已确认规则。
    4. 检查失效引用（dangling refs）与孤立证据（orphan sources）。

验收：
    - 所有 business rule 必须至少有一个 source ref。
    - 所有 P0/P1 用例必须至少引用一个 requirement/source。
    - 模型推断在输出中可见且可筛选。
"""

from __future__ import annotations

import hashlib
from typing import Iterable

from pydantic import BaseModel, ConfigDict, Field

from scripts.tc_engine.models import (
    BusinessRule,
    RequirementIR,
    Source,
    TestCase,
    ValidationError,
)

# ---------------------------------------------------------------------------
# 稳定 source ID 生成
# ---------------------------------------------------------------------------
_ID_PREFIX = {"prd": "PRD", "tech_design": "TD", "api": "API", "image": "IMG",
              "knowledge_l2": "KL2", "knowledge_l3": "KL3", "table": "TBL",
              "inference": "INF"}


def stable_source_id(source_type: str, content: str, location: str | None = None) -> str:
    """基于 (source_type, location, content) 生成确定性 source ID。

    同样的来源内容总是得到同样的 ID，支持增量与去重。
    """
    h = hashlib.sha256()
    h.update(source_type.encode("utf-8"))
    h.update(b"|")
    h.update((location or "").encode("utf-8"))
    h.update(b"|")
    h.update(content.encode("utf-8"))
    prefix = _ID_PREFIX.get(source_type, "SRC")
    return f"S-{prefix}-{h.hexdigest()[:10]}"


# ---------------------------------------------------------------------------
# Evidence Index 模型（派生产物，非四大核心 schema）
# ---------------------------------------------------------------------------
class EvidenceEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    source_id: str
    source_type: str
    location: str | None = None
    content_summary: str
    content_hash: str | None = None
    is_inference: bool = False
    referenced_by: list[str] = Field(default_factory=list)  # rule_id / case_id


class EvidenceIndex(BaseModel):
    model_config = ConfigDict(extra="forbid")

    requirement_id: str
    entries: dict[str, EvidenceEntry] = Field(default_factory=dict)
    inference_rule_ids: list[str] = Field(default_factory=list)
    orphan_source_ids: list[str] = Field(default_factory=list)
    dangling_refs: list[str] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# 引用收集
# ---------------------------------------------------------------------------
def _iter_rule_refs(rule: BusinessRule) -> Iterable[str]:
    yield from rule.source_refs


def _iter_case_refs(case: TestCase) -> Iterable[str]:
    """用例中所有指向 source 的引用（断言 source_refs 也计入）。"""
    yield from case.source_refs
    for a in case.assertions:
        yield from a.source_refs


# ---------------------------------------------------------------------------
# 失效引用 / 孤立证据
# ---------------------------------------------------------------------------
def find_dangling_refs(ir: RequirementIR, cases: list[TestCase]) -> list[str]:
    """返回所有引用了不存在 source 的 ref（去重保序）。"""
    source_ids = ir.source_id_set()
    registry = ir.ref_registry()  # 含 source_ids + 规则/操作/字段/...
    dangling: list[str] = []
    seen: set[str] = set()

    def _check(ref: str, *, must_be_source: bool) -> None:
        if must_be_source:
            ok = ref in source_ids
        else:
            ok = ref in source_ids or ref in registry
        if not ok and ref not in seen:
            seen.add(ref)
            dangling.append(ref)

    for rule in ir.business_rules:
        for ref in _iter_rule_refs(rule):
            _check(ref, must_be_source=True)
    for case in cases:
        for ref in case.source_refs:
            _check(ref, must_be_source=True)
        for ref in case.requirement_refs:
            _check(ref, must_be_source=False)
        for a in case.assertions:
            for ref in a.source_refs:
                _check(ref, must_be_source=False)
    return dangling


def find_orphan_sources(ir: RequirementIR, cases: list[TestCase]) -> list[str]:
    """返回未被任何规则/用例引用的 source_id（孤立证据）。"""
    referenced: set[str] = set()
    for rule in ir.business_rules:
        referenced.update(_iter_rule_refs(rule))
    for case in cases:
        referenced.update(_iter_case_refs(case))
    return [s.source_id for s in ir.sources if s.source_id not in referenced]


# ---------------------------------------------------------------------------
# 推断可见性
# ---------------------------------------------------------------------------
def list_inferences(ir: RequirementIR) -> list[BusinessRule]:
    """所有被标记为模型推断的业务规则（可筛选）。"""
    return [r for r in ir.business_rules if r.is_inference]


def assert_inferences_honest(ir: RequirementIR) -> None:
    """推断规则必须诚实：置信度 < 1.0，且其 source 中至少一个是 inference 类型。

    防止模型推断伪装为已确认规则。
    """
    inference_source_ids = {s.source_id for s in ir.sources if s.source_type == "inference"}
    for rule in ir.business_rules:
        if rule.is_inference:
            if rule.confidence >= 1.0:
                raise ValidationError(
                    f"推断规则 {rule.rule_id} 的 confidence={rule.confidence} 不应 >= 1.0"
                )
            if not any(ref in inference_source_ids for ref in rule.source_refs):
                raise ValidationError(
                    f"推断规则 {rule.rule_id} 必须引用一个 inference 类型的 source"
                )


# ---------------------------------------------------------------------------
# 构建 Evidence Index
# ---------------------------------------------------------------------------
def build_evidence_index(ir: RequirementIR, cases: list[TestCase]) -> EvidenceIndex:
    """从 IR + 用例构建证据索引。"""
    entries: dict[str, EvidenceEntry] = {
        s.source_id: EvidenceEntry(
            source_id=s.source_id,
            source_type=s.source_type,
            location=s.location,
            content_summary=s.content_summary,
            content_hash=s.content_hash,
            is_inference=(s.source_type == "inference"),
            referenced_by=[],
        )
        for s in ir.sources
    }

    def _add_ref(source_id: str, ref_by: str) -> None:
        if source_id in entries and ref_by not in entries[source_id].referenced_by:
            entries[source_id].referenced_by.append(ref_by)

    for rule in ir.business_rules:
        for ref in _iter_rule_refs(rule):
            _add_ref(ref, rule.rule_id)
    for case in cases:
        for ref in _iter_case_refs(case):
            _add_ref(ref, case.id)

    return EvidenceIndex(
        requirement_id=ir.requirement_id,
        entries=entries,
        inference_rule_ids=[r.rule_id for r in list_inferences(ir)],
        orphan_source_ids=find_orphan_sources(ir, cases),
        dangling_refs=find_dangling_refs(ir, cases),
    )


# ---------------------------------------------------------------------------
# 综合校验
# ---------------------------------------------------------------------------
def validate_evidence(ir: RequirementIR, cases: list[TestCase]) -> EvidenceIndex:
    """证据综合校验：规则/用例引用完整性 + 推断诚实性。

    返回构建好的 EvidenceIndex（含 orphan/dangling 诊断信息）。
    任何硬性违规抛出 ValidationError。
    """
    errors: list[str] = []

    # 业务规则必须至少有一个 source ref
    for rule in ir.business_rules:
        if len(rule.source_refs) == 0:
            errors.append(f"business rule {rule.rule_id} 必须至少有一个 source_ref")

    # P0/P1 用例必须至少引用一个 requirement/source
    for case in cases:
        if case.priority in ("P0", "P1") and not case.source_refs and not case.requirement_refs:
            errors.append(
                f"用例 {case.id} 优先级 {case.priority} 必须至少引用一个 requirement/source"
            )

    if errors:
        raise ValidationError(";\n".join(errors))

    assert_inferences_honest(ir)
    return build_evidence_index(ir, cases)


__all__ = [
    "stable_source_id",
    "EvidenceEntry",
    "EvidenceIndex",
    "find_dangling_refs",
    "find_orphan_sources",
    "list_inferences",
    "assert_inferences_honest",
    "build_evidence_index",
    "validate_evidence",
]
