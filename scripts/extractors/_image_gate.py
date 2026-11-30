"""
图片分析真实性闸门（Task 13 强化）。

核心改变：
  - 闸门读取**结构化** ``image-analysis.json``，不再仅凭 ``images-content.md`` 字节数判定。
  - ``images-content.md`` 只作为人类展示，不参与闸门判定。
  - 每张图片必须有：image_id、file_hash、type、content_summary、analysis_status。
  - UI 图必须含 ui_elements（字段/按钮/状态）；流程图必须含 steps（步骤/分支/异常）。
  - ``pending``/``待分析``/空摘要/数量不一致/>100 字节占位 md 均判失败。
  - 返回结构化结果（含 missing_ids、placeholder_entries），供调用方阻断或修复。

返回结构兼容旧调用方（passed/images_found/message/content_md 等）。
"""

import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List

_IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp")
_PLACEHOLDER_SUMMARY = {"", "待分析", "pending", "pending analysis", "tbd", "todo", "未分析"}
_DONE_STATUS = {"done", "completed", "ok"}


def _scan_images(images_dir: Path) -> List[Path]:
    files: List[Path] = []
    if images_dir.exists():
        for ext in _IMAGE_EXTS:
            files.extend(images_dir.rglob(f"*{ext}"))
    return sorted(files)


