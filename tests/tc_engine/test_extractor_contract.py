"""Task 4 验收：统一提取器产物契约。

验证：
  - ``--artifact-type prd``         -> 固定 ``prd.md`` / ``prd.json``
  - ``--artifact-type tech-design`` -> 固定 ``tech-design.md`` / ``tech-design.json`` / ``tech-design-api.yaml``
  - 不传 ``--artifact-type``         -> 兼容旧 ``{base_name}.*``
  - 产物 ``_meta`` 保存原始文件名
  - Word 与飞书来源生成相同结构的 PRD artifact（同固定名 + 同 metadata 形状）

端到端用 ``python -m scripts.extractors.<name>`` 方式调用，避免 ``docx.py`` 与
python-docx 库同名的直接运行循环导入问题（既有问题，非本任务引入）。
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
EXTRACTORS_DIR = PROJECT_ROOT / "scripts" / "extractors"

# 通过命名空间包导入契约模块（不把 scripts/extractors/ 塞进 sys.path，
# 否则测试进程内 ``import docx`` 会被本地 docx.py 遮蔽，与 python-docx 循环导入）。
from scripts.extractors._artifact_contract import (  # noqa: E402
    add_artifact_type_arg,
    infer_mode,
    make_meta,
    resolve_output_paths,
)


# ---------------------------------------------------------------------------
# 契约 helper 单测
# ---------------------------------------------------------------------------
def test_resolve_fixed_paths_prd() -> None:
    paths = resolve_output_paths("/out", "prd", "ignored")
    assert paths["md"] == "/out/prd.md"
    assert paths["json"] == "/out/prd.json"
    assert paths["api_yaml"] is None  # prd 不产出 api yaml


def test_resolve_fixed_paths_tech_design() -> None:
    paths = resolve_output_paths("/out", "tech-design", "ignored")
    assert paths["md"] == "/out/tech-design.md"
    assert paths["json"] == "/out/tech-design.json"
    assert paths["api_yaml"] == "/out/tech-design-api.yaml"


def test_resolve_legacy_paths_without_artifact_type() -> None:
    paths = resolve_output_paths("/out", None, "订单功能PRD")
    assert paths["md"] == "/out/订单功能PRD.md"
    assert paths["json"] == "/out/订单功能PRD.json"
    assert paths["api_yaml"] == "/out/订单功能PRD-api.yaml"


def test_infer_mode() -> None:
    assert infer_mode("prd") == "prd"
    assert infer_mode("tech-design") == "tech-design"
    assert infer_mode(None) == "auto"


def test_make_meta_contains_source_file() -> None:
    meta = make_meta("订单功能PRD.docx", "prd", "prd")
    assert meta["source_file"] == "订单功能PRD.docx"
    assert meta["artifact_type"] == "prd"
    assert meta["extraction_mode"] == "prd"


def test_add_artifact_type_arg_accepts_valid() -> None:
    parser = argparse.ArgumentParser()
    add_artifact_type_arg(parser)
    args = parser.parse_args(["--artifact-type", "prd"])
    assert args.artifact_type == "prd"


def test_add_artifact_type_arg_rejects_invalid() -> None:
    parser = argparse.ArgumentParser()
    add_artifact_type_arg(parser)
    with pytest.raises(SystemExit):
        parser.parse_args(["--artifact-type", "unknown"])


def test_word_and_feishu_produce_same_prd_contract() -> None:
    """Word 与飞书来源的 PRD artifact 必须解析到相同固定名 + 相同 metadata 形状。"""
    word_paths = resolve_output_paths("/req/extracted", "prd", "anything")
    feishu_paths = resolve_output_paths("/req/extracted", "prd", "feishu")
    assert word_paths == feishu_paths  # 同固定名

    word_meta = make_meta("xxx.docx", "prd", "prd")
    feishu_meta = make_meta("https://feishu/xxx", "prd", "prd")
    assert set(word_meta) == set(feishu_meta)  # 同 metadata 字段集


# ---------------------------------------------------------------------------
# 端到端：tech_design.py（.md 输入，无需 python-docx 的 Document）
# ---------------------------------------------------------------------------
def _run_module(module: str, args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", module, *args],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_tech_design_artifact_type_tech_design(tmp_path: Path) -> None:
    md = tmp_path / "api方案.md"
    md.write_text(
        "# 订单接口\n\n"
        "## 接口定义\n"
        "POST /api/v1/orders 创建订单\n"
        "GET /api/v1/orders/{id} 查询订单\n",
        encoding="utf-8",
    )
    out = tmp_path / "out"
    res = _run_module(
        "scripts.extractors.tech_design",
        [str(md), str(out), "--artifact-type", "tech-design", "--api-schema"],
    )
    assert res.returncode == 0, f"stderr={res.stderr}\nstdout={res.stdout}"
    assert (out / "tech-design.json").exists()
    assert (out / "tech-design.md").exists()
    assert (out / "tech-design-api.yaml").exists()
    data = json.loads((out / "tech-design.json").read_text(encoding="utf-8"))
    assert data["_meta"]["artifact_type"] == "tech-design"
    assert data["_meta"]["source_file"] == "api方案.md"
    # 不应出现 base_name 命名的产物
    assert not (out / "api方案.json").exists()


def test_tech_design_legacy_compat(tmp_path: Path) -> None:
    md = tmp_path / "legacy方案.md"
    md.write_text("# 旧模式\nPOST /api/x\n", encoding="utf-8")
    out = tmp_path / "out"
    res = _run_module("scripts.extractors.tech_design", [str(md), str(out)])
    assert res.returncode == 0, f"stderr={res.stderr}"
    # 兼容模式：base_name 命名
    assert (out / "legacy方案.json").exists()
    assert not (out / "tech-design.json").exists()


# ---------------------------------------------------------------------------
# 端到端：docx.py（生成最小 .docx，需 python-docx）
# ---------------------------------------------------------------------------
def _make_minimal_docx(path: Path) -> None:
    docx = pytest.importorskip("docx")  # python-docx
    doc = docx.Document()
    doc.add_heading("订单功能 PRD", level=1)
    doc.add_paragraph("卖家在订单列表点击「创建订单」按钮，填写收件人信息后提交。")
    doc.add_paragraph("订单状态包括：待支付、已支付、已发货、已签收。")
    doc.save(str(path))


def test_docx_artifact_type_prd(tmp_path: Path) -> None:
    docx_path = tmp_path / "订单功能PRD.docx"
    _make_minimal_docx(docx_path)
    out = tmp_path / "extracted"
    res = _run_module(
        "scripts.extractors.docx",
        [str(docx_path), str(out), "--artifact-type", "prd", "--no-api-schema"],
    )
    assert res.returncode == 0, f"stderr={res.stderr}\nstdout={res.stdout}"
    assert (out / "prd.md").exists()
    assert (out / "prd.json").exists()
    data = json.loads((out / "prd.json").read_text(encoding="utf-8"))
    assert data["_meta"]["artifact_type"] == "prd"
    assert data["_meta"]["source_file"] == "订单功能PRD.docx"
    assert not (out / "订单功能PRD.json").exists()


def test_docx_legacy_compat(tmp_path: Path) -> None:
    docx_path = tmp_path / "legacy.docx"
    _make_minimal_docx(docx_path)
    out = tmp_path / "out"
    res = _run_module(
        "scripts.extractors.docx",
        [str(docx_path), str(out), "--no-api-schema"],
    )
    assert res.returncode == 0, f"stderr={res.stderr}\nstdout={res.stdout}"
    assert (out / "legacy.md").exists()
    assert (out / "legacy.json").exists()


# ---------------------------------------------------------------------------
# feishu：契约级验证（端到端需联网，跳过）
# ---------------------------------------------------------------------------
def test_feishu_main_accepts_artifact_type() -> None:
    """飞书 CLI 接受 --artifact-type（不实际联网，仅校验 argparse 不因新参数报错）。"""
    res = _run_module("scripts.extractors.feishu", ["--help"])
    assert res.returncode == 0
    assert "--artifact-type" in res.stdout
