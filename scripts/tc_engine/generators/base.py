"""Generator 基类（Task 7/8）。

每个生成器声明：
    - ``name``：生成器标识
    - ``required``：是否为强制生成器（强制者恒启用）
    - ``applies_to(ir)``：是否适用于当前 IR（条件生成器据此启用）
    - ``dimensions``：关注维度
    - ``case_types``：产出的用例类型
    - ``build_task(ir)``：构造生成任务包（Task 8）

实际用例生成由 Provider（Task 8）完成；本模块只负责路由判断与任务包构造。
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from scripts.tc_engine.models import RequirementIR
from scripts.tc_engine.providers.base import GenerationTask


class Generator(ABC):
    name: str = ""
    required: bool = False
    dimensions: list[str] = []
    case_types: list[str] = []
    default_max_cases: int = 10
    priority_hint: str = "P1"

    @abstractmethod
    def applies_to(self, ir: RequirementIR) -> bool:
        """是否适用于该 IR（条件生成器的启用依据）。"""

    def is_enabled(self, ir: RequirementIR) -> bool:
        return self.required or self.applies_to(ir)

    def reason(self, ir: RequirementIR) -> str:
        if self.required:
            return "强制生成器"
        return "条件命中" if self.applies_to(ir) else "条件未命中"

    def build_task(self, ir: RequirementIR, *, max_cases: int | None = None) -> GenerationTask:
        """构造生成任务包：关注维度、允许证据、输出 Schema、最大用例预算。"""
        return GenerationTask(
            generator_name=self.name,
            dimensions=list(self.dimensions),
            allowed_evidence=[s.source_id for s in ir.sources],
            max_cases=max_cases if max_cases is not None else self.default_max_cases,
            case_types=list(self.case_types),
            priority_hint=self.priority_hint,
            focus=f"生成器 {self.name}，关注维度: {', '.join(self.dimensions)}",
        )


__all__ = ["Generator"]
