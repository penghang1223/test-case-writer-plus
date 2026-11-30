# 测试用例生成系统 - 操作指引

本文档说明如何使用测试用例生成系统快速生成高质量测试用例。

---

## 快速开始（3种方式）

### 方式1：从 input/ 目录生成（推荐）

**步骤1**：把需求文档放入 `input/prd/` 目录

```bash
# 用户操作：复制文档到input目录
cp "订单功能PRD.docx" test-case-writer-skill/input/prd/
```

**步骤2**：告诉AI生成测试用例

```
为 "input/prd/订单功能PRD.docx" 生成测试用例
```

**AI自动完成**：
1. 创建需求目录 `requirements/REQ-XXX-订单功能/`
2. 提取数据（Word → Markdown/JSON）
3. 按 [S0–S13 工作流](test-case-writer-skill/references/system/stage-workflow.md) 执行
4. 输出测试用例到 `output/current/test-cases/`

---

### 方式2：直接指定需求目录

如果需求目录已存在：

```
为 "requirements/REQ-001-订单支持更改商品配对信息" 重新生成测试用例
```

---

### 方式3：指定输出格式

```
为 "input/prd/订单功能PRD.docx" 生成测试用例，输出 XMind 格式
```

---

## 支持的输入格式

| 格式 | 扩展名 | 说明 |
|------|--------|------|
| Word文档 | .docx | PRD需求文档（推荐） |
| PDF文档 | .pdf | 支持OCR文字提取 |
| Excel表格 | .xlsx | API定义表格 |
| 图片 | .png/.jpg | 流程图/界面图（支持OCR） |

---

## 支持的输出格式

| 格式 | 扩展名 | 适用场景 |
|------|--------|----------|
| XMind | .md | 思维导图可视化（默认推荐） |
| Excel | .xlsx | 测试管理工具导入 |
| JSON | .json | 自动化测试框架集成 |
| CSV | .csv | 数据分析 |
| Markdown | .md | 文档化展示 |

---

## 工作模式选择

系统支持3种工作模式，根据需求复杂度自动或手动选择：

| 模式 | 用例数量 | 适用场景 | 如何指定 |
|------|----------|----------|----------|
| **快速模式** | ≤30条 | 简单接口（功能点≤3） | 说"快速模式" |
| **标准模式** | 30-80条 | 常规功能（功能点4-8） | 说"标准模式" |
| **深度模式** | 不设上限，宁多勿少 | 核心系统（功能点>8） | 说"深度模式"或"越全越好" |

**自动判断规则**（未指定模式时）：
- **默认 → 深度模式**（确保最全面覆盖）
- 用户显式说"快速模式" → 快速模式（功能点 ≤ 3，时间紧迫）
- 用户显式说"标准模式" → 标准模式（功能点 4-8，常规迭代）
- 涉及支付/库存/状态流转 → 建议深度模式（即使功能点少）

---

## 常用操作命令

### 生成测试用例

```bash
# 基础生成
为 "input/prd/订单功能PRD.docx" 生成测试用例

# 指定模式
为 "input/prd/订单功能PRD.docx" 生成测试用例，使用深度模式

# 指定格式
为 "input/prd/订单功能PRD.docx" 生成测试用例，输出Excel格式

# 指定目录（已存在的需求）
为 "requirements/REQ-001-订单功能" 重新生成测试用例
```

### PRD更新后重新生成

```bash
# PRD已更新，重新生成（自动创建新版本）
为 "input/prd/订单功能PRD.docx" 重新生成测试用例（已更新PRD）
```

### 批量生成

```bash
# 批量处理input目录下所有PRD
把 input/prd/ 目录下的所有PRD文档生成测试用例
```

---

## 目录结构说明

