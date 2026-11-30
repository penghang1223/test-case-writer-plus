"""语义签名、去重与合并（Task 9）。

第一阶段只做**确定性去重**，签名维度：

    entity + operation + initial_state + input_partition + expected_state + risk_type

规则：
    - 签名相同且断言相同 -> 删除重复项（保留首个）。
    - 签名相同但断言不同 -> 视为互补，合并断言、source_refs、requirement_refs、风险标签。
    - 前置状态 / 输入分区 / 预期状态不同 -> 签名不同，不合并。
    - 不误合并合法边界值与非法边界值（输入分区不同）。
    - 向量语义去重延后。
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

from scripts.tc_engine.models import Assertion, TestCase


@dataclass
class MergeReport:
    removed: list[str] = field(default_factory=list)  # 被删除的 case id
    merged: list[dict] = field(default_factory=list)  # [{"into": id, "from": id}]
    kept: list[str] = field(default_factory=list)
    input_count: int = 0
    output_count: int = 0


def _stable_hash(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def _input_partition(case: TestCase) -> str:
    """输入分区键：来自 test_data（区分 min / max / min-1 / max+1 等不同输入）。"""
    if not case.test_data:
        return ""
    try:
        return _stable_hash(json.dumps(case.test_data, sort_keys=True, ensure_ascii=False))
    except (TypeError, ValueError):
        return _stable_hash(str(case.test_data))


def _expected_state_key(case: TestCase) -> str:
    """预期状态键：只取状态机断言（type=state）的 (target, operator, expected)。

    非状态断言（db/response/ui/event/external）属于"检查"而非"状态结果"，
    不进入签名，从而允许同状态结果的互补断言被合并。
    """
    parts = []
    for a in case.assertions:
        if a.type == "state":
            parts.append(f"{a.target}{a.operator}{a.expected}")
    return _stable_hash("|".join(sorted(parts)))


def _assertion_key(case: TestCase) -> str:
    """断言全键：用于判断两条同签名用例断言是否完全相同。"""
    parts = []
    for a in case.assertions:
        parts.append(f"{a.type}|{a.target}|{a.operator}|{json.dumps(a.expected, ensure_ascii=False, default=str)}")
    return _stable_hash("||".join(sorted(parts)))


def compute_signature(case: TestCase) -> str:
    """计算确定性语义签名。"""
    entity = case.module
    operation = case.steps[0].action if case.steps else case.title
    initial_state = "|".join(case.preconditions)
    input_partition = _input_partition(case)
    expected_state = _expected_state_key(case)
    risk_type = case.risk_tags[0] if case.risk_tags else (case.case_types[0] if case.case_types else "")
    raw = f"{entity}§{operation}§{initial_state}§{input_partition}§{expected_state}§{risk_type}"
    sig = _stable_hash(raw)
    # 同步回写 case.semantic_signature，保持一致
    case.semantic_signature = sig
    return sig


def _union_assertions(base: list[Assertion], other: list[Assertion]) -> list[Assertion]:
    """断言并集（按 assertion_key 去重，保留互补断言）。"""
    seen: set[str] = set()
    merged: list[Assertion] = []
    for a in [*base, *other]:
        k = f"{a.type}|{a.target}|{a.operator}|{json.dumps(a.expected, ensure_ascii=False, default=str)}"
        if k not in seen:
            seen.add(k)
            merged.append(a)
    return merged


def _merge_into(keeper: TestCase, other: TestCase) -> None:
    """把 other 的断言/引用/标签合并进 keeper（互补合并）。"""
    keeper.assertions = _union_assertions(keeper.assertions, other.assertions)
    for ref in other.source_refs:
        if ref not in keeper.source_refs:
            keeper.source_refs.append(ref)
    for ref in other.requirement_refs:
        if ref not in keeper.requirement_refs:
            keeper.requirement_refs.append(ref)
    for tag in other.risk_tags:
        if tag not in keeper.risk_tags:
            keeper.risk_tags.append(tag)
    for ct in other.case_types:
        if ct not in keeper.case_types:
            keeper.case_types.append(ct)


def deduplicate(cases: list[TestCase]) -> tuple[list[TestCase], MergeReport]:
    """确定性去重 + 互补合并。返回 (去重后用例, 合并报告)。"""
    report = MergeReport(input_count=len(cases))
    buckets: dict[str, list[TestCase]] = {}
    order: list[str] = []

    for case in cases:
        sig = compute_signature(case)
        if sig not in buckets:
            buckets[sig] = []
            order.append(sig)
        buckets[sig].append(case)

    result: list[TestCase] = []
    for sig in order:
        group = buckets[sig]
        keeper = group[0]
        result.append(keeper)
        report.kept.append(keeper.id)
        for other in group[1:]:
            if _assertion_key(other) == _assertion_key(keeper):
                # 断言完全相同 -> 删除重复
                report.removed.append(other.id)
            else:
                # 断言互补 -> 合并
                _merge_into(keeper, other)
                report.merged.append({"into": keeper.id, "from": other.id})

    report.output_count = len(result)
    return result, report


__all__ = [
    "MergeReport",
    "compute_signature",
    "deduplicate",
]
