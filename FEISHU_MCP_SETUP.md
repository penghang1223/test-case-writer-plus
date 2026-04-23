# 飞书 MCP 集成方案 - 稳定版

## 问题解决

本方案解决以下问题：
1. ✅ cc-connect 容易断开连接
2. ✅ extract_feishu_doc.py 数据提取不全
3. ✅ 图片无法识别下载

---

## 方案架构

```
test-case-writer-skill/
├── mcp-feishu-server/          # 【新增】飞书 MCP 服务器
│   └── feishu_mcp_server.py    # Python 实现的稳定版 MCP 服务器
│
├── scripts/
│   ├── extract_feishu_doc.py    # 旧版本（保留备份）
│   └── extract_feishu_doc_v2.py # 【新增】修复增强版提取脚本
│
└── ~/.claude/mcp-servers.json   # 【更新】添加 feishu MCP 配置
```

---

## 使用方法

### 方法 1: 使用 MCP 工具（推荐，最稳定）

在 Claude Code 中直接使用飞书 MCP 工具：

```
请使用 feishu_read_doc 工具读取这个飞书文档：
https://xxx.feishu.cn/docx/AbCdEfG
```

MCP 工具会自动调用 `extract_feishu_doc_v2.py` 提取文档内容。

---

### 方法 2: 直接调用修复版脚本

```bash
python scripts/extract_feishu_doc_v2.py <飞书文档链接> <需求目录>
```

示例：
```bash
python scripts/extract_feishu_doc_v2.py "https://xxx.feishu.cn/docx/AbCdEfG" requirements/REQ-001-xxx
```

---

## extract_feishu_doc_v2.py 改进点

| 问题 | 旧版本 | v2 新版本 |
|------|--------|-----------|
| 数据提取不全 | 仅支持部分 block 类型 | 支持 30+ 种 block 类型 |
| 图片下载 | 不稳定，经常失败 | 带重试机制，指数退避 |
| Token 管理 | 每次都刷新 | 2 小时缓存 |
| 错误处理 | 容易崩溃 | 优雅降级，多字段尝试 |
| 表格解析 | 经常失败 | 兼容新旧 API |
| 嵌套结构 | 深度限制 | 支持 5 层嵌套 |

---

## v2 版本特性

### 1. 稳定性增强
- ✅ API 请求带 3 次重试
- ✅ 指数退避策略（1s, 2s, 4s）
- ✅ Token 缓存 2 小时
- ✅ 多字段名兼容

### 2. 数据完整性
- ✅ 支持 30+ 种飞书 block 类型
- ✅ 完整的表格解析
- ✅ 图片完整下载
- ✅ 嵌套列表完整保留
- ✅ Callout、图表等特殊块支持

### 3. 图片处理
- ✅ 自动下载到 `extracted/images/feishu/`
- ✅ 同步到 `output/images/feishu/`
- ✅ Markdown 引用正确
- ✅ prd.json 包含图片元数据

---

## MCP 服务器工具

### feishu_read_doc
读取飞书文档并保存到指定目录。

**参数:**
- `url` (必填): 飞书文档链接
- `output_dir` (可选): 输出目录

**返回:**
- JSON 格式的提取结果
- 包含 Markdown、图片、章节等信息

### feishu_send_message
发送飞书消息。

**参数:**
- `chat_id` (必填): 会话 ID
- `content` (必填): 消息内容

---

## 配置文件

确保 `~/.cc-connect/config.toml` 存在并包含：

```toml
app_id = "cli_xxxxxxxxxx"
app_secret = "xxxxxxxxxxxxxxxxxxxxxx"
```

---

## 验证安装

1. 重启 Claude Code 以加载 MCP 配置
2. 在对话中输入：
   ```
   列出可用的 MCP 工具
   ```
3. 应该能看到 `feishu_read_doc` 和 `feishu_send_message`

---

## 测试用例生成流程（新版）

```
用户: 请根据这个飞书文档生成测试用例
     https://xxx.feishu.cn/docx/AbCdEfG

Claude:
  1. 使用 feishu_read_doc 工具读取文档
  2. 保存到 requirements/REQ-xxx/extracted/
  3. 执行 Step 0.5 需求验证
  4. 执行 9 步生成流程
  5. 输出测试用例
```

---

## 故障排查

### 问题: MCP 服务器未加载

**解决:**
1. 检查 `~/.claude/mcp-servers.json` 格式正确
2. 重启 Claude Code
3. 查看 Claude Code 日志

### 问题: 提取失败

**解决:**
1. 确认 `~/.cc-connect/config.toml` 配置正确
2. 确认飞书应用有 `docx:document:readonly` 权限
3. 确认文档已发布或应用已添加到文档协作者

### 问题: 图片未下载

**解决:**
1. 检查网络连接
2. 确认飞书应用有 `drive:drive:readonly` 权限
3. 查看输出目录权限

---

## 回退方案

如果 v2 版本有问题，可以回退到旧版本：

```bash
# 重命名旧版本（如果已覆盖）
python scripts/extract_feishu_doc.py <链接> <目录>
```

---

## 下一步

1. 重启 Claude Code 加载 MCP 配置
2. 测试 `feishu_read_doc` 工具
3. 生成测试用例验证完整性
