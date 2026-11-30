"""Check documentation, environment and an optional requirement state."""

import argparse
import json
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts.config import PROJECT_ROOT, kb_root, output_root
from scripts.stage_constants import STAGES
from scripts.tools.check_env import checks
from scripts.tools.check_links import broken_links

ENTRY_POINTS = (
    "scripts/extractors/docx.py", "scripts/extractors/feishu.py",
    "scripts/extractors/tech_design.py", "scripts/output/xmind.py",
    "scripts/output/md2excel.py", "scripts/auto_push.py", "scripts/update_state.py",
)


def state_valid(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    current = value["current_stage"]
    if not isinstance(current, int) or not 0 <= current < len(STAGES):
        return False
    if set(value["stages"]) != set(STAGES):
        return False
    unfinished = False
    bypasses = {item["stage"] for item in value["bypasses"]}
    for stage in STAGES:
        entry = value["stages"][stage]
        if entry["status"] in {"done", "skipped", "in_progress"} and unfinished and stage not in bypasses:
            return False
        if entry["status"] not in {"done", "skipped"}:
            unfinished = True
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--requirement", type=Path)
    parser.add_argument("--setup", action="store_true", help="创建缺失目录骨架")
    args = parser.parse_args()
    directories = [PROJECT_ROOT / "input" / name for name in ("prd", "tech-design", "images")]
    directories.extend((kb_root(), PROJECT_ROOT / "raw-knowledge", output_root()))
    if args.setup:
        for path in directories:
            path.mkdir(parents=True, exist_ok=True)
    links = list(broken_links(PROJECT_ROOT))
    results = {"断链": not links, "脚本入口": all((PROJECT_ROOT / p).is_file() for p in ENTRY_POINTS),
               "目录骨架": all(p.is_dir() for p in directories), **checks()}
    if args.requirement:
        try:
            results["状态机"] = state_valid(args.requirement / "state.json")
        except (OSError, ValueError, KeyError, TypeError):
            results["状态机"] = False
    print("项目健康检查")
    for name, passed in results.items():
        print(f"- {name}: {'OK' if passed else '失败'}")
    for path, number, target in links:
        print(f"  {path}:{number} -> {target}")
    if not (kb_root() / "_index.yaml").is_file():
        print("- 知识库索引未配置")
    if not (PROJECT_ROOT / ".env").is_file():
        print("- 使用默认配置，可按需复制 .env.example")
    return int(not all(results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
