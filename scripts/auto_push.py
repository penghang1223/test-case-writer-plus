#!/usr/bin/env python3
"""
自动生成用例后自动推送到 meiyunji-new 仓库

用法:
    python scripts/auto_push.py [requirements_dir]

示例:
    python scripts/auto_push.py requirements/REQ-009-DC-e发票对接一期
    python scripts/auto_push.py                    # 自动检测变更
"""

import subprocess
import sys
from pathlib import Path
from datetime import datetime


def run(cmd, cwd=None, check=True):
    """执行 shell 命令并返回结果"""
    result = subprocess.run(
        cmd, shell=True, cwd=cwd, capture_output=True, text=True, encoding="utf-8"
    )
    if check and result.returncode != 0:
        return result.returncode, result.stdout, result.stderr
    return result.returncode, result.stdout, result.stderr


def get_repo_root():
    """获取 git 仓库根目录"""
    code, out, err = run("git rev-parse --show-toplevel", check=False)
    if code != 0:
        print("[错误] 当前目录不是 git 仓库")
        sys.exit(1)
    return Path(out.strip()).resolve()


def detect_req_dirs(repo_root: Path):
    """从 git status 中检测变更的 REQ 目录"""
    code, out, err = run("git status --porcelain", cwd=repo_root, check=False)
    req_names = set()
    for line in out.strip().split("\n"):
        if not line:
            continue
        path_part = line[3:] if len(line) > 3 else line
        if "requirements/" in path_part:
            rel = path_part.split("requirements/")[-1]
            parts = rel.split("/")
            if parts and parts[0]:
                req_names.add(parts[0])
    return sorted(req_names)


def main():
    repo_root = get_repo_root()
    req_arg = sys.argv[1] if len(sys.argv) > 1 else None

    # 检查 remote
    code, out, err = run("git remote", cwd=repo_root, check=False)
    if "meiyunji-new" not in out:
        print("[错误] 未配置 meiyunji-new remote，请先用 git remote add 添加")
        sys.exit(1)

    # 检查是否有变更
    code, out, err = run("git status --porcelain", cwd=repo_root, check=False)
    if not out.strip():
        print("[信息] 没有需要推送的变更")
        sys.exit(0)

    # 确定 REQ 名称
    req_dirs = detect_req_dirs(repo_root)
    if req_arg:
        req_name = Path(req_arg).name
    elif req_dirs:
        req_name = ", ".join(req_dirs)
    else:
        req_name = "misc"

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    commit_msg = f"auto: 生成用例后自动推送 - {req_name} ({now})"

    # Step 0: 更新文件引用计数器
    print("[0/4] 更新文件引用计数器 ...")
    try:
        counter_script = repo_root / "scripts" / "update_file_ref_counter.py"
        loaded_files_txt = repo_root / "requirements" / req_name.split(",")[0].strip() / "extracted" / ".loaded_files.txt"
        if counter_script.exists() and loaded_files_txt.exists():
            # 读取本次加载的文件列表并更新计数器
            subprocess.run(
                [sys.executable, str(counter_script), req_name.split(",")[0].strip(), "deep", "0"],
                stdin=loaded_files_txt.open("r", encoding="utf-8"),
                cwd=repo_root,
                check=False,
            )
            # 更新后删除标记文件
            loaded_files_txt.unlink()
            print("  [完成] 引用计数器已更新")
        else:
            print("  [跳过] 未找到 .loaded_files.txt 或计数器脚本")
    except Exception as e:
        print(f"[警告] 引用计数器更新失败: {e}")

    # Step 1: add
    print("[1/4] git add -A ...")
    code, _, err = run("git add -A", cwd=repo_root, check=False)
    if code != 0:
        print(f"[错误] git add 失败: {err}")
        sys.exit(1)

    # Step 2: commit
    print("[2/4] git commit ...")
    code, _, err = run(f'git commit -m "{commit_msg}"', cwd=repo_root, check=False)
    if code != 0:
        # 可能是空提交或 pre-commit hook 失败
        if "nothing to commit" in err.lower() or "nothing added" in err.lower():
            print("[信息] 没有实质变更需要提交")
            sys.exit(0)
        print(f"[错误] git commit 失败: {err}")
        sys.exit(1)

    # Step 3: pull with merge (自动合并，避免 rebase 冲突)
    print("[3/4] git pull meiyunji-new main ...")
    code, _, err = run("git pull meiyunji-new main --no-rebase", cwd=repo_root, check=False)
    if code != 0:
        print(f"[警告] git pull 遇到问题，尝试自动解决...")
        # 如果有冲突，优先保留本地（ours）因为本地是新生成的用例
        run("git checkout --ours .", cwd=repo_root, check=False)
        run("git add -A", cwd=repo_root, check=False)
        run(f'git commit -m "{commit_msg} [merge-conflict-resolved]"', cwd=repo_root, check=False)

    # Step 4: push
    print("[4/4] git push meiyunji-new main ...")
    code, _, err = run("git push meiyunji-new main", cwd=repo_root, check=False)
    if code != 0:
        print(f"[错误] git push 失败: {err}")
        sys.exit(1)

    print("[成功] 已自动推送到 meiyunji-new/main")


if __name__ == "__main__":
    main()
