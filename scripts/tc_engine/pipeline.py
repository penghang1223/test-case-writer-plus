"""Pipeline 执行框架（Task 3）。

作为执行顺序的协调器，集中管理阶段状态：

    requirement_ir -> candidate_generation -> deduplication
    -> coverage_audit -> gap_filling -> quality_gate -> export

硬性纪律（Task 3 验收）：
    1. 前一阶段失败时后一阶段不能开始。
    2. 中断后可以从最后成功阶段恢复（已 passed 的阶段跳过）。
    3. 所有产物写文件由 ArtifactStore 原子完成。

本模块只提供阶段编排与门禁；各阶段的具体实现由后续 Task 注入 ``handlers``。
"""

from __future__ import annotations

from typing import Callable

from scripts.tc_engine.artifacts import ArtifactStore
from scripts.tc_engine.models import RunManifest

# ---------------------------------------------------------------------------
# 阶段序列（唯一真源）
# ---------------------------------------------------------------------------
STAGES: list[str] = [
    "requirement_ir",
    "candidate_generation",
    "deduplication",
    "coverage_audit",
    "gap_filling",
    "quality_gate",
    "export",
]

STAGE_INDEX: dict[str, int] = {name: i for i, name in enumerate(STAGES)}

# 友好别名：CLI ``--until test-cases`` 等映射到实际阶段。
_UNTIL_ALIASES: dict[str, str] = {
    "ir": "requirement_ir",
    "test-cases": "quality_gate",
    "test_cases": "quality_gate",
    "audit": "coverage_audit",
    "gaps": "gap_filling",
    "export": "export",
}

# 阶段处理器：接收 store 与 manifest，返回该阶段写出的产物文件名列表。
StageHandler = Callable[[ArtifactStore, RunManifest], list[str]]


class StageOrderError(RuntimeError):
    """阶段顺序违规：前一阶段未通过时尝试启动后一阶段。"""


class StageHandlerMissing(KeyError):
    """未注册某阶段的处理器。"""


def resolve_stage(name: str) -> str:
    """把友好别名解析成实际阶段名。"""
    if name in STAGE_INDEX:
        return name
    if name in _UNTIL_ALIASES:
        return _UNTIL_ALIASES[name]
    raise ValueError(f"未知阶段或别名: {name}")


class Pipeline:
    """阶段编排器。"""

    def __init__(self, store: ArtifactStore, handlers: dict[str, StageHandler]) -> None:
        self.store = store
        self.handlers = handlers
        unknown = set(handlers) - set(STAGES)
        if unknown:
            raise ValueError(f"handlers 含未知阶段: {unknown}")

    # ------------------------------------------------------------------
    def run(
        self,
        requirement_id: str,
        input_hashes: dict[str, str] | None = None,
        until: str | None = None,
        force_from: str | None = None,
    ) -> RunManifest:
        """按顺序执行阶段，支持断点恢复与限定终点。

        Args:
            requirement_id: 需求 ID（如 REQ-001）。
            input_hashes: 输入文件哈希，写入 manifest 用于增量判断。
            until: 执行到该阶段（含）后停止；支持别名。
            force_from: 强制从该阶段起重跑（忽略其 passed 状态）；之前的阶段保持不变。
        """
        manifest = self.store.load_manifest_or_create(requirement_id, input_hashes)

        until_stage = resolve_stage(until) if until else None
        until_idx = STAGE_INDEX[until_stage] if until_stage else len(STAGES) - 1
        force_idx = STAGE_INDEX[resolve_stage(force_from)] if force_from else -1

        for idx, stage in enumerate(STAGES):
            if idx > until_idx:
                break

            rec = manifest.stages.get(stage)
            status = rec.status if rec else None
            forced = force_from is not None and idx >= force_idx

            # 断点恢复：已通过且不在强制重跑范围内 -> 跳过。
            if status == "passed" and not forced:
                continue

            # 失败阶段默认硬阻断：不自动重试，避免静默 flapping；需 force_from 显式重试。
            if status == "failed" and not forced:
                raise StageOrderError(
                    f"阶段 {stage} 之前已失败，需 force_from={stage} 显式重试后才能继续"
                )

            # running / pending / 未开始 / 被强制：先校验前置阶段已通过，再执行。
            self._ensure_previous_passed(stage, manifest)
            self._run_stage(stage, manifest)

        return manifest

    # ------------------------------------------------------------------
    def _ensure_previous_passed(self, stage: str, manifest: RunManifest) -> None:
        idx = STAGE_INDEX[stage]
        if idx == 0:
            return
        prev = STAGES[idx - 1]
        prev_rec = manifest.stages.get(prev)
        if prev_rec is None or prev_rec.status != "passed":
            raise StageOrderError(
                f"阶段 {stage} 不能启动：前置阶段 {prev} 状态为 "
                f"{prev_rec.status if prev_rec else '未开始'}"
            )

    # ------------------------------------------------------------------
    def _run_stage(self, stage: str, manifest: RunManifest) -> None:
        handler = self.handlers.get(stage)
        if handler is None:
            raise StageHandlerMissing(stage)
        self.store.mark_stage_running(manifest, stage)
        try:
            artifacts = handler(self.store, manifest)
        except Exception as exc:  # noqa: BLE001 - 任意阶段失败都记录到 manifest
            self.store.mark_stage_failed(manifest, stage, f"{type(exc).__name__}: {exc}")
            raise
        self.store.mark_stage_passed(manifest, stage, artifacts or [])

    # ------------------------------------------------------------------
    @staticmethod
    def last_passed_stage(manifest: RunManifest) -> str | None:
        """返回最后通过的阶段名，用于断点恢复定位。"""
        last = None
        for stage in STAGES:
            rec = manifest.stages.get(stage)
            if rec and rec.status == "passed":
                last = stage
            else:
                break
        return last

    @staticmethod
    def is_complete(manifest: RunManifest) -> bool:
        """所有阶段是否均已通过。"""
        return all(
            manifest.stages.get(s) and manifest.stages[s].status == "passed"
            for s in STAGES
        )


__all__ = [
    "STAGES",
    "STAGE_INDEX",
    "StageHandler",
    "StageOrderError",
    "StageHandlerMissing",
    "Pipeline",
    "resolve_stage",
]
