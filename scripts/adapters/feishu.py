"""Reuse the existing Feishu extractor behind the common source interface."""

from .base import FetchResult


class FeishuSource:
    def fetch(self, url_or_path, dest_dir):
        from scripts.extractors.feishu import extract_feishu_document

        result = extract_feishu_document(url_or_path, str(dest_dir), artifact_type="prd")
        if not result.get("success"):
            return FetchResult(False, error_code=result.get("error_code", "DOC_EXTRACT"),
                               error_message=result.get("error_message") or result.get("message"),
                               suggestion=result.get("suggestion"))
        extracted = dest_dir / "extracted"
        markdown = extracted / "prd.md"
        if not markdown.is_file():
            return FetchResult(False, error_code="DOC_EXTRACT", error_message="飞书提取未产出 prd.md")
        images = sorted(p for p in (extracted / "images").rglob("*") if p.is_file())
        return FetchResult(True, result.get("title", ""), markdown.read_text(encoding="utf-8"), images,
                           suggestion=result.get("warning"))
