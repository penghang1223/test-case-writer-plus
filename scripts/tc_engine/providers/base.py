"""Provider Protocol 与生成任务包（Task 8）。

设计要点：
    - Provider 不绑定具体模型供应商；首期提供 FixtureProvider 供测试。
    - Provider 返回**原始 dict 列表**（可校验 JSON），由框架统一 Pydantic 校验。
    - Provider 不得绕过校验直接写最终文件。
    - 非法输出 -> ``invoke_provider`` 抛 ``ValidationError``，pipeline 明确失败。
"""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel, ConfigDict, Field

from scripts.tc_engine.models import (
    RequirementIR,
    TestCase,
    ValidationError,
    validate_cases_against_ir,
)

PROVIDER_VERSION = "1.0.0"


class GenerationTask(BaseModel):
    """生成任务包：告诉 Provider 关注什么、可用什么证据、产多少。"""

    model_config = ConfigDict(extra="forbid")

    generator_name: str
    dimensions: list[str] = Field(default_factory=list)
    allowed_evidence: list[str] = Field(default_factory=list)  # 允许引用的 source_ids
    max_cases: int = 10
    case_types: list[str] = Field(default_factory=list)
    priority_hint: str = "P1"
    focus: str = ""  # 自然语言关注点（供真实模型 adapter 使用）
    target_gap: dict[str, Any] | None = None  # 补洞目标：序列化的 CoverageItem

    @property
    def output_schema(self) -> str:
        """输出 Schema 引用：TestCase。"""
        return "test-case.schema.json"


@runtime_checkable
class GenerationProvider(Protocol):
    """模型供应商协议。返回原始 dict 列表，框架负责校验。"""

    name: str

    def generate_cases(
        self,
        task: GenerationTask,
        requirement_ir: RequirementIR,
        existing_cases: list[TestCase],
    ) -> list[dict[str, Any]]:
        ...


def invoke_provider(
    provider: GenerationProvider,
    task: GenerationTask,
    requirement_ir: RequirementIR,
    existing_cases: list[TestCase] | None = None,
) -> list[TestCase]:
    """调用 Provider 并强制校验输出。

    - 每个 dict 必须能通过 ``TestCase.model_validate``，否则 ``ValidationError``。
    - 校验通过后再校验引用完整性（``validate_cases_against_ir``）。
    - Provider 无法绕过本步骤直接产出最终用例。
    """
    raw = provider.generate_cases(task, requirement_ir, existing_cases or [])
    cases: list[TestCase] = []
    for i, payload in enumerate(raw):
        if not isinstance(payload, dict):
            raise ValidationError(
                f"Provider {getattr(provider,'name','?')} 输出[{i}] 不是 JSON 对象: {type(payload)}"
            )
        try:
            cases.append(TestCase.model_validate(payload))
        except Exception as exc:  # noqa: BLE001
            raise ValidationError(
                f"Provider {getattr(provider,'name','?')} 输出非法用例[{i}]: {exc}"
            ) from exc
    validate_cases_against_ir(requirement_ir, cases)
    return cases


__all__ = [
    "PROVIDER_VERSION",
    "GenerationTask",
    "GenerationProvider",
    "invoke_provider",
]
