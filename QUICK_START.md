# 🚀 快速启动指南

## ✅ 配置完成

cc-connect 已经配置完成，可以开始使用飞书机器人控制 Claude Code。

## 🎯 立即开始

### 1. 启动 cc-connect

```bash
# 方法 1: 使用快速启动脚本
scripts\cc-connect-quick-start.bat

# 方法 2: 直接命令行
cc-connect
```

### 2. 在飞书中使用

启动后，打开飞书，找到你的机器人，发送以下命令：

```
/help
```

### 3. 开始对话

```
用户: /help
机器人: 显示帮助信息

用户: /new test-case
机器人: 创建新会话

用户: 请帮我生成测试用例
机器人: [Claude Code 执行测试用例生成]
```

## 📱 飞书机器人命令

### 基本命令
- `/help` - 显示帮助信息
- `/new` - 开始新会话
- `/list` - 列出所有会话
- `/switch <id>` - 切换会话
- `/current` - 显示当前会话

### 目录控制
- `/dir` - 显示当前工作目录
- `/dir <path>` - 切换到指定路径
- `/dir reset` - 重置为默认目录

### 模型控制
- `/model` - 列出可用模型
- `/model switch <alias>` - 切换模型
- `/mode` - 显示权限模式
- `/mode yolo` - 自动批准所有工具

### 定时任务
- `/cron add "0 6 * * *" "任务描述"` - 添加定时任务
- `/cron list` - 列出定时任务

## 🎯 测试用例生成示例

### 场景 1: 生成测试用例
```
用户: /new test-case-gen
机器人: 已创建新会话 "test-case-gen"

用户: /dir C:\Users\admin\Desktop\test-case-writer-plus
机器人: 工作目录已切换

用户: 请根据 input/prd/ 目录下的 PRD 生成测试用例
机器人: [Claude Code 执行测试用例生成流程...]
```

### 场景 2: 分析需求
```
用户: 请分析 extracted/prd.json 中的需求
机器人: [Claude Code 读取并分析需求...]
```

### 场景 3: 运行测试脚本
```
用户: 请运行测试脚本
机器人: [Claude Code 执行测试脚本...]
```

## 🔧 故障排除

### 问题 1: cc-connect 无法启动
- 检查 Node.js 版本（需要 v14+）
- 确认 npm 全局安装权限
- 查看日志：`~/.cc-connect/logs/cc-connect.log`

### 问题 2: 飞书机器人无响应
- 检查 App ID 和 App Secret 是否正确
- 确认应用已发布
- 检查网络连接

### 问题 3: Claude Code 命令执行失败
- 确认 Claude Code 已安装
- 检查工作目录权限
- 查看 Claude Code 日志

## 📚 参考文档

- [cc-connect 官方文档](https://github.com/chenhg5/cc-connect)
- [飞书配置指南](~/.cc-connect/feishu-setup.md)
- [集成说明](CC_CONNECT_INTEGRATION.md)

## 🎯 下一步

1. **启动 cc-connect** - 运行启动脚本
2. **测试机器人** - 在飞书中发送 `/help`
3. **生成测试用例** - 使用自然语言命令
4. **探索更多功能** - 查看帮助文档

现在你已经完成了所有配置，可以开始使用飞书机器人控制 Claude Code 了！