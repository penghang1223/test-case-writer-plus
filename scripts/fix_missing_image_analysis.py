#!/usr/bin/env python3
"""
修复缺失的图片 AI 视觉分析

用途：
  当 extracted/images/ 中存在图片但 images-content.md 缺失时，
  本脚本自动生成修复提示词和任务清单，辅助 Claude Code 完成图片分析。

用法：
    python scripts/fix_missing_image_analysis.py <requirements_dir>

示例：
    python scripts/fix_missing_image_analysis.py requirements/REQ-009-DC-e发票对接一期
"""

import json
import sys
from pathlib import Path
from datetime import datetime

# 引入闸门检查模块
sys.path.insert(0, str(Path(__file__).parent / "extractors"))
from _image_gate import check_image_analysis_gate, format_image_list


def generate_analysis_prompt(req_dir: Path, image_files: list) -> str:
    """生成供 Claude Code 使用的图片分析提示词"""

    # 按子目录分组
    groups = {}
    extracted_dir = req_dir / "extracted"
    images_dir = extracted_dir / "images"
    for img in image_files:
        rel = img.relative_to(images_dir)
        subdir = rel.parent if str(rel.parent) != "." else "root"
        groups.setdefault(str(subdir), []).append(img)

    lines = [
        "# 图片AI视觉分析任务",
        "",
        f"> 需求目录: {req_dir}",
        f"> 生成时间: {datetime.now().isoformat()}",
        f"> 待分析图片: {len(image_files)} 张",
        "",
        "## 执行指令",
        "",
        "请按以下步骤为当前需求完成图片AI视觉分析：",
        "",
        "### Step 1: 读取关键图片",
        "",
        "按优先级分组读取图片文件（使用 Read 工具）：",
        "",
    ]

    priority_order = [
        ("界面截图（弹窗/表单/设置页）", "prd/", "优先分析包含输入字段、按钮、表单的界面截图"),
        ("列表页截图", "prd/", "优先分析包含数据列表、筛选条件、分页的截图"),
        ("流程图/状态机", "prd/", "分析流程步骤、决策分支、异常路径"),
        ("文档模板（如DACE）", "prd/", "分析模板字段布局、条形码、QR CODE区域"),
        ("技术方案截图", "tech-design/", "分析接口定义、表结构、架构图"),
        ("其他截图", "prd/", "补充分析剩余图片"),
    ]

    for label, default_dir, hint in priority_order:
        lines.extend([
            f"**{label}** — {hint}",
            "",
        ])

    lines.extend([
        "### Step 2: 生成 images-content.md",
        "",
        f"将分析结果写入文件: `{extracted_dir / 'images-content.md'}`",
        "",
        "文件必须包含以下结构：",
        "",
        "```markdown",
        "# 图片分析结果（{需求名称}）",
        "",
        "> 分析时间: YYYY-MM-DD",
        "> 图片总数: N张",
        "",
        "---",
        "",
        "## 图片总览",
        "",
        "| 序号 | 文件名 | 类型 | 关键内容摘要 |",
        "|------|--------|------|--------------|",
        "| 1 | feishu_xxx.png | 界面截图 | 添加账号弹窗，含字段A/B/C |",
        "| ... | ... | ... | ... |",
        "",
        "## 详细分析",
        "",
        "### 1. {图片用途}（{文件名}）",
        "",
        "**图片信息**",
        "- 类型：界面截图/流程图/表格/文档模板",
        "- 来源：PRD第X页 / 技术方案第Y页",
        "",
        "**识别的界面元素**",
        "- 输入字段：[{名称}, {类型}, {placeholder}, {约束}]",
        "- 按钮：[{文案}, {状态}]",
        "- 提示信息：{关键文案}",
        "",
        "**测试场景建议**",
        "- TC-IMG-001: {基于图片元素建议的测试场景}",
        "- TC-IMG-002: {边界条件或异常场景}",
        "",
        "## 补充图片分类概要",
        "",
        "剩余图片按类别概括...",
        "",
        "## 图片分析总结",
        "",
        "### 关键发现",
        "1. {原用例未覆盖的UI/布局风险}",
        "2. {DACE模板/导出/套餐额度等专项缺失}",
        "",
        "### 建议补充用例数量",
        "- P0: N条",
        "- P1: N条",
        "- P2: N条",
        "- P3: N条",
        "```",
        "",
    ])

    lines.extend([
        "### Step 3: 补充测试用例",
        "",
        "基于 images-content.md 的分析结果，在测试用例文件中补充 UI 验证用例：",
        "",
        "1. 读取现有测试用例文件（`output/current/test-cases/*.md`）",
        "2. 在'UI交互细节'章节中补充用例，覆盖：",
        "   - Tab切换、字段校验、按钮状态",
        "   - 列表筛选/分页/空状态/状态标签颜色",
        "   - 弹窗交互（中文拦截、字数限制、禁用态）",
        "   - 打印模板字段完整性、条形码、QR CODE",
        "   - 导出功能选项完整性",
        "   - 套餐额度用量展示与超限提示",
        "3. 更新 4项强制校验结果 的统计数字",
        "",
        "---",
        "",
    ])

    # 添加图片清单
    lines.append(format_image_list(images_dir))

    return "\n".join(lines)


