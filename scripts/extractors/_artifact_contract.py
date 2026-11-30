"""统一提取器产物契约（Task 4）。

消除 ``{原文件名}.json`` 与固定 ``prd.json`` / ``tech-design.json`` 的不一致。

规则：
    - ``--artifact-type prd``          -> 固定 ``prd.md``、``prd.json``
    - ``--artifact-type tech-design``  -> 固定 ``tech-design.md``、``tech-design.json``、可选 ``tech-design-api.yaml``
    - 不传 ``--artifact-type``          -> 兼容旧模式，使用 ``{base_name}.*``（保留旧 CLI 行为）

新 pipeline 只读取固定名称；原始文件名保存到产物的 ``_meta`` 字段，不再体现在核心产物文件名中。
本模块不依赖 python-docx / requests，可被测试直接导入。
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

ARTIFACT_PRD = "prd"
ARTIFACT_TECH_DESIGN = "tech-design"
VALID_ARTIFACT_TYPES: tuple[str, ...] = (ARTIFACT_PRD, ARTIFACT_TECH_DESIGN)

# 各 artifact-type 对应的固定产物文件名（None 表示该类型不产出此文件）。
FIXED_NAMES: dict[str, dict[str, str | None]] = {
    ARTIFACT_PRD: {"md": "prd.md", "json": "prd.json", "api_yaml": None},
    ARTIFACT_TECH_DESIGN: {
        "md": "tech-design.md",
        "json": "tech-design.json",
        "api_yaml": "tech-design-api.yaml",
    },
}


def resolve_output_paths(
    output_dir: str | Path,
    artifact_type: str | None = None,
    base_name: str | None = None,
) -> dict[str, str | None]:
    """返回 ``{md, json, api_yaml}`` 路径字典。

    artifact_type 给定 -> 固定名；否则 -> legacy ``{base_name}.*`` 名（兼容）。
    """
    out = Path(output_dir)
    if artifact_type in FIXED_NAMES:
        names = FIXED_NAMES[artifact_type]
        return {
            "md": str(out / names["md"]) if names["md"] else None,
            "json": str(out / names["json"]),
            "api_yaml": str(out / names["api_yaml"]) if names["api_yaml"] else None,
        }
    bn = base_name or "extracted"
    return {
        "md": str(out / f"{bn}.md"),
        "json": str(out / f"{bn}.json"),
        "api_yaml": str(out / f"{bn}-api.yaml"),
    }


def infer_mode(artifact_type: str | None) -> str:
    """artifact-type -> 提取模式（prd / tech-design / auto）。"""
    return {
        ARTIFACT_PRD: "prd",
        ARTIFACT_TECH_DESIGN: "tech-design",
    }.get(artifact_type or "", "auto")


def make_meta(
    source_file: str | None,
    artifact_type: str | None,
    mode: str | None = None,
) -> dict[str, Any]:
    """构造产物 metadata，保存原始文件名与产物类型。"""
    return {
        "source_file": source_file,
        "artifact_type": artifact_type,
        "extraction_mode": mode or infer_mode(artifact_type),
    }


def add_artifact_type_arg(parser: Any) -> None:
    """把 ``--artifact-type`` 参数加到给定 argparse parser。"""
    parser.add_argument(
        "--artifact-type",
        choices=list(VALID_ARTIFACT_TYPES),
        default=None,
        help="产物类型：prd -> 固定 prd.md/prd.json；tech-design -> 固定 tech-design.*",
    )


__all__ = [
    "ARTIFACT_PRD",
    "ARTIFACT_TECH_DESIGN",
    "VALID_ARTIFACT_TYPES",
    "FIXED_NAMES",
    "resolve_output_paths",
    "infer_mode",
    "make_meta",
    "add_artifact_type_arg",
]
