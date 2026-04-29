#!/usr/bin/env python3
"""
Skill 知识同步工具
保持 test-case-writer-skill/references/knowledge/ 与 knowledgebase/ 同步。

用法:
    python scripts/sync_skill_knowledge.py           # 同步已变更的文件
    python scripts/sync_skill_knowledge.py --force   # 强制全量同步
"""

import hashlib
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "knowledgebase" / "_distillation"))
from config import KB_ROOT, SKILL_KB_ROOT

PROJECT_ROOT = Path(__file__).parent.parent

# 同步映射: skill 路径 <- knowledgebase 源路径
SYNC_MAP = {
    # 业务实体
    "references/knowledge/business-entities/order.md": "01-业务实体/Order.md",
    "references/knowledge/business-entities/inventory.md": "01-业务实体/Inventory.md",
    "references/knowledge/business-entities/product.md": "01-业务实体/Product.md",
    "references/knowledge/business-entities/promotion.md": "01-业务实体/Promotion.md",
    "references/knowledge/business-entities/User.md": "01-业务实体/User.md",
    "references/knowledge/business-entities/Task.md": "01-业务实体/Task.md",
    "references/knowledge/business-entities/Subscription.md": "01-业务实体/Subscription.md",
    "references/knowledge/business-entities/StoreAuth.md": "01-业务实体/StoreAuth.md",
    "references/knowledge/business-entities/Warehouse.md": "01-业务实体/Warehouse.md",
    "references/knowledge/business-entities/Procurement.md": "01-业务实体/Procurement.md",
    # API
    "references/knowledge/api-patterns/upseller-apis.md": "02-API模式/upseller-apis.md",
    # 数据样本
    "references/knowledge/data-samples/sku-formats.md": "03-数据样本/sku-formats.md",
    # 缺陷根因
    "references/knowledge/defect-root-causes.md": "05-缺陷根因/defect-root-causes.md",
}


def file_hash(path):
    if not path.exists():
        return None
    h = hashlib.md5()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def sync(force=False):
    synced = []
    skipped = []
    errors = []

    for skill_rel, kb_rel in SYNC_MAP.items():
        kb_path = KB_ROOT / kb_rel
        skill_path = PROJECT_ROOT / skill_rel

        if not kb_path.exists():
            skipped.append((skill_rel, "源文件不存在"))
            continue

        # 检查是否变更
        if not force:
            kb_hash = file_hash(kb_path)
            skill_hash = file_hash(skill_path)
            if kb_hash == skill_hash:
                skipped.append((skill_rel, "未变更"))
                continue

        # 确保目录存在
        skill_path.parent.mkdir(parents=True, exist_ok=True)

        try:
            shutil.copy2(str(kb_path), str(skill_path))
            synced.append(skill_rel)
        except Exception as e:
            errors.append((skill_rel, str(e)))

    return synced, skipped, errors


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Skill 知识同步")
    parser.add_argument("--force", action="store_true", help="强制全量同步")
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")

    synced, skipped, errors = sync(force=args.force)

    print(f"已同步: {len(synced)} 个文件")
    for s in synced:
        print(f"  + {s}")

    if skipped:
        print(f"\n跳过: {len(skipped)} 个文件")
        for s, reason in skipped:
            print(f"  ~ {s} ({reason})")

    if errors:
        print(f"\n错误: {len(errors)} 个文件")
        for s, err in errors:
            print(f"  ! {s}: {err}")

    # 也同步 knowledge-core.md
    core_src = KB_ROOT / "_distilled" / "knowledge-core.md"
    core_dst = SKILL_KB_ROOT / "knowledge-core.md"
    if core_src.exists():
        if args.force or file_hash(core_src) != file_hash(core_dst):
            core_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(core_src), str(core_dst))
            print(f"\nknowledge-core.md 已同步")

    print(f"\n总计: {len(synced)} 同步, {len(skipped)} 跳过, {len(errors)} 错误")


if __name__ == "__main__":
    main()