def generate_task_json(req_dir: Path, image_files: list) -> dict:
    """生成机器可读的任务清单 JSON"""
    extracted_dir = req_dir / "extracted"
    images_dir = extracted_dir / "images"

    tasks = []
    for i, img in enumerate(sorted(image_files), 1):
        rel = img.relative_to(images_dir)
        size_kb = img.stat().st_size / 1024
        tasks.append({
            "id": i,
            "filename": img.name,
            "relative_path": str(rel),
            "size_kb": round(size_kb, 1),
            "status": "pending",
            "type": "unknown",
            "priority": "medium",
            "analysis": "",
            "test_cases": [],
        })

    return {
        "req_dir": str(req_dir),
        "generated_at": datetime.now().isoformat(),
        "total_images": len(tasks),
        "images_dir": str(images_dir),
        "output_file": str(extracted_dir / "images-content.md"),
        "tasks": tasks,
    }


def main():
    if len(sys.argv) < 2:
        print("用法: python scripts/fix_missing_image_analysis.py <requirements_dir>")
        print("示例: python scripts/fix_missing_image_analysis.py requirements/REQ-009-DC-e发票对接一期")
        sys.exit(1)

    req_dir = Path(sys.argv[1]).resolve()
    if not req_dir.exists():
        print(f"[错误] 目录不存在: {req_dir}")
        sys.exit(1)

    print(f"[检查] 需求目录: {req_dir}")

    # 使用闸门检查
    gate = check_image_analysis_gate(req_dir)

    if gate["passed"]:
        print(f"[OK] 图片分析已完整，无需修复")
        print(f"  - 图片数: {gate['images_found']}")
        print(f"  - 分析文件: {gate['content_md']}")
        sys.exit(0)

    # 发现问题，生成修复材料
    print(f"[发现] 需要修复的图片分析: {gate['images_found']} 张")

    extracted_dir = Path(gate["extracted_dir"])
    images_dir = Path(gate["images_dir"])

    # 收集图片文件
    image_exts = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp")
    image_files = []
    for ext in image_exts:
        image_files.extend(images_dir.rglob(f"*{ext}"))

    # 生成提示词文件
    prompt_file = extracted_dir / "image-analysis-prompt.md"
    prompt_content = generate_analysis_prompt(req_dir, image_files)
    prompt_file.write_text(prompt_content, encoding="utf-8")
    print(f"[生成] 修复提示词: {prompt_file}")

    # 生成任务清单 JSON
    task_json = generate_task_json(req_dir, image_files)
    task_file = extracted_dir / "image-analysis-tasks.json"
    task_file.write_text(json.dumps(task_json, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[生成] 任务清单: {task_file}")

    # 生成一个极简的 images-content.md 框架（仅含总览表，具体内容需AI填充）
    content_md = extracted_dir / "images-content.md"
    if not content_md.exists():
        framework = [
            "# 图片分析结果",
            "",
            f"> 分析时间: {datetime.now().strftime('%Y-%m-%d')}",
            f"> 图片总数: {len(image_files)} 张",
            f"> 状态: 待完成AI视觉分析",
            "",
            "---",
            "",
            "## 图片总览",
            "",
            "| 序号 | 文件名 | 类型 | 关键内容摘要 |",
            "|------|--------|------|--------------|",
        ]
        for i, img in enumerate(sorted(image_files), 1):
            rel = img.relative_to(images_dir)
            framework.append(f"| {i} | {rel} | 待分析 | 待分析 |")
        framework.extend([
            "",
            "## 详细分析",
            "",
            "> 请使用 Claude Code 的 Read 工具逐张读取图片，填充以下内容",
            "",
        ])
        content_md.write_text("\n".join(framework), encoding="utf-8")
        print(f"[生成] 分析框架: {content_md}")

    print("\n" + "=" * 60)
    print("修复材料已生成，请按以下方式完成图片分析：")
    print("=" * 60)
    print()
    print(f"方式A - Claude Code 自动修复（推荐）：")
    print(f"  1. 在 Claude Code 中发送命令：")
    print(f"     请为 {req_dir.name} 执行图片AI视觉分析")
    print(f"  2. Claude 会自动读取图片并填充 images-content.md")
    print()
    print(f"方式B - 手动参考提示词：")
    print(f"  1. 打开提示词文件: {prompt_file}")
    print(f"  2. 按其中的 Step 1-3 手动执行")
    print()
    print(f"方式C - 批量读取后分析：")
    print(f"  1. 先运行: python scripts/extractors/_image_gate.py {req_dir}")
    print(f"  2. 确认闸门通过后继续生成用例")
    print("=" * 60)

    sys.exit(1)


if __name__ == "__main__":
    main()
