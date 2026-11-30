"""条件生成器：UI / API / Data / Integration / Security / Performance。

每个生成器仅在 IR 包含对应信号时启用，避免对纯 UI 或纯 API 需求无意义地全量启用。
"""

from __future__ import annotations

from scripts.tc_engine.generators.base import Generator
from scripts.tc_engine.models import RequirementIR

_SECURITY_HINTS = ("鉴权", "权限", "敏感", "token", "密码", "auth", "security", "越权", "租户")
_PERF_HINTS = ("并发", "响应时间", "吞吐", "批量", "性能", "qps", "latency", "concurrency")


class UIGenerator(Generator):
    name = "ui"
    dimensions = ["ui_elements", "interaction_states", "empty_states"]
    case_types = ["ui"]
    default_max_cases = 10
    priority_hint = "P1"

    def applies_to(self, ir: RequirementIR) -> bool:
        return len(ir.ui_elements) > 0


class APIGenerator(Generator):
    name = "api"
    dimensions = ["api_params", "auth", "idempotency", "error_responses"]
    case_types = ["api"]
    default_max_cases = 12
    priority_hint = "P1"

    def applies_to(self, ir: RequirementIR) -> bool:
        return any(i.type == "api" for i in ir.interfaces)


class DataGenerator(Generator):
    name = "data"
    dimensions = ["write_consistency", "rollback", "cross_table", "migration"]
    case_types = ["data"]
    default_max_cases = 10
    priority_hint = "P1"

    def applies_to(self, ir: RequirementIR) -> bool:
        # 数据库接口 或 持久化字段（sql 表字段）视为数据写入场景
        has_db = any(i.type == "database" for i in ir.interfaces)
        has_fields = len(ir.fields) > 0
        return has_db or has_fields


class IntegrationGenerator(Generator):
    name = "integration"
    dimensions = ["timeout", "retry", "duplicate", "out_of_order", "external_sync"]
    case_types = ["integration"]
    default_max_cases = 10
    priority_hint = "P1"

    def applies_to(self, ir: RequirementIR) -> bool:
        return any(i.type in ("event", "external") for i in ir.interfaces)


class SecurityGenerator(Generator):
    name = "security"
    dimensions = ["auth", "sensitive_fields", "cross_tenant", "injection"]
    case_types = ["security"]
    default_max_cases = 10
    priority_hint = "P0"

    def applies_to(self, ir: RequirementIR) -> bool:
        if any(r.category.lower() in ("security", "auth") for r in ir.risks):
            return True
        blob = " ".join(r.description for r in ir.business_rules) + " " + " ".join(
            f.name for f in ir.fields
        )
        return any(h in blob.lower() for h in _SECURITY_HINTS)


class PerformanceGenerator(Generator):
    name = "performance"
    dimensions = ["concurrency", "response_time", "batch_size", "resource_limit"]
    case_types = ["performance"]
    default_max_cases = 8
    priority_hint = "P1"

    def applies_to(self, ir: RequirementIR) -> bool:
        if any(r.category.lower() == "performance" for r in ir.risks):
            return True
        blob = " ".join(r.description for r in ir.business_rules)
        return any(h in blob.lower() for h in _PERF_HINTS)


__all__ = [
    "UIGenerator",
    "APIGenerator",
    "DataGenerator",
    "IntegrationGenerator",
    "SecurityGenerator",
    "PerformanceGenerator",
]
