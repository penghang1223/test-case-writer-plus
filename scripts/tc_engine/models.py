"""tc_engine 核心数据契约（Task 2）。

四个唯一核心数据契约：
    - RequirementIR       需求结构化中间表示
    - TestCase            Canonical 测试用例（最终唯一事实源）
    - CoverageLedger      覆盖矩阵
    - RunManifest         运行清单与阶段状态

设计原则：
    1. AI 负责理解与候选生成，程序负责 Schema 校验与证据追溯。
    2. 所有业务规则必须可追溯到 source；模型推断不得伪装为已确认规则。
    3. P0/P1 必须含机器可检查的结构化断言，禁止"结果正确"等模糊预期。
    4. JSON Schema 由 Pydantic 模型生成（见 ``generate_schemas``），避免两套定义漂移。
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

# ---------------------------------------------------------------------------
# 版本
# ---------------------------------------------------------------------------
SCHEMA_VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# 受限枚举（用 Literal 表达有限集合，校验由 Pydantic 自动完成）
# ---------------------------------------------------------------------------
Priority = Literal["P0", "P1", "P2", "P3"]

CaseType = Literal[
    "functional",
    "boundary",
    "negative",
    "state",
    "business_rule",
    "risk",
    "invariant",
    "ui",
    "api",
    "data",
    "integration",
    "security",
    "performance",
    "compatibility",
]

SourceType = Literal[
    "prd",
    "tech_design",
    "api",
    "image",
    "knowledge_l2",
    "knowledge_l3",
    "table",
    "inference",
]

AssertionType = Literal["response", "state", "db", "ui", "event", "external"]

AmbiguityKind = Literal["blocking", "non_blocking"]

InterfaceType = Literal["api", "event", "database", "external"]

CoverageStatus = Literal["covered", "uncovered", "partial"]

StageStatusLiteral = Literal["pending", "running", "passed", "failed", "skipped"]


# ---------------------------------------------------------------------------
# Requirement IR 子模型
# ---------------------------------------------------------------------------
class Source(BaseModel):
    """证据来源：PRD 段落、表格、图片、API、知识条目或模型推断。"""

    model_config = ConfigDict(extra="forbid")

    source_id: str
    source_type: SourceType
    file_path: str | None = None
    location: str | None = None  # 例如 "3.2 节"、"表1 第3行"、"图片右上区域"
    content_summary: str
    content_hash: str | None = None


class Actor(BaseModel):
    model_config = ConfigDict(extra="forbid")

    actor_id: str
    name: str
    role: str | None = None
    permissions: list[str] = Field(default_factory=list)


class FieldSpec(BaseModel):
    """字段规格：类型、必填、长度、范围、枚举、默认值。"""

    model_config = ConfigDict(extra="forbid")

    field_id: str
    name: str
    entity: str | None = None
    type: str
    required: bool = False
    min_length: int | None = None
    max_length: int | None = None
    min_value: float | None = None
    max_value: float | None = None
    enum_values: list[str] = Field(default_factory=list)
    default: Any | None = None
    source_refs: list[str] = Field(default_factory=list)


class DecisionRow(BaseModel):
    model_config = ConfigDict(extra="forbid")

    row_id: str = Field(min_length=1)
    conditions: dict[str, bool] = Field(min_length=1)
    expected: str = Field(min_length=1)


class BusinessRule(BaseModel):
    model_config = ConfigDict(extra="forbid")

    rule_id: str  # BR-001
    description: str
    source_refs: list[str] = Field(default_factory=list)
    confidence: float = 1.0  # 0.0 ~ 1.0；<1.0 表示推断
    is_inference: bool = False
    decision_rows: list[DecisionRow] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_decision_rows(self) -> BusinessRule:
        if len({row.row_id for row in self.decision_rows}) != len(self.decision_rows):
            raise ValueError("规则内决策表行 ID 不可重复")
        return self


class StateTransition(BaseModel):
    model_config = ConfigDict(extra="forbid")

    from_state: str
    to_state: str
    trigger: str | None = None
    is_legal: bool = True  # False 表示该流转被禁止（用于生成负向用例）


class StateMachine(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sm_id: str
    entity: str
    states: list[str]
    transitions: list[StateTransition]
    terminal_states: list[str] = Field(default_factory=list)
    source_refs: list[str] = Field(default_factory=list)


class Operation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    operation_id: str
    name: str
    actor: str | None = None
    entity: str | None = None
    preconditions: list[str] = Field(default_factory=list)
    source_refs: list[str] = Field(default_factory=list)


class Interface(BaseModel):
    model_config = ConfigDict(extra="forbid")

    interface_id: str
    type: InterfaceType
    name: str
    method: str | None = None
    path: str | None = None
    params: list[FieldSpec] = Field(default_factory=list)
    source_refs: list[str] = Field(default_factory=list)


class UIElement(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ui_id: str
    page: str | None = None
    type: str  # field/button/dialog/list/...
    label: str | None = None
    states: list[str] = Field(default_factory=list)
    image_source_id: str | None = None
    source_refs: list[str] = Field(default_factory=list)


class Risk(BaseModel):
    model_config = ConfigDict(extra="forbid")

    risk_id: str
    category: str  # inventory/order/payment/concurrency/...
    description: str
    invariant: str | None = None  # 必须成立的不变量
    severity: Priority = "P1"
    source_refs: list[str] = Field(default_factory=list)


class Ambiguity(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ambiguity_id: str  # AMB-001
    description: str
    kind: AmbiguityKind
    conflicting_sources: list[str] = Field(default_factory=list)
    proposed_resolution: str | None = None


class KnowledgeRef(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ref_id: str
    layer: Literal["L2", "L3"]
    path: str
    rule_summary: str
    conflicts_with_prd: bool = False


class RequirementIR(BaseModel):
    """需求结构化中间表示：PRD/技术方案/API/图片/知识的唯一合并模型。"""

    model_config = ConfigDict(extra="forbid")

    requirement_id: str
    title: str
    input_hash: str
    schema_version: str = SCHEMA_VERSION
    sources: list[Source]
    actors: list[Actor] = Field(default_factory=list)
    entities: list[str] = Field(default_factory=list)
    operations: list[Operation] = Field(default_factory=list)
    fields: list[FieldSpec] = Field(default_factory=list)
    business_rules: list[BusinessRule] = Field(default_factory=list)
    state_machines: list[StateMachine] = Field(default_factory=list)
    interfaces: list[Interface] = Field(default_factory=list)
    ui_elements: list[UIElement] = Field(default_factory=list)
    risks: list[Risk] = Field(default_factory=list)
    ambiguities: list[Ambiguity] = Field(default_factory=list)
    knowledge_refs: list[KnowledgeRef] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate_refs_and_states(self) -> RequirementIR:
        source_ids = {s.source_id for s in self.sources}

        # 业务规则：必须至少有一个 source ref，且全部引用必须存在。
        for rule in self.business_rules:
            if len(rule.source_refs) == 0:
                raise ValueError(
                    f"business rule {rule.rule_id} 必须至少有一个 source_ref"
                )
            missing = [r for r in rule.source_refs if r not in source_ids]
            if missing:
                raise ValueError(
                    f"business rule {rule.rule_id} 引用了不存在的 source_ref: {missing}"
                )

        # 状态机：流转的 from/to 必须在 states 中；终态必须是已声明状态。
        for sm in self.state_machines:
            state_set = set(sm.states)
            for t in sm.transitions:
                if t.from_state not in state_set:
                    raise ValueError(
                        f"state machine {sm.sm_id} 流转 from_state '{t.from_state}' 未声明"
                    )
                if t.to_state not in state_set:
                    raise ValueError(
                        f"state machine {sm.sm_id} 流转 to_state '{t.to_state}' 未声明"
                    )
            for ts in sm.terminal_states:
                if ts not in state_set:
                    raise ValueError(
                        f"state machine {sm.sm_id} 终态 '{ts}' 未声明"
                    )
        return self

    def ref_registry(self) -> set[str]:
        """所有可被 TestCase 引用的 ID 集合（source + 规则 + 操作 + 字段 + 风险 + 状态机 + 接口 + UI + 角色）。"""
        ids: set[str] = set()
        ids.update(s.source_id for s in self.sources)
        ids.update(r.rule_id for r in self.business_rules)
        ids.update(o.operation_id for o in self.operations)
        ids.update(f.field_id for f in self.fields)
        ids.update(rk.risk_id for rk in self.risks)
        ids.update(sm.sm_id for sm in self.state_machines)
        ids.update(i.interface_id for i in self.interfaces)
        ids.update(u.ui_id for u in self.ui_elements)
        ids.update(a.actor_id for a in self.actors)
        return ids

    def source_id_set(self) -> set[str]:
        return {s.source_id for s in self.sources}


# ---------------------------------------------------------------------------
# Canonical Test Case
# ---------------------------------------------------------------------------
class Step(BaseModel):
    model_config = ConfigDict(extra="forbid")

    seq: int = Field(ge=1)
    action: str
    input_data: Any | None = None


class Assertion(BaseModel):
    """结构化断言：禁止"结果正确"等模糊预期。"""

    model_config = ConfigDict(extra="forbid")

    type: AssertionType
    target: str = Field(min_length=1)  # 例如 "Order.status"、"response.body.code"
    operator: str = Field(min_length=1)  # equals/not_equals/contains/matches/...
    expected: Any
    source_refs: list[str] = Field(default_factory=list)


class TestCase(BaseModel):
    """Canonical 测试用例：所有输出格式的唯一事实源。"""

    # 告知 pytest 不要把本模型类当成测试用例收集（类名以 Test 开头会被误判）。
    __test__ = False

    model_config = ConfigDict(extra="forbid")

    id: str  # TC-XXX
    title: str
    module: str
    priority: Priority
    case_types: list[CaseType]
    risk_tags: list[str] = Field(default_factory=list)
    source_refs: list[str] = Field(default_factory=list)
    requirement_refs: list[str] = Field(default_factory=list)
    preconditions: list[str] = Field(default_factory=list)
    test_data: dict[str, Any] | None = None
    steps: list[Step]
    assertions: list[Assertion]
    cleanup: list[str] = Field(default_factory=list)
    automation_candidate: bool = False
    generated_by: str
    generator_version: str
    semantic_signature: str

    @model_validator(mode="after")
    def _validate_steps_and_assertions(self) -> TestCase:
        if len(self.steps) == 0:
            raise ValueError(f"test case {self.id} 步骤不能为空")
        if self.priority in ("P0", "P1") and len(self.assertions) == 0:
            raise ValueError(
                f"test case {self.id} 优先级 {self.priority} 必须至少包含一条结构化断言"
            )
        return self


# ---------------------------------------------------------------------------
# Coverage Ledger
# ---------------------------------------------------------------------------
class CoverageItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    dimension: str  # business_rule/field/state/actor/risk/ui/api/image/data/integration
    item_id: str
    description: str
    required: bool = True
    covered_by: list[str] = Field(default_factory=list)  # 覆盖它的 case IDs
    status: CoverageStatus = "uncovered"


class CoverageLedger(BaseModel):
    model_config = ConfigDict(extra="forbid")

    requirement_id: str
    schema_version: str = SCHEMA_VERSION
    items: list[CoverageItem] = Field(default_factory=list)
    summary: dict[str, float] = Field(default_factory=dict)  # 各维度覆盖率


# ---------------------------------------------------------------------------
# Run Manifest
# ---------------------------------------------------------------------------
class StageRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: StageStatusLiteral = "pending"
    started_at: str | None = None
    finished_at: str | None = None
    artifacts: list[str] = Field(default_factory=list)
    error: str | None = None


class RunManifest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    run_id: str
    requirement_id: str
    input_hashes: dict[str, str] = Field(default_factory=dict)
    pipeline_version: str = "1.0.0"
    current_stage: str
    stages: dict[str, StageRecord] = Field(default_factory=dict)
    schema_version: str = SCHEMA_VERSION


# ---------------------------------------------------------------------------
# 跨文档校验：TestCase 引用必须能在 IR 中定位
# ---------------------------------------------------------------------------
class ValidationError(Exception):
    """IR / 用例集校验失败时抛出，聚合所有错误信息。"""


def validate_cases_against_ir(ir: RequirementIR, cases: list[TestCase]) -> None:
    """校验用例集相对 IR 的引用完整性（Task 2 验收）。

    - 用例 ID 不得重复。
    - 用例 source_refs 必须全部存在于 IR.sources。
    - 用例 requirement_refs 必须全部存在于 IR 的 ref_registry。
    - 断言 source_refs 必须全部存在于 IR.source_id_set ∪ ref_registry。
    - P0/P1 用例必须至少引用一个 requirement/source（证据可追溯）。
    """
    errors: list[str] = []
    source_ids = ir.source_id_set()
    registry = ir.ref_registry()

    seen_ids: set[str] = set()
    for case in cases:
        if case.id in seen_ids:
            errors.append(f"重复的用例 ID: {case.id}")
        seen_ids.add(case.id)

        for ref in case.source_refs:
            if ref not in source_ids:
                errors.append(
                    f"用例 {case.id} source_ref '{ref}' 不存在于 IR.sources"
                )
        for ref in case.requirement_refs:
            if ref not in registry:
                errors.append(
                    f"用例 {case.id} requirement_ref '{ref}' 不存在于 IR"
                )
        for i, a in enumerate(case.assertions):
            for ref in a.source_refs:
                if ref not in source_ids and ref not in registry:
                    errors.append(
                        f"用例 {case.id} 断言[{i}] source_ref '{ref}' 不存在于 IR"
                    )

        if case.priority in ("P0", "P1"):
            if not case.source_refs and not case.requirement_refs:
                errors.append(
                    f"用例 {case.id} 优先级 {case.priority} 必须至少引用一个 requirement/source"
                )

    if errors:
        raise ValidationError(";\n".join(errors))


# ---------------------------------------------------------------------------
# JSON Schema 生成（从模型派生，避免两套定义漂移）
# ---------------------------------------------------------------------------
_SCHEMA_MODELS: dict[str, type[BaseModel]] = {
    "requirement-ir": RequirementIR,
    "test-case": TestCase,
    "coverage-ledger": CoverageLedger,
    "run-manifest": RunManifest,
}


def generate_schemas(output_dir: str | None = None) -> dict[str, dict[str, Any]]:
    """生成四个核心契约的 JSON Schema。

    Args:
        output_dir: 若提供，将每个 schema 写成 ``<name>.schema.json``。

    Returns:
        ``{schema_name: schema_dict}``。
    """
    import json
    from pathlib import Path

    schemas: dict[str, dict[str, Any]] = {}
    out = Path(output_dir) if output_dir else None
    for name, model in _SCHEMA_MODELS.items():
        schema = model.model_json_schema()
        schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
        schemas[name] = schema
        if out is not None:
            out.mkdir(parents=True, exist_ok=True)
            (out / f"{name}.schema.json").write_text(
                json.dumps(schema, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
    return schemas


__all__ = [
    "SCHEMA_VERSION",
    "Source",
    "Actor",
    "FieldSpec",
    "BusinessRule",
    "StateTransition",
    "StateMachine",
    "Operation",
    "Interface",
    "UIElement",
    "Risk",
    "Ambiguity",
    "KnowledgeRef",
    "RequirementIR",
    "Step",
    "Assertion",
    "TestCase",
    "CoverageItem",
    "CoverageLedger",
    "StageRecord",
    "RunManifest",
    "ValidationError",
    "validate_cases_against_ir",
    "generate_schemas",
]
