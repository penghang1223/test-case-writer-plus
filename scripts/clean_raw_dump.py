#!/usr/bin/env python3
"""
原始文档分类归档工具
将 knowledgebase 中 3400+ 原始 dump 文件移动到 _raw/ 目录下，按主题分类。

用法:
    python scripts/clean_raw_dump.py --dry-run          # 预览
    python scripts/clean_raw_dump.py --source business  # 处理业务知识库
    python scripts/clean_raw_dump.py --source tech-ops  # 处理技术运营
    python scripts/clean_raw_dump.py --source tech      # 处理技术知识库
    python scripts/clean_raw_dump.py --source all       # 处理全部
"""

import argparse
import shutil
import sys
from pathlib import Path

# Add config to path
sys.path.insert(0, str(Path(__file__).parent.parent / "knowledgebase" / "_distillation"))
from config import KB_ROOT, LEGACY_DUMP_DIRS

# 关键词 → 分类目录映射
CATEGORY_KEYWORDS = [
    ("订单", "01-订单"), ("order", "01-订单"),
    ("库存", "02-库存"), ("inventory", "02-库存"), ("仓库", "02-库存"),
    ("产品", "03-产品"), ("product", "03-产品"), ("商品", "03-产品"), ("SKU", "03-产品"),
    ("促销", "04-促销"), ("promotion", "04-促销"), ("折扣", "04-促销"),
    ("采购", "05-采购"), ("procurement", "05-采购"), ("箱唛", "05-采购"),
    ("物流", "06-物流"), ("配送", "06-物流"),
    ("财务", "07-财务"), ("发票", "07-财务"),
    ("套餐", "08-套餐"), ("subscription", "08-套餐"), ("VIP", "08-套餐"),
    ("税务", "09-税务"), ("tax", "09-税务"), ("NF-e", "09-税务"), ("CFDI", "09-税务"),
    ("店铺", "10-店铺"), ("store", "10-店铺"), ("授权", "10-店铺"),
    ("用户", "11-用户"), ("user", "11-用户"), ("CRM", "11-用户"), ("客户", "11-用户"),
    ("任务", "12-任务"), ("task", "12-任务"), ("跟进", "12-任务"),
    ("海外仓", "13-海外仓"), ("三方仓", "13-海外仓"), ("安兔", "13-海外仓"),
    ("Mercado", "14-Mercado"), ("美客多", "14-Mercado"),
    ("TikTok", "15-TikTok"), ("tiktok", "15-TikTok"),
    ("例会", "90-例会"), ("复盘", "91-复盘"), ("故障", "92-故障"),
    ("规范", "93-规范"), ("配置", "94-配置"),
]

SOURCE_MAP = {
    "business": ("01-UpSeller业务知识库", "business_knowledge"),
    "tech-ops": ("01-UpSeller业务知识库-备用运营", "tech_operations"),
    "tech": ("02-UpSeller技术运营知识库", "tech_knowledge"),
}


def detect_category(filename):
    """根据文件名关键词检测分类"""
    fname = filename.lower()
    for keyword, category in CATEGORY_KEYWORDS:
        if keyword.lower() in fname:
            return category
    return "00-未分类"


def process_source(source_dir, target_base, dry_run=False):
    """处理一个源目录"""
    report = []
    if not source_dir.exists():
        print(f"  [跳过] {source_dir.name} 不存在")
        return report

    count = 0
    for f in sorted(source_dir.rglob("*")):
        if f.is_file() and f.suffix in (".md", ".json", ".yaml", ".yml"):
            category = detect_category(f.name)
            target_dir = target_base / category
            target_path = target_dir / f.name

            # 处理重名
            if target_path.exists():
                stem = f.stem
                suffix = f.suffix
                i = 1
                while target_path.exists():
                    target_path = target_dir / f"{stem}_{i}{suffix}"
                    i += 1

            report.append({
                "source": str(f.relative_to(KB_ROOT)),
                "target": str(target_path.relative_to(KB_ROOT)),
                "category": category,
                "action": "move" if not dry_run else "preview",
            })

            if not dry_run:
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.move(str(f), str(target_path))
            count += 1

    print(f"  处理 {count} 个文件 ({'预览' if dry_run else '已移动'})")
    return report


def main():
    parser = argparse.ArgumentParser(description="原始文档分类归档")
    parser.add_argument("--source", default="all", choices=["business", "tech-ops", "tech", "all"])
    parser.add_argument("--dry-run", action="store_true", help="预览模式，不实际移动")
    parser.add_argument("--report", action="store_true", help="生成迁移报告")
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")

    if args.source == "all":
        to_process = list(SOURCE_MAP.values())
    else:
        to_process = [SOURCE_MAP[args.source]]

    all_reports = []
    for src_name, target_sub in to_process:
        src_dir = KB_ROOT / src_name
        target_base = KB_ROOT / "_raw" / target_sub
        print(f"\n处理: {src_name} -> _raw/{target_sub}/")
        report = process_source(src_dir, target_base, args.dry_run)
        all_reports.extend(report)

    if args.report:
        report_path = KB_ROOT / "_raw" / "_migration-report.md"
        report_path.parent.mkdir(parents=True, exist_ok=True)
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("# 原始文档迁移报告\n\n")
            f.write(f"共处理 {len(all_reports)} 个文件\n\n")
            f.write("| 源文件 | 目标路径 | 分类 | 操作 |\n")
            f.write("|--------|---------|------|------|\n")
            for r in all_reports:
                f.write(f"| {r['source']} | {r['target']} | {r['category']} | {r['action']} |\n")
        print(f"\n报告已写入: {report_path}")

    # 分类统计
    categories = {}
    for r in all_reports:
        cat = r["category"]
        categories[cat] = categories.get(cat, 0) + 1
    print("\n分类统计:")
    for cat, count in sorted(categories.items()):
        print(f"  {cat}: {count}")
    print(f"\n总计: {len(all_reports)}")


if __name__ == "__main__":
    main()
