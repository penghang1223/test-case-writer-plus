"""Create a requirement workspace without changing existing requirements."""

import argparse
from pathlib import Path
import re

try:
    from .config import output_root
    from .update_state import new_state, write_state
except ImportError:
    from config import output_root
    from update_state import new_state, write_state


def initialize(root: Path, title: str, channel: str) -> Path:
    name = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "-", title).strip(" .")
    if not name:
        raise ValueError("需求标题不能为空")
    root.mkdir(parents=True, exist_ok=True)
    lock = root / ".requirement-init.lock"
    lock.mkdir()
    try:
        indices = [int(m[1]) for p in root.iterdir() if (m := re.match(r"REQ-(\d+)-", p.name))]
        number = max(indices, default=0) + 1
        path = root / f"REQ-{number:03d}-{name}"
        path.mkdir()
        for folder in ("input/prd", "input/prototype", "input/tech-design", "artifacts", "extracted",
                       "output/current/test-cases", "output/versions"):
            (path / folder).mkdir(parents=True)
        write_state(path / "state.json", new_state(title, channel))
        (root / ".current").write_text(path.name + "\n", encoding="utf-8")
        (root / ".next_req_id").write_text(f"{number + 1:03d}\n", encoding="utf-8")
        return path
    finally:
        lock.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title")
    parser.add_argument("channel", choices=("local", "feishu", "dingtalk"))
    parser.add_argument("--root", type=Path, default=output_root())
    args = parser.parse_args()
    try:
        print(initialize(args.root, args.title, args.channel))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"需求初始化失败：{exc}\n")


if __name__ == "__main__":
    main()
