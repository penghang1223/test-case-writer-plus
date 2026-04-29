---
entity_type: 业务实体
platform: UpSeller
source_req: REQ-XXX
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
risk_level: P1
status: active
related_entities: []
tags: [entity]
version: "1.0"
---

# {EntityName} {中文名}

## 实体定义

{实体描述}

## 数据库表结构

### 主表: t_{table_name}

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|

## 状态机

```mermaid
stateDiagram-v2
    [*] --> state1
    state1 --> state2
```

### 状态定义

| 状态值 | 中文名 | 说明 |
|--------|--------|------|

## 核心业务规则

```yaml
rule_id: {RULE-ID}
name: 规则名称
trigger: 触发条件
checks:
  - 校验项1
  - 校验项2
```

## 关联实体

| 关联实体 | 关联方式 | 关联字段 | 业务场景 |
|----------|----------|----------|----------|

## 常见测试场景

### 高优先级场景 (P0)

1. **场景名称**
   - 前置条件
   - 操作步骤
   - 预期结果

### 中优先级场景 (P1)

1. **场景名称**
   - 前置条件
   - 操作步骤
   - 预期结果

## 历史缺陷模式

| 根因 | 常见表现 | 测试重点 |
|------|----------|----------|

## 来源

- REQ-XXX
