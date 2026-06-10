#!/usr/bin/env python3
"""
pytest test case generator — converts test-case-writer-plus output to executable pytest scripts.

Input formats supported:
  - XMind Markdown (-xmind.md) — parsed via structured markdown parser
  - JSON (.json) — parsed directly from structured data

Output:
  - pytest test suite with markers, fixtures, and assertion skeletons
  - conftest.py with base fixtures and pytest configuration

Usage:
  python scripts/output/pytest_gen.py <input_file>
  python scripts/output/pytest_gen.py requirements/REQ-036-xxx/output/current/test-cases/xxx-xmind.md
  python scripts/output/pytest_gen.py requirements/REQ-036-xxx/output/current/test-cases/xxx-json.json [--output-dir ./tests]

Options:
  --output-dir DIR    Output directory for generated tests (default: same dir as input)
  --title TITLE       Test suite title override
  --markers           Generate markers only (skip assertion generation)
  --dry-run           Parse and report stats without generating files
"""

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Optional


# ─── Data Structures ───────────────────────────────────────────────────────

@dataclass
class AssertionHint:
    type: str        # SQL / Response / State / DB / External
    query: str = ""
    expected: str = ""
    operator: str = ""  # eq / ne / gt / lt / gte / lte / contains / exists
    raw: str = ""


@dataclass
class TestCase:
    id: str
    name: str
    module: str
    submodule: str = ""
    priority: str = "P1"
    preconditions: list = field(default_factory=list)
    test_steps: list = field(default_factory=list)
    expected_results: list = field(default_factory=list)
    assertion_hints: list = field(default_factory=list)  # list of AssertionHint
    test_method: str = ""
    test_data: dict = field(default_factory=dict)
    remarks: str = ""
    tags: list = field(default_factory=list)
    is_ambiguity: bool = False  # AMB-* entries


# ─── Markdown Parser ───────────────────────────────────────────────────────

