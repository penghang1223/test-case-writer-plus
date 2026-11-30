# S6 候选生成

只向生成会话提供批准范围、提取证据、IR 和召回摘要。按模型任务包生成候选 JSON，优先覆盖已确认的核心用例。

使用 `generate --provider-command /path/to/connector` 让各生成任务在独立进程执行。也可将任务包分配给独立模型会话并使用 `review` 接收输出。

回到 [14 阶段执行入口](../stage-workflow.md)。
