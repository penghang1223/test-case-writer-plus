"""Check local Markdown links in project documentation."""

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXCLUDED = {"requirements", "input", "knowledge", "raw-knowledge", "tmp", "node_modules"}
LINK = re.compile(r"\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|((?:[^\s()]+|\([^()\n]*\))+))")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def broken_links(root):
    for path in sorted(root.rglob("*.md")):
        if any(part in EXCLUDED or part.startswith(".") for part in path.relative_to(root).parts):
            continue
        fence = None
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            marker = FENCE.match(line)
            if marker:
                run = marker[1]
                if fence is None:
                    fence = run
                elif run[0] == fence[0] and len(run) >= len(fence):
                    fence = None
                continue
            if fence:
                continue
            for match in LINK.finditer(line):
                raw = match[1] or match[2]
                parsed = urlsplit(raw)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = unquote(parsed.path)
                if not (path.parent / target).exists():
                    yield path.relative_to(root), number, raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("."))
    root = parser.parse_args().root
    if not root.is_dir():
        parser.error("root must be a directory")
    missing = list(broken_links(root))
    for path, number, target in missing:
        print(f"{path}:{number} -> {target}")
    print(f"broken links: {len(missing)}")
    return int(bool(missing))


if __name__ == "__main__":
    raise SystemExit(main())