class MarkdownParser:
    """Parse XMind-importable markdown into structured TestCase objects."""

    # Patterns for XMind markdown format:
    # - TC-XXX：用例名称  (list item with TC ID)
    #   - **优先级**: P0
    #   - **前置条件**: ...
    #   - **测试步骤**:
    #     1. ...
    #   - **预期结果**:
    #     - ...
    TC_PATTERN = re.compile(r'^-\s+(TC-\d+)：(.+)$')
    ATTR_PATTERN = re.compile(r'^\s+-\s+\*\*(.+?)\*\*[:：]\s*(.*)$')
    STEP_PATTERN = re.compile(r'^\s+\d+\.\s+(.+)$')
    RESULT_PATTERN = re.compile(r'^\s+-\s+(.+)$')
    MODULE_PATTERN = re.compile(r'^##\s+[一二三四五六七八九十百]+、\[P\d\]\s+(.+)$')
    SUBMODULE_PATTERN = re.compile(r'^###\s+\d+\.\d+\s+(.+)$')
    AMB_PATTERN = re.compile(r'^-\s+(AMB-\d+)：')

    def parse(self, content: str) -> tuple[list[TestCase], dict]:
        """Parse markdown content into test cases and metadata."""
        cases = []
        meta = {"title": "", "priority_counts": {}, "module_count": 0}

        lines = content.split("\n")
        current_module = ""
        current_submodule = ""
        current_case = None
        current_section = None  # which attribute we're currently parsing
        pending_sub_items = []  # sub-items for the current section

        def flush_case():
            nonlocal current_case, current_section, pending_sub_items
            if current_case is None:
                return
            # flush any pending sub-items
            if current_section and pending_sub_items:
                self._assign_sub_items(current_case, current_section, pending_sub_items)
                pending_sub_items = []
            if current_case.name and not current_case.is_ambiguity:
                cases.append(current_case)
                p = current_case.priority
                meta["priority_counts"][p] = meta["priority_counts"].get(p, 0) + 1
            current_case = None
            current_section = None

        for line in lines:
            stripped = line.strip()
            if not stripped:
                continue

            # Title
            if line.startswith("# ") and not line.startswith("## "):
                meta["title"] = stripped[2:]
                continue

            # Module heading
            m = self.MODULE_PATTERN.match(stripped)
            if m:
                flush_case()
                current_module = m.group(1)
                meta["module_count"] += 1
                continue

            # Submodule heading
            m = self.SUBMODULE_PATTERN.match(stripped)
            if m:
                flush_case()
                current_submodule = m.group(1)
                continue

            # AMB-* ambiguity entry — skip but track
            m = self.AMB_PATTERN.match(stripped)
            if m:
                flush_case()
                continue

            # Test case heading
            m = self.TC_PATTERN.match(stripped)
            if m:
                flush_case()
                current_case = TestCase(
                    id=m.group(1),
                    name=m.group(2).strip(),
                    module=current_module,
                    submodule=current_submodule,
                )
                current_section = None
                continue

            if current_case is None:
                continue

            # Attribute line: - **优先级**: P0
            m = self.ATTR_PATTERN.match(line)
            if m:
                # flush previous section's sub-items
                if current_section and pending_sub_items:
                    self._assign_sub_items(current_case, current_section, pending_sub_items)
                    pending_sub_items = []

                attr_name = m.group(1).strip()
                attr_value = m.group(2).strip()

                if attr_name == "优先级":
                    current_case.priority = attr_value
                    current_section = None
                elif attr_name == "前置条件":
                    current_section = "preconditions"
                    if attr_value:
                        # inline conditions separated by ；
                        for cond in re.split(r'[；;]', attr_value):
                            cond = cond.strip()
                            if cond:
                                current_case.preconditions.append(cond)
                elif attr_name == "测试步骤":
                    current_section = "steps"
                elif attr_name == "预期结果":
                    current_section = "expected_results"
                elif attr_name == "测试方法":
                    current_case.test_method = attr_value
                elif attr_name == "测试数据":
                    current_section = "test_data"
                    if attr_value:
                        self._parse_test_data(current_case, attr_value)
                elif attr_name == "备注":
                    current_case.remarks = attr_value
                elif attr_name == "标签":
                    current_case.tags = [t.strip() for t in attr_value.split(",")]
                continue

            # Numbered step (under 测试步骤)
            m = self.STEP_PATTERN.match(line)
            if m and current_section == "steps":
                current_case.test_steps.append(m.group(1).strip())
                continue

            # Bullet item (under 预期结果, 前置条件, etc.)
            m = self.RESULT_PATTERN.match(line)
            if m and current_section:
                pending_sub_items.append(m.group(1).strip())
                continue

        # final flush
        flush_case()

        return cases, meta

    def _assign_sub_items(self, case: TestCase, section: str, items: list):
        if section == "preconditions":
            case.preconditions.extend(items)
        elif section == "steps":
            case.test_steps.extend(items)
        elif section == "expected_results":
            case.expected_results.extend(items)
            # parse assertion hints from expected results
            for item in items:
                hint = self._parse_assertion_hint(item)
                if hint:
                    case.assertion_hints.append(hint)
        elif section == "test_data":
            for item in items:
                if ":" in item:
                    k, v = item.split(":", 1)
                    case.test_data[k.strip()] = v.strip()

    def _parse_test_data(self, case: TestCase, value: str):
        # key: value; key2: value2 format
        for pair in re.split(r'[；;]', value):
            if ":" in pair:
                k, v = pair.split(":", 1)
                case.test_data[k.strip()] = v.strip()

    ASSERTION_TYPE_RE = re.compile(
        r'^(SQL|Response|State|DB|External)\s*[:：]\s*(.*)', re.IGNORECASE
    )

    def _parse_assertion_hint(self, text: str) -> Optional[AssertionHint]:
        m = self.ASSERTION_TYPE_RE.match(text.strip())
        if not m:
            return None
        atype = m.group(1).capitalize()
        rest = m.group(2).strip()

        hint = AssertionHint(type=atype, raw=text)

        if atype == "SQL":
            # SELECT ... = expected_value
            eq_match = re.search(r'\s*=\s*(\d+)\s*$', rest)
            ne_match = re.search(r'≠\s*[\'"]?([^\'"]+?)[\'"]?\s*$', rest)
            if eq_match:
                # Extract SQL query (before the = expected)
                hint.query = rest[:eq_match.start()].strip()
                hint.expected = eq_match.group(1)
                hint.operator = "eq"
            elif ne_match:
                hint.query = rest[:ne_match.start()].strip()
                hint.expected = ne_match.group(1).strip()
                hint.operator = "ne"
            else:
                hint.query = rest
        elif atype == "Response":
            hint.expected = rest
            hint.operator = "eq"
        elif atype == "State":
            # 订单当前状态=invoice_pending
            state_match = re.search(r'=\s*([^\s]+)', rest)
            if state_match:
                hint.query = rest[:state_match.start()].strip()
                hint.expected = state_match.group(1)
                hint.operator = "eq"
            else:
                hint.query = rest
        elif atype in ("DB", "External"):
            hint.query = rest

        return hint


