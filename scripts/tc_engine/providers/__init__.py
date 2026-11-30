"""providers 包：模型供应商抽象与 fixture 实现。"""

from scripts.tc_engine.providers.base import (
    GenerationProvider,
    GenerationTask,
    invoke_provider,
)
from scripts.tc_engine.providers.fixture import FixtureProvider

__all__ = [
    "GenerationTask",
    "GenerationProvider",
    "invoke_provider",
    "FixtureProvider",
]
