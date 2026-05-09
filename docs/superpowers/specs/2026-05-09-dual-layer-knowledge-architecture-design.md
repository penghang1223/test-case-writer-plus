# 双层知识架构设计

**日期**: 2026-05-09
**状态**: 待审核
**作者**: Claude

---

## 背景与痛点

### 当前问题

1. **知识库数据臃肿且利用率低**：`knowledgebase/` 有 61 个内容文件 + `_raw/` 数百个原始文件，但大量目录（04-13）是空壳。AI 加载了大量冗余内容，关键信息被稀释。

2. **Upseller 多模块多平台业务逻辑复杂**：产品、订单、采购、库存、客服、数据、财务，每个模块下又有美客多、虾皮、亚马逊等多个平台。现有知识库没有清晰的模块/平台分层。

3. **商品与产品概念混淆**：`Product.md` 实体同时承载了"商品"（SKU/Item）和"产品"（Product）两个概念，导致生成用例时缺少重点业务逻辑、状态流转、触发条件等。

4. **知识层数据不新**：知识库数据可能不是最新的，与当前 PRD/技术方案存在差异，AI 无法判断以哪个为准。

### 设计目标

- 建立**原始数据层**（你手动放文档）+ **知识层**（LLM 自动维护）的双层架构
- 知识层是**辅助参考**，不是 PRD 的替代品
- PRD/技术方案是主数据，冲突时以 PRD 为准
- 知识层以 PRD 新内容反向更新，保持最新
- 用例生成时 AI 只加载精简匹配的知识模块

---

## 一、目录结构

### 原始数据层（raw-knowledge/）

你手动把业务知识文档按模块放入此目录。

```
raw-knowledge/
├── 01-product/              # 产品模块原始数据
│   ├── 美客多产品需求.docx
│   ├── 虾皮产品需求.docx
│   └── 亚马逊产品差异.docx
├── 02-order/                # 订单模块原始数据
├── 03-procurement/          # 采购模块原始数据
├── 04-inventory/            # 库存模块原始数据
├── 05-customer-service/     # 客服模块原始数据
├── 06-data/                 # 数据模块原始数据
├── 07-finance/              # 财务模块原始数据
└── 99-common/               # 通用知识（跨模块共用）
```

模块编号与 Upseller 业务模块一一对应。

### 知识层（knowledge/）

由 LLM 从原始数据层自动提炼生成，是 AI 生成用例时的参考知识。

```
knowledge/
├── _index.yaml              # 模块索引（声明各模块关键词、包含文件）
├── product.md               # 产品模块知识
├── order.md                 # 订单模块知识
├── procurement.md           # 采购模块知识
├── inventory.md             # 库存模块知识
├── customer-service.md      # 客服模块知识
├── data.md                  # 数据模块知识
├── finance.md               # 财务模块知识
├── common.md                # 通用知识
└── state-machines/          # 状态机专项
    ├── product-states.md
    ├── order-states.md
    ├── procurement-states.md
    └── inventory-states.md
```

### 历史知识库处理

- 保留现有 `knowledgebase/` 作为历史归档，不删除
- 不再在执行引擎中引用，改为仅手动查阅时使用

---

## 二、知识层文件格式

每个 `knowledge/*.md` 文件统一模板（不限制行数，以"生成用例能用上"为标准）：

```yaml
---
module: product
updated_at: 2026-05-09
source_files:
  - raw-knowledge/01-product/美客多产品需求.docx
  - raw-knowledge/01-product/虾皮产品需求.docx
version: 1.0
---
```

### 内容区块

