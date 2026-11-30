"""Requirement IR 构建器（Task 6）。

把 PRD、技术方案、图片分析、知识上下文合并为唯一 RequirementIR。

合并优先级（高 -> 低）：
    1. 当前 PRD/技术方案明确内容
    2. 当前图片可见内容
    3. L2 项目知识
    4. L3 基线知识
    5. 模型推断

冲突不能静默覆盖：同一字段多来源约束不一致 -> 写入 ``ambiguities[]``。
缺少技术方案时仍可构建合法 IR（技术方案为可选输入）。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from scripts.tc_engine.evidence import stable_source_id
from scripts.tc_engine.models import (
    Actor,
    Ambiguity,
    BusinessRule,
    FieldSpec,
    Interface,
    KnowledgeRef,
    Operation,
    RequirementIR,
    Source,
    StateMachine,
    UIElement,
)

# ---------------------------------------------------------------------------
# 合并优先级常量（数字越小优先级越高）
# ---------------------------------------------------------------------------
P_PRD = 1
P_IMAGE = 2
P_KNOWLEDGE_L2 = 3
P_KNOWLEDGE_L3 = 4
P_INFERENCE = 5


@dataclass
class IRBuildResult:
    ir: RequirementIR
    conflicts: list[Ambiguity] = field(default_factory=list)


# ---------------------------------------------------------------------------
# 从提取产物生成 Source
# ---------------------------------------------------------------------------
def _source_from_text(
    source_type: str, content: str, location: str | None = None, file_path: str | None = None
) -> Source:
    sid = stable_source_id(source_type, content, location)
    return Source(
        source_id=sid,
        source_type=source_type,  # type: ignore[arg-type]
        file_path=file_path,
        location=location,
        content_summary=content[:200],
        content_hash=stable_source_id(source_type, content, location),
    )


def _inference_source(content: str) -> Source:
    return _source_from_text("inference", content, location="模型推断")


# ---------------------------------------------------------------------------
# 字段冲突检测
# ---------------------------------------------------------------------------
def _field_conflicts(fields: list[tuple[FieldSpec, int]]) -> list[Ambiguity]:
    """同一 (entity, name) 在多来源中约束不一致 -> ambiguity。"""
    by_key: dict[tuple[str, str], list[tuple[FieldSpec, int]]] = {}
    for f, pri in fields:
        key = (f.entity or "", f.name)
        by_key.setdefault(key, []).append((f, pri))
    conflicts: list[Ambiguity] = []
    for (entity, name), group in by_key.items():
        if len(group) < 2:
            continue
        # 比较约束签名：type/required/min/max/enum
        sigs = {
            (g.type, g.required, g.min_value, g.max_value, tuple(g.enum_values))
            for g, _ in group
        }
        if len(sigs) > 1:
            desc = " / ".join(
                f"[{g.entity}.{g.name} type={g.type} required={g.required} "
                f"min={g.min_value} max={g.max_value} enum={g.enum_values}]"
                for g, _ in group
            )
            amb_id = f"AMB-FIELD-{entity}-{name}".replace(" ", "-")
            conflicts.append(
                Ambiguity(
                    ambiguity_id=amb_id,
                    description=f"字段 {entity}.{name} 多来源约束冲突: {desc}",
                    kind="non_blocking",
                    conflicting_sources=[g.source_refs[0] for g, _ in group if g.source_refs],
                )
            )
    return conflicts


# ---------------------------------------------------------------------------
# 主构建函数
# ---------------------------------------------------------------------------
def build_from_artifacts(
    *,
    requirement_id: str,
    title: str,
    input_hash: str,
    prd: dict[str, Any] | None = None,
    tech_design: dict[str, Any] | None = None,
    image_analysis: dict[str, Any] | None = None,
    knowledge_refs: list[dict[str, Any]] | None = None,
    actors: list[dict[str, Any]] | None = None,
    state_machines: list[dict[str, Any]] | None = None,
) -> IRBuildResult:
    """从提取产物合并 IR。

    各 artifact 均为可选；缺少技术方案时仍可构建合法 IR。
    冲突写入 ``ir.ambiguities`` 与返回的 ``conflicts``。
    """
    sources: list[Source] = []
    fields_with_pri: list[tuple[FieldSpec, int]] = []
    interfaces: list[Interface] = []
    ui_elements: list[UIElement] = []
    business_rules: list[BusinessRule] = []
    ambiguities: list[Ambiguity] = []
    operations: list[Operation] = []

    # ---- PRD ----
    if prd:
        for sec in prd.get("sections", []):
            content = sec.get("content") or sec.get("text") or str(sec)
            src = _source_from_text("prd", content, location=sec.get("heading") or sec.get("title") or sec.get("location"))
            sources.append(src)
        for spec in prd.get("fields", []):
            field_spec = FieldSpec.model_validate(spec)
            fields_with_pri.append((field_spec, P_PRD))
        operations = [Operation.model_validate(op) for op in prd.get("operations", [])]
        state_machines = [*(state_machines or []), *prd.get("state_machines", [])]
        ambiguities.extend(Ambiguity.model_validate(a) for a in prd.get("ambiguities", []))
        # PRD 表格 -> 字段候选（简化：表格行的列名视为字段）
        for tbl in prd.get("tables", []):
            content = tbl.get("caption") or "表格"
            src = _source_from_text("table", content, location=tbl.get("location"))
            sources.append(src)
        # PRD 业务规则
        for br in prd.get("business_rules", []):
            br = br if isinstance(br, dict) else {"description": str(br)}
            desc = br.get("description") or br.get("text") or str(br)
            src = _source_from_text("prd", f"规则:{desc}", location="business_rules")
            sources.append(src)
            business_rules.append(
                BusinessRule(
                    rule_id=br.get("rule_id") or f"BR-{len(business_rules)+1:03d}",
                    description=desc,
                    source_refs=[src.source_id],
                    is_inference=br.get("is_inference", False),
                    decision_rows=br.get("decision_rows", []),
                )
            )

    # ---- 技术方案（可选）----
    if tech_design:
        for api in tech_design.get("api_definitions", []):
            content = f"{api.get('method','')} {api.get('path','')} {api.get('name','')}"
            src = _source_from_text("api", content, location=api.get("name"))
            sources.append(src)
            interfaces.append(
                Interface(
                    interface_id=api.get("id") or f"IF-{len(interfaces)+1:03d}",
                    type="api",
                    name=api.get("name") or api.get("path") or "未命名接口",
                    method=api.get("method"),
                    path=api.get("path"),
                    source_refs=[src.source_id],
                )
            )
        # SQL 表 -> 字段
        for sql in tech_design.get("sql_definitions", []):
            entity = sql.get("table_name") or f"table_{len(fields_with_pri)}"
            tbl_src = _source_from_text("tech_design", f"表:{entity}", location=entity)
            sources.append(tbl_src)
            for col in sql.get("columns", []):
                name = col.get("name") or col.get("column") or "unknown"
                fields_with_pri.append(
                    (
                        FieldSpec(
                            field_id=f"F-{entity}-{name}",
                            name=name,
                            entity=entity,
                            type=col.get("type", "string"),
                            required=col.get("required", False),
                            source_refs=[tbl_src.source_id],
                        ),
                        P_PRD,  # 技术方案定义的字段，优先级与 PRD 同层（用于冲突检测）
                    )
                )
        # 技术方案业务规则
        for br in tech_design.get("business_rules", []):
            br = br if isinstance(br, dict) else {"description": str(br)}
            desc = br.get("description") or str(br)
            src = _source_from_text("tech_design", f"规则:{desc}")
            sources.append(src)
            business_rules.append(
                BusinessRule(
                    rule_id=br.get("rule_id") or f"BR-TD-{len(business_rules)+1:03d}",
                    description=desc,
                    source_refs=[src.source_id],
                    decision_rows=br.get("decision_rows", []),
                )
            )

    # ---- 图片分析 -> UI 元素 + image sources ----
    if image_analysis:
        for img in image_analysis.get("images", []):
            content = img.get("content_summary") or img.get("summary") or img.get("description")
            if not content or content in ("待分析", "pending"):
                continue  # 占位内容不进入 IR（Task 13 图片门禁会再次校验）
            src = _source_from_text("image", content, location=img.get("image_id"))
            sources.append(src)
            for ue in img.get("ui_elements", []):
                ui_elements.append(
                    UIElement(
                        ui_id=ue.get("ui_id") or f"UI-{len(ui_elements)+1:03d}",
                        page=ue.get("page"),
                        type=ue.get("type", "field"),
                        label=ue.get("label"),
                        states=ue.get("states", []),
                        image_source_id=src.source_id,
                        source_refs=[src.source_id],
                    )
                )

    # ---- 知识引用 ----
    krefs: list[KnowledgeRef] = []
    for kr in knowledge_refs or []:
        krefs.append(
            KnowledgeRef(
                ref_id=kr.get("ref_id") or f"KR-{len(krefs)+1:03d}",
                layer=kr.get("layer", "L3"),  # type: ignore[arg-type]
                path=kr.get("path", ""),
                rule_summary=kr.get("rule_summary", ""),
                conflicts_with_prd=kr.get("conflicts_with_prd", False),
            )
        )

    # ---- 字段冲突检测 ----
    ambiguities.extend(_field_conflicts(fields_with_pri))
    fields = [f for f, _ in fields_with_pri]

    # ---- 无 source 的规则标记为推断 ----
    if business_rules and not sources:
        inf_src = _inference_source("无来源的规则推断")
        sources.append(inf_src)
        for r in business_rules:
            if not r.source_refs:
                r.source_refs = [inf_src.source_id]
                r.is_inference = True
                r.confidence = 0.5

    # 至少保证一个 source（IR 模型要求 sources 非空）
    if not sources:
        sources.append(_inference_source("空需求占位"))

    ir = RequirementIR(
        requirement_id=requirement_id,
        title=title,
        input_hash=input_hash,
        sources=sources,
        actors=[Actor.model_validate(actor) for actor in [*(actors or []), *((prd or {}).get("actors", []))]],
        entities=sorted({f.entity for f in fields if f.entity}),
        fields=fields,
        operations=operations,
        state_machines=[StateMachine.model_validate(sm) for sm in state_machines or []],
        business_rules=business_rules,
        interfaces=interfaces,
        ui_elements=ui_elements,
        ambiguities=ambiguities,
        knowledge_refs=krefs,
    )
    return IRBuildResult(ir=ir, conflicts=ambiguities)


def build_requirement_ir(
    requirement_dir: str,
    *,
    requirement_id: str,
    title: str,
    input_hash: str,
) -> IRBuildResult:
    """从 requirements/REQ-XXX/extracted/ 读取产物并构建 IR。"""
    import json
    from pathlib import Path

    extracted = Path(requirement_dir) / "extracted"

    def _load(name: str) -> dict | None:
        p = extracted / name
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
        return None

    return build_from_artifacts(
        requirement_id=requirement_id,
        title=title,
        input_hash=input_hash,
        prd=_load("prd.json"),
        tech_design=_load("tech-design.json"),
        image_analysis=_load("image-analysis.json"),
    )


__all__ = [
    "IRBuildResult",
    "build_from_artifacts",
    "build_requirement_ir",
    "P_PRD",
    "P_IMAGE",
    "P_KNOWLEDGE_L2",
    "P_KNOWLEDGE_L3",
    "P_INFERENCE",
]
