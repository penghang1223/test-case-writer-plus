"""最小 import smoke test。

验证工程基线（Task 1 验收）：
  - Python >= 3.11
  - Pydantic v2 可用
  - PyYAML 可用
  - tests/fixtures 目录存在
不联网、不写 requirements/、不导入任何含副作用的模块。
"""

import sys
from pathlib import Path

FIXTURES_DIR = Path(__file__).resolve().parent.parent / "fixtures"


def test_python_version_meets_requirement():
    assert sys.version_info >= (3, 11), f"需要 Python >= 3.11，当前 {sys.version}"


def test_pydantic_v2_available():
    import pydantic

    assert int(pydantic.VERSION.split(".")[0]) >= 2, f"需要 Pydantic v2，当前 {pydantic.VERSION}"


def test_pyyaml_available():
    import yaml

    assert yaml.__version__


def test_fixtures_dir_exists():
    assert FIXTURES_DIR.is_dir(), f"fixtures 目录应存在: {FIXTURES_DIR}"
