---
module: inventory
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Inventory.md
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
version: 1.0
---

# Inventory 模块知识

## 1. 实体定义

### Inventory（库存）

**定义**：SKU 在各仓库的库存数量管理。

**关键字段**：
- id: 库存ID
- skuId: SKU ID
- warehouseId: 仓库ID
- availableQty: 可用库存
- occupiedQty: 占用库存
- totalQty: 总库存
- inTransitQty: 在途库存

**核心规则**：
- [INV-QTY-001] 库存数量非负约束：availableQty >= 0, occupiedQty >= 0
- [INV-FORMULA-001] totalQty = availableQty + occupiedQty
- [INV-CONCURRENT-001] 并发库存扣减安全（数据库乐观锁/分布式锁，同一SKU同一仓库的并发扣减必须串行化，重试3次后仍失败则返回库存不足）
- [INV-SYNC-001] 库存从平台同步时，本地库存与平台库存差异处理

### InventoryLog / InventoryFlow（库存流水）

**定义**：每次库存变更产生的流水记录。

**关键字段**：
- id: 流水ID
- skuId: SKU ID
- warehouseId: 仓库ID
- flowType: 变更类型（销售占用/销售释放/销售扣减/采购入库/库存回滚）
- quantity: 变更数量（正数）
- orderId: 关联订单ID（如有关联）
- createTime: 创建时间

## 2. 状态机

库存没有传统的"状态"，而是通过操作事件产生变更。详见 [state-machines/inventory-states.md](state-machines/inventory-states.md)

## 3. 历史业务规则

- [INV-OCCUPY-001] 订单创建时占用库存，库存不足时拦截
- [INV-RELEASE-001] 订单取消时释放占用库存
- [INV-DEDUCT-001] 发货时扣减占用库存
- [INV-RECEIVE-001] 采购入库时增加可用库存
- [INV-SYNC-DIFF-001] 平台库存与本地库存差异处理策略
- [INV-EDIT-001] 编辑配对时释放旧库存 + 占用新库存的原子性
- [INV-ORDER-001] 创建订单时校验新配对库存充足

## 4. 历史缺陷与坑

- 并发超卖：两个订单同时扣减最后 1 个库存（见 RC-008）
- 负库存：库存为 0 时仍可创建订单（见 RC-001）
- 库存流水导出上限：导出大量流水时性能问题（见 RC-001）
- 库存同步延迟导致前端显示不一致
- 三方仓库存变更同步异常

## 5. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/inventory/query | GET | 库存查询 | skuId, warehouseId |
| GET /api/inventory/list | GET | 库存列表 | page, size, skuId, warehouseId |
| POST /api/inventory/sync | POST | 同步三方仓 | warehouseId, skuIds[] |
| GET /api/inventory/flow | GET | 库存流水 | skuId, page, size |
| POST /api/inventory/occupy | POST | 占用库存 | skuId, warehouseId, quantity |
| POST /api/inventory/release | POST | 释放库存 | skuId, warehouseId, quantity |
| POST /api/inventory/deduct | POST | 扣减库存 | skuId, warehouseId, quantity |
| GET /api/inventory/export | GET | 库存导出 | skuId, warehouseId, dateRange |

## 6. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Order | 订单创建 → 占用；订单取消 → 释放；编辑配对 → 释放旧+占用新 |
| Product | 产品配对变更 → 库存同步 |
| Procurement | 采购入库 → 库存增加（采购入库流水类型） |
| Warehouse | 库存按仓库维度管理 |
| Finance | 库存成本核算 |
