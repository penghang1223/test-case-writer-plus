# 第1章：认识 OpenClaw（深度解析）

## 1.1 OpenClaw 的诞生背景

OpenClaw 起源于开发者对现有 AI 助手的思考：大多数 AI 只能回答问题，却不能真正帮你干活。于是他们设计了一个"有爪子的 AI"——既能理解你的意图，又能像你的手一样操作电脑。

## 1.2 核心架构详解

OpenClaw 由三个核心组件构成：

🌟 Gateway：所有消息的中转站，它接收聊天消息，调用 AI 模型理解意图，再调用对应的 Skills 执行操作，最后将结果返回给聊天客户端。Gateway 本身是一个 Node.js 服务，运行在本地 18789 端口。

Skills：每个 Skill 是一个独立的模块，可以是用 JavaScript 编写的函数，也可以是调用外部 API 的脚本。它们被 Gateway 动态加载，AI 根据用户指令选择调用哪个 Skill。

记忆系统：基于 SQLite 的向量数据库，存储用户与 AI 的交互历史，支持语义搜索。三层结构确保常用记忆始终在上下文，大量历史按需加载，极大节省 Token。

## 1.3 数据流向示例

当你对 AI 说："帮我整理下载文件夹"，数据流向如下：

- 消息通过飞书 → Gateway
- Gateway 将消息发送给 AI 模型（如混元、DeepSeek）
- AI 理解意图，识别出需要调用 file-organizer Skill
- Gateway 调用 file-organizer Skill，传入参数（下载文件夹路径）
- Skill 执行文件整理操作，返回结果
- Gateway 将结果通过飞书回复给你
整个过程在本地完成，只有 AI 模型调用可能涉及云端（如果你使用的是云端模型 API），但文件内容不会离开你的电脑。

## 1.4 Gateway 的工作原理

Gateway 是 OpenClaw 的大脑，它是一个基于 Express + WebSocket 的 Node.js 服务。主要组件包括：

- 消息路由器：根据消息来源（飞书、微信等）解析发送者身份，调用对应的处理器。
- AI 模型管理器：管理多个模型提供商的连接池，支持流式输出和重试机制。
- Skill 加载器：启动时扫描 ~/.openclaw/skills/ 目录，动态加载所有 Skill 模块，并缓存以提高性能。
- 记忆客户端：通过 HTTP 或 Unix Socket 与本地的记忆服务（Python 进程）通信，进行向量检索。
- 工作流引擎：解析 YAML 工作流定义，调度步骤执行，处理条件分支和并行。