```
test-case-writer-skill/
│
├── input/                           # 【放原始文档】
│   ├── prd/                         # PRD需求文档
│   ├── tech-design/                 # 技术设计文档
│   └── images/                      # 相关图片
│
├── requirements/                    # 【生成的工作区】
│   └── REQ-{编号}-{需求名称}/
│       ├── input/                   # 原始文档副本
│       ├── extracted/               # 提取的结构化数据
│       │   ├── prd.md               # Word转Markdown
│       │   ├── prd.json             # 结构化数据
│       │   └── images/              # 提取的图片
│       └── output/                  # 生成的测试用例
│           ├── current/             # 【最新版本】
│           │   └── test-cases/
│           │       ├── README.md
│           │       └── {需求名}-{格式标识}.{扩展名}
│           ├── version-report.md    # 版本差异报告
│           └── versions/            # 【历史版本】
│               └── 2024-04-10-1/
│
└── test-case-writer-skill/          # 【系统配置】
    ├── references/system/           # 执行引擎
    ├── references/patterns/         # 测试模式
    └── references/quality/          # 质量校验
```

---

## 输出文件命名规范

所有生成的文件遵循统一命名：

```
{需求名}-{格式标识}.{扩展名}
```

**示例**：
- `订单支持更改商品配对信息-xmind.md`
- `库存同步功能-excel.xlsx`

**当前版本**：`output/current/test-cases/` 只保留最新版本
**历史版本**：`output/versions/` 归档所有历史版本

---

## 版本控制

### 首次生成
- 版本号：`YYYY-MM-DD-N`
- 输出到 `output/current/test-cases/`

### PRD更新后重新生成
- 自动检测变更
- 生成新版本号（`YYYY-MM-DD-N`）
- 归档旧版本到 `output/versions/{YYYY-MM-DD-N}/`
- 生成 `version-report.md` 差异报告

### 查看版本历史
```bash
cat requirements/REQ-XXX-*/output/version-report.md
ls requirements/REQ-XXX-*/output/versions/
```

---

## 质量校验机制

系统自动执行6项强制校验：

| 校验项 | 说明 | 失败处理 |
|--------|------|----------|
| **优先级分布** | P0/P1/P2/P3占比合规 | 自动降级/补充 |
| **风险覆盖** | 业务对象触发Risk Pattern | 补充风险用例 |
| **参数覆盖** | 边界值/枚举/必填全覆盖 | 补充参数用例 |
| **断言检查** | P0/P1用例有结构化断言 | 转换自然语言断言 |
| **图片覆盖** | 每张图片被至少1条用例引用 | 补充UI/API用例 |
| **UI元素覆盖** | 每个按钮/字段/状态变化有验证 | 补充交互用例 |

---

## 常见问题

### Q1: 生成的用例在哪里？

**A**: 在 `requirements/REQ-XXX-需求名/output/current/test-cases/` 目录

```bash
# 查看最新版本
ls requirements/REQ-001-*/output/current/test-cases/

# 查看版本历史
ls requirements/REQ-001-*/output/versions/
```

### Q2: 如何修改已生成的用例？

**A**: 建议重新生成而非手动修改：
1. 更新原始PRD文档
2. 运行："为 requirements/REQ-XXX-需求名 重新生成测试用例"

### Q3: 如何导出为Excel？

**A**: 
```
为 "input/prd/订单功能PRD.docx" 生成测试用例，输出Excel格式
```

或使用转换脚本：
```bash
python scripts/output/md2excel.py "requirements/REQ-XXX-需求名/extracted/test-cases.json" --output "./test-cases.xlsx"
```

### Q4: P0用例太多/太少怎么办？

**A**: 指定不同模式调整：
- P0太多 → 使用"标准模式"
- P0太少 → 使用"深度模式"

### Q5: 图片中的流程图能被识别吗？

**A**: 可以。Word文档中的图片会自动：
1. 提取到 `extracted/images/`
2. OCR识别文字内容
3. 追加到 `extracted/prd.md`

---

## 最佳实践

### 1. 首次使用
```bash
# 1. 准备PRD文档
cp "你的PRD.docx" test-case-writer-skill/input/prd/

# 2. 告诉AI生成
# "为 'input/prd/你的PRD.docx' 生成测试用例，使用深度模式"

# 3. 查看结果
# 文件在 requirements/REQ-XXX-你的需求/output/current/test-cases/
```

### 2. PRD迭代流程
```
更新PRD → 重新生成 → 查看version-report.md → 评审新增用例
```

