"""Gap Filling Loop（Task 11）。

规则：
    1. 第一次生成后计算 gaps。
    2. 按 P0 风险 > 业务规则 > 状态 > 边界 > UI/API 顺序排序。
    3. 每个 gap 生成明确任务包（带 target_gap）。
    4. 补充后再次去重和覆盖审计。
    5. 最大迭代 3 次。
    6. 连续两次迭代无覆盖提升则停止并报告 blocker。
    7. 非阻塞歧义可生成带假设标签用例；阻塞歧义不得伪造业务结论。

验收：
    - 补洞后覆盖率单调不下降。
    - 达标后立即停止，不额外生成低价值用例。
    - 未解决缺口最终明确列出，不能隐藏。
"""

from __future__ import annotations

from dataclasses import dataclass, field

from scripts.tc_engine.coverage import build_coverage_ledger, find_gaps
from scripts.tc_engine.deduplicate import deduplicate
from scripts.tc_engine.models import CoverageItem, RequirementIR, TestCase
from scripts.tc_engine.providers.base import GenerationProvider, GenerationTask, invoke_provider
from scripts.tc_engine.router import route

# 维度优先级（数字越小越先补）
_GAP_PRIORITY: dict[str, int] = {
    "risk": 0,
    "business_rule": 1,
    "state": 2,
    "field": 3,
    "ui": 4,
    "api": 4,
    "image": 4,
    "data": 5,
    "integration": 5,
    "actor": 6,
    "operation": 6,
}

_DIM_TO_GENERATOR: dict[str, str] = {
    "field": "boundary",
    "state": "state_machine",
    "risk": "risk",
    "business_rule": "functional",
    "ui": "ui",
    "api": "api",
    "image": "ui",
    "data": "data",
    "integration": "integration",
    "actor": "risk",
    "operation": "functional",
}


@dataclass
class GapFillIteration:
    index: int
    gaps_before: int
    gaps_after: int
    cases_added: int
    generated_ids: list[str] = field(default_factory=list)


@dataclass
class GapFillResult:
    cases: list[TestCase]
    final_gaps: list[CoverageItem]
    iterations: list[GapFillIteration]
    blockers: list[str]
    stopped_reason: str
    coverage_history: list[float] = field(default_factory=list)


def _sort_gaps(gaps: list[CoverageItem]) -> list[CoverageItem]:
    return sorted(gaps, key=lambda g: _GAP_PRIORITY.get(g.dimension, 99))


def _gap_to_task(gap: CoverageItem, ir: RequirementIR) -> GenerationTask:
    gen_name = _DIM_TO_GENERATOR.get(gap.dimension, "functional")
    return GenerationTask(
        generator_name=gen_name,
        dimensions=[gap.dimension],
        allowed_evidence=[s.source_id for s in ir.sources],
        max_cases=1,
        case_types=[gen_name],
        priority_hint="P0" if gap.dimension in ("risk", "state") else "P1",
        focus=f"补洞：{gap.dimension} {gap.item_id} ({gap.description})",
        target_gap=gap.model_dump(),
    )


def fill_gaps(
    ir: RequirementIR,
    cases: list[TestCase],
    provider: GenerationProvider,
    *,
    max_iterations: int = 3,
    target_coverage: float = 1.0,
) -> GapFillResult:
    """执行 Gap Filling Loop。"""
    current = list(cases)
    iterations: list[GapFillIteration] = []
    coverage_history: list[float] = []
    no_improve = 0
    stopped_reason = "达到最大迭代次数"

    # 路由决策：只对启用的生成器维度补洞（避免补未启用维度）
    enabled_dims = _enabled_dimensions(ir)

    for i in range(1, max_iterations + 1):
        ledger = build_coverage_ledger(ir, current)
        coverage_history.append(ledger.summary.get("overall", 0.0))
        gaps = [g for g in find_gaps(ledger) if _gap_dimension_enabled(g, enabled_dims)]
        gaps_before = len(gaps)

        if ledger.summary.get("overall", 0.0) >= target_coverage or gaps_before == 0:
            stopped_reason = "达标停止，不额外生成低价值用例"
            break

        added: list[TestCase] = []
        for gap in _sort_gaps(gaps):
            task = _gap_to_task(gap, ir)
            try:
                new_cases = invoke_provider(provider, task, ir, current)
            except Exception:  # noqa: BLE001 - 单个 gap 失败不阻断整体
                continue
            added.extend(new_cases)

        if not added:
            no_improve += 1
        else:
            current, _report = deduplicate(current + added)
            ledger_after = build_coverage_ledger(ir, current)
            gaps_after = len([g for g in find_gaps(ledger_after) if _gap_dimension_enabled(g, enabled_dims)])
            iterations.append(
                GapFillIteration(i, gaps_before, gaps_after, len(added), [c.id for c in added])
            )
            # 单调不下降：gaps_after 必须 <= gaps_before
            if gaps_after >= gaps_before:
                no_improve += 1
            else:
                no_improve = 0

        if no_improve >= 2:
            stopped_reason = "连续两次迭代无覆盖提升，停止并报告 blocker"
            break

    final_ledger = build_coverage_ledger(ir, current)
    coverage_history.append(final_ledger.summary.get("overall", 0.0))
    final_gaps = [g for g in find_gaps(final_ledger) if _gap_dimension_enabled(g, enabled_dims)]
    blockers = [g.item_id for g in final_gaps]  # 未解决缺口明确列出，不隐藏

    return GapFillResult(
        cases=current,
        final_gaps=final_gaps,
        iterations=iterations,
        blockers=blockers,
        stopped_reason=stopped_reason,
        coverage_history=coverage_history,
    )


def _enabled_dimensions(ir: RequirementIR) -> set[str]:
    """根据路由启用的生成器，推导应参与补洞的维度集合。"""
    enabled = set(route(ir).enabled)
    dims: set[str] = set()
    dim_map = {
        "functional": {"business_rule", "operation"},
        "boundary": {"field"},
        "state_machine": {"state"},
        "risk": {"risk", "actor"},
        "ui": {"ui", "image"},
        "api": {"api"},
        "data": {"data"},
        "integration": {"integration"},
        "security": set(),
        "performance": set(),
    }
    for gen in enabled:
        dims |= dim_map.get(gen, set())
    return dims


def _gap_dimension_enabled(gap: CoverageItem, enabled_dims: set[str]) -> bool:
    return gap.dimension in enabled_dims


__all__ = [
    "GapFillIteration",
    "GapFillResult",
    "fill_gaps",
]