# ─── JSON Parser ───────────────────────────────────────────────────────────

class JsonParser:
    """Parse JSON test case output into TestCase objects."""

    def parse(self, data: dict) -> tuple[list[TestCase], dict]:
        test_suite = data.get("testSuite", {})
        raw_cases = data.get("testCases", [])
        meta = {
            "title": test_suite.get("name", ""),
            "priority_counts": {},
            "module_count": 0,
        }
        modules_seen = set()
        cases = []

        for raw in raw_cases:
            case = TestCase(
                id=raw.get("id", ""),
                name=raw.get("name", ""),
                module=raw.get("module", ""),
                priority=raw.get("priority", "P1"),
                preconditions=raw.get("preconditions", []),
                test_method=raw.get("testMethod", ""),
                test_data=raw.get("testData", {}),
                remarks=raw.get("remarks", ""),
            )
            # Parse steps
            for step in raw.get("testSteps", []):
                if isinstance(step, dict):
                    case.test_steps.append(step.get("action", ""))
                else:
                    case.test_steps.append(str(step))

            case.expected_results = raw.get("expectedResults", [])

            # Parse assertions
            for assertion in raw.get("assertions", []):
                hint = AssertionHint(
                    type=assertion.get("type", ""),
                    query=assertion.get("query", ""),
                    expected=str(assertion.get("expected", "")),
                    operator=assertion.get("operator", ""),
                )
                case.assertion_hints.append(hint)

            modules_seen.add(case.module)
            cases.append(case)
            p = case.priority
            meta["priority_counts"][p] = meta["priority_counts"].get(p, 0) + 1

        meta["module_count"] = len(modules_seen)
        return cases, meta


# ─── Pytest Code Generator ─────────────────────────────────────────────────

def sanitize_function_name(name: str) -> str:
    """Convert Chinese case name to ASCII-safe function name (no hyphens)."""
    # Replace hyphens with underscores, remove all non-ASCII/alphanumeric
    name = name.replace('-', '_')
    result = re.sub(r'[^a-zA-Z0-9_]', '_', name)
    # Replace consecutive underscores
    result = re.sub(r'_+', '_', result)
    result = result.strip('_')
    if not result:
        result = "test_case"
    return result


def priority_to_marker(priority: str) -> str:
    return f"pytest.mark.{priority.lower()}"


