"""Task 13 验收：图片分析真实性门禁。"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
EXTRACTORS_DIR = PROJECT_ROOT / "scripts" / "extractors"

# 命名空间导入，避免把 scripts/extractors 塞进 sys.path 污染其它测试
# （否则 test_extractor_contract 里 import docx 会被本地 docx.py 遮蔽）。
from scripts.extractors._image_gate import (  # noqa: E402
    build_pending_task_manifest,
    check_image_analysis_gate,
)


def _make_image(path: Path, size: int = 200) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + b"x" * size)
    return path


def _make_analysis(extracted: Path, images: list[dict]) -> Path:
    p = extracted / "image-analysis.json"
    p.write_text(json.dumps({"images": images}, ensure_ascii=False, indent=2), encoding="utf-8")
    return p


def _valid_entry(filename: str, *, img_type: str = "screenshot", extra: dict | None = None) -> dict:
    e = {
        "image_id": filename,
        "file": f"images/{filename}",
        "file_hash": "sha256:abc123",
        "type": img_type,
        "content_summary": "订单列表页含创建按钮与状态筛选",
        "analysis_status": "done",
    }
    if extra:
        e.update(extra)
    return e


# ---------------------------------------------------------------------------
# 基础
# ---------------------------------------------------------------------------
def test_passes_when_no_images(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    (req / "extracted").mkdir(parents=True)
    res = check_image_analysis_gate(req)
    assert res["passed"] is True
    assert res["images_found"] == 0


def test_fails_when_images_but_no_json(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    _make_image(req / "extracted" / "images" / "a.png")
    res = check_image_analysis_gate(req)
    assert res["passed"] is False
    assert res["warning"] == "IMAGE_ANALYSIS_REQUIRED"
    assert "a.png" in res["missing_ids"]


# ---------------------------------------------------------------------------
# >100 字节占位 md 仍失败
# ---------------------------------------------------------------------------
def test_placeholder_md_over_100_bytes_still_fails(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    _make_image(req / "extracted" / "images" / "a.png")
    md = req / "extracted" / "images-content.md"
    md.write_text("# 图片分析结果\n" + "| 待分析 |" * 50, encoding="utf-8")  # >100 字节占位
    assert md.stat().st_size > 100
    res = check_image_analysis_gate(req)
    assert res["passed"] is False  # md 不算通过，必须有结构化 json


# ---------------------------------------------------------------------------
# 数量不一致：54 张图只分析 53 张
# ---------------------------------------------------------------------------
def test_count_mismatch_reports_missing_id(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    extracted = req / "extracted"
    for i in range(54):
        _make_image(extracted / "images" / f"img{i:03d}.png")
    entries = [_valid_entry(f"img{i:03d}.png") for i in range(53)]  # 少一张
    _make_analysis(extracted, entries)
    res = check_image_analysis_gate(req)
    assert res["passed"] is False
    assert res["analyzed_count"] == 53
    assert len(res["missing_ids"]) == 1
    assert "img053.png" in res["missing_ids"]


# ---------------------------------------------------------------------------
# pending / 空摘要 -> 失败
# ---------------------------------------------------------------------------
def test_pending_status_fails(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    extracted = req / "extracted"
    _make_image(extracted / "images" / "a.png")
    _make_analysis(extracted, [{
        "image_id": "a.png", "file": "images/a.png", "file_hash": "h",
        "type": "screenshot", "content_summary": "x", "analysis_status": "pending",
    }])
    res = check_image_analysis_gate(req)
    assert res["passed"] is False
    assert len(res["placeholder_entries"]) == 1


def test_empty_summary_fails(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    extracted = req / "extracted"
    _make_image(extracted / "images" / "a.png")
    _make_analysis(extracted, [{
        "image_id": "a.png", "file": "images/a.png", "file_hash": "h",
        "type": "screenshot", "content_summary": "待分析", "analysis_status": "done",
    }])
    res = check_image_analysis_gate(req)
    assert res["passed"] is False


# ---------------------------------------------------------------------------
# UI 图需 ui_elements；流程图需 steps
# ---------------------------------------------------------------------------
def test_ui_image_requires_ui_elements(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    extracted = req / "extracted"
    _make_image(extracted / "images" / "a.png")
    _make_analysis(extracted, [_valid_entry("a.png", img_type="ui")])  # 无 ui_elements
    res = check_image_analysis_gate(req)
    assert res["passed"] is False
    assert any("ui_elements" in r for p in res["placeholder_entries"] for r in p["reasons"])


def test_flow_image_requires_steps(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    extracted = req / "extracted"
    _make_image(extracted / "images" / "a.png")
    _make_analysis(extracted, [_valid_entry("a.png", img_type="flow")])  # 无 steps
    res = check_image_analysis_gate(req)
    assert res["passed"] is False


# ---------------------------------------------------------------------------
# 合法 json -> 通过
# ---------------------------------------------------------------------------
def test_valid_json_passes(tmp_path: Path) -> None:
    req = tmp_path / "REQ-1"
    extracted = req / "extracted"
    _make_image(extracted / "images" / "a.png")
    _make_analysis(extracted, [
        _valid_entry("a.png", img_type="ui", extra={"ui_elements": [{"label": "创建", "type": "button"}]})
    ])
    res = check_image_analysis_gate(req)
    assert res["passed"] is True
    assert res["analyzed_count"] == 1


# ---------------------------------------------------------------------------
# 修复脚本只生成任务（pending），不生成会被判为完成的结果
# ---------------------------------------------------------------------------
def test_fix_script_generates_pending_task_not_passing(tmp_path: Path) -> None:
    req = tmp_path / "REQ-001-IMG"
    extracted = req / "extracted"
    _make_image(extracted / "images" / "a.png")
    _make_image(extracted / "images" / "b.png")

    res = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "scripts" / "fix_missing_image_analysis.py"), str(req)],
        cwd=PROJECT_ROOT, capture_output=True, text=True, timeout=60,
    )
    # 脚本应退出码 1（仍有未完成分析）
    assert res.returncode == 1, res.stdout + res.stderr
    manifest_path = extracted / "image-analysis.json"
    assert manifest_path.exists()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    # 全部条目应为 pending（任务，非结果）
    assert all(e["analysis_status"] == "pending" for e in manifest["images"])
    # 闸门仍然不通过（pending 不算完成）
    gate = check_image_analysis_gate(req)
    assert gate["passed"] is False


def test_build_pending_task_manifest_is_pending() -> None:
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        imgdir = Path(d) / "images"
        _make_image(imgdir / "x.png")
        manifest = build_pending_task_manifest(imgdir)
        assert manifest["status"] == "pending"
        assert all(e["analysis_status"] == "pending" for e in manifest["images"])
        assert all(e["file_hash"] for e in manifest["images"])
