#!/usr/bin/env python3
"""
更新文件引用次数统计
用法: python scripts/update_file_ref_counter.py <req_id> <mode> <total_cases> [loaded_files.txt]

示例:
  python scripts/update_file_ref_counter.py REQ-019 deep 342
  # 然后从 stdin 读取本次加载的文件列表

或在命令行直接指定文件列表:
  python scripts/update_file_ref_counter.py REQ-019 deep 342 --files \
    references/system/execution-engine.md \
    references/patterns/risk-patterns.md
"""

import sys
import os
import yaml
from datetime import datetime

COUNTER_PATH = "test-case-writer-skill/references/file-reference-counts.yaml"


def load_counter():
    if os.path.exists(COUNTER_PATH):
        with open(COUNTER_PATH, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    return {"meta": {}, "generations": [], "files": {}}


def save_counter(data):
    with open(COUNTER_PATH, "w", encoding="utf-8") as f:
        yaml.dump(data, f, allow_unicode=True, sort_keys=False, default_flow_style=False)


def discover_all_files():
    """发现项目中所有可引用文件"""
    files = set()

    # references/
    for root, dirs, fnames in os.walk("test-case-writer-skill/references"):
        for fname in fnames:
            if fname.endswith(".md"):
                path = os.path.join(root, fname).replace(os.sep, "/")
                files.add(path)

    # assets/
    for root, dirs, fnames in os.walk("test-case-writer-skill/assets"):
        for fname in fnames:
            if fname.endswith(".md") or fname.endswith(".xmind"):
                path = os.path.join(root, fname).replace(os.sep, "/")
                files.add(path)

    # knowledge/
    if os.path.exists("knowledge"):
        for root, dirs, fnames in os.walk("knowledge"):
            for fname in fnames:
                if fname.endswith(".md") or fname.endswith(".yaml"):
                    path = os.path.join(root, fname).replace(os.sep, "/")
                    files.add(path)

    # Top-level docs
    for fname in ["CLAUDE.md", "SKILL.md", "OPERATIONS.md", "AGENTS.md", "QUICKSTART.md"]:
        if os.path.exists(fname):
            files.add(fname)

    return sorted(files)


def update_counter(req_id, mode, total_cases, loaded_files):
    data = load_counter()
    today = datetime.now().strftime("%Y-%m-%d")

    # Update meta
    meta = data.get("meta", {})
    total_gen = meta.get("total_generations", 0) + 1
    meta["last_updated"] = today
    meta["total_generations"] = total_gen
    meta["last_requirement"] = req_id
    data["meta"] = meta

    # Add generation record
    gen = {
        "requirement": req_id,
        "date": today,
        "mode": mode,
        "total_cases": int(total_cases),
        "loaded_files": sorted(set(loaded_files)),
    }
    data.setdefault("generations", []).append(gen)

    # Ensure all discoverable files are in the counter
    all_files = discover_all_files()
    files_section = data.get("files", {})

    for f in all_files:
        if f not in files_section:
            files_section[f] = {
                "total_loads": 0,
                "load_rate": "0.0%",
                "last_loaded": None,
                "requirements": [],
            }

    # Update loaded files
    for f in loaded_files:
        if f in files_section:
            entry = files_section[f]
            entry["total_loads"] = entry.get("total_loads", 0) + 1
            entry["last_loaded"] = today
            reqs = entry.get("requirements", [])
            if req_id not in reqs:
                reqs.append(req_id)
                entry["requirements"] = reqs
            entry["load_rate"] = f"{entry['total_loads'] / total_gen * 100:.1f}%"

    data["files"] = files_section
    save_counter(data)

    # Print summary
    loaded_count = len(set(loaded_files))
    total_discovered = len(all_files)
    print(f"[{req_id}] Counter updated.")
    print(f"  Total generations: {total_gen}")
    print(f"  Files loaded this time: {loaded_count}/{total_discovered}")
    print(f"  Counter file: {COUNTER_PATH}")

    # Print never-loaded files (potential candidates for removal)
    never_loaded = [f for f, v in files_section.items() if v.get("total_loads", 0) == 0]
    if never_loaded:
        print(f"\n  Never loaded ({len(never_loaded)} files):")
        for f in never_loaded[:10]:
            print(f"    - {f}")
        if len(never_loaded) > 10:
            print(f"    ... and {len(never_loaded) - 10} more")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python update_file_ref_counter.py <req_id> <mode> <total_cases> [file1 file2 ...]")
        print("  or:  echo 'file1\\nfile2' | python update_file_ref_counter.py <req_id> <mode> <total_cases>")
        sys.exit(1)

    req_id = sys.argv[1]
    mode = sys.argv[2]
    total_cases = sys.argv[3]

    if len(sys.argv) > 4 and sys.argv[4] != "--files":
        # Read from remaining args
        loaded_files = sys.argv[4:]
    elif "--files" in sys.argv:
        idx = sys.argv.index("--files")
        loaded_files = sys.argv[idx + 1:]
    else:
        # Read from stdin
        loaded_files = [line.strip() for line in sys.stdin if line.strip()]

    update_counter(req_id, mode, total_cases, loaded_files)
