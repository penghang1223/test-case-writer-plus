# S0–S13 用例工作流

每次只加载当前阶段的操作说明。[阶段 ID](../../../scripts/stage_constants.py) 与 [状态更新命令](../../../scripts/update_state.py) 校验顺序和人工审批。原执行引擎提供详细知识、Pattern、覆盖和图片参考。

| 阶段 | 职责 |
|---|---|
+| [S0](stages/S0-init.md) | 初始化 |
| [S1](stages/S1-parsing.md) | 资料提取 |
| [S2](stages/S2-analyzing.md) | 需求结构化 |
| [S3](stages/S3-prd-reviewing.md) | PRD 评审 |
| [S4](stages/S4-confirming.md) | 用户确认 |
| [S5](stages/S5-recalling.md) | 知识召回 |
| [S6](stages/S6-generating.md) | 候选生成 |
| [S7](stages/S7-self-check.md) | 覆盖审计 |
| [S8](stages/S8-formatting.md) | 格式输出 |
| [S9](stages/S9-uploading.md) | 上传 |
| [S10](stages/S10-waiting-modify.md) | 等待人工修改 |
| [S11](stages/S11-downloading.md) | 接收人工版 |
| [S12](stages/S12-analyzing-diff.md) | 修订对比 |
| [S13](stages/S13-updating-kb.md) | 知识回灌 |

从仓库根目录运行：

```bash
python scripts/init_requirement.py "需求名称" local
python scripts/update_state.py "$req" 0_init done --next-stage 1
python -m scripts.tc_engine.cli fetch "$req" "原始资料.docx"
```

用例最终交付对应 S8。根据用户的渠道和评审安排进入 S9 至 S13。恢复工作时读取 `state.json` 的 `current_stage` 和对应产物，人工审批通过后写入实际确认记录。
