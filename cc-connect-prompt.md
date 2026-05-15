# cc-connect 调用提示词模板

通过飞书 cc-connect 机器人调用 Claude Code 生成测试用例时，使用以下提示词格式：

---

## 标准模板（推荐）

```
为以下飞书文档生成测试用例：[飞书文档链接]

【执行要求】
1. 先读取 test-case-writer-skill/references/system/execution-engine.md，严格按 15 步流程执行
2. 输出格式为 XMind Markdown，必须遵守 output-schema.md 规范：
   - 文件以 # 一级标题开头（XMind 中心节点）
   - 用例必须用列表形式：- TC-XXX：用例名称
   - 每个用例下包含：测试方法、前置条件、测试步骤、预期结果
   - 用例之间空一行分隔
   - 禁止用标题形式写用例（禁止 ### TC-XXX 格式）
   - 禁止加粗用例编号和名称（禁止 **TC-XXX：** 格式）
   - 文件末尾添加用例统计
3. 用例数量不设上限，宁多勿少，每个场景都要展开，正向+异常+边界+状态流转全部覆盖
4. 用例中不显示优先级标签（P0/P1/P2/P3 不在用例中出现）
5. 需求目录名必须严格从飞书文档 metadata.title 提取，编号使用 shell 扫描 requirements/ 取最大 +1
6. 生成完成后执行 auto_push.py 推送到远程仓库
```

---

## 使用说明

| 字段 | 说明 |
|------|------|
| `[飞书文档链接]` | 替换为实际的飞书文档 URL，支持 docx 和 wiki 两种格式 |
| 执行要求 1 | 强制加载执行引擎，确保按标准 15 步流程执行 |
| 执行要求 2 | 锁定 XMind Markdown 格式，避免 AI 使用其他格式输出 |
| 执行要求 3 | 放开用例数量限制，确保覆盖全面 |
| 执行要求 4 | 避免在用例中混入 P0/P1 标签，保持导图整洁 |
| 执行要求 5 | 防止 AI 自行命名目录，确保命名一致性 |
| 执行要求 6 | 确保用例生成后自动推送到 meiyunji-new 仓库 |

## 常见场景

### 场景 1：单文档生成
```
为以下飞书文档生成测试用例：https://your-company.feishu.cn/wiki/xxxxx

【执行要求】
（同上完整要求）
```

### 场景 2：指定快速模式
```
为以下飞书文档生成测试用例：[飞书文档链接]

【执行要求】
1. 先读取 test-case-writer-skill/references/system/execution-engine.md，严格按 15 步流程执行
2. 使用快速模式输出 XMind Markdown
3. 用例中不显示优先级标签
4. 需求目录名必须严格从飞书文档 metadata.title 提取，编号扫描 requirements/ 取最大 +1
5. 生成完成后执行 auto_push.py 推送
```

### 场景 3：补充生成 / 重新生成
```
对需求 REQ-019 重新生成测试用例，输入文档：[飞书文档链接]

【执行要求】
1. 先读取 test-case-writer-skill/references/system/execution-engine.md，严格按 15 步流程执行
2. 输出格式为 XMind Markdown，遵守 output-schema.md 规范（列表形式写用例，不用标题）
3. 用例数量不设上限，宁多勿少，全场景覆盖
4. 用例中不显示优先级标签
5. 目录名严格从 metadata.title 提取
6. 生成完成后执行 auto_push.py 推送
```

---

## 注意事项

1. **链接必须完整**：飞书文档 URL 要包含完整的域名和 token
2. **不要在链接中夹带多余文字**：链接前后可以加说明，但链接本身不能被包裹或在代码块中
3. **不要省略执行要求**：省略后 AI 可能跳过关键步骤（如图片分析、自动推送）
4. **飞书文档权限**：确保文档对 UpSeller 应用有查看权限，否则 feishu.py 会拉取失败
