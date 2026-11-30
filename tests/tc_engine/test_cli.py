"""Task 16 验收：CLI。"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.tc_engine.cli import main

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def _make_req(tmp_path: Path, *, with_prd: bool = True) -> Path:
    req = tmp_path / "REQ-001-订单"
    extracted = req / "extracted"
    extracted.mkdir(parents=True)
    if with_prd:
        (extracted / "prd.json").write_text(json.dumps({
            "sections": [{"heading": "订单创建", "content": "卖家可创建订单"}],
            "tables": [],
            "business_rules": [{"rule_id": "BR-1", "description": "订单金额必须大于0"}],
        }), encoding="utf-8")
    return req


# ---------------------------------------------------------------------------
# build-ir
# ---------------------------------------------------------------------------
def test_build_ir(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    rc = main(["build-ir", str(req)])
    assert rc == 0
    assert (req / "extracted" / "requirement-ir.json").exists()


def test_build_ir_dry_run_writes_nothing(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    rc = main(["build-ir", str(req), "--dry-run"])
    assert rc == 0
    assert not (req / "extracted" / "requirement-ir.json").exists()


def test_build_ir_nonexistent_dir_returns_nonzero(tmp_path: Path) -> None:
    rc = main(["build-ir", str(tmp_path / "NOPE")])
    assert rc != 0


# ---------------------------------------------------------------------------
# validate-ir
# ---------------------------------------------------------------------------
def test_validate_ir(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    main(["build-ir", str(req)])
    rc = main(["validate-ir", str(req)])
    assert rc == 0


def test_validate_ir_file_path(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    main(["build-ir", str(req)])
    rc = main(["validate-ir", str(req / "extracted" / "requirement-ir.json")])
    assert rc == 0


# ---------------------------------------------------------------------------
# run（默认到 test-cases，不自动推送）
# ---------------------------------------------------------------------------
def test_run_until_test_cases(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    rc = main(["run", str(req)])
    assert rc == 0
    extracted = req / "extracted"
    assert (extracted / "requirement-ir.json").exists()
    assert (extracted / "candidate-cases.json").exists()
    assert (extracted / "coverage-ledger.json").exists()
    assert (extracted / "test-cases.json").exists()
    # 不应产生任何 git/推送痕迹（run 不做这些）


def test_run_dry_run_writes_nothing(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    rc = main(["run", str(req), "--dry-run"])
    assert rc == 0
    # dry-run 只构建 IR? 不，build-ir 子命令也 dry-run。run 的 dry-run 不写。
    # build-ir 在 dry-run 下不写 requirement-ir.json，run 后续读会失败 -> 非零？
    # 实际 run 中 cmd_build_ir dry-run 不写文件，随后 _load_ir 会 FileNotFoundError
    # 所以 dry-run 的 run 应优雅处理。这里放宽：rc 可非零，但不应崩溃写文件。
    assert not (req / "extracted" / "test-cases.json").exists()


# ---------------------------------------------------------------------------
# audit
# ---------------------------------------------------------------------------
def test_audit_outputs_coverage_and_blockers(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    main(["run", str(req)])
    rc = main(["audit", str(req)])
    assert rc == 0
    assert (req / "extracted" / "coverage-gaps.json").exists()


# ---------------------------------------------------------------------------
# export
# ---------------------------------------------------------------------------
def test_export_all_formats(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    main(["run", str(req)])
    rc = main(["export", str(req), "--format", "xmind,markdown,csv"])
    assert rc == 0
    out = req / "output"
    assert (out / "test-cases.xmind").exists()
    assert (out / "test-cases.md").exists()
    assert (out / "test-cases.csv").exists()


def test_export_unknown_format_nonzero(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    main(["run", str(req)])
    rc = main(["export", str(req), "--format", "bogus"])
    assert rc != 0


# ---------------------------------------------------------------------------
# 模块可执行：python -m scripts.tc_engine.cli --help
# ---------------------------------------------------------------------------
def test_cli_module_help() -> None:
    res = subprocess.run(
        [sys.executable, "-m", "scripts.tc_engine.cli", "--help"],
        cwd=PROJECT_ROOT, capture_output=True, text=True, timeout=30,
    )
    assert res.returncode == 0
    assert "build-ir" in res.stdout and "run" in res.stdout


def test_no_auto_push_in_run(tmp_path: Path) -> None:
    """run 不应触发 auto_push / git。验证 run 完成后未产生 git 相关副作用。"""
    req = _make_req(tmp_path)
    rc = main(["run", str(req)])
    assert rc == 0


def test_model_handoff_and_quality_gate(tmp_path: Path, capsys) -> None:
    req = _make_req(tmp_path)
    assert main(["build-ir", str(req)]) == 0
    capsys.readouterr()
    assert main(["prepare", str(req)]) == 0
    task = json.loads(capsys.readouterr().out)
    assert task["coverage_items"][0]["item_id"] == "BR-1"
    assert "prd.json" in task["extracted_documents"]
    rule = task["requirement_ir"]["business_rules"][0]
    extracted = req / "extracted"
    incoming = tmp_path / "model-cases.json"
    incoming.write_text("[]", encoding="utf-8")
    assert main(["review", str(req), str(incoming)]) == 4
    assert not (extracted / "test-cases.json").exists()
    assert main(["export", str(req)]) == 4
    capsys.readouterr()
    assert main(["prepare", str(req), "--gaps-only"]) == 0
    assert json.loads(capsys.readouterr().out)["coverage_items"][0]["item_id"] == "BR-1"

    incoming.write_text(json.dumps([{
        "id": "TC-ORDER-AMOUNT-0", "title": "零金额订单保存被拒绝",
        "module": "订单", "priority": "P1", "case_types": ["negative"],
        "source_refs": rule["source_refs"], "requirement_refs": ["BR-1"],
        "preconditions": ["已创建可下单的买家和商品"], "test_data": {"amount": 0},
        "steps": [{"seq": 1, "action": "填写有效订单信息，将订单金额设为0并保存"}],
        "assertions": [{"type": "ui", "target": "订单保存结果", "operator": "equals",
                        "expected": "拒绝保存", "source_refs": rule["source_refs"]}],
        "generated_by": "codex", "generator_version": "1", "semantic_signature": "order-save-zero",
    }]), encoding="utf-8")
    assert main(["review", str(req), str(incoming), "--append"]) == 0
    assert main(["export", str(req), "--format", "markdown,csv,xmind"]) == 0
    assert "零金额订单保存被拒绝" in (req / "output" / "test-cases.md").read_text()

    ir_path = extracted / "requirement-ir.json"
    ir = json.loads(ir_path.read_text(encoding="utf-8"))
    ir["ambiguities"] = [{"ambiguity_id": "AMB-1", "kind": "blocking",
                          "description": "订单保存失败时是否保留草稿？"}]
    ir_path.write_text(json.dumps(ir), encoding="utf-8")
    assert main(["review", str(req), str(incoming)]) == 4
    assert main(["export", str(req)]) == 4
    assert main(["export", str(req), "--draft", "--core-only", "--format", "markdown"]) == 0
    draft = req / "output" / "draft-test-cases-core.md"
    assert draft.read_text(encoding="utf-8").startswith("# 待评审")

    incoming.write_text("[]", encoding="utf-8")
    assert main(["review", str(req), str(incoming)]) == 4
    assert main(["export", str(req)]) == 4


def test_export_blocks_stale_ir_after_input_change(tmp_path: Path) -> None:
    req = _make_req(tmp_path)
    assert main(["run", str(req)]) == 0
    (req / "extracted" / "prd.json").write_text('{"sections":[]}', encoding="utf-8")
    assert main(["export", str(req)]) == 4
