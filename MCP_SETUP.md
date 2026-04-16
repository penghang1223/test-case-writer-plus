# MCP 服务器配置指南

## ✅ 已安装的 MCP 服务器

### 1. Chrome DevTools MCP
- **包名**: `chrome-devtools-mcp`
- **状态**: ✅ 已安装
- **用途**: Chrome 浏览器调试和自动化

### 2. Filesystem MCP
- **包名**: `@modelcontextprotocol/server-filesystem`
- **状态**: ✅ 已安装并运行
- **用途**: 文件系统访问（C 盘）
- **命令**: `npx -y @modelcontextprotocol/server-filesystem C:\\`

### 3. GitHub MCP
- **包名**: `@modelcontextprotocol/server-github`
- **状态**: ✅ 已安装并运行
- **用途**: GitHub 仓库操作
- **命令**: `npx -y @modelcontextprotocol/server-github`
- **环境变量**: `GITHUB_TOKEN`

### 4. Memory MCP
- **包名**: `@modelcontextprotocol/server-memory`
- **状态**: ✅ 已安装并运行
- **用途**: 知识图谱存储和检索
- **命令**: `npx -y @modelcontextprotocol/server-memory`

## ⚠️ 需要配置的 MCP 服务器

### 1. Brave Search MCP
- **包名**: `@modelcontextprotocol/server-brave-search`
- **状态**: ⚠️ 需要 API 密钥
- **环境变量**: `BRAVE_API_KEY`
- **配置**: 在 `mcp-servers.json` 中设置

### 2. PostgreSQL MCP
- **包名**: `@modelcontextprotocol/server-postgres`
- **状态**: ⚠️ 需要数据库 URL
- **配置**: 在 `mcp-servers.json` 中设置数据库连接字符串

### 3. Slack MCP
- **包名**: `@modelcontextprotocol/server-slack`
- **状态**: ⚠️ 需要 Slack 凭证
- **环境变量**: `SLACK_BOT_TOKEN`, `SLACK_TEAM_ID`
- **配置**: 在 `mcp-servers.json` 中设置

### 4. Google Drive MCP
- **包名**: `@modelcontextprotocol/server-gdrive`
- **状态**: ⚠️ 需要认证
- **配置**: 运行 `npx -y @modelcontextprotocol/server-gdrive auth`

## ❌ 不可用的 MCP 服务器

1. **server-git** - 包不存在
2. **server-fetch** - 包不存在
3. **server-playwright** - 包不存在
4. **server-sqlite** - 包不存在
5. **server-sentry** - 包不存在

## 🔧 配置步骤

### 1. 配置环境变量

创建环境变量文件 `C:\Users\admin\.mcp-env`：

```bash
# GitHub Token
set GITHUB_TOKEN=your_github_token_here

# Brave API Key
set BRAVE_API_KEY=your_brave_api_key_here

# Slack 凭证
set SLACK_BOT_TOKEN=your_slack_bot_token_here
set SLACK_TEAM_ID=your_slack_team_id_here

# PostgreSQL 数据库
set DATABASE_URL=postgresql://user:password@localhost/dbname
```

### 2. 更新 MCP 配置文件

编辑 `.claude\mcp-servers.json`，替换占位符为实际值：

```json
{
  "mcpServers": {
    "github": {
      "env": {
        "GITHUB_TOKEN": "your_actual_github_token"
      }
    },
    "brave-search": {
      "env": {
        "BRAVE_API_KEY": "your_actual_brave_api_key"
      }
    }
  }
}
```

### 3. 重启 cc-connect

```bash
# 停止当前运行的 cc-connect
scripts\stop-cc-connect.bat

# 重新启动
scripts\cc-connect-quick-start.bat
```

## 🎯 在 Claude Code 中使用 MCP

### 基本命令

```
用户: 使用 filesystem 服务器列出 C:\ 目录
用户: 使用 github 服务器查看仓库
用户: 使用 memory 服务器存储信息
用户: 使用 brave-search 搜索信息
```

### 示例对话

```
用户: 使用 filesystem 服务器列出 C:\Users\admin\Desktop 目录
机器人: [Claude Code 使用 filesystem MCP 服务器...]

用户: 使用 github 服务器查看我的仓库
机器人: [Claude Code 使用 github MCP 服务器...]

用户: 使用 memory 服务器记住我的偏好设置
机器人: [Claude Code 使用 memory MCP 服务器...]
```

## 🔍 故障排除

### 问题 1: MCP 服务器无法启动

- 检查环境变量是否设置正确
- 确认网络连接正常
- 查看日志文件：`~/.cc-connect/logs/cc-connect.log`

### 问题 2: 权限错误

- 确认文件系统权限
- 检查 API 密钥权限
- 验证数据库连接权限

### 问题 3: 版本兼容性

- 某些 MCP 服务器已弃用
- 考虑使用替代方案
- 查看官方文档获取最新信息

## 📚 参考文档

- [MCP 官方文档](https://modelcontextprotocol.io)
- [cc-connect 文档](https://github.com/chenhg5/cc-connect)
- [Claude Code 文档](https://docs.anthropic.com/claude/code)

## 🎯 下一步

1. **配置环境变量** - 设置 API 密钥和凭证
2. **更新配置文件** - 替换占位符为实际值
3. **重启服务** - 重新启动 cc-connect
4. **测试功能** - 在飞书中测试 MCP 服务器

需要我帮你配置具体的 API 密钥吗？