# Benchmark（Task 17）

用脱敏历史需求评估 `tc_engine` 新流程相对旧流程的收益。**用证据证明更好，而不是凭感觉宣布最优。**

## 运行

```bash
python tests/benchmark/evaluate.py --manifest tests/benchmark/manifest.yaml --output tests/benchmark/report.md
```

产出：
- `report.md`：人类可读报告（含逐样本指标 + 聚合 + 新旧对比）。
- `results.json`：机器可读结果。

## 指标（同口径）

| 指标 | 来源 |
|------|------|
| 需求条款覆盖率 | Coverage Ledger `business_rule` |
| 边界/非法状态召回率 | Coverage Ledger `field` / `state` |
| 高风险覆盖率 | Coverage Ledger `risk` |
| 无来源断言数量 | P0/P1 用例中无 source_refs/requirement_refs 的计数 |
| 重复率 | deduplicate report |
| 质量分 | quality.score 总分 |
| 平均生成耗时 | build-ir + generate + fill-gaps 计时 |
| 模型调用次数 / token | Provider 调用计数（FixtureProvider 为 0） |
| P0/P1 首批可交付时间 | 首批 P0/P1 用例产出耗时 |
| 历史缺陷召回率 / 人工接受率 | 需样本 manifest 提供 `known_defects` / 人工标注（可选） |

## 纪律

1. **新旧同口径**：`manifest.old_baseline` 指向旧流程同指标基线 JSON 时才做对比。
2. **未胜出指标必须保留**：对比表中 `✗未胜出(保留)` 项不得删除。
3. **未完成不宣称最优**：样本数 < `min_samples_for_conclusion`（默认 10）时报告标注 `INCOMPLETE`，禁止"最好/最优"结论。

## 补充样本

当前仅含 1 个合成 fixture（`fixtures/sample_order`）用于骨架验证。要得到真实结论：

1. 选取 10~20 个脱敏历史需求（覆盖 UI 密集 / API 技术方案 / 状态机 / 库存资金高风险 / 图片较多 / 异步集成）。
2. 每个样本放入 `fixtures/<id>/extracted/{prd.json,tech-design.json}`（**脱敏**：不含真实客户数据/PRD 原文/客户图片）。
3. 在 `manifest.yaml` 的 `samples` 下追加条目，填 `category`、可选 `expected_rules`、`known_defects`。
4. 提供旧流程基线 `old_baseline.json`（同口径聚合指标），在 manifest 指向它。
5. 重新运行 evaluate.py。

> 真实模型 adapter 接入后，`token_cost` 与真实 `provider_calls` 才有意义；当前 FixtureProvider 不消耗 token。