### 3. 多人协作
- 不同需求独立目录：REQ-001-订单、REQ-002-库存
- 各自管理版本历史
- 通过version-report追踪变更

---

## 快速命令速查表

| 操作 | 命令示例 |
|------|----------|
| 基础生成 | `为 "input/prd/订单PRD.docx" 生成测试用例` |
| 深度模式 | `为 "input/prd/订单PRD.docx" 生成测试用例，使用深度模式` |
| 指定格式 | `为 "input/prd/订单PRD.docx" 生成测试用例，输出XMind格式` |
| 重新生成 | `为 "requirements/REQ-001-订单" 重新生成测试用例` |
| PRD更新 | `为 "input/prd/订单PRD.docx" 重新生成测试用例（已更新）` |
| 批量生成 | `把 input/prd/ 目录下的所有PRD生成测试用例` |

---

## 系统架构（了解原理）

```
输入 → Step1:知识上下文 → Step2:数据提取 → Step3:需求验证 → Step4:图片分析闸门
     → Step5:输入分类 → Step6:技术方案分析 → Step7:Pattern路由
     → Step8:风险叠加 → Step9:扩展生成 → Step10:去重规范
     → Step11:优先级判定 → Step12:覆盖验证 → Step13:输出格式化
     → Step14:知识沉淀 → Step15:自动归档推送 → 输出
```

**核心文件**：
- `stage-workflow.md` — S0–S13 工作流
- `pattern-registry.md` — Pattern注册中心
- `quality-checks.md` — 6项强制校验

---

**文档版本**: v1.1  
**最后更新**: 2026-05-09

---

## 知识层管理（/update-knowledge）

### 背景

系统采用双层知识架构：
- `raw-knowledge/` — 原始数据层，手动放入业务知识文档
- `knowledge/` — 知识层，由 LLM 从原始数据层自动提炼

### 使用流程

**步骤 1**：把业务知识文档放入原始数据层

```bash
# 将文档放入对应模块目录
cp "CHANNEL_A产品需求.docx" raw-knowledge/01-product/
cp "订单技术方案.docx" raw-knowledge/02-order/
```

**步骤 2**：触发知识层更新

```
/update-knowledge product          # 更新产品模块知识
/update-knowledge order            # 更新订单模块知识
/update-knowledge all              # 更新所有模块知识
```

**步骤 3**：AI 执行以下操作
1. 读取 raw-knowledge/ 下指定模块的所有文档
2. 提取业务逻辑、状态机、API定义、平台差异
3. 更新对应的 knowledge/{module}.md 文件
4. 输出变更摘要报告

### 变更报告格式

```
## 知识层更新报告 - product 模块

### 新增
- [PROD-ML-002] CHANNEL_A产品支持箱唛信息（来源：CHANNEL_A产品需求.docx）

### 变更
- 产品状态机：新增"审核中→已驳回"状态转换（来源：订单技术方案.docx）

### 废弃
- ~~[PROD-OLD-001] 旧版批量编辑规则~~（DEPRECATED: 2026-05-09 由 CHANNEL_A产品需求.docx 废弃）

### 统计
- 新增规则: 2 条
- 变更规则: 1 条
- 废弃规则: 1 条
- 更新时间: 2026-05-09
```

### 支持的模块

| 模块命令 | 对应目录 | 知识文件 |
|----------|----------|----------|
| `/update-knowledge product` | raw-knowledge/01-product/ | knowledge/product.md |
| `/update-knowledge order` | raw-knowledge/02-order/ | knowledge/order.md |
| `/update-knowledge procurement` | raw-knowledge/03-procurement/ | knowledge/procurement.md |
| `/update-knowledge inventory` | raw-knowledge/04-inventory/ | knowledge/inventory.md |
| `/update-knowledge customer-service` | raw-knowledge/05-customer-service/ | knowledge/customer-service.md |
| `/update-knowledge data` | raw-knowledge/06-data/ | knowledge/data.md |
| `/update-knowledge finance` | raw-knowledge/07-finance/ | knowledge/finance.md |
| `/update-knowledge all` | 所有目录 | 所有知识文件 |