def generate_assertion_code(hint: AssertionHint, indent: str = "    ") -> str:
    """Generate pytest assertion code from a structured assertion hint."""
    lines = []

    if hint.type == "SQL":
        if hint.operator == "eq":
            lines.append(f'{indent}# SQL Assertion: {hint.query}')
            lines.append(f'{indent}result = db_session.execute(text("{hint.query}"))')
            lines.append(f'{indent}assert result.scalar() == {hint.expected}')
        elif hint.operator == "ne":
            lines.append(f'{indent}# SQL Assertion: {hint.query}')
            lines.append(f'{indent}result = db_session.execute(text("{hint.query}"))')
            lines.append(f'{indent}assert result.scalar() != "{hint.expected}"')
        else:
            lines.append(f'{indent}# TODO: Implement SQL assertion for: {hint.raw}')

    elif hint.type == "Response":
        if "成功" in hint.expected and "无异常" in hint.expected:
            lines.append(f'{indent}# Response Assertion: {hint.expected}')
            lines.append(f'{indent}assert result is not None')
            lines.append(f'{indent}assert not hasattr(result, "error")')
        elif "返回" in hint.expected or "正常" in hint.expected:
            lines.append(f'{indent}# Response Assertion: {hint.expected}')
            lines.append(f'{indent}assert result is not None')
        elif "空结果" in hint.expected or "空" in hint.expected:
            lines.append(f'{indent}# Response Assertion: {hint.expected}')
            lines.append(f'{indent}assert result == [] or result is None')
        elif "异常" in hint.expected or "抛" in hint.expected:
            lines.append(f'{indent}# Response Assertion: expect exception')
            lines.append(f'{indent}with pytest.raises(Exception):')
            lines.append(f'{indent}    ... # TODO: add specific exception type')
        else:
            lines.append(f'{indent}# TODO: Response assertion for: {hint.expected}')

    elif hint.type == "State":
        if hint.operator == "eq":
            lines.append(f'{indent}# State Assertion: {hint.query} = {hint.expected}')
            lines.append(f'{indent}assert get_entity_state(...) == "{hint.expected}"')
        elif hint.operator == "ne":
            lines.append(f'{indent}# State Assertion: {hint.query} != {hint.expected}')
            lines.append(f'{indent}assert get_entity_state(...) != "{hint.expected}"')

    elif hint.type == "DB":
        lines.append(f'{indent}# DB Assertion: {hint.query} → {hint.expected}')
        lines.append(f'{indent}# TODO: Implement DB assertion')

    elif hint.type == "External":
        lines.append(f'{indent}# External System Assertion: {hint.query}')
        lines.append(f'{indent}# TODO: Implement external assertion')

    return "\n".join(lines)


def generate_expected_result_comment(text: str, indent: str = "    ") -> str:
    """Generate a comment for non-structured expected results."""
    # Check if it contains structured assertion patterns
    if re.match(r'^(SQL|Response|State|DB|External)\s*[:：]', text, re.IGNORECASE):
        return ""  # handled by assertion code generation

    # Check for 不发送 / 不调用 patterns
    if "不发送" in text or "不调用" in text:
        if "Kafka" in text or "kafka" in text or "消息" in text:
            return f'{indent}# Verify: NO Kafka messages sent'
        if "Service" in text or "调用" in text:
            return f'{indent}# Verify: Service method NOT called — mock_service.method.assert_not_called()'

    # Check for 成功 patterns
    if "成功" in text:
        return f'{indent}# Verify: {text}'

    # Default: comment
    return f'{indent}# Verify: {text}'


