"""Preserve a baseline and reopen generation for a new version."""

import argparse
from pathlib import Path

try:
    from .archive_version import archive
    from .update_state import update
except ImportError:
    from archive_version import archive
    from update_state import update


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requirement", type=Path)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    try:
        state = args.requirement / "state.json"
        if not state.is_file():
            raise ValueError("需求缺少 state.json")
        snapshot = archive(args.requirement, baseline=args.baseline)
        update(state, "1_parsing", "pending", metadata={"prior_version": snapshot.name})
        print(snapshot)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"重新生成准备失败：{exc}\n")


if __name__ == "__main__":
    main()
