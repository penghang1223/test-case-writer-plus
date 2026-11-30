"""质量评分与最终门禁（Task 12）。

评分（权重）：
    需求追溯覆盖率 25% + 业务规则覆盖率 20% + 状态/边界/异常覆盖率 20%
    + 高风险覆盖率 15% + 断言可执行性 10% + 测试数据可准备性 5% + 非重复率 5%

硬门禁：
    - 需求规则追溯率 100%
    - P0/P1 结构化断言率 100%
    - 明确约束字段边界覆盖率 100%
    - 已定义状态机合法流转覆盖率 100%
    - 强制风险 Pattern 覆盖率 100%
    - 图片分析与引用覆盖率 100%
    - 无来源业务断言不得进入 P0/P1
    - 重复率 < 5%

模糊断言（"结果正确"等）被拒绝/降级；缺测试数据准备 -> warning。
"""

from __future__ import annotations

from dataclasses import dataclass, field

from scripts.tc_engine.coverage import build_coverage_ledger, find_gaps
from scripts.tc_engine.deduplicate import deduplicate
from scripts.tc_engine.models import Assertion, CoverageLedger, RequirementIR, TestCase

# 模糊断言 target 黑名单
_FUZZY_TARGETS = {
    "结果", "结果正确", "操作成功", "数据正常", "正常", "成功", "正确", "符合预期", "无误"
}

_WEIGHTS = {
    "requirement_traceability": 0.25,
    "business_rule": 0.20,
    "state_boundary_exception": 0.20,
    "high_risk": 0.15,
    "assertion_executability": 0.10,
    "test_data_readiness": 0.05,
    "non_duplicate": 0.05,
}


@dataclass
class GateResult:
    name: str
    passed: bool
    actual: float
    threshold: float
    reason: str = ""


@dataclass
class QualityReport:
    total_score: float
    dimension_scores: dict[str, float] = field(default_factory=dict)
    gates: list[GateResult] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    fuzzy_assertions: list[dict] = field(default_factory=list)
    hard_pass: bool = False

    def failed_gates(self) -> list[GateResult]:
        return [g for g in self.gates if not g.passed]


def is_fuzzy_assertion(a: Assertion) -> bool:
    """断言是否模糊（"结果正确"等不可验证预期）。"""
    target = (a.target or "").strip()
    expected = str(a.expected).strip()
    if target.lower() in {t.lower() for t in _FUZZY_TARGETS}:
        return True
    if expected.lower() in {t.lower() for t in _FUZZY_TARGETS}:
        return True
    if not a.operator or a.operator.lower() in {"check", "verify", "validate"}:
        return True
    return False


def _ratio(ledger: CoverageLedger, dimension: str) -> float:
    return ledger.summary.get(dimension, 1.0)


def score(ir: RequirementIR, cases: list[TestCase], ledger: CoverageLedger | None = None) -> QualityReport:
    """计算质量评分与硬门禁。"""
    if ledger is None:
        ledger = build_coverage_ledger(ir, cases)

    # 维度得分（0..100）
    dim: dict[str, float] = {}
    dim["requirement_traceability"] = _ratio(ledger, "business_rule") * 100
    dim["business_rule"] = _ratio(ledger, "business_rule") * 100
    state_bound = (_ratio(ledger, "state") + _ratio(ledger, "field")) / 2
    dim["state_boundary_exception"] = state_bound * 100
    dim["high_risk"] = _ratio(ledger, "risk") * 100

    # 断言可执行性：非模糊结构化断言占比（P0/P1 为重点）
    p0p1 = [c for c in cases if c.priority in ("P0", "P1")]
    if p0p1:
        executable = sum(
            1 for c in p0p1 if c.assertions and not any(is_fuzzy_assertion(a) for a in c.assertions)
        )
        dim["assertion_executability"] = executable / len(p0p1) * 100
    else:
        dim["assertion_executability"] = 100.0

    # 测试数据可准备性：有 test_data 或 preconditions 的用例占比
    if cases:
        ready = sum(1 for c in cases if c.test_data or c.preconditions)
        dim["test_data_readiness"] = ready / len(cases) * 100
    else:
        dim["test_data_readiness"] = 0.0

    # 非重复率
    _, dup_report = deduplicate(list(cases))
    if dup_report.input_count:
        dup_rate = (dup_report.input_count - dup_report.output_count) / dup_report.input_count
        dim["non_duplicate"] = (1 - dup_rate) * 100
    else:
        dim["non_duplicate"] = 100.0

    total = sum(dim[k] * w for k, w in _WEIGHTS.items())

    # 模糊断言收集
    fuzzy: list[dict] = []
    for c in cases:
        for a in c.assertions:
            if is_fuzzy_assertion(a):
                fuzzy.append({"case_id": c.id, "target": a.target, "expected": str(a.expected)})

    # warnings
    warnings: list[str] = []
    if cases:
        no_data = [c for c in cases if not c.test_data and not c.preconditions]
        if no_data:
            warnings.append(f"{len(no_data)} 条用例缺少测试数据准备方式（test_data/preconditions 为空）")
    if fuzzy:
        warnings.append(f"{len(fuzzy)} 条模糊断言（已降级，硬门禁将失败）")

    # 硬门禁
    gates: list[GateResult] = []
    gates.append(_gate("requirement_traceability_100", dim["requirement_traceability"] / 100, 1.0))
    gates.append(_gate("p0p1_structured_assertion_100", dim["assertion_executability"] / 100, 1.0))
    gates.append(_gate("field_boundary_100", _ratio(ledger, "field"), 1.0))
    gates.append(_gate("state_legal_100", _ratio(ledger, "state"), 1.0))
    gates.append(_gate("risk_pattern_100", _ratio(ledger, "risk"), 1.0))
    gates.append(_gate("image_coverage_100", _ratio(ledger, "image"), 1.0))

    # 无来源业务断言不得进入 P0/P1
    sourceless = [
        c.id for c in p0p1
        if not c.source_refs and not c.requirement_refs
    ]
    gates.append(GateResult(
        name="no_sourceless_p0p1",
        passed=not sourceless,
        actual=0.0 if sourceless else 1.0,
        threshold=1.0,
        reason=f"无来源 P0/P1 用例: {sourceless}" if sourceless else "所有 P0/P1 用例均有来源",
    ))

    # 重复率 < 5%
    dup_rate = 1 - dim["non_duplicate"] / 100
    gates.append(GateResult(
        name="duplicate_rate_lt_5pct",
        passed=dup_rate < 0.05,
        actual=dup_rate,
        threshold=0.05,
        reason=f"重复率 {dup_rate:.1%}" + ("" if dup_rate < 0.05 else " >= 5%"),
    ))

    hard_pass = all(g.passed for g in gates)
    return QualityReport(
        total_score=round(total, 2),
        dimension_scores={k: round(v, 2) for k, v in dim.items()},
        gates=gates,
        warnings=warnings,
        fuzzy_assertions=fuzzy,
        hard_pass=hard_pass,
    )


def _gate(name: str, actual: float, threshold: float) -> GateResult:
    return GateResult(
        name=name,
        passed=actual >= threshold,
        actual=actual,
        threshold=threshold,
        reason=f"{actual:.1%} (要求 {threshold:.0%})" + ("" if actual >= threshold else " 未达标"),
    )


__all__ = [
    "GateResult",
    "QualityReport",
    "score",
    "is_fuzzy_assertion",
]
