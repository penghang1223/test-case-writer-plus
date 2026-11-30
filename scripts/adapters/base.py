from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol


@dataclass
class FetchResult:
    success: bool
    title: str = ""
    markdown: str = ""
    images: list[Path] = field(default_factory=list)
    error_code: str | None = None
    error_message: str | None = None
    suggestion: str | None = None


class DocumentSource(Protocol):
    def fetch(self, url_or_path: str, dest_dir: Path) -> FetchResult: ...


class DocumentSink(Protocol):
    def upload_markdown(self, content: str, name: str, folder: str | None) -> str: ...
    def upload_file(self, path: Path, folder: str | None) -> str: ...
