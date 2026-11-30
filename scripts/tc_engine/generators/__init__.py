"""generators 包：自适应生成器集合。"""

from scripts.tc_engine.generators.base import Generator
from scripts.tc_engine.generators.boundary import BoundaryGenerator
from scripts.tc_engine.generators.functional import FunctionalGenerator
from scripts.tc_engine.generators.risk import RiskGenerator
from scripts.tc_engine.generators.specialized import (
    APIGenerator,
    DataGenerator,
    IntegrationGenerator,
    PerformanceGenerator,
    SecurityGenerator,
    UIGenerator,
)
from scripts.tc_engine.generators.state_machine import StateMachineGenerator

# 全量生成器注册表（路由用）
ALL_GENERATORS: list[Generator] = [
    FunctionalGenerator(),
    BoundaryGenerator(),
    StateMachineGenerator(),
    RiskGenerator(),
    UIGenerator(),
    APIGenerator(),
    DataGenerator(),
    IntegrationGenerator(),
    SecurityGenerator(),
    PerformanceGenerator(),
]

__all__ = [
    "Generator",
    "ALL_GENERATORS",
    "FunctionalGenerator",
    "BoundaryGenerator",
    "StateMachineGenerator",
    "RiskGenerator",
    "UIGenerator",
    "APIGenerator",
    "DataGenerator",
    "IntegrationGenerator",
    "SecurityGenerator",
    "PerformanceGenerator",
]
