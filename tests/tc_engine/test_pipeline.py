"""Task 3 验收：ArtifactStore 原子写入 + Pipeline 阶段门禁与断点恢复。"""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

from scripts.tc_engine.artifacts import (
    ARTIFACT_RUN_MANIFEST,
    ARTIFACT_TEST_CASES,
    ArtifactStore,
)
from scripts.tc_engine.models import RunManifest
from scripts.tc_engine.pipeline import (
    STAGES,
    Pipeline,
    StageOrderError,
)


# ---------------------------------------------------------------------------
# 助手
# ---------------------------------------------------------------------------
def make_store(tmp_path: Path) -> ArtifactStore:
    return ArtifactStore(tmp_path / "REQ-001")


def make_pipeline(store: ArtifactStore, handlers: dict) -> Pipeline:
    return Pipeline(store, handlers)


def passed_handler(artifact: str = "out.json"):
    def _h(store: ArtifactStore, manifest: RunManifest) -> list[str]:
        store.write_json(artifact, {"ok": True})
        return [artifact]
    return _h


# ---------------------------------------------------------------------------
# 验收 1：前一阶段失败 -> 后一阶段不能启动
# ---------------------------------------------------------------------------
def test_stage_gating_blocks_after_failure(tmp_path: Path) -> None:
    store = make_store(tmp_path)

    def fail_handler(store: ArtifactStore, manifest: RunManifest) -> list[str]:
        raise RuntimeError("模拟阶段失败")

    pipeline = make_pipeline(
        store,
        {
            "requirement_ir": fail_handler,
            "candidate_generation": passed_handler(),
        },
    )
    # 第一阶段失败
    with pytest.raises(RuntimeError, match="模拟阶段失败"):
        pipeline.run("REQ-001")
    mf = store.load_manifest()
    assert mf.stages["requirement_ir"].status == "failed"
    assert mf.stages["requirement_ir"].error is not None

    # 第二阶段不能启动（门禁）
    with pytest.raises(StageOrderError):
        pipeline.run("REQ-001")


# ---------------------------------------------------------------------------
# 验收 2：中断后从最后成功阶段恢复（已 passed 的阶段跳过）
# ---------------------------------------------------------------------------
def test_resume_skips_passed_stages(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    call_log: list[str] = []

    def log(name: str):
        def _h(store: ArtifactStore, manifest: RunManifest) -> list[str]:
            call_log.append(name)
            return []
        return _h

    pipeline = make_pipeline(
        store,
        {
            "requirement_ir": log("ir"),
            "candidate_generation": log("gen"),
            "deduplication": log("dedup"),
            "coverage_audit": log("audit"),
            "gap_filling": log("gap"),
            "quality_gate": log("quality"),
            "export": log("export"),
        },
    )

    # 第一次只跑到 candidate_generation
    pipeline.run("REQ-001", until="candidate_generation")
    assert call_log == ["ir", "gen"]

    # 第二次完整跑：ir 和 gen 已 passed，应跳过，从 deduplication 继续
    pipeline.run("REQ-001")
    assert call_log == ["ir", "gen", "dedup", "audit", "gap", "quality", "export"]
    assert Pipeline.is_complete(store.load_manifest())


def test_resume_after_interruption_at_running(tmp_path: Path) -> None:
    """模拟某阶段卡在 running（进程被杀），恢复时应重跑该阶段。"""
    store = make_store(tmp_path)
    # 手工造一个 ir 通过、gen 卡 running 的 manifest
    mf = store.create_manifest("REQ-001", {})
    store.mark_stage_passed(mf, "requirement_ir", [])
    store.mark_stage_running(mf, "candidate_generation")

    ran: list[str] = []
    pipeline = make_pipeline(
        store,
        {
            "requirement_ir": passed_handler(),
            "candidate_generation": lambda s, m: ran.append("gen") or [],
            "deduplication": lambda s, m: ran.append("dedup") or [],
            "coverage_audit": lambda s, m: ran.append("audit") or [],
            "gap_filling": lambda s, m: ran.append("gap") or [],
            "quality_gate": lambda s, m: ran.append("q") or [],
            "export": lambda s, m: ran.append("ex") or [],
        },
    )
    pipeline.run("REQ-001")
    # ir 已 passed 跳过；gen 重跑；后续继续
    assert ran == ["gen", "dedup", "audit", "gap", "q", "ex"]
    assert store.load_manifest().stages["candidate_generation"].status == "passed"


# ---------------------------------------------------------------------------
# 验收 3：原子写入，无半写入 JSON
# ---------------------------------------------------------------------------
def test_atomic_write_no_tmp_leftover(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    store.write_json("data.json", {"a": 1})
    assert store.path("data.json").exists()
    # 不应残留 .tmp 文件
    assert not store.path("data.json.tmp").exists()
    assert store.read_json("data.json") == {"a": 1}


def test_atomic_write_target_unchanged_on_replace_failure(tmp_path: Path) -> None:
    """若 os.replace 失败，目标文件应保持旧内容，不被半写入覆盖。"""
    store = make_store(tmp_path)
    store.write_json("data.json", {"version": "old"})

    real_replace = os.replace

    def boom(src, dst):  # noqa: ANN001
        raise OSError("模拟替换失败")

    os.replace = boom  # type: ignore[assignment]
    try:
        with pytest.raises(OSError):
            store.write_json("data.json", {"version": "new"})
    finally:
        os.replace = real_replace  # type: ignore[assignment]

    # 目标文件仍是旧内容（未被半写入）
    assert store.read_json("data.json") == {"version": "old"}


def test_manifest_persisted_after_each_stage(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    pipeline = make_pipeline(
        store,
        {stage: passed_handler(f"{stage}.json") for stage in STAGES},
    )
    pipeline.run("REQ-001")
    mf = store.load_manifest()
    for stage in STAGES:
        assert mf.stages[stage].status == "passed"
        assert mf.stages[stage].started_at is not None
        assert mf.stages[stage].finished_at is not None


def test_until_stops_early(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    ran: list[str] = []
    pipeline = make_pipeline(
        store,
        {stage: (lambda s, m, name=stage: ran.append(name) or []) for stage in STAGES},
    )
    pipeline.run("REQ-001", until="test-cases")  # 别名 -> quality_gate
    assert ran == [
        "requirement_ir",
        "candidate_generation",
        "deduplication",
        "coverage_audit",
        "gap_filling",
        "quality_gate",
    ]
    # export 不应执行
    assert "export" not in ran


def test_force_from_reruns_stage(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    ir_calls: list[int] = []

    def ir_handler(s, m):
        ir_calls.append(len(ir_calls))
        return []

    pipeline = make_pipeline(
        store,
        {stage: (lambda s, m: []) for stage in STAGES},
    )
    pipeline.handlers["requirement_ir"] = ir_handler
    pipeline.run("REQ-001")
    assert len(ir_calls) == 1

    # 第二次强制从 requirement_ir 重跑
    pipeline.run("REQ-001", force_from="requirement_ir")
    assert len(ir_calls) == 2


def test_run_manifest_roundtrip(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    mf = store.create_manifest("REQ-001", {"prd.docx": "sha256:abc"})
    assert mf.input_hashes == {"prd.docx": "sha256:abc"}
    loaded = store.load_manifest()
    assert loaded is not None
    assert loaded.run_id == mf.run_id
    assert loaded.requirement_id == "REQ-001"
