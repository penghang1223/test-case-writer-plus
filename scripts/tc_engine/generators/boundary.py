"""强制生成器：边界与负向用例。"""

from __future__ import annotations

from scripts.tc_engine.generators.base import Generator
from scripts.tc_engine.models import RequirementIR


class BoundaryGenerator(Generator):
    name = "boundary"
    required = True
    dimensions = ["field_min", "field_max", "min_minus_1", "max_plus_1", "enum_invalid", "required_missing"]
    case_types = ["boundary", "negative"]
    default_max_cases = 20
    priority_hint = "P1"

    def applies_to(self, ir: RequirementIR) -> bool:
        return True
