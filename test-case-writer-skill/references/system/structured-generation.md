# 结构化生成与覆盖审计

在仓库根目录运行。先确认需求身份并提取为 `extracted/prd.json`，有技术方案或图片时同时保留对应结构化产物。

1. 运行 `python -m scripts.tc_engine.cli build-ir "$req"` 和 `python -m scripts.tc_engine.cli prepare "$req"`。根据输出的原文和 IR Schema，把明确的字段约束、条件矩阵、状态流转和 UI 行为补进 `requirement-ir.json`，保留原始证据 ID 和 `input_hash`。用 `validate-ir "$req"` 校验后重新执行 `prepare "$req"`。
2. 当前模型按任务包的 `case_schema` 编写候选 JSON 数组。保留核心规则、实际可准备的测试数据、操作和可观察预期。任务包的数量用于估算工作量，明确适用的关键用例全部覆盖。遇到会改变预期的关键歧义时写入 IR 的 `ambiguities`，待确认部分可以随报告交付。
3. 运行 `python -m scripts.tc_engine.cli review "$req" model-cases.json`。退出码 4 表示待评审，检查 `extracted/quality-report.json` 和 `extracted/coverage-gaps.json`。用 `prepare "$req" --gaps-only` 取得缺口后生成补充用例，再用 `review "$req" gap-cases.json --append` 合并。修改已有用例时提交完整替换稿。
4. 用 `export "$req" --format markdown,xmind,csv` 导出已通过的版本。首批核心用例提前评审时使用 `export "$req" --draft --core-only`，评审稿使用独立文件名。

## 审计匹配约定

- UI 和 API 断言的 `target` 使用对应覆盖项 ID，可加属性后缀。具体按钮的每种适用状态分别验证，接口断言使用 `response` 类型。
- 字段用例将实际值写入 `test_data`，断言定位到字段 ID、实体字段名或具体覆盖项。缺失必填用例显式提供缺少该字段的输入字典。
- 状态流转断言使用具体流转覆盖项，步骤写明起始状态及触发动作。业务条件表记录明确的输入组合和预期，将布尔组合写入 `test_data.conditions`。通过 `requirement_refs` 引用该业务规则，并以决策行覆盖项 ID 作为断言目标。
- 当前 AI 会话可走 `prepare` 与 `review`。如已配置独立的模型连接器，可向 `generate`、`fill-gaps` 或 `run` 传入 `--provider-command`。每次调用启用新的进程，标准输入包含任务、IR、已有用例摘要和 Schema，标准输出为候选 JSON 数组。无连接器时，这三个命令使用离线 fixture。
