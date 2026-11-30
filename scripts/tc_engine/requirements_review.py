"""Produce review checklists and recall local knowledge for the active requirement."""

from pathlib import Path
import re

import yaml


def recall_knowledge(root: Path, text: str) -> tuple[dict, list]:
    index = root / "_index.yaml"
    raw = yaml.safe_load(index.read_text(encoding="utf-8")) if index.is_file() else {}
    modules = (raw or {}).get("modules", {})
    if isinstance(modules, list):
        modules = {m["name"]: m for m in modules}
    selections = {}
    possible = []
    queue = []
    text = text.casefold()
    root = root.resolve()
    for name, module in modules.items():
        matches = [str(key) for key in module.get("keywords", []) if str(key).casefold() in text]
        if not matches:
            possible.append(name)
            continue
        for path in (module.get("file"), module.get("state_machine"), *module.get("state_machines", [])):
            if path:
                queue.append((str(path), 0, matches))
    matched_words = {str(word) for module in modules.values() for word in module.get("keywords", [])
                     if str(word).casefold() in text}
    for path in sorted((root / "extraction-reports").glob("*-feedback.md")):
        if path.resolve().is_relative_to(root):
            content = path.read_text(encoding="utf-8").casefold()
            matches = sorted(word for word in matched_words if word.casefold() in content)
            if matches:
                queue.append((path.relative_to(root).as_posix(), 0, matches))
    while queue:
        name, depth, keywords = queue.pop(0)
        relative = name.removeprefix("knowledge/")
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or path in selections:
            continue
        if not path.is_file() and depth:
            path = next((candidate for candidate in sorted(root.rglob(f"{Path(relative).name}.md"))
                         if candidate.resolve().is_relative_to(root)), path)
        if not path.is_file() or path in selections:
            continue
        content = path.read_text(encoding="utf-8")
        if re.search(r"(?im)^status:\s*deprecated\s*$", content):
            continue
        selections[path] = {
            "path": path.relative_to(root).as_posix(),
            "keywords": keywords,
            "excerpt": content[:6000],
        }
        if depth < 2:
            for link in re.findall(r"\[\[([^|#\]]+)(?:[|#][^\]]*)?\]\]", content):
                queue.append((link, depth + 1, keywords))
    return {v["path"]: v for v in selections.values()}, possible


def review_prd(ir):
    """Deterministic evidence checks. Human/model review supplies semantic judgments."""
    rules = [r for r in ir.business_rules if not r.is_inference]
    normalized = [" ".join(r.description.casefold().split()) for r in rules]
    dims = {
        "完整性": (25, sum(map(bool, [ir.operations or rules, rules, ir.fields,
                                     ir.ui_elements or ir.interfaces, ir.risks or ir.ambiguities])) / 5),
        "一致性": (20, int(not ir.ambiguities)),
        "可测试性": (25, sum(bool(r.description.strip()) and not re.search(r"适当|尽量|合理范围$", r.description)
                             for r in rules) / len(rules) if rules else 0),
        "追溯性": (15, sum(bool(r.source_refs) for r in rules) / len(rules) if rules else 0),
        "无冗余": (15, len(set(normalized)) / len(rules) if rules else 0),
    }
    score = round(sum(weight * ratio for weight, ratio in dims.values()), 1)
    blocking = [a.description for a in ir.ambiguities if a.kind == "blocking"]
    lines = ["# S3 需求评审", "", "| 维度 | 得分 | 满分 |", "|---|---:|---:|"]
    lines.extend(f"| {name} | {weight * ratio:.1f} | {weight} |" for name, (weight, ratio) in dims.items())
    lines.extend(["", f"初筛评分 {score}/100。需复核终态行为、导出打印、状态回退、异常中断及组合条件。",
                  "", "## 问题与证据"])
    lines.extend(f"- {a.description}（{', '.join(a.conflicting_sources) or '待定位原文'}）" for a in ir.ambiguities)
    if not rules:
        lines.append("- 尚未提取有证据的业务规则。")
    lines.extend(["", "## 知识库发现"])
    lines.extend(f"- {ref.path}：{ref.rule_summary}" for ref in ir.knowledge_refs)
    lines.extend(["", "## 结论", "请用户确认并补充问题。" if score < 70 or blocking else "初筛通过，可进入范围确认。"])
    return score, blocking, "\n".join(lines) + "\n"
