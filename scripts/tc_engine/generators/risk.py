"""强制生成器：风险与不变量用例。

库存 / 资金 / 订单 状态需求必须启用本生成器（Task 7 验收）。
本生成器为强制，恒启用；``applies_to`` 额外识别高风险实体用于聚焦。
"""

from __future__ import annotations

from scripts.tc_engine.generators.base import Generator
from scripts.tc_engine.models import RequirementIR

# 高风险实体关键词（库存/资金/订单 等）
_HIGH_RISK_KEYWORDS = ("库存", "inventory", "资金", "payment", "订单", "order", "并发", "金额")


class RiskGenerator(Generator):
    name = "risk"
    required = True
    dimensions = ["invariants", "concurrency", "idempotency", "cross_tenant", "uniqueness"]
    case_types = ["risk", "invariant"]
    default_max_cases = 12
    priority_hint = "P0"

    def applies_to(self, ir: RequirementIR) -> bool:
        # 强制生成器，恒启用；此处仅标注是否命中高风险实体
        return True

    def has_high_risk_entity(self, ir: RequirementIR) -> bool:
        text = " ".join(ir.entities).lower()
        joined = " ".join(ir.entities) + " " + " ".join(r.description for r in ir.business_rules)
        return any(kw in joined.lower() for kw in _HIGH_RISK_KEYWORDS) or any(
            kw in text for kw in _HIGH_RISK_KEYWORDS
        )
