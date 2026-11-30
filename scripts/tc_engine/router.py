"""自适应 Generator Router（Task 7）。

根据 IR 内容决定启用哪些生成器：
    - 强制生成器（Functional/Boundary/StateMachine/Risk）恒启用。
    - 条件生成器（UI/API/Data/Integration/Security/Performance）按 IR 信号启用。

验收：
    - 纯 UI 需求不会无意义启用所有专项生成器。
    - 库存/资金/订单 状态需求必须启用 Risk Generator（Risk 为强制，恒启用）。
    - Router 决策写入 run manifest。
"""

from __future__ import annotations

from dataclasses import dataclass, field

from scripts.tc_engine.generators import ALL_GENERATORS
from scripts.tc_engine.models import RequirementIR

FORCED_GENERATORS = {"functional", "boundary", "state_machine", "risk"}
CONDITIONAL_GENERATORS = {"ui", "api", "data", "integration", "security", "performance"}


@dataclass
class RouterDecision:
    enabled: list[str] = field(default_factory=list)
    disabled: list[str] = field(default_factory=list)
    reasons: dict[str, str] = field(default_factory=dict)

    def as_manifest_entry(self) -> dict[str, object]:
        """供 RunManifest 记录的字典形式。"""
        return {
            "enabled": list(self.enabled),
            "disabled": list(self.disabled),
            "reasons": dict(self.reasons),
        }


def route(ir: RequirementIR) -> RouterDecision:
    """对 IR 执行路由，返回启用的生成器集合与原因。"""
    decision = RouterDecision()
    for gen in ALL_GENERATORS:
        if gen.is_enabled(ir):
            decision.enabled.append(gen.name)
        else:
            decision.disabled.append(gen.name)
        decision.reasons[gen.name] = gen.reason(ir)
    return decision


def enabled_generators(ir: RequirementIR) -> list[str]:
    return route(ir).enabled


__all__ = [
    "RouterDecision",
    "route",
    "enabled_generators",
    "FORCED_GENERATORS",
    "CONDITIONAL_GENERATORS",
]
