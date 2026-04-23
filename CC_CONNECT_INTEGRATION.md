# cc-connect 集成指南

## 🎯 目标

通过 cc-connect 将 Claude Code 连接到飞书机器人，实现从飞书聊天中控制本地 AI 代理生成测试用例。

## 📦 安装 cc-connect

### 方法 1: 通过 npm 安装（推荐）

```bash
npm install -g cc-connect
```

### 方法 2: 下载二进制文件

```bash
# Windows
# 从 GitHub Releases 下载最新版本
# https://github.com/chenhg5/cc-connect/releases
```

### 验证安装

```bash
cc-connect --version
```

## ⚙️ 配置 cc-connect

### 1. 创建配置目录

```bash
mkdir -p ~/.cc-connect
```

### 2. 复制配置文件

我已经为你创建了配置文件：`~/.cc-connect/config.toml`

### 3. 配置飞书应用

参考 `~/.cc-connect/feishu-setup.md` 中的步骤：

1. 创建飞书应用
2. 获取 App ID 和 App Secret
3. 配置权限范围（必须包含 `im:message`、`docx:document:readonly`、`drive:drive:readonly`）
4. 发布应用

### 4. 更新配置文件

编辑 `~/.cc-connect/config.toml`，替换以下占位符：

- `YOUR_FEISHU_APP_ID` → 你的飞书 App ID
- `YOUR_FEISHU_APP_SECRET` → 你的飞书 App Secret

## 🚀 启动 cc-connect

### 方法 1: 使用启动脚本

```bash
# Windows
scripts\start-cc-connect.bat
```

### 方法 2: 直接命令行

```bash
cc-connect
```

## 📱 飞书机器人使用指南

### 基本命令

| 命令 | 说明 |
|------|------|
| `/new` | 开始新会话 |
| `/list` | 列出所有会话 |
| `/switch <id>` | 切换会话 |
| `/current` | 显示当前会话 |
| `/dir [path]` | 显示或切换工作目录 |

### 测试用例生成命令

| 命令 | 说明 |
|------|------|
| `/new test-case` | 创建测试用例生成会话 |
| `/dir C:\Users\admin\Desktop\test-case-writer-plus` | 切换到项目目录 |
| `/model switch sonnet` | 切换到 Sonnet 模型 |
| `/mode yolo` | 自动批准所有工具 |

### 示例对话

```
用户: /new test-case
机器人: 已创建新会话 "test-case-1"

用户: /dir C:\Users\admin\Desktop\test-case-writer-plus
机器人: 工作目录已切换到: C:\Users\admin\Desktop\test-case-writer-plus

用户: 请帮我生成测试用例，PRD 在 input/prd/ 目录下
机器人: [Claude Code 执行测试用例生成流程...]
```

## 🔧 项目配置

### 多项目支持

如果需要管理多个项目，可以在 `config.toml` 中添加：

```toml
[[projects]]
name = "project1"
work_dir = "C:\\path\\to\\project1"
agent = "claude-code"
platform = "feishu"

[[projects]]
name = "project2"
work_dir = "C:\\path\\to\\project2"
agent = "claude-code"
platform = "feishu"
```

### 会话管理

- 自动重置：空闲 60 分钟后自动重置会话
- 持久化：会话状态保存在 `~/.cc-connect/data/`

## 🔒 安全配置

### 管理员用户

在 `config.toml` 中设置管理员用户：

```toml
admin_from = ["your_user_id"]
```

### 权限控制

- `/dir reset` - 需要管理员权限
- `/shell` - 需要管理员权限
- `/cron` - 需要管理员权限

## 📊 监控和调试

### 查看日志

```bash
# 日志文件位置
~/.cc-connect/logs/cc-connect.log
```

### 健康检查

```bash
# 检查 cc-connect 状态
cc-connect doctor
```

### 调试模式

```bash
# 启动调试模式
cc-connect --debug
```

## 🔄 集成测试用例生成流程

### 1. 启动会话

```
用户: /new test-case-gen
机器人: 已创建新会话 "test-case-gen"
```

### 2. 切换到项目目录

```
用户: /dir C:\Users\admin\Desktop\test-case-writer-plus
机器人: 工作目录已切换到: C:\Users\admin\Desktop\test-case-writer-plus
```

### 3. 生成测试用例

```
用户: 请根据 input/prd/ 目录下的 PRD 生成测试用例
机器人: [Claude Code 执行以下步骤:]
1. 读取 PRD 文件
2. 分析需求
3. 生成测试用例
4. 输出到 requirements/ 目录
```

### 通过飞书文档链接生成测试用例

如果你已经在项目中配置了 `docx:document:readonly` 和 `drive:drive:readonly` 权限，可以直接发送飞书文档链接：

```
用户: 请根据这个 PRD 生成测试用例：https://xxx.feishu.cn/docx/AbCdEfG
机器人: [Claude Code 执行以下步骤:]
1. 调用 scripts/extract_feishu_doc.py 拉取飞书文档内容
2. 保存到 requirements/REQ-xxx/extracted/prd.md 和 prd.json
3. 进入标准 9 步执行流程（Step 0.5 ~ Step 8）
4. 输出测试用例到 requirements/REQ-xxx/output/
```

> **注意**：
> - 支持 `docx` 和 `wiki` 两种链接格式
> - 文档中的图片会自动下载到 `extracted/images/feishu/`
> - AI 会对图片进行视觉分析并生成 `images-content.md`

### 4. 查看结果

```
用户: 请列出生成的测试用例文件
机器人: [Claude Code 执行 ls 命令...]
```

## 📚 参考文档

- [cc-connect 官方文档](https://github.com/chenhg5/cc-connect)
- [飞书平台配置指南](~/.cc-connect/feishu-setup.md)
- [配置文件示例](~/.cc-connect/config.toml)

## 🐛 故障排除

### 问题 1: cc-connect 无法启动

- 检查 Node.js 版本（需要 v14+）
- 确认 npm 全局安装权限
- 查看日志文件

### 问题 2: 飞书机器人无响应

- 检查 App ID 和 App Secret
- 确认应用已发布
- 检查网络连接

### 问题 3: Claude Code 命令执行失败

- 确认 Claude Code 已安装
- 检查工作目录权限
- 查看 Claude Code 日志

## 🎯 下一步

1. **配置飞书应用** - 按照 `feishu-setup.md` 步骤操作
2. **更新配置文件** - 替换占位符为实际值
3. **启动 cc-connect** - 使用启动脚本或命令行
4. **测试机器人** - 在飞书中发送 `/help` 命令
5. **生成测试用例** - 使用自然语言命令控制 Claude Code