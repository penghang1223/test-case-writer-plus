"""
快速记录文件改动到 memory/file_changes_log.md

用法:
    python scripts/log_change.py <文件路径> "改动摘要"

示例:
    python scripts/log_change.py references/system/execution-engine.md "Step 12 新增第5项校验"
    python scripts/log_change.py references/schemas/output-schema.md "修正默认格式为XMind Markdown"
"""

import sys
import os
from datetime import datetime

LOG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "..",
    ".claude",
    "projects",
    "C--Users-admin-Desktop-test-case-writer-plus",
    "memory",
    "file_changes_log.md",
)

# 如果在项目根目录运行，也支持相对路径
ALT_LOG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    ".claude",
    "projects",
    "C--Users-admin-Desktop-test-case-writer-plus",
    "memory",
    "file_changes_log.md",
)


def find_log_path():
    """尝试找到 file_changes_log.md"""
    for p in [LOG_PATH, ALT_LOG_PATH]:
        if os.path.exists(p):
            return p
    # 如果都找不到，尝试从环境变量或默认路径
    home = os.path.expanduser("~")
    default = os.path.join(
        home,
        ".claude",
        "projects",
        "C--Users-admin-Desktop-test-case-writer-plus",
        "memory",
        "file_changes_log.md",
    )
    if os.path.exists(default):
        return default
    return None


def main():
    if len(sys.argv) < 3:
        print("用法: python scripts/log_change.py <文件路径> \"改动摘要\"")
        print("示例: python scripts/log_change.py references/system/execution-engine.md \"Step 12 新增校验\"")
        sys.exit(1)

    file_path = sys.argv[1]
    summary = sys.argv[2]
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    log_path = find_log_path()
    if not log_path:
        print(f"错误: 找不到 file_changes_log.md")
        print(f"  尝试过: {LOG_PATH}")
        print(f"  尝试过: {ALT_LOG_PATH}")
        sys.exit(1)

    # 读取现有内容
    with open(log_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 找到插入点（第一个 ## 分隔线之后）
    marker = "---\n"
    insert_pos = content.find(marker)
    if insert_pos == -1:
        print("错误: 找不到日志分隔线 ---")
        sys.exit(1)

    insert_pos += len(marker)

    # 构建新记录
    action = "EDIT"
    new_entry = f"""
## {now} | USER | EDIT

**文件**: `{file_path}`
**摘要**: {summary}

---

"""

    # 插入新记录
    new_content = content[:insert_pos] + new_entry + content[insert_pos:]

    with open(log_path, "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"已记录: {file_path} | {summary}")
    print(f"时间: {now}")


if __name__ == "__main__":
    main()
