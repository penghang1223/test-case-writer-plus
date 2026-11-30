"""Read local Markdown or Word into the standard extracted PRD artifacts."""

import subprocess
import sys
from pathlib import Path
import shutil

from scripts.adapters.base import FetchResult
from scripts.config import PROJECT_ROOT
from scripts.tc_engine.artifacts import ArtifactStore


def store_markdown(title: str, markdown: str, requirement: Path) -> FetchResult:
    store = ArtifactStore(requirement)
    store.extracted_dir.mkdir(parents=True, exist_ok=True)
    store.path("prd.md").write_text(markdown, encoding="utf-8")
    store.write_json("prd.json", {
        "metadata": {"title": title},
        "sections": [{"title": title, "content": markdown}],
    })
    return FetchResult(True, title, markdown)


class LocalSource:
    def fetch(self, url_or_path: str, dest_dir: Path) -> FetchResult:
        source = Path(url_or_path).expanduser()
        if not source.is_file():
            return FetchResult(False, error_code="DOC_NOT_FOUND", error_message="本地文档不存在")
        if source.suffix.lower() in (".md", ".txt"):
            return store_markdown(source.stem, source.read_text(encoding="utf-8"), dest_dir)
        if source.suffix.lower() != ".docx":
            return FetchResult(False, error_code="DOC_FORMAT", error_message="支持 Markdown、TXT、DOCX")
        extracted = dest_dir / "extracted"
        result = subprocess.run(
            [sys.executable, str(PROJECT_ROOT / "scripts/extractors/docx.py"), str(source),
             str(extracted), "--artifact-type", "prd"], capture_output=True, text=True,
        )
        markdown = extracted / "prd.md"
        if result.returncode and (not markdown.is_file() or "图片分析" not in result.stderr):
            return FetchResult(False, error_code="DOC_EXTRACT", error_message=result.stderr.strip())
        images = sorted(p for p in (extracted / "images").rglob("*") if p.is_file())
        return FetchResult(True, source.stem, markdown.read_text(encoding="utf-8"), images,
                           suggestion="请完成图片分析" if result.returncode else None)


class LocalSink:
    def __init__(self, output: Path):
        self.output = output

    def upload_markdown(self, content, name, folder=None):
        destination = self._destination(name, folder)
        destination.write_text(content, encoding="utf-8")
        return str(destination)

    def upload_file(self, path, folder=None):
        destination = self._destination(path.name, folder)
        if path.resolve() != destination.resolve():
            shutil.copy2(path, destination)
        return str(destination)

    def _destination(self, name, folder):
        if Path(name).name != name or name in ("", ".", ".."):
            raise ValueError("非法文件名")
        root = self.output.resolve()
        destination = (root / (folder or "") / name).resolve()
        if not destination.is_relative_to(root):
            raise ValueError("文件路径超出本地输出目录")
        destination.parent.mkdir(parents=True, exist_ok=True)
        return destination