def _file_hash(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return f"sha256:{h.hexdigest()[:16]}"


def _load_json(path: Path) -> dict | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def _validate_entry(entry: dict) -> List[str]:
    """返回该图片条目的不合格原因列表（空表示合格）。"""
    reasons: List[str] = []
    for field in ("image_id", "file_hash", "type", "content_summary", "analysis_status"):
        if not entry.get(field):
            reasons.append(f"缺字段 {field}")

    summary = str(entry.get("content_summary", "")).strip().lower()
    if summary in _PLACEHOLDER_SUMMARY:
        reasons.append(f"content_summary 为占位/空: {entry.get('content_summary')!r}")

    status = str(entry.get("analysis_status", "")).strip().lower()
    if status and status not in _DONE_STATUS:
        reasons.append(f"analysis_status 非 done: {status!r}")

    img_type = str(entry.get("type", "")).strip().lower()
    if img_type == "ui" and not entry.get("ui_elements"):
        reasons.append("UI 图缺 ui_elements（字段/按钮/状态）")
    if img_type == "flow" and not entry.get("steps"):
        reasons.append("流程图缺 steps（步骤/分支/异常）")
    return reasons


def _entry_covers(image_file: Path, entries: list[dict]) -> bool:
    """该图片文件是否被某条目覆盖（按 file 路径或 image_id 匹配）。"""
    name = image_file.name
    rel = image_file.name
    for e in entries:
        f = e.get("file") or e.get("path") or ""
        if f and (f.endswith(name) or Path(f).name == name):
            return True
        if e.get("image_id") and e.get("image_id") == name:
            return True
    return False


def check_image_analysis_gate(base_dir: Path) -> Dict[str, Any]:
    """
    检查图片分析真实性。

    Args:
        base_dir: 需求目录或 extracted 目录。

    Returns:
        含 passed/images_found/analyzed_count/missing_ids/placeholder_entries/
        message/warning/content_md/image_analysis_json 等字段的字典。
    """
    extracted_dir = base_dir if base_dir.name == "extracted" else base_dir / "extracted"
    images_dir = extracted_dir / "images"
    content_md = extracted_dir / "images-content.md"
    analysis_json = extracted_dir / "image-analysis.json"

    image_files = _scan_images(images_dir)
    images_found = len(image_files)

    result: Dict[str, Any] = {
        "passed": True,
        "images_found": images_found,
        "analyzed_count": 0,
        "analysis_exists": False,
        "missing_ids": [],
        "placeholder_entries": [],
        "message": "",
        "warning": "",
        "extracted_dir": str(extracted_dir),
        "images_dir": str(images_dir),
        "content_md": str(content_md),
        "image_analysis_json": str(analysis_json),
    }

    if images_found == 0:
        return result  # 无图片，直接通过

    # 必须有结构化 image-analysis.json；仅有 md（哪怕 >100 字节）不算通过
    analysis = _load_json(analysis_json)
    if analysis is None:
        result["passed"] = False
        result["warning"] = "IMAGE_ANALYSIS_REQUIRED"
        result["analysis_exists"] = content_md.exists() and content_md.stat().st_size > 100
        result["missing_ids"] = [f.name for f in image_files]
        result["message"] = _format_message(
            images_found, missing=result["missing_ids"],
            note="缺少结构化 image-analysis.json（images-content.md 仅供人类展示，不参与判定）",
        )
        return result

    entries = analysis.get("images", []) if isinstance(analysis, dict) else []
    valid: list[dict] = []
    placeholders: list[dict] = []
    for e in entries:
        if not isinstance(e, dict):
            continue
        reasons = _validate_entry(e)
        if reasons:
            placeholders.append({"image_id": e.get("image_id", "?"), "reasons": reasons})
        else:
            valid.append(e)

    missing = [f.name for f in image_files if not _entry_covers(f, valid)]

    result["analysis_exists"] = True
    result["analyzed_count"] = len(valid)
    result["missing_ids"] = missing
    result["placeholder_entries"] = placeholders

    if missing or placeholders or len(valid) < images_found:
        result["passed"] = False
        result["warning"] = "IMAGE_ANALYSIS_REQUIRED"
        result["message"] = _format_message(
            images_found,
            analyzed=len(valid),
            missing=missing,
            placeholders=placeholders,
        )

    return result


def _format_message(
    images_found: int,
    analyzed: int = 0,
    missing: list[str] | None = None,
    placeholders: list[dict] | None = None,
    note: str = "",
) -> str:
    lines = [
        "=" * 60,
        "【图片分析闸门阻断】IMAGE_ANALYSIS_REQUIRED",
        "=" * 60,
        f"图片总数: {images_found}",
    ]
    if analyzed is not None and (missing or placeholders):
        lines.append(f"已合格分析: {analyzed}")
    if missing:
        lines.append(f"缺失分析的图片 ({len(missing)}): {missing[:10]}{' ...' if len(missing)>10 else ''}")
    if placeholders:
        lines.append(f"占位/不合格条目 ({len(placeholders)}):")
        for p in placeholders[:10]:
            lines.append(f"  - {p['image_id']}: {'; '.join(p['reasons'])}")
    if note:
        lines.append(note)
    lines.append("修复: python scripts/fix_missing_image_analysis.py <requirements_dir>")
    lines.append("或由 Claude Code 逐张 Read 图片，生成结构化 image-analysis.json")
    lines.append("=" * 60)
    return "\n".join(lines)


def enforce_image_analysis_gate(base_dir: Path) -> Dict[str, Any]:
    """强制检查，失败时默认终止进程（SKIP_IMAGE_GATE=1 仅用于调试）。"""
    result = check_image_analysis_gate(base_dir)
    if not result["passed"]:
        print(result["message"], file=sys.stderr)
        skip = os.environ.get("SKIP_IMAGE_GATE", "").strip()
        if skip not in ("1", "true", "yes"):
            sys.exit(1)
        else:
            print("[警告] SKIP_IMAGE_GATE=1 已设置，跳过图片分析闸门（不推荐）", file=sys.stderr)
    return result


def format_image_list(images_dir: Path) -> str:
    """生成图片清单 Markdown 文本，用于修复提示词。"""
    image_files = _scan_images(images_dir)
    lines = ["## 待分析图片清单", ""]
    for i, img in enumerate(image_files, 1):
        rel_path = img.relative_to(images_dir.parent)
        size_kb = img.stat().st_size / 1024
        lines.append(f"{i}. `{rel_path}` ({size_kb:.1f} KB)")
    lines.append("")
    return "\n".join(lines)


def build_pending_task_manifest(images_dir: Path) -> dict:
    """为修复脚本生成 pending 任务清单（非通过结果）：每张图片一条 pending 条目。

    闸门会拒绝 pending 条目，因此本清单本身不会被判为完成。
    """
    images = _scan_images(images_dir)
    entries = []
    for i, img in enumerate(images, 1):
        entries.append({
            "image_id": f"IMG-{i:03d}",
            "file": str(img.relative_to(images_dir.parent)) if images_dir.parent.exists() else img.name,
            "file_hash": _file_hash(img),
            "type": "",
            "content_summary": "",
            "analysis_status": "pending",
        })
    return {"images": entries, "status": "pending", "note": "任务清单，需 AI 视觉分析后填充实实体字段"}


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    res = check_image_analysis_gate(target)
    print(f"passed={res['passed']}, images={res['images_found']}, "
          f"analyzed={res['analyzed_count']}, missing={len(res['missing_ids'])}, "
          f"placeholder={len(res['placeholder_entries'])}")
    if not res["passed"]:
        print(res["message"])
        sys.exit(1)
