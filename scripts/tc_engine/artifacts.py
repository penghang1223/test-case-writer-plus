"""Artifact Store（Task 3）。

负责每个需求工作区 ``requirements/REQ-XXX/extracted/`` 下产物的读写：

    requirement-ir.json
    evidence-index.json
    run-manifest.json
    candidate-cases.json
    coverage-ledger.json
    coverage-gaps.json
    test-cases.json

关键纪律：
    - 写文件采用临时文件 + ``os.replace`` 原子替换，避免半写入 JSON。
    - 运行清单（RunManifest）持久化每一步状态，支持断点恢复。
    - 前一阶段失败时后一阶段不能开始（由 pipeline 强制）。
"""

from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pydantic import BaseModel

from scripts.tc_engine.models import RunManifest, StageRecord

# ---------------------------------------------------------------------------
# extracted/ 目录下的标准产物文件名
# ---------------------------------------------------------------------------
ARTIFACT_REQUIREMENT_IR = "requirement-ir.json"
ARTIFACT_EVIDENCE_INDEX = "evidence-index.json"
ARTIFACT_RUN_MANIFEST = "run-manifest.json"
ARTIFACT_CANDIDATE_CASES = "candidate-cases.json"
ARTIFACT_COVERAGE_LEDGER = "coverage-ledger.json"
ARTIFACT_COVERAGE_GAPS = "coverage-gaps.json"
ARTIFACT_TEST_CASES = "test-cases.json"

PIPELINE_VERSION = "1.0.0"


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _atomic_write_text(path: Path, text: str) -> None:
    """原子写文本：先写临时文件，再 ``os.replace`` 替换。

    ``os.replace`` 在 POSIX 上是原子的；即使进程在写临时文件时崩溃，
    目标文件也只可能是旧版本或新版本，不会出现半写入状态。
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def _atomic_read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ArtifactStore:
    """单一需求工作区的产物仓库。"""

    def __init__(self, requirement_dir: str | Path) -> None:
        self.requirement_dir = Path(requirement_dir).resolve()
        self.extracted_dir = self.requirement_dir / "extracted"

    # ------------------------------------------------------------------
    # 路径
    # ------------------------------------------------------------------
    def path(self, name: str) -> Path:
        return self.extracted_dir / name

    def exists(self, name: str) -> bool:
        return self.path(name).exists()

    # ------------------------------------------------------------------
    # 原子读写
    # ------------------------------------------------------------------
    def write_json(self, name: str, data: Any) -> Path:
        text = json.dumps(data, ensure_ascii=False, indent=2, default=str) + "\n"
        path = self.path(name)
        _atomic_write_text(path, text)
        return path

    def read_json(self, name: str) -> Any:
        return json.loads(_atomic_read_text(self.path(name)))

    def write_model(self, name: str, model: BaseModel) -> Path:
        text = model.model_dump_json(indent=2) + "\n"
        path = self.path(name)
        _atomic_write_text(path, text)
        return path

    def read_model(self, name: str, model_cls: type[BaseModel]) -> BaseModel:
        return model_cls.model_validate_json(_atomic_read_text(self.path(name)))

    # ------------------------------------------------------------------
    # 运行清单
    # ------------------------------------------------------------------
    def manifest_path(self) -> Path:
        return self.path(ARTIFACT_RUN_MANIFEST)

    def create_manifest(self, requirement_id: str, input_hashes: dict[str, str] | None = None) -> RunManifest:
        mf = RunManifest(
            run_id=f"run-{uuid.uuid4().hex[:12]}",
            requirement_id=requirement_id,
            input_hashes=input_hashes or {},
            pipeline_version=PIPELINE_VERSION,
            current_stage="",
            stages={},
            schema_version="1.0.0",
        )
        self.save_manifest(mf)
        return mf

    def load_manifest(self) -> RunManifest | None:
        if not self.exists(ARTIFACT_RUN_MANIFEST):
            return None
        return self.read_model(ARTIFACT_RUN_MANIFEST, RunManifest)

    def load_manifest_or_create(
        self, requirement_id: str, input_hashes: dict[str, str] | None = None
    ) -> RunManifest:
        mf = self.load_manifest()
        if mf is None:
            mf = self.create_manifest(requirement_id, input_hashes)
        return mf

    def save_manifest(self, manifest: RunManifest) -> Path:
        return self.write_model(ARTIFACT_RUN_MANIFEST, manifest)

    # ------------------------------------------------------------------
    # 阶段记录助手
    # ------------------------------------------------------------------
    def mark_stage_running(self, manifest: RunManifest, stage: str) -> None:
        rec = manifest.stages.setdefault(stage, StageRecord())
        rec.status = "running"
        rec.started_at = _utc_now_iso()
        rec.error = None
        manifest.current_stage = stage
        self.save_manifest(manifest)

    def mark_stage_passed(self, manifest: RunManifest, stage: str, artifacts: list[str]) -> None:
        rec = manifest.stages.setdefault(stage, StageRecord())
        rec.status = "passed"
        rec.finished_at = _utc_now_iso()
        rec.artifacts = list(artifacts)
        rec.error = None
        manifest.current_stage = stage
        self.save_manifest(manifest)

    def mark_stage_failed(self, manifest: RunManifest, stage: str, error: str) -> None:
        rec = manifest.stages.setdefault(stage, StageRecord())
        rec.status = "failed"
        rec.finished_at = _utc_now_iso()
        rec.error = error
        manifest.current_stage = stage
        self.save_manifest(manifest)


__all__ = [
    "ArtifactStore",
    "ARTIFACT_REQUIREMENT_IR",
    "ARTIFACT_EVIDENCE_INDEX",
    "ARTIFACT_RUN_MANIFEST",
    "ARTIFACT_CANDIDATE_CASES",
    "ARTIFACT_COVERAGE_LEDGER",
    "ARTIFACT_COVERAGE_GAPS",
    "ARTIFACT_TEST_CASES",
    "PIPELINE_VERSION",
]
