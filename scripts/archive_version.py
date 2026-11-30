"""Archive a local version and retain its generation evidence."""

import argparse
from datetime import date, datetime, timezone
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

try:
    from .update_state import write_state
except ImportError:
    from update_state import write_state


def archive(requirement: Path, *, label="ai", baseline: Path | None = None) -> Path:
    versions = requirement / "output" / "versions"
    versions.mkdir(parents=True, exist_ok=True)
    published = requirement / "output" / "current" / "test-cases"
    if baseline is not None and not baseline.is_file():
        raise ValueError("基线文件不存在")
    if baseline is None and not any(published.glob("*")):
        raise ValueError("没有可归档的正式用例，请先导出")
    lock = versions / ".archive.lock"
    lock.mkdir()
    try:
        today = date.today().isoformat()
        used = [int(p.name.rsplit("-", 1)[-1]) for p in versions.glob(f"{today}-*")
                if p.name.rsplit("-", 1)[-1].isdigit()]
        destination = versions / f"{today}-{max(used, default=0) + 1}"
        with TemporaryDirectory(dir=versions) as work:
            staged = Path(work) / "version"
            cases = staged / "test-cases"
            cases.mkdir(parents=True)
            if baseline is not None:
                shutil.copy2(baseline, cases / baseline.name)
            else:
                for item in published.iterdir():
                    if item.is_file() and not item.is_symlink() and not item.name.startswith("draft-"):
                        shutil.copy2(item, cases / item.name)
            if not any(cases.iterdir()):
                raise ValueError("目录中没有正式用例")
            write_state(staged / "version-meta.json", {
                "version": destination.name, "label": label,
                "archived_at": datetime.now(timezone.utc).isoformat(),
                "files": sorted(item.name for item in cases.iterdir()),
            })
            staged.rename(destination)
        return destination
    finally:
        lock.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requirement", type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--label", default="ai")
    args = parser.parse_args()
    try:
        print(archive(args.requirement, label=args.label, baseline=args.baseline))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"归档失败：{exc}\n")


if __name__ == "__main__":
    main()
