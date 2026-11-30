# 测试用例格式 A 与 B

两种格式共享 Canonical Test Case JSON。标题使用一级标题，版本目录采用 `YYYY-MM-DD-N`。正式文件名保持稳定。

| 格式 | 使用场景 | 命令选项 |
|---|---|---|
| A 完整用例 | 实际执行、回归和可追溯交付 | `--case-format fullcase` |
| B 测试点 | 快速评审覆盖范围 | `--case-format testpoint` |

格式 A 包含用例 ID、前置条件、编号步骤、数据、可观察预期及证据。格式 B 保留优先级、用例 ID、具体预期和证据。Excel 与 XMind 可从同一份结构化数据导出。
