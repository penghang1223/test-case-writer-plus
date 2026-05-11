## 什么是 OpenClaw？

OpenClaw 是一个开源的 AI 智能体框架和运行时环境。

### 核心特点

- 🔧 工具连接 - 飞书、Discord、GitHub、日历、邮件等
- 🤖 自主执行 - 写代码、查资料、发消息、管理文件
- 👥 多 Agent 协作 - 产品经理、开发工程师、测试工程师配合
- 🏠 本地优先 - 运行在自己的机器上，数据隐私可控
## 架构详解

### 架构

### 核心组件

OpenClaw Gateway 是中央调度器，管理所有会话和工具调用。

### 会话系统（4 种类型）

1. 主会话 (main)

- 用途：与主人直接对话
- 特点：有完整记忆、可调用所有工具
2. 子会话 (subagent)

- 用途：委托任务给其他 Agent
- 特点：隔离环境、可指定模型
3. ACP 会话

- 用途：调用外部编码 Agent（Codex/Claude Code）
- 特点：线程绑定、适合编程任务
4. 心跳会话

- 用途：定期后台任务
- 特点：自动触发、批量检查
## 工具系统（50+ 内置工具）

### 文件操作

- read / write / edit - 文件读写和精确编辑
- exec - 执行 shell 命令
- process - 管理后台进程
### 网络与浏览器

- web_search - Brave API 搜索
- web_fetch - 抓取网页内容
- browser - 浏览器自动化（点击/输入/截图）
### 消息与通知

- message - 发送消息（飞书/Discord/Telegram 等）
- tts - 文本转语音
### Agent 协作

- sessions_spawn - 创建子 Agent
- subagents - 管理子 Agent（列表/转向/终止）
- sessions_send - 跨会话通信
### 企业集成

- feishu_* - 飞书全家桶（文档/表格/云盘/知识库）
- github - GitHub 操作
- slack - Slack 集成
### 记忆系统

- memory_search - 语义搜索记忆
- memory_get - 读取特定记忆片段
## 技能系统（Skills）

技能是预定义的工作流，告诉 Agent 在特定场景下怎么做。

### 技能结构

skills/
├── skill-name/
│ ├── SKILL.md（核心指令：何时触发、怎么做）
│ ├── scripts/（辅助脚本）
│ └── assets/（资源文件）

### 示例技能

- coding-agent - 自动调用 Codex/Claude Code 写代码
- memory-auto-extract - 从对话中自动提取记忆
- feishu-doc - 飞书文档操作
- github - GitHub 工作流
- healthcheck - 安全审计和系统检查
## 记忆系统（Memory）

### 两层记忆架构

短期记忆（Daily Notes）

- 位置：memory/YYYY-MM-DD.md
- 记录每天的原始对话和事件
- 自动创建和更新
长期记忆（MEMORY.md）

- 经过筛选和整理的重要信息
- 只在主会话加载（保护隐私）
- 支持语义搜索（向量检索）
### 记忆提取规则

✅ 应该记录：

- 主人的偏好（喜欢喝热拿铁）
- 重要决定（决定学习 AI）
- 项目进展（完成了 XX 功能）
- 待办事项（明天要开会）
❌ 不应该记录：

- 临时对话（"好的"、"明白了"）
- 公开信息（天气、新闻）
- 敏感隐私（密码、密钥）
## 配置与部署

### 核心配置文件

~/.openclaw/
├── config.yaml（主配置：模型、工具、渠道）
├── workspace/（工作目录）
│ ├── SOUL.md（人设定义）
│ ├── USER.md（主人信息）
│ ├── AGENTS.md（工作规范）
│ ├── HEARTBEAT.md（心跳任务）
│ └── memory/（记忆文件）
└── skills/（自定义技能）

### 部署命令

安装（npm）：npm install -g openclaw

配置渠道（飞书/Discord 等）：openclaw channels add feishu

启动 Gateway：openclaw gateway start

查看状态：openclaw status

## 安全机制

### 权限控制

- 工具级别权限（哪些工具可用）
- 会话级别隔离（子 Agent 无法访问主会话记忆）
- 文件访问限制（默认只能访问 workspace）
### 安全原则

- 删除/修改操作需要确认
- 敏感命令（rm/sudo）需要显式授权
- 外部 API 调用需要配置密钥
## 与传统 AI 的区别

### 传统 AI（ChatGPT/Claude）

- 运行位置：云端 API
- 数据访问：无法访问本地文件
- 工具调用：有限的插件
- 记忆：会话内临时记忆
- 多 Agent：单一模型
- 隐私：数据发送到云端
- 成本：按 token 计费
### OpenClaw

- 运行位置：本地机器
- 数据访问：可访问文件/摄像头/智能家居
- 工具调用：50+ 内置工具 + 自定义
- 记忆：持久化向量记忆
- 多 Agent：可协调多个专业 Agent
- 隐私：数据本地可控
- 成本：只需付模型 API 费
## 学习资源

- 官方文档：https://docs.openclaw.ai
- GitHub：https://github.com/openclaw/openclaw
- 技能市场：https://clawhub.com
- 社区：https://discord.com/invite/clawd
## 典型应用场景

### 个人助理

- 日程管理
- 邮件处理
- 信息整理
### 开发辅助

- 代码生成
- Bug 修复
- 测试用例
### 企业自动化

- 数据同步
- 报告生成
- 跨平台协作
