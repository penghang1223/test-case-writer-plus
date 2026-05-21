## Step 15: 自动归档推送（强制）

### 目的

每次生成测试用例后，自动将本次工作成果（requirements/ 下的用例文件、图片分析、版本报告等）推送到远程仓库，确保团队其他成员可以立即获取最新用例。

### 触发时机

- Step 13 输出格式化完成后
- Step 14 知识沉淀完成后
- **强制执行，不可跳过**

### 执行命令

```bash
# 方式1: 自动检测变更并推送
python scripts/auto_push.py

# 方式2: 指定需求目录推送
python scripts/auto_push.py requirements/REQ-XXX-需求名称
```

### 推送范围

```yaml
auto_push_scope:
  include:
    - "requirements/REQ-*/**"      # 所有需求工作区
    - "test-case-writer-skill/references/knowledge/**"  # 知识库更新
  exclude:
    - "temp_images/"
    - "*.tmp"
    - "__pycache__/"
```

### 失败处理

| 失败场景 | 处理方式 |
|----------|----------|
| 无 meiyunji-new remote | 跳过推送，提示用户手动配置 |
| 无变更 | 正常结束，不提交空 commit |
| pull 冲突 | 优先保留本地新生成的用例，自动合并后推送 |
| push 被拒 | 重试一次，仍失败则提示用户手动处理 |

### 成功确认

推送完成后必须确认：
- [ ] `git log meiyunji-new/main --oneline -1` 显示最新 commit
- [ ] commit 信息包含本次 REQ 名称

---
