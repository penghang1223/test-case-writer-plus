#!/usr/bin/env python3
"""
文件改动记录脚本

用法:
    python log_change.py <file_path> "改动摘要"

示例:
    python log_change.py references/system/execution-engine.md "新增Step 0.6图片分析闸门"
    python log_change.py CLAUDE.md "修正版本号格式"
"""

import sys
import os
from datetime import datetime
from pathlib import Path

MEMORY_DIR = Path("C:/Users/admin/.claude/projects/C--Users-admin-Desktop-test-case-writer-plus/memory")
LOG_FILE = MEMORY_DIR / "file_changes_log.md"

def log_change(file_path: str, summary: str, actor: str = "USER"):
    """向改动日志追加一条记录"""

    if not MEMORY_DIR.exists():
        MEMORY_DIR.mkdir(parents=True, exist_ok=True)

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    action = "EDIT"

    # 判断动作类型
    p = Path(file_path)
    if not p.exists():
        action = "DELETE"
    elif LOG_FILE.exists():
        # 检查是否是新文件（日志中未出现过）
        content = LOG_FILE.read_text(encoding="utf-8") if LOG_FILE.exists() else ""
        if file_path not in content:
            action = "CREATE"

    # 构建记录
    record = f"""## {now} | {actor} | {action}

**文件**: `{file_path}`
**摘要**: {summary}

---

"""

    # 读取现有内容
    existing = ""
    if LOG_FILE.exists():
        existing = LOG_FILE.read_text(encoding="utf-8")

    # 新记录插入到标题之后
    if existing:
        lines = existing.split("\n")
        # 找到第一个 ## 开头的行（第一条记录）
        insert_idx = len(lines)
        for i, line in enumerate(lines):
            if line.startswith("## ") and i > 2:  # 跳过标题行
                insert_idx = i
                break
        new_lines = lines[:insert_idx] + [record.rstrip()] + [""] + lines[insert_idx:]
        new_content = "\n".join(new_lines)
    else:
        new_content = f"""# 文件改动日志

> 最新记录在前。双方（AI + 用户）修改文件后都必须在此记录。
> 启动新会话时，AI会先读取此文件了解最新变更。

{record}"""

    LOG_FILE.write_text(new_content, encoding="utf-8")
    print(f"[OK] 已记录: {file_path} -> {action}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法: python log_change.py <file_path> \"改动摘要\"")
        print("示例: python log_change.py CLAUDE.md \"修正版本号格式\"")
        sys.exit(1)

    file_path = sys.argv[1]
    summary = sys.argv[2]
    log_change(file_path, summary)