def generate_test_function(case: TestCase, indent: str = "") -> str:
    """Generate a single pytest test function."""
    lines = []

    # Decorators
    lines.append(f'{indent}@{priority_to_marker(case.priority)}')
    if case.module:
        lines.append(f'{indent}@pytest.mark.module("{case.module}")')
    if case.submodule:
        # Sanitize submodule for marker
        safe_sub = re.sub(r'[^a-zA-Z0-9_]', '_', case.submodule)[:40]
        lines.append(f'{indent}@pytest.mark.submodule("{safe_sub}")')
    if any(t in case.priority for t in ("P0",)):
        lines.append(f'{indent}@pytest.mark.smoke')

    # Function name
    func_name = f"test_{case.id.lower().replace('-', '_')}_{sanitize_function_name(case.name)}"
    lines.append(f'{indent}def {func_name}(self):')

    # Docstring
    lines.append(f'{indent}    """TC: {case.id} — {case.name}')
    lines.append(f'{indent}    模块: {case.module}')
    if case.submodule:
        lines.append(f'{indent}    子模块: {case.submodule}')
    if case.preconditions:
        lines.append(f'{indent}    前置条件: {"；".join(case.preconditions)}')
    lines.append(f'{indent}    """')
    lines.append("")

    # Preconditions as setup comments
    if case.preconditions:
        lines.append(f'{indent}    # ── Setup / Preconditions ──')
        for i, cond in enumerate(case.preconditions, 1):
            lines.append(f'{indent}    # {i}. {cond}')
        lines.append("")

    # Test steps
    if case.test_steps:
        lines.append(f'{indent}    # ── Test Steps ──')
        for i, step in enumerate(case.test_steps, 1):
            lines.append(f'{indent}    # Step {i}: {step}')
            # Try to generate actionable code from step text
            step_code = generate_step_code(step, indent + "    ")
            if step_code:
                lines.append(step_code)
        lines.append("")

    # Expected results + assertions
    if case.expected_results:
        lines.append(f'{indent}    # ── Assertions / Expected Results ──')
        for result in case.expected_results:
            # Try structured assertion first
            hint_match = re.match(r'^(SQL|Response|State|DB|External)\s*[:：]\s*(.*)', result, re.IGNORECASE)
            if hint_match:
                hint = AssertionHint(
                    type=hint_match.group(1).capitalize(),
                    raw=result,
                )
                rest = hint_match.group(2).strip()

                # Quick parse for common patterns
                if hint.type == "SQL":
                    eq = re.search(r'\s*=\s*(\d+)\s*$', rest)
                    ne = re.search(r'≠\s*[\'"]?([^\'"]+?)[\'"]?\s*$', rest)
                    if eq:
                        lines.append(f'{indent}    # SQL: {rest[:eq.start()]}')
                        lines.append(f'{indent}    # assert db_count(...) == {eq.group(1)}')
                    elif ne:
                        lines.append(f'{indent}    # SQL: {rest[:ne.start()]}')
                        lines.append(f'{indent}    # assert db_value(...) != "{ne.group(1).strip()}"')
                    else:
                        lines.append(f'{indent}    # TODO SQL: {result}')
                elif hint.type == "Response":
                    lines.append(f'{indent}    # Response: {rest}')
                    if "成功" in rest and "无异常" in rest:
                        lines.append(f'{indent}    # TODO: assert result is not None')
                    elif "空结果" in rest:
                        lines.append(f'{indent}    # TODO: assert result == [] or result is None')
                    elif "异常" in rest or "抛" in rest:
                        lines.append(f'{indent}    # TODO: assert raises specific exception')
                    else:
                        lines.append(f'{indent}    # TODO: assert response check')
                elif hint.type == "State":
                    state_match = re.search(r'=\s*([^\s]+)', rest)
                    if state_match:
                        lines.append(f'{indent}    # State: {rest[:state_match.start()]} = {state_match.group(1)}')
                        lines.append(f'{indent}    # assert entity.state == "{state_match.group(1)}"')
                elif hint.type == "DB":
                    lines.append(f'{indent}    # TODO DB: {result}')
                elif hint.type == "External":
                    lines.append(f'{indent}    # TODO External: {result}')
            else:
                # Non-structured expected result
                comment = generate_expected_result_comment(result, indent + "    ")
                if comment:
                    lines.append(comment)

        lines.append("")

    # Final skip placeholder
    lines.append(f'{indent}    # ⚠️  Generated from manual test case — bind fixtures/actions before execution')
    lines.append(f'{indent}    pytest.skip("Generated stub — implement project-specific fixtures before running")')

    return "\n".join(lines)


def generate_step_code(step: str, indent: str) -> str:
    """Try to generate actionable code from a test step description."""
    lines = []

    # Detect API call patterns
    api_match = re.search(r'(GET|POST|PUT|DELETE|PATCH)\s+(/[^\s,，]+)', step)
    if api_match:
        method = api_match.group(1)
        path = api_match.group(2)
        lines.append(f'{indent}response = client.{method.lower()}("{path}")')
        return "\n".join(lines)

    # Detect function call patterns
    func_match = re.search(r'调用\s+([a-zA-Z_]\w+)\(', step)
    if func_match:
        func_name = func_match.group(1)
        lines.append(f'{indent}# TODO: call {func_name}(...)')
        return "\n".join(lines)

    # Detect Kafka patterns
    if "Kafka" in step or "kafka" in step or "消息" in step:
        if "发送" in step or "查询" in step:
            lines.append(f'{indent}# TODO: verify Kafka messages')
            return "\n".join(lines)

    # Detect DB preparation
    if "准备" in step and ("订单" in step or "数据" in step):
        lines.append(f'{indent}# TODO: prepare test data in database')
        return "\n".join(lines)

    return ""


