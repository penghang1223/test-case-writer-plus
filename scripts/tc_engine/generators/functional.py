"""强制生成器：功能用例。"""

from __future__ import annotations

from scripts.tc_engine.generators.base import Generator
from scripts.tc_engine.models import RequirementIR


class FunctionalGenerator(Generator):
    name = "functional"
    required = True
    dimensions = ["operations", "business_rules", "happy_path"]
    case_types = ["functional"]
    default_max_cases = 15
    priority_hint = "P0"

    def applies_to(self, ir: RequirementIR) -> bool:
        return True