| 区块 | 内容 | 用途 |
|------|------|------|
| **1. 实体定义** | Product vs SKU 的完整定义、字段、各平台结构差异 | 明确概念边界，防止用例混淆 |
| **2. 状态机（完整）** | 各状态、所有转换条件、前置/后置条件、禁止转换场景、平台差异 | 覆盖状态流转测试场景 |
| **3. 历史业务规则** | 已有的隐含规则、PRD 可能没提到的隐藏逻辑、标注来源需求/版本 | 补全 PRD 未提及但实际存在的约束 |
| **4. 历史缺陷与坑** | 曾经出过 bug 的场景、容易被 PRD 遗漏的边缘情况 | 提醒易遗漏风险点 |
| **5. API 列表** | 接口路径、方法、参数、响应、错误码、边界值、枚举值 | 补充 PRD 未详细描述的接口细节 |
| **6. 测试场景参考** | 正向/异常/边界场景库、历史缺陷场景（防回归） | 提供标准场景参考 |
| **7. 模块间交互** | 与其他模块的关联影响点（产品→订单、产品→库存等） | 发现跨模块测试场景 |

### 状态机文件（state-machines/*.md）

单独存放，因为这是 AI 最需要精确信息的地方：

```yaml
---
entity: product
module: product
updated_at: 2026-05-09
---
```

包含：
- 状态列表（每个状态的详细说明）
- 转换矩阵（源状态 → 目标状态 → 触发条件 → 前置条件 → 后置条件）
- 禁止转换场景 + 预期错误表现
- 各平台状态差异对照表

### 模块索引（_index.yaml）

```yaml
modules:
  product:
    keywords: [产品, 商品, product, sku, item, 美客多, 虾皮, 亚马逊, 刊登, 配对]
    file: knowledge/product.md
    state_machine: knowledge/state-machines/product-states.md
  order:
    keywords: [订单, order, 下单, 取消, 退款, 同步]
    file: knowledge/order.md
    state_machine: knowledge/state-machines/order-states.md
  # ... 其他模块
```

用于 Step -1 关键词快速匹配。

---

## 三、知识层更新流程（/update-knowledge）

### 触发方式

用户手动触发，每次放入新文档后执行。

### 命令

```
/update-knowledge [模块名]

示例：
/update-knowledge product        # 只更新产品模块
/update-knowledge all            # 更新所有模块
```

### 执行步骤

```
用户放入新文档到 raw-knowledge/01-product/
        ↓
用户触发 /update-knowledge product
        ↓
Step 1: LLM 读取 raw-knowledge/01-product/ 下的所有文档
        ↓
Step 2: 提取业务逻辑、状态机、API定义、平台差异、规则
        ↓
Step 3: 与现有 knowledge/product.md 对比
  - 新增内容 → 追加到对应区块
  - 变更内容 → 更新对应区块，标注变更来源
  - 废弃内容 → 标记为 ~~DEPRECATED: 日期 + 来源~~，不直接删除
        ↓
Step 4: 更新 knowledge/state-machines/ 下的状态机文件
        ↓
Step 5: 更新 knowledge/_index.yaml 的版本号和 source_files
        ↓
Step 6: 输出变更摘要报告（新增/变更/废弃项）
```

### 关键规则

- **不删除历史内容**：废弃项标记 `~~DEPRECATED: 2026-05-09 由 REQ-XXX 废弃~~`
- **必须输出变更报告**：方便审核
- **支持增量/全量更新**：增量更新指定模块，全量更新所有模块

---

## 四、与用例生成流程的集成

### 仅影响 Step -1（知识上下文）

Step 0 ~ Step 9 流程完全不受影响。

### 新的 Step -1 执行流程

```yaml
step_-1_knowledge_context:
  step_1_extract_keywords:
    source: "prd.json metadata.title + business_objects"
    action: "提取需求关键词（模块名、业务实体、平台、操作类型）"

  step_2_match_index:
    action: "用关键词匹配 knowledge/_index.yaml"
    method: "关键词模糊匹配，确定需要加载的知识模块"

  step_3_load_knowledge:
    action: "加载匹配的知识层文件"
    example: "PRD涉及'产品'、'美客多' → 加载 product.md + state-machines/product-states.md"

  step_4_inject_context:
    action: "将知识注入 execution_context.knowledge"
    output: "knowledge_report.md: 列出加载的知识文件"

  step_5_conflict_detection:
    action: "在后续步骤中，发现 PRD 与知识层冲突时"
    rule: "以 PRD 为准，记录冲突项到 output/knowledge-conflicts.md"
```

