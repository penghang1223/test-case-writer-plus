## Step 14: 知识提取（持续学习）

### 目的

从每次生成的测试用例中提取有价值的业务数据，沉淀到知识库，用于持续提升后续生成的准确性和覆盖率。

### 触发时机

- Step 13 输出格式化完成后

### 提取内容

```yaml
knowledge_extraction:
  business_entities:
    source: "prd.json, tech-design.json, 生成的测试用例"
    extract_fields:
      - 实体名称和描述
      - 字段列表（名称、类型、约束）
      - 状态机定义
      - 业务规则
    output: "knowledge/{module}.md"
    format: "Obsidian YAML frontmatter + Markdown"

  api_patterns:
    source: "tech-design.json 中的 api_definitions"
    extract_fields:
      - URL 模式（/api/{module}/{action}）
      - 请求参数结构
      - 响应格式
      - 错误码模式
    output: "knowledge/common.md"
    format: "Obsidian YAML frontmatter + Markdown"

  data_samples:
    source: "测试用例中的测试数据"
    extract_fields:
      - SKU 编码格式
      - 订单号格式
      - 典型测试数据值
      - 边界值样本
    output: "knowledge/{module}.md"

  platform_rules:
    source: "业务规则、校验逻辑"
    extract_fields:
      - 字段长度限制
      - 数值范围限制
      - 状态流转规则
      - 平台特定约束
    output: "knowledge/{module}.md"

  extraction_report:
    source: "本次知识提取全过程"
    output: "knowledge/reports/{YYYYMMDD}-{req_id}-知识提取.md"
    format: "Obsidian YAML frontmatter + Markdown"
```

### 提取流程

```yaml
extraction_steps:
  step_1_analyze_input:
    action: "分析本次输入的 PRD 和技术方案"
    extract:
      - 识别业务实体（Order, Inventory, Promotion等）
      - 识别 API 接口列表
      - 识别字段定义和约束
    
  step_2_compare_existing:
    action: "与现有知识库对比"
    check:
      - 实体是否已存在？
      - 字段是否有新增？
      - 规则是否有变更？
    
  step_3_update_knowledge_base:
    action: "更新知识库文件"
    rules:
      - 新实体: 创建新的 .md 文件
      - 字段新增: 追加到现有实体文件
      - 规则变更: 追加新规则，保留历史
      - API模式: 补充到 api-patterns 文件
    
  step_4_generate_report:
    action: "生成知识提取报告"
    output:
      - 本次提取的实体清单
      - 新增/变更的字段
      - 新增的业务规则
      - 更新的知识库文件列表
```

### 知识库文件更新示例

**更新 Order 实体**:
```markdown
## 新增字段（来自 REQ-XXX）

| 字段名 | 类型 | 必填 | 说明 | 来源 |
|--------|------|------|------|------|
| newField | string | N | 新字段说明 | REQ-XXX |

## 新增业务规则（来自 REQ-XXX）

```yaml
rule_id: ORDER-NEW-001
name: 新规则名称
source: REQ-XXX
description: 规则描述
```
```

### 与 Pattern 的联动

```yaml
知识驱动 Pattern 优化:
  场景: 从知识库识别到 Order 实体
  动作:
    - 自动触发 Order Risk Pattern
    - 自动触发 Inventory Risk Pattern（如有关联）
    - 自动应用订单状态机测试
    - 自动应用库存扣减测试
  
  场景: 从知识库识别到 promotion 接口
  动作:
    - 自动识别为 TK 促销活动
    - 自动应用时间边界测试
    - 自动应用自动延续测试
```

### 使用知识库提升生成质量

```yaml
场景1_字段类型识别:
  输入: "skuId 字段"
  知识库: sku-formats.md
  提升: 自动生成合法的 SKU 测试数据

场景2_状态机生成:
  输入: "订单状态流转"
  知识库: order.md 中的状态机定义
  提升: 自动生成完整的状态流转用例

场景3_API 模式识别:
  输入: "/api/order/edit-relation"
  知识库: upseller-apis.md
  提升: 自动识别为编辑配对接口，触发关联测试

场景4_业务规则应用:
  输入: "库存扣减"
  知识库: inventory.md 中的扣减规则
  提升: 自动生成并发扣减、幂等性测试
```

### 提取报告模板

```markdown
# 知识提取报告

## 本次提取摘要

- **需求**: REQ-XXX-需求名称
- **提取时间**: YYYY-MM-DD HH:mm:ss
- **知识库版本**: v1.X

## 实体更新

| 实体 | 操作 | 变更内容 |
|------|------|----------|
| Order | 更新 | 新增字段 xxx |
| Promotion | 新增 | 创建新实体文件 |

## API 模式更新

| 模块 | 新增接口 | 模式识别 |
|------|----------|----------|
| 订单 | /api/order/xxx | 编辑类接口 |

## 数据样本更新

| 类型 | 新增样本数 |
|------|-----------|
| SKU 编码 | 5 个 |

## 文件变更清单

- `business-entities/order.md` - 更新
- `business-entities/promotion.md` - 新增
- `api-patterns/upseller-apis.md` - 更新
```

---
