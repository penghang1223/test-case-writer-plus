# 输出格式化与版本控制（Step 13）

> 本文件是 [execution-engine.md](execution-engine.md) 的子文档。

- 上一阶段：[用例生成流程（Step 6-12）](generation-flow.md)
- 下一阶段：[归档推送流程（Step 14-15）](archive-push-flow.md)

---

## Step 13: 输出格式化

### 版本控制（基于日期的新方案）

**版本号格式**：`YYYY-MM-DD-N`（日期 + 当日序号）

**优点**：
- 一眼看出时间顺序
- 同一天多次生成不冲突
- 与 Git 提交历史对应
- 无需手动决定 major/minor

```yaml
version_control:
  step_1_detect: "检测历史版本（读取 versions/ 目录）"
  step_2_generate_version: "生成新版本号"
    format: "YYYY-MM-DD-N"
    examples:
      - "2025-04-10-1"   # 4月10日第1次生成
      - "2025-04-10-2"   # 4月10日第2次生成
      - "2025-04-13-1"   # 4月13日第1次生成

  step_3_move_current: "归档旧版本到 versions/"
    condition: "current/ 目录已存在（再次生成时）"
    action: "mv current/ versions/{previous_version}/"
    note: "首次生成时 current/ 不存在，跳过此步，不创建冗余副本"

  step_4_create_current: "创建新的 current/ 目录"
    structure:
      current/:               # 【当前版本】固定目录名，始终指向最新
        test-cases/          # 测试用例文件（不含版本号，简化使用）
          {需求名}-{格式标识}.{扩展名}   # 示例: 订单功能-xmind.md
          README.md          # 当前版本说明
        images/              # 图片符号链接

  step_5_generate_report: "生成版本报告"
    output:
      - "version-history.md"   # 所有版本历史总览
      - "version-latest.md"    # 最新版本与前版本的对比
```

### 目录结构对比

**旧方案（混乱）**：
```
output/
├── test-cases/              # 当前版本，但文件名带版本号
│   ├── 需求-v3.1-xmind.md   # 版本号在文件名中
│   └── README.md            # 版本历史
├── versions/
│   ├── v1.0_20250410/       # 版本号格式不一致
│   └── v2.0_20250410/       # 同一天多个版本难以区分顺序
└── version-report.md        # 仅对比两个版本
```

**新方案（清晰）**：
```
output/
├── current/                 # 【当前版本】固定目录名
│   └── test-cases/
│       ├── 需求-xmind.md    # 文件名不含版本号，始终是最新
│       └── README.md        # 当前版本信息
│
├── versions/                # 【历史版本】
│   ├── 2025-04-10-1/        # 第1次生成
│   ├── 2025-04-10-2/        # 第2次生成（同日下午）
│   ├── 2025-04-13-1/        # 4月13日生成
│   └── 2025-04-14-1/        # 4月14日生成
│
├── version-history.md       # 【版本历史总览】所有版本对比
└── version-latest.md        # 【最新对比】本次 vs 上次
```

### 用户模板路由（Step 13 前置步骤）

**在输出格式化前，先确定使用哪个模板。**

模板搜索路径（按优先级）：
1. `assets/templates/user/{用户名}-{格式}.md` — 用户定制模板
2. `assets/templates/user/default-{格式}.md` — 用户默认模板
3. `assets/templates/{格式}-template.md` — 系统默认模板（兜底）

触发规则：
- "用张三的模板" / "按张三的格式" → 匹配 `user/张三-xmind.md`
- "用李四的Excel格式" → 匹配 `user/李四-excel.md`
- "用默认模板" → 匹配 `user/default-xmind.md`
- 未指定任何模板 → 回退到系统模板 `xmind-template.md`

可定制项：用例编号规则、字段顺序、是否显示优先级、模块标题格式、用例分隔方式、统计表格样式

### 输出格式
```yaml
output_formats:
  markdown:
    description: "标准 Markdown 格式"
    use_case: "文档化展示、Git 管理"
    
  xmind_markdown:
    description: "XMind 可导入的 Markdown 格式"
    use_case: "思维导图展示、评审"
    default: true
    import_method: "XMind -> 文件 -> 导入 -> Markdown"
    format_spec: "references/schemas/output-schema.md#XMind 思维导图格式"
    critical_rules:
      - "文件必须以 # 一级标题 开头（XMind中心节点），禁止直接从 ## 二级标题开始"
      - "用例必须使用列表形式: `- TC-XXX：`"
      - "优先级放在用例属性中: `  - **优先级**: P0`"
      - "模块带优先级标签: `## 一、[P0] 模块名`"
      - "禁止用标题形式写用例: `### TC-XXX-P0:`"
  
  xmind_file:
    description: "XMind 原生二进制文件"
    use_case: "直接用 XMind 软件打开"
    extension: ".xmind"
    generator: "scripts/output/xmind.py"
```

### 文件头部（强制）

每个测试用例文件必须以 `# 标题` 开头（XMind 思维导图中心节点），格式如下：

```markdown
# {需求名} - 测试用例

> 需求目录: {requirements/REQ-XXX-需求名称}
> 生成日期: {YYYY-MM-DD}
> 模式: {deep/full/fast}

---

## 一、[P0] 模块名
...
```

**禁止直接从 `## 二级标题` 开始**，必须有 `# 一级标题` 作为文件入口。

### 文件命名规范（强制）

**current/ 目录中的文件（无版本号）**：
```
{需求名}-{格式标识}.{扩展名}
```

| 元素 | 格式 | 示例 |
|------|------|------|
| 需求名 | 中文需求名 | `订单支持更改商品配对信息` |
| 格式标识 | xmind/excel/json/csv | `xmind` |
| 扩展名 | .md/.xlsx/.json/.xmind | `.md` |

**正确示例（current/ 目录）**：
```
订单支持更改商品配对信息-xmind.md
库存同步功能-excel.xlsx
支付接口测试-json.json
```

**versions/ 目录中的文件（保留版本号）**：
```
versions/2025-04-10-1/test-cases/订单支持更改商品配对信息-xmind.md
versions/2025-04-10-2/test-cases/订单支持更改商品配对信息-xmind.md
```

**禁止的命名**（会导致混乱）：
```
❌ 订单支持更改商品配对信息-v3.1-xmind.md     (current/ 中不需要版本号)
❌ 订单支持更改商品配对信息-XMind格式.md       (主观描述)
❌ 补充测试用例-API数据库库存.md              (无法关联需求)
❌ test-cases-final.md                        (无需求名)
```

### 歧义清单输出（非阻塞，内联到用例文件）

Step 13 输出测试用例时，如存在歧义清单则追加到用例文件末尾，作为独立模块。
清单需按类型分组展示：歧义（ambiguity）、AI 不理解（not_understood）、需确认（needs_confirmation）。

```yaml
ambiguity_output:
  condition: "extracted/ambiguities.json 存在且非空"
  action: |
    1. 读取 extracted/ambiguities.json
    2. 按 type 分组：歧义 → AI不理解 → 需确认
    3. 追加到测试用例文件末尾，作为独立章节（如 "## 十一、歧义问题清单"）
    4. 格式：AMB-XXX 编号，列表嵌套结构（类型/严重度/位置/问题/影响/建议确认方式）
    5. AI不理解项标注为"AI 不理解，需人工解答"；需确认项标注为"AI 的理解（待确认）"
    6. 不使用表格，格式与用例保持一致
  output_file: "同测试用例文件（如 需求名-xmind.md）"
  on_empty: "不生成歧义模块，不提示"
  blocking: false  # 不阻塞流程
```

---
