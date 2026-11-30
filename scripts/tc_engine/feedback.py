"""Compare AI and human Markdown case lists and report edits for review."""

from collections import Counter
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from html import escape
from pathlib import Path
import re

CASE = re.compile(r"^\s*[-*]\s+(?:\*\*\[(P[0-3])\]\s*(.+?)\*\*\s*$|(TC-[\w-]+)[：:]\s*(.+))")


def normalize(value):
    value = value.replace("**", "").replace("[通过]", "✅").replace("\\+", "+")
    return re.sub(r"\s+", " ", re.sub(r"^\s*\d+\.\s*", "", value)).strip()


@dataclass
class Entry:
    parent: tuple[str, ...]
    title: str
    case_id: str | None
    body: list[str] = field(default_factory=list)


def parse(text):
    cases = []
    sections = {}
    current = None
    for line in text.splitlines():
        heading = re.match(r"^(#{1,5})\s+(.*)", line)
        if heading:
            depth = len(heading[1])
            sections = {n: section for n, section in sections.items() if n < depth}
            sections[depth] = normalize(heading[2])
            current = None
            continue
        match = CASE.match(line)
        if match:
            parent = tuple(section for level, section in sections.items() if level != 1)
            current = Entry(parent, normalize(match[2] or match[4]), match[3])
            cases.append(current)
        elif current and line.strip():
            body = normalize(line)
            case_id = re.match(r"^-\s*用例[：:]\s*(TC-[\w-]+)$", body)
            if case_id:
                current.case_id = case_id[1]
            else:
                current.body.append(body)
    return cases


def compare(ai_text, human_text):
    ai, human = parse(ai_text), parse(human_text)
    if not ai or not human:
        raise ValueError("两份 Markdown 均须包含可识别用例")
    open_indices = set(range(len(human)))
    changes = []
    matches = {}
    # Reserve exact IDs first so title similarity cannot consume them.
    ids = Counter(entry.case_id for entry in human if entry.case_id)
    ai_ids = Counter(entry.case_id for entry in ai if entry.case_id)
    index = {entry.case_id: i for i, entry in enumerate(human)
             if entry.case_id and ids[entry.case_id] == 1}
    for i, entry in enumerate(ai):
        if entry.case_id in index and ai_ids[entry.case_id] == 1:
            j = index[entry.case_id]
            matches[i] = j
            open_indices.remove(j)
    for i, entry in enumerate(ai):
        if i not in matches:
            scores = [(SequenceMatcher(None, entry.title, human[j].title).ratio(), j)
                      for j in sorted(open_indices) if entry.parent == human[j].parent]
            scores.sort(reverse=True)
            if scores and scores[0][0] >= 0.78 and (len(scores) < 2 or scores[0][0] > scores[1][0]):
                matches[i] = scores[0][1]
                open_indices.remove(matches[i])
        if i not in matches:
            changes.append(("删除", entry.title, "", "待复核删除原因"))
            continue
        other = human[matches[i]]
        category = "未变" if (entry.title, entry.body) == (other.title, other.body) else "修改"
        changes.append((category, entry.title, other.title, "" if category == "未变" else "待复核修改原因"))
    unmatched_ai = [ai[i] for i in range(len(ai)) if i not in matches]
    for j in sorted(open_indices):
        possible = any(e.parent == human[j].parent and
                       SequenceMatcher(None, e.title, human[j].title).ratio() >= 0.45 for e in unmatched_ai)
        changes.append(("新增", "", human[j].title, "疑似拆分或合并，待复核" if possible else "待复核新增原因"))
    counts = Counter(item[0] for item in changes)
    n, d, e, a, u = len(ai), counts["删除"], counts["修改"], counts["新增"], counts["未变"]
    return {"N": n, "D": d, "E": e, "A": a, "U": u, "adoption_rate": u / (n - d + a)}, changes


def write_reports(ai_path: Path, human_path: Path, out: Path):
    stats, changes = compare(ai_path.read_text(encoding="utf-8"), human_path.read_text(encoding="utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    rate = f"{stats['adoption_rate']:.1%}"
    categories = ("知识库不全", "生成质量不足", "需求理解偏差", "规则覆盖不足")
    rows = ["# S12 人工修订对比", "", "| 指标 | 计数 |", "|---|---:|"]
    rows.extend(f"| {key} | {stats[key]} |" for key in ("N", "D", "E", "A", "U"))
    rows.extend([f"| 采纳率 | {rate} |", "", "## 归因交叉表（人工确认后填写）",
                 "| 归因 | 新增 | 删除 | 修改 |", "|---|---|---|---|"])
    rows.extend(f"| {item} | 待确认 | 待确认 | 待确认 |" for item in categories)
    rows.extend(["", "## 逐条分析", "| 变化 | AI 版 | 人工版 | 归因建议 |", "|---|---|---|---|"])
    for change in changes:
        rows.append("| " + " | ".join(value.replace("|", "\\|") for value in change) + " |")
    (out / "diff-report.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    body = "".join("<tr>" + "".join(f"<td>{escape(value)}</td>" for value in item) + "</tr>" for item in changes)
    (out / "diff-report.html").write_text(
        '<!doctype html><html lang="zh"><meta charset="utf-8"><title>S12 修订对比</title>'
        f"<h1>S12 人工修订对比</h1><p>N={stats['N']} D={stats['D']} E={stats['E']} "
        f"A={stats['A']} U={stats['U']} · 采纳率 {rate}</p>"
        "<h2>逐条分析</h2><table><tr><th>变化</th><th>AI 版</th><th>人工版</th><th>归因建议</th></tr>"
        f"{body}</table></html>", encoding="utf-8")
    return stats
