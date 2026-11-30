#!/usr/bin/env python3
"""Archive explicitly selected generated test cases to a configured Git remote."""

import argparse
import subprocess
import sys
from pathlib import Path

ALLOWED_SUFFIXES = {".md", ".json", ".csv", ".xlsx", ".xmind"}


def git(*args, cwd=None, check=True):
    return subprocess.run(["git", *args], cwd=cwd, check=check, capture_output=True, text=True)


def eligible_files(root: Path, requirement: Path) -> list[str]:
    if requirement.parent != root / "requirements" or not requirement.name.startswith("REQ-"):
        raise ValueError("仅支持仓库 requirements/ 下的单个 REQ 目录")
    files = []
    for folder in (requirement / "output" / "current" / "test-cases", requirement / "output"):
        if not folder.is_dir() or folder.resolve() != folder:
            continue
        for path in sorted(folder.iterdir()):
            if path.is_file() and not path.is_symlink() and path.suffix in ALLOWED_SUFFIXES:
                if folder.name == "test-cases" or path.stem.startswith("test-cases"):
                    if not path.name.startswith("draft-"):
                        files.append(path.relative_to(root).as_posix())
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requirement", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--message")
    parser.add_argument("--remote", help="显式指定发布目标 Git remote")
    args = parser.parse_args(argv)
    try:
        root = Path(git("rev-parse", "--show-toplevel").stdout.strip()).resolve()
        paths = eligible_files(root, args.requirement.resolve())
        if args.dry_run:
            print("\n".join(paths) if paths else "没有可归档的用例文件")
            return 0
        if not args.remote:
            parser.error("发布时必须指定 --remote")
        if not paths or args.remote not in git("remote", cwd=root).stdout.splitlines():
            print("没有可归档文件或未配置目标远程")
            return 0
        if git("diff", "--cached", "--name-only", cwd=root).stdout:
            raise ValueError("暂存区已有改动，请先处理现有暂存内容")
        branch = git("branch", "--show-current", cwd=root).stdout.strip()
        if not branch or branch in {"main", "master"}:
            raise ValueError("发布用例前请切换到独立分支")
        git("add", "-f", "--", *paths, cwd=root)
        if not git("diff", "--cached", "--name-only", cwd=root).stdout:
            print("没有用例内容变更")
            return 0
        git("commit", "-m", args.message or f"archive: {args.requirement.name} 测试用例", cwd=root)
        git("push", "--", args.remote, f"HEAD:refs/heads/{branch}", cwd=root)
    except (ValueError, subprocess.CalledProcessError) as exc:
        print(f"归档失败：{getattr(exc, 'stderr', None) or exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
