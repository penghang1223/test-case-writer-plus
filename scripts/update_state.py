"""Persist an ordered, resumable S0–S13 workflow."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

try:
    from .stage_constants import APPROVAL_STAGES, STAGES
except ImportError:
    from stage_constants import APPROVAL_STAGES, STAGES

COMPLETE = {"done", "skipped"}
STATUSES = {"pending", "in_progress", "done", "skipped", "failed"}
DEFAULT_CONFIG = {
    "input_supplement": [], "output_formats": ["md", "xmind"], "upload_target": "default",
    "test_dimensions": ["functional", "error", "boundary"], "case_format": "testpoint",
    "title_version": None, "test_scope": ["all"], "test_granularity": "ui_only",
}


def write_state(path, value):
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        except BaseException:
            stream.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def new_state(title, channel):
    return {
        "title": title, "channel": channel, "current_stage": 0, "plan_config": DEFAULT_CONFIG.copy(),
        "stages": {stage: {"status": "pending"} for stage in STAGES}, "bypasses": [],
    }


def update(path, stage, status, *, next_stage=None, approval=None, reason=None, metadata=None):
    if stage not in STAGES or status not in STATUSES:
        raise ValueError("未知的阶段或状态")
    idx = STAGES.index(stage)
    state = json.loads(path.read_text(encoding="utf-8"))
    if idx > state["current_stage"] + 1 and not reason:
        raise ValueError("不可跳过当前阶段")
    if status in COMPLETE | {"in_progress"} and not reason:
        if any(state["stages"][previous]["status"] not in COMPLETE for previous in STAGES[:idx]):
            raise ValueError("前序阶段尚未完成")
    if idx in APPROVAL_STAGES and status == "done" and not (approval and approval.strip()):
        raise ValueError("请提供实际人工确认记录")
    if next_stage is not None and (not 0 <= next_stage < len(STAGES) or next_stage > idx + 1):
        raise ValueError("下一阶段只能顺延一位或回退")
    if next_stage == idx + 1 and status not in COMPLETE:
        raise ValueError("状态完成后才可进入下一阶段")
    metadata = dict(metadata or {})
    proposed = metadata.pop("plan_config", None)
    if proposed is not None:
        if idx != 4 or status != "done" or set(proposed) - DEFAULT_CONFIG.keys():
            raise ValueError("流程配置只能在 S4 工序确认时写入")
        config = {**state["plan_config"], **proposed}
        if (config["case_format"] not in ("testpoint", "fullcase")
                or config["test_granularity"] not in ("ui_only", "ui_with_api_note", "both")
                or not config["test_scope"] or not config["output_formats"]):
            raise ValueError("流程配置中的格式、范围或粒度不合法")
        state["plan_config"] = config
    now = datetime.now(timezone.utc).isoformat()
    if reason:
        state["bypasses"].append({"stage": stage, "status": status, "reason": reason, "at": now})
    record = {**state["stages"][stage], **metadata, "status": status, "updated_at": now}
    if idx in APPROVAL_STAGES:
        record["human_intervention"] = bool(approval and status == "done")
        record["approval"] = approval if status == "done" else None
    state["stages"][stage] = record
    if status in {"pending", "failed", "in_progress"} or (next_stage is not None and next_stage < idx):
        boundary = idx if next_stage is None or next_stage >= idx else next_stage - 1
        for later in STAGES[boundary + 1:]:
            if later != stage or boundary < idx:
                state["stages"][later] = {"status": "pending"}
    state["current_stage"] = idx if next_stage is None else next_stage
    write_state(path, state)
    return state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requirement", type=Path)
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("status", choices=sorted(STATUSES))
    parser.add_argument("--next-stage", type=int)
    parser.add_argument("--approval", help="用户的实际确认记录")
    parser.add_argument("--force", metavar="REASON")
    parser.add_argument("--metadata", type=Path, help="阶段产物或 plan_config 的 JSON")
    args = parser.parse_args()
    try:
        metadata = json.loads(args.metadata.read_text(encoding="utf-8")) if args.metadata else None
        value = update(args.requirement / "state.json", args.stage, args.status, next_stage=args.next_stage,
                       approval=args.approval, reason=args.force, metadata=metadata)
    except (ValueError, OSError, TypeError) as exc:
        parser.exit(1, f"状态更新失败：{exc}\n")
    print(STAGES[value["current_stage"]])


if __name__ == "__main__":
    main()
