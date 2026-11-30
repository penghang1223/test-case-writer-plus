"""Record human edits, measure adoption and apply individually approved knowledge."""

import argparse
import csv
from datetime import date
import hashlib
import json
from pathlib import Path
import shutil

from scripts.archive_version import archive
from scripts.config import kb_root
from scripts.tc_engine.feedback import write_reports
from scripts.update_state import update

ATTRIBUTIONS = {"知识库不全", "生成质量不足", "需求理解偏差", "规则覆盖不足"}
HISTORY_FIELDS = ("日期", "需求", "版本", "AI用例数", "人工新增", "删除", "修改", "覆盖率", "归因摘要")


def receive_feedback(requirement, human, baseline=None):
    state_file = requirement / "state.json"
    state = json.loads(state_file.read_text(encoding="utf-8"))
    if baseline is None:
        location = state["stages"]["9_uploading"].get("ai_baseline_md")
        if location:
            path = requirement / location
            if path.is_file():
                baseline = path
    if baseline is None:
        published = requirement / "output" / "current" / "test-cases"
        files = [p for p in published.glob("*.md") if "_人工修改版" not in p.stem and not p.name.startswith("draft-")]
        if len(files) == 1:
            baseline = files[0]
    if baseline is None or not baseline.is_file() or not human.is_file():
        raise ValueError("请提供实际 AI 基线和人工修订 Markdown")
    if baseline.suffix.lower() != ".md" or human.suffix.lower() != ".md":
        raise ValueError("人工修订与 AI 基线须为 Markdown")
    update(state_file, "11_downloading", "in_progress")
    snapshot = archive(requirement, baseline=baseline)
    target = requirement / "output" / "current" / "test-cases" / f"{requirement.name}_人工修改版.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    if human.resolve() != target.resolve():
        shutil.copy2(human, target)
    update(state_file, "11_downloading", "done", next_stage=12, metadata={
        "archive": snapshot.relative_to(requirement).as_posix(),
        "ai_baseline_md": (snapshot / "test-cases" / baseline.name).relative_to(requirement).as_posix(),
        "human_md": target.relative_to(requirement).as_posix(),
    })
    return snapshot, target


def record_feedback(requirement, ai, human, *, version=None):
    out = requirement / "output"
    stats = write_reports(ai, human, out)
    version = version or hashlib.sha256(ai.read_bytes() + b"\0" + human.read_bytes()).hexdigest()[:12]
    history = out / "adoption-history.csv"
    previous = None
    exists = history.is_file() and history.stat().st_size > 0
    if exists:
        with history.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        if rows:
            previous = rows[-1]
        if any(row["版本"] == version for row in rows):
            return stats
    with history.open("a", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        if not exists:
            writer.writerow(HISTORY_FIELDS)
        writer.writerow((date.today().isoformat(), requirement.name, version, stats["N"],
                         stats["A"], stats["D"], stats["E"], f"{stats['adoption_rate']:.1%}", "待人工归因"))
    if previous:
        with (out / "diff-report.md").open("a", encoding="utf-8") as stream:
            stream.write(f"\n## 与上次对比\n\n- 上次覆盖率 {previous['覆盖率']}，"
                         f"本次 {stats['adoption_rate']:.1%}。\n")
    return stats


def apply_knowledge(requirement, candidates, approval, root):
    if not approval or not approval.strip():
        raise ValueError("请提供实际审批记录")
    payload = json.loads(candidates.read_text(encoding="utf-8"))
    if not isinstance(payload, list) or not payload or not all(isinstance(item, dict) for item in payload):
        raise ValueError("回灌清单必须为非空 JSON 数组")
    approved = [item for item in payload if item.get("approved") is True]
    if not approved:
        raise ValueError("需要逐条标记已批准的知识")
    for item in approved:
        if item.get("attribution") not in ATTRIBUTIONS or not item.get("rule") or not item.get("evidence"):
            raise ValueError("每条知识须包含归因、可复用规则及原文证据")
    target = root / "extraction-reports"
    evidence_key = hashlib.sha256(candidates.read_bytes()).hexdigest()[:12]
    path = target / f"{requirement.name}-{evidence_key}-feedback.md"
    state = requirement / "state.json"
    update(state, "13_updating_kb", "in_progress")
    target.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        lines = ["---", "type: analysis", "module: feedback", "status: active",
                 f"updated_at: {date.today().isoformat()}", "---", "",
                 f"# {requirement.name} 已审核知识", "", f"审批记录：{approval}"]
        for item in approved:
            lines.extend(["", f"## {item['attribution']}", str(item["rule"]), "", f"来源：{item['evidence']}"])
        with path.open("x", encoding="utf-8") as stream:
            stream.write("\n".join(lines) + "\n")
    update(state, "13_updating_kb", "done", approval=approval, metadata={"knowledge_report": str(path)})
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    diff = sub.add_parser("diff", help="比较 AI 与人工 Markdown")
    diff.add_argument("requirement", type=Path)
    diff.add_argument("baseline", type=Path)
    diff.add_argument("human", type=Path)
    diff.add_argument("--version")
    receive = sub.add_parser("receive", help="归档 AI 基线并接收人工修订")
    receive.add_argument("requirement", type=Path)
    receive.add_argument("human", type=Path)
    receive.add_argument("--baseline", type=Path)
    apply = sub.add_parser("apply", help="写入已批准的知识")
    apply.add_argument("requirement", type=Path)
    apply.add_argument("candidates", type=Path)
    apply.add_argument("--approval", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "receive":
            snapshot, target = receive_feedback(args.requirement, args.human, args.baseline)
            print(f"基线 {snapshot} · 人工版 {target}")
        elif args.command == "diff":
            result = record_feedback(args.requirement, args.baseline, args.human, version=args.version)
            if (args.requirement / "state.json").is_file():
                update(args.requirement / "state.json", "12_analyzing_diff", "done",
                       metadata={"adoption_rate": result["adoption_rate"], "report": "output/diff-report.md"})
            print(json.dumps(result, ensure_ascii=False))
        else:
            if not args.approval.strip():
                raise ValueError("请提供实际审批记录")
            print(apply_knowledge(args.requirement, args.candidates, args.approval, kb_root()))
    except (ValueError, OSError, TypeError, KeyError) as exc:
        parser.exit(1, f"反馈处理失败：{exc}\n")


if __name__ == "__main__":
    main()
