---
entity_type: 业务实体
platform: UpSeller
source_req: REQ-001, REQ-005
extracted_at: 2025-04-14
risk_level: P0
status: active
related_entities: [Order, Product, PurchaseOrder, Warehouse]
tags: [entity, upseller, p0]
---

# 库存实体 (Inventory)

## 实体定义

库存是 UpSeller 平台的核心业务实体，管理商品的可用库存、占用库存、在途库存等，支持多仓库、多平台同步。

## 数据库表结构

### 主表: t_inventory

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| id | string | Y | 库存ID | 主键 |
| skuId | string | Y | SKU ID | 关联商品 |
| warehouseId | string | Y | 仓库ID | 关联仓库 |
| availableQty | integer | Y | 可用库存 | >= 0 |
| occupiedQty | integer | Y | 占用库存 | >= 0 |
| totalQty | integer | Y | 总库存 | = 可用 + 占用 |
| inTransitQty | integer | N | 在途库存 | >= 0 |

### 流水表: t_inventory_flow

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| id | string | Y | 流水ID | 主键 |
| skuId | string | Y | SKU ID | |
| warehouseId | string | Y | 仓库ID | |
| flowType | enum | Y | 流水类型 | 占用/释放/扣减/回滚 |
| quantity | integer | Y | 数量 | 正数 |
| orderId | string | N | 关联订单 | |
| createTime | datetime | Y | 创建时间 | |

### 流水类型 (flowType)

| 类型 | 说明 | 触发场景 |
|------|------|----------|
| 销售占用 | 创建/编辑订单时占用 | 订单创建、编辑配对 |
| 销售释放 | 取消/编辑订单时释放 | 订单取消、编辑释放 |
| 销售扣减 | 发货时确认扣减 | 订单发货 |
| 采购入库 | 采购单入库增加 | 采购入库 |
| 库存回滚 | 异常时回滚 | 库存同步异常 |

## 核心规则

### 规则 1: 库存非负约束

```yaml
rule_id: INV-QTY-001
name: 库存数量非负约束
checks:
  - availableQty >= 0
  - occupiedQty >= 0
  - totalQty = availableQty + occupiedQty
error_handling:
  - 任何计算导致负库存: 事务回滚，返回错误
```

### 规则 2: 并发扣减安全

```yaml
rule_id: INV-CONCURRENT-001
name: 并发库存扣减安全
mechanism: 数据库乐观锁/分布式锁
constraints:
  - 同一SKU同一仓库的并发扣减必须串行化
  - 使用版本号或数据库行锁
  - 重试3次后仍失败则返回库存不足
```

## 关联实体

- [[Order]] - 订单触发库存占用/释放/扣减
- [[Product]] - SKU 关联商品
- [[PurchaseOrder]] - 采购单入库增加库存
- [[Warehouse]] - 多仓库库存管理

## 常见测试场景 (P0)

1. **并发超卖** - 两个订单同时扣减最后1个库存
2. **库存释放** - 取消订单后可用库存恢复
3. **编辑配对** - 释放旧库存 + 占用新库存的原子性
4. **负库存拦截** - 库存为0时创建订单
5. **三方仓同步** - 第三方仓库库存变更同步

---

**提取来源**: REQ-001, REQ-005
**提取时间**: 2025-04-14
**维护状态**: active


## 关联引用

### 被引用

- Order (01-业务实体\Order.md)
- 实体关系图谱 (01-业务实体\实体关系图谱.md)
- upseller-apis (02-API模式\upseller-apis.md)
- defect-root-causes (05-缺陷根因\defect-root-causes.md)

### 引用了

- Order
- Product
- PurchaseOrder
- Warehouse