### 输出

- `execution_context.knowledge` 填充完成
- `knowledge_report.md`：列出加载的知识文件及匹配得分
- `output/knowledge-conflicts.md`（如有冲突）：PRD 与知识层的差异项

### 用例生成后的知识层更新提示

用例生成完成后，如果检测到知识层冲突或 PRD 包含新知识：

```
检测到以下知识层可能需要更新：
1. [product.md] PRD 新增了"产品配对支持箱唛"规则，知识层未包含
2. [product-states.md] PRD 新增了"审核中→已驳回"状态转换

是否执行 /update-knowledge product 更新知识层？(y/n)
```

---

## 五、商品与产品概念分离

### 问题

当前 `Product.md` 同时承载了 Product（产品）和 SKU/Item（商品）两个概念。

### 解决方案

在 `knowledge/product.md` 中明确区分：

```markdown
## 1. 实体定义

### Product（产品）
- 定义：产品的抽象概念，对应 Product/UP
- 美客多：Family（产品家族）/ UP（产品信息）
- 虾皮：Product（产品）
- 亚马逊：ASIN（产品标识）

### SKU（商品）
- 定义：可销售的最小单元，对应 Item/SKU
- 美客多：Item（销售信息）
- 虾皮：SKU（单品）
- 亚马逊：SKU（单品）

### 关系
- 一个 Product 下有多个 SKU
- Product 关注产品属性（分类、品牌、规格）
- SKU 关注销售属性（价格、库存、变体）
```

---

## 六、文件变更清单

### 新增文件/目录

| 路径 | 内容 |
|------|------|
| `raw-knowledge/` | 原始数据层目录（7 个模块子目录 + 99-common） |
| `knowledge/` | 知识层目录（7 个模块文件 + state-machines/ + _index.yaml） |
| `knowledge/state-machines/` | 状态机文件目录 |
| `knowledge/_index.yaml` | 模块索引文件 |

### 修改文件

| 路径 | 变更 |
|------|------|
| `test-case-writer-skill/references/system/execution-engine.md` | Step -1 改为从 `knowledge/` 加载 |
| `test-case-writer-skill/SKILL.md` | 更新文档加载顺序说明 |
| `CLAUDE.md` | 更新知识库相关章节 |
| `OPERATIONS.md` | 新增 /update-knowledge 操作说明 |

### 保留不变

| 路径 | 说明 |
|------|------|
| `knowledgebase/` | 历史归档，不再在执行引擎中引用 |
| Step 0 ~ Step 9 | 流程完全不变 |

---

## 七、自审

### 1. Placeholder 扫描

无 "TBD"、"TODO" 或未完成的章节。

### 2. 内部一致性

- 原始数据层只读，知识层由 LLM 维护，PRD/技术方案优先级高于知识层——三者关系清晰，无矛盾
- Step -1 的变更不影响 Step 0 ~ Step 9——已明确标注

### 3. 范围检查

本设计覆盖：目录结构、文件格式、更新流程、流程集成、概念分离、文件变更。范围适合一个实现计划。

### 4. 歧义检查

- "生成用例时用 PRD 为准"——已明确：冲突时以 PRD 为准，记录冲突到 `output/knowledge-conflicts.md`
- "知识层更新触发"——已明确：用户手动触发 `/update-knowledge`，不是自动生成用例时自动触发
- "不限制行数"——已明确：知识层以"生成用例能用上"为标准，宁全不简

---

## 用户审核

设计文档已编写完成，请审核并确认是否可以进入实现计划阶段。