def generate_test_class(cases: list[TestCase], module_name: str, class_name: str = None) -> str:
    """Generate a pytest test class for a module."""
    if class_name is None:
        class_name = f"Test{re.sub(r'[^a-zA-Z0-9]', '_', module_name)}"
        class_name = re.sub(r'_+', '_', class_name).strip('_')
    # Ensure it starts with a letter
    if not class_name[0].isalpha():
        class_name = "Test_" + class_name

    lines = []
    lines.append("")
    lines.append(f"class {class_name}:")
    lines.append(f'    """模块: {module_name}"""')
    lines.append("")

    # Group by submodule
    submodules = {}
    for case in cases:
        sub = case.submodule or "默认分组"
        if sub not in submodules:
            submodules[sub] = []
        submodules[sub].append(case)

    for sub_name, sub_cases in submodules.items():
        if sub_name != "默认分组":
            lines.append(f"    # ── {sub_name} ──")
            lines.append("")

        for case in sub_cases:
            func_code = generate_test_function(case, indent="    ")
            lines.append(func_code)
            lines.append("")

    return "\n".join(lines)


def generate_conftest(module_names: list[str], output_dir: str) -> str:
    """Generate conftest.py with base fixtures."""
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f'''"""
Base pytest configuration for auto-generated test cases.

Generated by pytest_gen.py — test-case-writer-plus
Date: {date_str}

Fixtures below are STUBS. Replace with project-specific implementations.
"""
import pytest
from datetime import datetime


# ─── Database Fixtures ────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def db_session():
    """Provide a database session for DB assertions.

    Replace with your actual DB connection (SQLAlchemy, raw connection, etc.).
    """
    # TODO: Implement actual DB connection
    # Example with SQLAlchemy:
    # engine = create_engine("postgresql://user:pass@host/dbname")
    # with engine.connect() as conn:
    #     yield conn
    yield None


@pytest.fixture
def clean_db(db_session):
    """Ensure clean database state before each test."""
    # TODO: Clear test tables or use transactions
    yield
    # TODO: Rollback transaction after test


# ─── API Client Fixtures ──────────────────────────────────────────────────

@pytest.fixture
def client():
    """Provide an HTTP client for API testing.

    Replace with your actual API client (requests, httpx, FastAPI TestClient, etc.).
    """
    # TODO: Implement actual API client
    # Example with httpx:
    # with httpx.Client(base_url="http://localhost:8080") as c:
    #     yield c
    yield None


# ─── Kafka Fixtures ───────────────────────────────────────────────────────

@pytest.fixture
def kafka_producer():
    """Provide a Kafka producer for publishing test messages."""
    # TODO: Implement with kafka-python or confluent-kafka
    yield None


@pytest.fixture
def kafka_consumer():
    """Provide a Kafka consumer for verifying published messages."""
    # TODO: Implement with kafka-python or confluent-kafka
    yield None


# ─── Mock Fixtures ────────────────────────────────────────────────────────

@pytest.fixture
def mock_tax_service():
    """Mock external tax bureau service."""
    # TODO: Implement with unittest.mock or pytest-mock
    from unittest.mock import MagicMock
    return MagicMock()


@pytest.fixture
def mock_order_service():
    """Mock internal order service for isolation testing."""
    from unittest.mock import MagicMock
    return MagicMock()


# ─── Test Data Fixtures ───────────────────────────────────────────────────

@pytest.fixture
def test_order_data():
    """Provide standard test order data."""
    return {{
        "sku_id": "SKU-TEST-001",
        "quantity": 10,
        "puid": "TEST_PUID_001",
    }}


@pytest.fixture
def test_user_config():
    """Provide standard user config for auto-invoice testing."""
    return {{
        "puid": "TEST_PUID_001",
        "orderAutoInvoice": True,
    }}


# ─── Marker Registration (for pytest < 7.0 compatibility) ─────────────────

def pytest_configure(config):
    config.addinivalue_line("markers", "p0: Priority 0 — critical tests")
    config.addinivalue_line("markers", "p1: Priority 1 — important tests")
    config.addinivalue_line("markers", "p2: Priority 2 — suggested tests")
    config.addinivalue_line("markers", "p3: Priority 3 — optional tests")
    config.addinivalue_line("markers", "module(name): Group tests by module")
    config.addinivalue_line("markers", "submodule(name): Group tests by submodule")
    config.addinivalue_line("markers", "smoke: Quick smoke tests (P0 subset)")
'''


