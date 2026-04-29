"""
图片分析闸门 - 强制检查 extracted/images/ 存在时 images-content.md 必须存在

用途：
  1. 在 docx.py / feishu.py 提取流程末尾调用，阻断未分析图片的用例生成
  2. 在 fix_missing_image_analysis.py 中调用，检测遗漏

返回结构化结果，不直接退出（由调用方决定是否终止进程）
"""

import os
import sys
from pathlib import Path
from typing import Dict


def check_image_analysis_gate(base_dir: Path) -> Dict:
    """
    检查图片分析完整性。

    如果 extracted/images/ 中存在图片但 images-content.md 缺失，
    返回失败结果和详细修复指引。

    Args:
        base_dir: 需求目录（如 requirements/REQ-001-xxx）或 extracted 目录

    Returns:
        {
            "passed": bool,
            "images_found": int,
            "analysis_exists": bool,
            "message": str,
            "extracted_dir": str,
            "images_dir": str,
            "content_md": str,
        }
    """
    # 推断 extracted 目录
    extracted_dir = base_dir if base_dir.name == "extracted" else base_dir / "extracted"
    images_dir = extracted_dir / "images"
    content_md = extracted_dir / "images-content.md"

    # 扫描所有图片文件（递归子目录）
    image_exts = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp")
    image_files = []
    if images_dir.exists():
        for ext in image_exts:
            image_files.extend(images_dir.rglob(f"*{ext}"))

    images_found = len(image_files)
    # 分析文件存在且大于 100 字节才认为有效
    analysis_exists = content_md.exists() and content_md.stat().st_size > 100

    result = {
        "passed": True,
        "images_found": images_found,
        "analysis_exists": analysis_exists,
        "message": "",
        "extracted_dir": str(extracted_dir),
        "images_dir": str(images_dir),
        "content_md": str(content_md),
    }

    if images_found > 0 and not analysis_exists:
        result["passed"] = False
        result["message"] = (
            f"\n{'='*60}\n"
            f"【图片分析闸门阻断】\n"
            f"{'='*60}\n"
            f"检测到 {images_found} 张图片已提取到:\n"
            f"  {images_dir}\n"
            f"\n"
            f"但图片 AI 视觉分析结果缺失:\n"
            f"  {content_md} (不存在或内容为空)\n"
            f"\n"
            f"根据 execution-engine.md Step 0.6 强制要求:\n"
            f"  1. 必须对每张图片执行 AI 视觉分析\n"
            f"  2. 必须生成 extracted/images-content.md\n"
            f"  3. 分析完成后才能继续生成测试用例\n"
            f"\n"
            f"修复方式（选择其一）:\n"
            f"  A. 自动修复: python scripts/fix_missing_image_analysis.py {base_dir}\n"
            f"  B. 手动分析: 在 Claude Code 中逐张 Read 图片并生成 images-content.md\n"
            f"  C. 跳过检查: 设置环境变量 SKIP_IMAGE_GATE=1 （不推荐）\n"
            f"{'='*60}\n"
        )

    return result


def enforce_image_analysis_gate(base_dir: Path) -> Dict:
    """
    强制检查图片分析完整性，失败时默认终止进程。

    可通过环境变量 SKIP_IMAGE_GATE=1 跳过（仅用于特殊调试场景）。
    """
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
    """生成图片清单 Markdown 文本，用于修复提示词"""
    image_exts = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp")
    image_files = []
    if images_dir.exists():
        for ext in image_exts:
            image_files.extend(images_dir.rglob(f"*{ext}"))

    lines = ["## 待分析图片清单", ""]
    for i, img in enumerate(sorted(image_files), 1):
        rel_path = img.relative_to(images_dir.parent)  # relative to extracted/
        size_kb = img.stat().st_size / 1024
        lines.append(f"{i}. `{rel_path}` ({size_kb:.1f} KB)")

    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    res = check_image_analysis_gate(target)
    print(f"passed={res['passed']}, images={res['images_found']}, analysis_exists={res['analysis_exists']}")
    if not res["passed"]:
        print(res["message"])
        sys.exit(1)
