---
entity_type: 业务实体
platform: UpSeller
source_req: REQ-002
extracted_at: 2025-04-14
risk_level: P1
status: active
related_entities: [Product]
tags: [entity, upseller, p1]
---

# 促销实体 (Promotion)

## 实体定义

促销活动管理 TikTok 等平台的营销活动，支持自动延续机制。

## 数据库表结构

### 主表

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| id | string | Y | 活动ID | 主键 |
| activity_name | string | Y | 活动名称 | |
| begin_time | datetime | Y | 开始时间 | 必须 > 当前时间 |
| end_time | datetime | Y | 结束时间 | 必须 > 开始时间 |
| renew_end_time | datetime | N | 延续截止 | 最长3年 |
| activity_status | enum | Y | 活动状态 | 0=未开启, 1=生效中, 2=已结束 |
| status | enum | Y | 执行状态 | 1=生效中, 2=手动结束, 3=执行完成 |

## 状态机

```mermaid
stateDiagram-v2
    [*] --> 未开启: 创建
    未开启 --> 生效中: 到达开始时间
    生效中 --> 已结束: 到达结束时间
    生效中 --> 手动结束: 用户操作
    已结束 --> 自动延续: 触发延续(结束前1.5h)
    自动延续 --> 生效中: 创建新活动
```

## 核心规则

### 规则 1: 自动延续

```yaml
rule_id: PRM-RENEW-001
name: 促销活动自动延续
trigger: 活动结束前1.5小时
process:
  1. 复制父活动配置
  2. 创建新活动记录
  3. 发布产品到平台
  4. 记录延续结果
constraints:
  - 延续截止时间最长3年
  - 执行中不可修改
  - 延续失败需告警
```

## 关联实体

- [[Product]] - 参与活动的产品

## 常见测试场景 (P0)

1. **时间边界** - 活动刚好在边界时间点开始/结束
2. **自动延续** - 结束前1.5h触发，延续失败告警
3. **手动结束** - 执行中手动结束，状态正确变更
4. **VIP权益** - VIP用户促销权益校验

---

**提取来源**: REQ-002
**提取时间**: 2025-04-14
**维护状态**: active


## 关联引用

### 被引用

- 实体关系图谱 (01-业务实体\实体关系图谱.md)
- upseller-apis (02-API模式\upseller-apis.md)
- defect-root-causes (05-缺陷根因\defect-root-causes.md)

### 引用了

- Product