def generate_pytest_ini() -> str:
    """Generate pytest.ini configuration."""
    return '''[pytest]
testpaths = .
python_files = test_*.py
python_classes = Test*
python_functions = test_*
markers =
    p0: Priority 0 — critical tests (must pass)
    p1: Priority 1 — important tests
    p2: Priority 2 — suggested tests
    p3: Priority 3 — optional tests
    module(name): Group tests by module name
    submodule(name): Group tests by submodule name
    smoke: Quick smoke tests (P0 subset)
    manual: Requires manual verification
    ui: UI/browser-based test
addopts = -v --tb=short
'''.lstrip()


def generate_requirements_txt() -> str:
    """Generate requirements.txt for test execution."""
    return '''# Dependencies for auto-generated pytest scripts
pytest>=7.0
pytest-html>=3.0          # HTML test report
pytest-xdist>=3.0          # Parallel execution
'''.lstrip()


# ─── Main Generator ────────────────────────────────────────────────────────

def generate_all(cases: list[TestCase], meta: dict, output_dir: str, title: str = ""):
    """Generate complete pytest test suite from parsed test cases."""

    os.makedirs(output_dir, exist_ok=True)

    # Group cases by module
    modules = {}
    for case in cases:
        if case.module not in modules:
            modules[case.module] = []
        modules[case.module].append(case)

    # Generate main test file
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    suite_title = title or meta.get("title", "Auto-generated Test Suite")

    lines = []
    lines.append('"""')
    lines.append(f'Auto-generated pytest suite from test-case-writer-plus')
    lines.append(f'标题: {suite_title}')
    lines.append(f'生成时间: {date_str}')
    lines.append(f'总用例数: {len(cases)}')
    lines.append(f'优先级分布: {meta.get("priority_counts", {})}')
    lines.append(f'模块数: {meta.get("module_count", 0)}')
    lines.append('"""')
    lines.append('import pytest')
    lines.append('')

    # Deduplicate class names — many Chinese modules produce same ASCII name
    class_name_counts = {}
    for module_name in modules:
        raw = re.sub(r'[^a-zA-Z0-9]', '_', module_name)
        raw = re.sub(r'_+', '_', raw).strip('_')
        if not raw or raw[0].isalpha() and len(raw) < 3:
            # Too short or non-descriptive — keep Chinese in comment only
            raw = ""
        base = f"Test{raw}" if raw else "TestModule"
        class_name_counts[module_name] = base

    # Resolve collisions
    seen_names = {}
    for module_name, base in class_name_counts.items():
        if base in seen_names:
            # Append counter to disambiguate
            seen_names[base] += 1
            class_name_counts[module_name] = f"{base}{seen_names[base]}"
        else:
            seen_names[base] = 1

    for module_name, module_cases in modules.items():
        class_code = generate_test_class(module_cases, module_name,
                                         class_name=class_name_counts[module_name])
        lines.append(class_code)
        lines.append('')

    # Summary comment at end
    lines.append('')
    lines.append('# ─── Test Suite Summary ─────────────────────────────────────────────────')
    lines.append(f'# Total: {len(cases)} test cases')
    for p, count in sorted(meta.get("priority_counts", {}).items()):
        lines.append(f'# {p}: {count} cases')
    lines.append(f'# Modules: {meta.get("module_count", 0)}')
    lines.append('#')
    lines.append('# To run all tests:')
    lines.append('#   pytest test_suite.py -v')
    lines.append('#')
    lines.append('# To run P0 only:')
    lines.append('#   pytest test_suite.py -v -m p0')
    lines.append('#')
    lines.append('# To run specific module:')
    lines.append('#   pytest test_suite.py -v -m "module(模块名)"')
    lines.append('#')
    lines.append('# Before execution: implement fixtures in conftest.py')
    lines.append('')

    # Determine output filename — must be ASCII-safe for Python import
    base_name = re.sub(r'[^a-zA-Z0-9]', '_', suite_title)[:50]
    base_name = re.sub(r'_+', '_', base_name).strip('_')
    if not base_name:
        base_name = "test_suite"
    if not base_name.startswith('test'):
        base_name = 'test_' + base_name
    test_file = os.path.join(output_dir, f"{base_name}.py")

    with open(test_file, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Generate conftest.py if not exists
    conftest_path = os.path.join(output_dir, "conftest.py")
    if not os.path.exists(conftest_path):
        with open(conftest_path, "w", encoding="utf-8") as f:
            f.write(generate_conftest(list(modules.keys()), output_dir))

    # Generate pytest.ini if not exists
    ini_path = os.path.join(output_dir, "pytest.ini")
    if not os.path.exists(ini_path):
        with open(ini_path, "w", encoding="utf-8") as f:
            f.write(generate_pytest_ini())

    # Generate requirements.txt if not exists
    req_path = os.path.join(output_dir, "requirements.txt")
    if not os.path.exists(req_path):
        with open(req_path, "w", encoding="utf-8") as f:
            f.write(generate_requirements_txt())

    return {
        "test_file": test_file,
        "conftest": conftest_path,
        "pytest_ini": ini_path,
        "requirements": req_path,
        "case_count": len(cases),
        "module_count": len(modules),
        "priority_counts": meta.get("priority_counts", {}),
    }


# ─── CLI Entry Point ───────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Convert test-case-writer-plus output to pytest scripts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/output/pytest_gen.py requirements/REQ-036-xxx/output/current/test-cases/xxx-xmind.md
  python scripts/output/pytest_gen.py requirements/REQ-036-xxx/output/current/test-cases/xxx-json.json
  python scripts/output/pytest_gen.py input.md --output-dir ./tests
        """,
    )
    parser.add_argument("input_file", help="Input test case file (.md or .json)")
    parser.add_argument("--output-dir", help="Output directory (default: same as input)")
    parser.add_argument("--title", help="Test suite title override")
    parser.add_argument("--dry-run", action="store_true", help="Parse and report stats only")

    args = parser.parse_args()

    # Validate input file
    input_path = Path(args.input_file)
    if not input_path.exists():
        print(f"ERROR: Input file not found: {input_path}")
        sys.exit(1)

    content = input_path.read_text(encoding="utf-8")
    ext = input_path.suffix.lower()

    # Parse input
    if ext == ".json":
        data = json.loads(content)
        parser_obj = JsonParser()
        cases, meta = parser_obj.parse(data)
    elif ext in (".md", ".markdown"):
        parser_obj = MarkdownParser()
        cases, meta = parser_obj.parse(content)
    else:
        # Try markdown first, then JSON
        try:
            parser_obj = MarkdownParser()
            cases, meta = parser_obj.parse(content)
        except Exception:
            try:
                data = json.loads(content)
                parser_obj = JsonParser()
                cases, meta = parser_obj.parse(data)
            except Exception:
                print(f"ERROR: Unsupported file format: {ext}")
                print("Supported formats: .md, .json")
                sys.exit(1)

    if not cases:
        print("WARNING: No test cases found in input file.")
        sys.exit(0)

    # Print stats
    print(f"=" * 60)
    print(f"Pytest Generator — Parsed Successfully")
    print(f"=" * 60)
    print(f"  Title:        {meta.get('title', 'N/A')}")
    print(f"  Test cases:   {len(cases)}")
    print(f"  Modules:      {meta.get('module_count', 0)}")
    print(f"  Priority dist: {meta.get('priority_counts', {})}")
    print(f"=" * 60)

    if args.dry_run:
        print("\n[Dry run] No files generated.")
        print("\nTop 5 test cases:")
        for case in cases[:5]:
            print(f"  [{case.priority}] {case.id}: {case.name[:60]}")
        return

    # Determine output directory
    if args.output_dir:
        output_dir = args.output_dir
    else:
        output_dir = str(input_path.parent)

    # Generate
    result = generate_all(cases, meta, output_dir, title=args.title or meta.get("title", ""))

    print(f"\nGenerated files:")
    print(f"  Test suite:   {result['test_file']}")
    print(f"  Conftest:     {result['conftest']}")
    print(f"  pytest.ini:   {result['pytest_ini']}")
    print(f"  requirements: {result['requirements']}")
    print(f"\nTo run tests:")
    print(f"  cd {output_dir}")
    print(f"  pip install -r requirements.txt")
    print(f"  pytest test_*.py -v          # run all")
    print(f"  pytest test_*.py -v -m p0    # run P0 only")


if __name__ == "__main__":
    main()
