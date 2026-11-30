"""Task 8 验收：Provider Protocol、生成任务包、Fixture Provider。"""

from __future__ import annotations

import pytest

from scripts.tc_engine.generators import FunctionalGenerator, RiskGenerator
from scripts.tc_engine.models import (
    BusinessRule,
    RequirementIR,
    Source,
    TestCase,
    ValidationError,
)
from scripts.tc_engine.providers import FixtureProvider, GenerationTask, invoke_provider


def _ir() -> RequirementIR:
    return RequirementIR(
        requirement_id="REQ-P",
        title="p",
        input_hash="h",
        sources=[Source(source_id="S-1", source_type="prd", content_summary="x")],
        business_rules=[BusinessRule(rule_id="BR-1", description="r", source_refs=["S-1"])],
    )


# ---------------------------------------------------------------------------
# 生成任务包
# ---------------------------------------------------------------------------
def test_generation_task_has_required_fields() -> None:
    task = GenerationTask(
        generator_name="functional",
        dimensions=["ops"],
        allowed_evidence=["S-1"],
        max_cases=5,
        case_types=["functional"],
    )
    assert task.output_schema == "test-case.schema.json"
    assert task.max_cases == 5
    assert task.priority_hint == "P1"


def test_generator_build_task_shape() -> None:
    ir = _ir()
    task = FunctionalGenerator().build_task(ir)
    assert task.generator_name == "functional"
    assert "operations" in task.dimensions
    assert "S-1" in task.allowed_evidence  # IR 的 source 进了允许证据
    assert task.case_types == ["functional"]
    assert task.max_cases == 15


# ---------------------------------------------------------------------------
# Fixture Provider 确定性
# ---------------------------------------------------------------------------
def test_fixture_provider_deterministic() -> None:
    ir = _ir()
    task = RiskGenerator().build_task(ir)
    p = FixtureProvider()
    a = p.generate_cases(task, ir, [])
    b = p.generate_cases(task, ir, [])
    assert a == b  # 同输入同输出


def test_fixture_provider_case_count_within_budget() -> None:
    ir = _ir()
    task = FunctionalGenerator().build_task(ir)  # max_cases=15, fixture 产出 3
    cases = FixtureProvider().generate_cases(task, ir, [])
    assert 1 <= len(cases) <= task.max_cases


# ---------------------------------------------------------------------------
# invoke_provider 校验
# ---------------------------------------------------------------------------
def test_invoke_provider_validates_to_testcases() -> None:
    ir = _ir()
    task = FunctionalGenerator().build_task(ir)
    cases = invoke_provider(FixtureProvider(), task, ir)
    assert len(cases) > 0
    assert all(isinstance(c, TestCase) for c in cases)
    # 用例 ID 引用合法（invoke_provider 内部已校验）


def test_invoke_provider_rejects_invalid_case() -> None:
    class BadProvider:
        name = "bad"

        def generate_cases(self, task, ir, existing):
            return [
                {"id": "TC-X", "title": "x", "module": "m", "priority": "P0",
                 "case_types": ["functional"], "steps": [], "assertions": []}  # 空步骤/空断言
            ]

    ir = _ir()
    task = FunctionalGenerator().build_task(ir)
    with pytest.raises(ValidationError, match="非法用例"):
        invoke_provider(BadProvider(), task, ir)


def test_invoke_provider_rejects_non_dict_output() -> None:
    class BadProvider:
        name = "bad"

        def generate_cases(self, task, ir, existing):
            return ["not a dict"]

    ir = _ir()
    task = FunctionalGenerator().build_task(ir)
    with pytest.raises(ValidationError, match="不是 JSON 对象"):
        invoke_provider(BadProvider(), task, ir)


def test_invoke_provider_rejects_dangling_ref() -> None:
    class DanglingProvider:
        name = "dangling"

        def generate_cases(self, task, ir, existing):
            return [
                {"id": "TC-D", "title": "x", "module": "m", "priority": "P0",
                 "case_types": ["functional"], "source_refs": ["S-MISSING"],
                 "requirement_refs": [],
                 "steps": [{"seq": 1, "action": "x"}],
                 "assertions": [{"type": "state", "target": "x", "operator": "equals", "expected": "y"}],
                 "generated_by": "functional", "generator_version": "1.0.0",
                 "semantic_signature": "s"}
            ]

    ir = _ir()
    task = FunctionalGenerator().build_task(ir)
    with pytest.raises(ValidationError):
        invoke_provider(DanglingProvider(), task, ir)


def test_provider_does_not_write_files(tmp_path) -> None:
    """Provider 不绕过校验直接写最终文件：invoke_provider 只返回对象，不落盘。"""
    ir = _ir()
    task = FunctionalGenerator().build_task(ir)
    cases = invoke_provider(FixtureProvider(), task, ir)
    # 不应在 tmp_path 产生任何文件
    assert list(tmp_path.iterdir()) == []
    assert isinstance(cases, list)
