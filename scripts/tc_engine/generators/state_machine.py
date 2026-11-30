"""强制生成器：状态机与业务规则用例。"""

from __future__ import annotations

from scripts.tc_engine.generators.base import Generator
from scripts.tc_engine.models import RequirementIR


class StateMachineGenerator(Generator):
    name = "state_machine"
    required = True
    dimensions = ["legal_transitions", "illegal_transitions", "terminal_states", "business_rules"]
    case_types = ["state", "business_rule"]
    default_max_cases = 15
    priority_hint = "P0"

    def applies_to(self, ir: RequirementIR) -> bool:
        # 即使没有显式状态机，业务规则也始终需要覆盖
        return True
