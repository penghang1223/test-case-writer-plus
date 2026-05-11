---
module: inventory
updated_at: 2026-05-11
source_files:
  - knowledgebase/01-业务实体/Inventory.md
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
  - raw-knowledge/04-inventory/Inventory.md
  - raw-knowledge/04-inventory/Warehouse.md
  - raw-knowledge/04-inventory/warehouse-thirdparty.md
version: 2.0
---

# Inventory 模块知识

## 1. 实体定义

### 1.1 Inventory（库存）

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

### 1.2 InventoryLog / InventoryFlow（库存流水）

**定义**：每次库存变更产生的流水记录。

**关键字段**：
- id: 流水ID
- skuId: SKU ID
- warehouseId: 仓库ID
- flowType: 变更类型（销售占用/销售释放/销售扣减/采购入库/库存回滚）
- quantity: 变更数量（正数）
- orderId: 关联订单ID（如有关联）
- createTime: 创建时间

### 1.3 Warehouse（仓库）

**定义**：仓库实体管理商品的仓储信息，支持自有仓和三方仓两种模式。

**关键字段**：
- id: 仓库ID
- name: 仓库名称
- type: 仓库类型（自有仓/三方仓）
- status: 仓库状态
- isDefault: 是否默认仓库

**业务规则**：
- [WH-NAME-001] 仓库名称唯一性校验（仅校验可用仓库，已删除仓库名称可复用）
- [WH-LIMIT-001] 仓库上限20个/用户
- [WH-DEFAULT-001] 默认仓库不可删除
- [WH-DELETE-001] 删除仓库时提示"关联流水将被删除且无法复原"
- [WH-DELETE-002] 删除仓库时校验：若该仓库库存清单存在则拦截删除
- [WH-DELETE-003] 删除仓库后需清理 operate_record 表关联流水（历史缺陷：脏数据未清理）

### 1.4 ShelfSpace（货架位）

**定义**：仓库内货架位管理，用于精细化库位管理。

**关键字段**：
- id: 货架位ID
- warehouseId: 仓库ID
- code: 货架位编码
- status: 货架位状态

**状态机**：
| 状态码 | 含义 | 说明 |
|--------|------|------|
| 0 | 空置 | 未分配商品 |
| 1 | 已占用 | 已分配商品，未满 |
| 2 | 已占满 | 达到最大使用次数 |
| 9 | 可回收 | 待清理回收 |

**业务规则**：
- [SHELF-MAX-001] 单个货架位最大使用20次（达到后状态变为已占满）
- [SHELF-TOTAL-001] 同一仓库货架位总数上限9990个

### 1.5 InboundOrder（入库单）

**定义**：商品入库的单据管理。

**入库类型**：
| 类型编码 | 类型名称 | 说明 |
|----------|----------|------|
| 退货 | 退货入库 | 订单退货商品入库 |
| 盘盈 | 盘盈入库 | 盘点多出的商品 |
| 调拨 | 调拨入库 | 从其他仓库调入 |
| 其他 | 其他入库 | 其他原因入库 |

**状态机**：
| 状态码 | 含义 |
|--------|------|
| 0 | 待审核 |
| 1 | 已审核 |

**业务规则**：
- [IN-LIMIT-001] 单次最多入库1000个商品
- [IN-SN-001] 手动入库单号规则："IN"+puid对应入库号，Redis取值，每100个更新DB

### 1.6 OutboundOrder（出库单）

**定义**：商品出库的单据管理。

**业务规则**：
- [OUT-QTY-001] 出库数量必须小于可用库存
- [OUT-COMBO-001] 组合商品出库时实时计算子商品库存，取最小值校验
- [OUT-SN-001] 出库单号规则："OUT"前缀

### 1.7 ComboSkuInventory（组合商品库存）

**定义**：由多个子SKU组成的组合商品的库存计算逻辑。

**计算规则**：
- [COMBO-CALC-001] 按子商品比例循环计算，取最小总库存的子商品决定组合商品库存
- [COMBO-CALC-002] 部分子商品总库存不够分配则组合总库存为0

**示例**：
```
组合SKU-A = 子SKU-1(需2个) + 子SKU-2(需3个)
子SKU-1库存=10, 子SKU-2库存=6
计算: min(10/2, 6/3) = min(5, 2) = 2
组合SKU-A可分配库存=2
```

### 1.8 LowStockAlert（低库存预警）

**定义**：库存低于阈值时触发预警通知。

**预警方式**：
| 方式 | 计算公式 | 说明 |
|------|----------|------|
| 固定值 | 用户设定固定阈值 | 简单直接 |
| 备货天数 | 日均销量 x 备货天数 | 动态计算 |

**设置维度**：
- 仓库+SKU维度：针对特定仓库的特定SKU设置
- 仓库全局维度：整个仓库的全局阈值设置

### 1.9 InventorySyncRule（库存同步规则）

**定义**：控制三方仓库存同步到店铺的规则配置。

**业务规则**：
- [SYNC-LIMIT-001] 最多20条规则/用户
- [SYNC-SUPPORT-001] 支持按店铺+SKU圈品筛选
- [SYNC-SETTINGS-001] 可设置：不同步、安全库存、最大/最小同步库存数、按区间同步（最多10条区间）
- [SYNC-PRIORITY-001] 优先级数值越小越高，商品命中多条规则以高优先级为准
- [SYNC-PARALLEL-001] 基础规则和高级规则触发的同步任务不允许并行
- [SYNC-INTERVAL-001] 触发间隔限制2小时
- [SYNC-VIP-001] 高级规则需进阶版以上会员（Vip2），套餐过期后不再执行
- [SYNC-STOCK-001] 安全库存按低库存维度处理：每个仓库的低库存单独与可用库存比较
- [SYNC-CLOSE-001] 关闭后进行中的同步任务仍处理完，高级规则保留但不生效

### 1.10 三方仓影子库存模型

**定义**：三方仓场景下UpSeller与WMS之间的库存映射模型，解决超卖问题。

**字段定义**：
| 字段名 | 说明 |
|--------|------|
| UpSeller占用数 | UpSeller系统产生的库存占用 |
| UpSeller可用库存 | UpSeller侧可用库存 |
| 三方仓其他占用 | = 3PL占用 - UP已推单占用（最小为0） |
| 三方仓不可用 | 三方仓标记为不可用的库存 |
| 三方仓现有库存 | 三方仓实际总库存 |

**核心公式**：
```
三方仓其他占用 = max(3PL占用 - UP已推单占用, 0)
UP可用库存 = 三方仓现有库存 - 三方仓不可用 - UP占用库存 - 三方仓其他占用(max=0)
```

**设计意义**：
- 三方仓其他占用 = 非UpSeller推单导致的三方仓占用（如其他系统推单）
- 通过此字段解决超卖场景：当其他系统占用库存时，UpSeller可正确感知并扣减可用量

## 2. 状态机

库存没有传统的"状态"，而是通过操作事件产生变更。详见 [state-machines/inventory-states.md](state-machines/inventory-states.md)

**子实体状态机汇总**：
| 实体 | 状态 | 说明 |
|------|------|------|
| Warehouse | 可用/禁用/删除 | 详见1.3 |
| ShelfSpace | 0空置/1已占用/2已占满/9可回收 | 详见1.4 |
| InboundOrder | 0待审核/1已审核 | 详见1.5 |
| 3PL服务商 | 已启用/禁用/删除 | 详见3.2 |

## 3. 业务规则

### 3.1 库存操作规则

- [INV-OCCUPY-001] 订单创建时占用库存，库存不足时拦截
- [INV-RELEASE-001] 订单取消时释放占用库存
- [INV-DEDUCT-001] 发货时扣减占用库存
- [INV-RECEIVE-001] 采购入库时增加可用库存
- [INV-SYNC-DIFF-001] 平台库存与本地库存差异处理策略
- [INV-EDIT-001] 编辑配对时释放旧库存 + 占用新库存的原子性
- [INV-ORDER-001] 创建订单时校验新配对库存充足

### 3.2 库存清单删除校验

- [INV-DEL-001] 现有库存>0不可删除库存清单
- [INV-DEL-002] 调拨单发货后目标仓有在途SKU不可删除

### 3.3 导出限制

- [INV-EXPORT-001] 按时间导出最多90天
- [INV-EXPORT-002] 数据最多5000条，分1000一组查询

### 3.4 库存同步商业化

- [INV-BIZ-001] 库存同步权益作为套餐权益项
- [INV-BIZ-002] 权益值类型区分无限制（Integer.MAX_VALUE）和具体数值
- [INV-BIZ-003] 套餐升级后需发送事件处理同步权益变更

### 3.5 调拨单成本分摊

**分摊公式**：
```
分摊费用 = [(SKU单价 x 数量) / 总成本] x (运费 + 其他费用) / 数量
调拨成本 = 单价 + 分摊费用
```

**业务规则**：
- [INV-ALLOC-001] 入库后收货仓需重新计算平均成本（移动加权平均）
- [INV-ALLOC-002] 调拨价为空不触发成本分摊计算
- [INV-ALLOC-003] 调拨价为0触发成本分摊计算

## 4. 缺陷与根因分析

### 4.1 历史缺陷

| 编号 | 缺陷 | 根因 | 严重度 |
|------|------|------|--------|
| RC-001 | 负库存：库存为0时仍可创建订单 | 库存扣减前未加锁 | P0 |
| RC-008 | 并发超卖：两个订单同时扣减最后1个库存 | 并发扣减竞态条件 | P0 |
| RC-INV-001 | 库存流水导出上限：导出大量流水时性能问题 | 未做分批导出 | P1 |
| RC-INV-002 | 库存同步延迟导致前端显示不一致 | 异步同步机制 | P1 |
| RC-INV-003 | 三方仓库存变更同步异常 | 接口超时重试策略 | P1 |

### 4.2 新增缺陷

| 编号 | 缺陷 | 根因 | 严重度 |
|------|------|------|--------|
| RC-INV-010 | 组合SKU多子商品同步数量不准 | 技术方案未验证真实数据结构，自测仅单一组合样本 | P0 |
| RC-INV-011 | 库存同步死锁（Kafka消费者） | t_inventory_message_push唯一索引并发插入 | P0 |
| RC-INV-012 | 三方仓定时同步导致超卖 | 扣减时序差异 | P0 |
| RC-INV-013 | 删除仓库后脏数据 | operate_record表流水未清理 | P1 |

## 5. 并发与边界场景

### 5.1 库存同步Kafka死锁

- **现象**：t_inventory_message_push表唯一索引并发插入导致死锁
- **根因**：多个消费者同时处理同一SKU的同步消息
- **影响**：同步任务堆积，库存数据不一致

### 5.2 热点用户问题

- **现象**：大用户（SKU多、同步频繁）阻塞小用户消费
- **解决方案**：梯度延迟推送

### 5.3 梯度延迟推送策略

| 用户规模 | 推送频率 | 说明 |
|----------|----------|------|
| >1000 SKU | 每12小时 | 大用户降频 |
| 500-1000 SKU | 每6小时 | 中用户适度降频 |
| <=500 SKU | 实时 | 小用户实时推送 |

### 5.4 平台特定库存差异

- **Shein/Amazon**：部分取消订单时库存差异处理需特殊逻辑
- **组合SKU多子商品**：库存同步数量不准（见RC-INV-010）
- **三方仓定时同步**：超卖风险（见RC-INV-012）

## 6. API 列表

### 6.1 核心库存API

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

### 6.2 仓库管理API

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/warehouse/index | GET | 仓库列表 | - |
| POST /api/warehouse/save-update | POST | 新增/编辑仓库 | name, type, isDefault |
| POST /api/warehouse/del | POST | 删除仓库 | warehouseId |

### 6.3 货架位API

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/sku-shelf-space/list | GET | 货架位列表 | warehouseId |
| POST /api/sku-shelf-space/save-update | POST | 新增/编辑货架位 | warehouseId, code |
| POST /api/sku-shelf-space/batch-add | POST | 批量新增货架位 | warehouseId, codes[] |
| POST /api/sku-shelf-space/to-recovery | POST | 单个货架位回收 | shelfSpaceId |
| POST /api/sku-shelf-space/batch-recovery | POST | 批量回收货架位 | shelfSpaceIds[] |
| POST /api/sku-shelf-space/delete | POST | 删除货架位 | shelfSpaceId |
| POST /api/sku-shelf-space/batch-delete | POST | 批量删除货架位 | shelfSpaceIds[] |

### 6.4 入出库单API

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| POST /api/warehouse-inout-list/add-in-to-examine | POST | 入库单提交审核 | warehouseId, items[] |
| POST /api/warehouse-inout-list/add-in | POST | 新增入库单 | warehouseId, type, items[] |
| POST /api/warehouse-inout-list/add-out-to-examine | POST | 出库单提交审核 | warehouseId, items[] |
| POST /api/warehouse-inout-list/add-out | POST | 新增出库单 | warehouseId, items[] |
| GET /api/warehouse-inout-list/in-list | GET | 入库单列表 | page, size, type |
| GET /api/warehouse-inout-list/out-list | GET | 出库单列表 | page, size |
| GET /api/warehouse-inout-list/examine-list | GET | 审核列表 | page, size |
| POST /api/warehouse-inout-list/batch-examine-list | POST | 批量审核 | ids[], action |
| POST /api/warehouse-inout-list/scan-out | POST | 扫码出库 | barcode, quantity |
| POST /api/warehouse-inout-list/import | POST | 导入入出库单 | file |
| POST /api/warehouse-inout-list/export-inout-list | POST | 导出入出库单 | type, dateRange |

### 6.5 低库存预警API

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/warehouse-sku-low-stock/get-low-stock | GET | 查询低库存设置 | warehouseId, skuId |
| POST /api/warehouse-sku-low-stock/set-low-stock | POST | 设置低库存预警 | warehouseId, skuId, threshold |
| POST /api/warehouse-sku-low-stock/set-low-stock-batch | POST | 批量设置低库存 | warehouseId, skuIds[], threshold |
| POST /api/warehouse-sku-low-stock/global-set-low-stock | POST | 全局低库存设置 | warehouseId, threshold |

### 6.6 库存清单API

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| POST /api/warehouse-sku/update-shelf | POST | 更新货架位 | skuId, warehouseId, shelfCode |
| GET /api/warehouse-sku/list | GET | 库存清单列表 | page, size, warehouseId |
| GET /api/warehouse-sku/group-list | GET | 分组库存清单 | warehouseId, groupBy |
| POST /api/warehouse-sku/update-onhand-price | POST | 更新在手成本价 | skuId, price |
| POST /api/warehouse-sku/del | POST | 删除库存清单 | skuId, warehouseId |

### 6.7 Mercado多仓API

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| POST /items/multiwarehouse | POST | 创建多仓库存 | sku, network_node_id |
| GET /users/$USER_ID/stores/search | GET | 查询仓库列表 | - |

### 6.8 Walmart库存API

| 接口 | 方法 | 说明 | 适用范围 |
|------|------|------|----------|
| GET /v3/inventory | GET | 单仓库存查询 | 所有站点 |
| PUT /v3/inventories/{sku} | PUT | 多仓库存更新 | 仅墨西哥 |
| POST /v3/feeds | POST | 批量库存Feed | 仅墨西哥（异步） |

**Walmart ShipNode概念**：库存与ShipNode关联，多仓场景需指定ShipNode。

## 7. WMS服务商字段映射

### 7.1 各家WMS字段对照表

| WMS服务商 | 总库存 | 可用库存 | 占用/锁定 | 在途 | 不可用 | 备注 |
|-----------|--------|----------|-----------|------|--------|------|
| 极风 | totalNum | availableNum | lockedNum | onTheWayNum | nonGoodNum | 完整五字段 |
| 易仓 | - | sellable | reserved | - | unsellable | 无总库存概念 |
| 纬狮 | totalQty | availableQty | waitOutBoundQty | intransitQty | - | - |
| 谷仓 | - | sellable | reserved | - | - | 不对接不可用 |
| 橙运 | inventoryQuantity | - | - | - | - | 仅一个字段，其他置0，存在超卖风险 |
| Borurio | - | sellableQuantity | inventoryConsumed | - | - | 无总库存 |
| 福仓 | totalQuantity | sellableQuantity | - | - | - | 仅两字段 |
| 安骏 | - | pi_sellable | pi_reserved | - | - | - |
| 斗仓 | - | availableStockNum | lockedStockNum | - | - | - |
| 雅仓 | - | usableNum | occupiedNum | - | - | - |

### 7.2 特殊风险提示

- **橙运**：仅返回一个inventoryQuantity字段，其他字段置0，库存模型简单，存在超卖风险
- **易仓/谷仓/Borurio**：无总库存概念，总库存需通过可用+占用推算
- **谷仓**：不对接不可用字段，异常库存无法感知

## 8. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Order | 订单创建 → 占用；订单取消 → 释放；编辑配对 → 释放旧+占用新 |
| Product | 产品配对变更 → 库存同步；组合商品库存按子商品比例计算 |
| Procurement | 采购入库 → 库存增加（flowType=采购入库） |
| Warehouse | 库存按仓库维度管理；仓库删除影响库存清单 |
| Finance | 库存成本核算；调拨单成本分摊（移动加权平均） |
| Platform | 多平台库存同步（Walmart/Mercado/Shein/Amazon等） |
| 3PL/WMS | 三方仓影子库存模型；10家WMS服务商字段映射 |

## 9. 平台库存对接

### 9.1 Walmart

- 单仓模式：GET /v3/inventory
- 多仓模式：PUT /v3/inventories/{sku}（仅墨西哥支持）
- 批量模式：POST /v3/feeds 异步Feed（仅墨西哥支持）
- ShipNode概念：库存与ShipNode关联

### 9.2 Mercado Libre

- 多仓：POST /items/multiwarehouse，network_node_id为仓库ID
- 创建产品时通过stock_locations参数设置库存位置
- 查询仓库：GET /users/$USER_ID/stores/search

### 9.3 Temu 物流规则

| 站点 | 物流类型 | 说明 |
|------|----------|------|
| 巴西 | Call面单/自发货 | 订单同步区分 call 面单 / 自发货 |
| 墨西哥 | Call面单 | 订单直接默认为 call 面单 |

**物流设置**：
- Temu 物流设置调整为用户级别按 shipCompanyId + shipLogisticsType 合并
- Temu 物流按线上物流逻辑处理
- Temu 安排发货逻辑分2类订单处理：
  1. Call面单：用户手动重新选择物流；或支持自动安排，配置规则
  2. 自发货订单处理

**待分配物流优先走分配规则**：
- Temu 巴西站：优先走分配规则 > 固定分配物流 [TEMU BR] J&T express Drop off -2
- Temu 墨西哥站：优先走分配规则 > 固定分配物流 [TEMU MX] J&T express Standard

## 10. 三方仓实体（Warehouse-3PL）

### 10.1 字段定义

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| name | String | 是 | 服务商名称 |
| type | String | 是 | 服务商类型 |
| wms_type | Integer | 是 | WMS类型编码，必须在(1-12)白名单内 |
| app_key | String | 是 | 第三方应用标识 |
| app_token | String | 是 | 应用密钥（加密存储） |
| domain | String | 是 | 接口域名 |
| status | Integer | 是 | 0=禁用, 1=启用 |
| webhook_url | String | 否 | 回调地址 |

### 10.2 状态机

```
已启用 → 禁用 → 已启用
已启用 → 删除（仅当无授权时）
```

### 10.3 业务规则

- [WMS-001] wms_type 必须在白名单 (1,2,3,4,5,6,7,8,9,10,11,12) 内，否则物流配置不展示
- [WMS-002] 存在授权的供应商不可直接删除
- [WMS-003] 禁用供应商后，APP端不再展示
- [WMS-004] 三方仓授权支持新增授权、重新授权、删除授权
- [WMS-005] 授权信息有效性校验（账号&密码、appkey、apptoken等）

### 10.4 三方仓测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 三方仓服务商管理 | P0 | wms_type白名单校验、授权状态 |
| 三方仓商品推送 | P0 | SKU/标题/重量尺寸/条码/价格准确性 |
| 三方仓商品更新 | P0 | 修改字段精准同步、重复商品处理 |
| 三方仓采购单 | P0 | 创建/推送/取消、状态映射 |
| 三方仓库存同步 | P0 | 手动/定时触发、0/负数异常处理 |
| 三方仓订单推送 | P0 | 重点字段验证、巴西订单发票确认 |
| Webhook对接 | P0 | 回调接收与处理 |
| 三方仓授权删除 | P0 | 仅当无授权时可删除 |

## 11. 安兔海外仓 API

### 11.1 认证方式

- **接口**: POST /openapi/oauth/token
- **签名算法**: HMAC-SHA256
- **签名参数**: `appKey={appKey}&nonce={nonce}&timestamp={timestamp}`
- **请求头**: X-App-Key, X-Timestamp, X-Nonce, X-Sign, X-Sign-Type
- **Token传递**: Authorization: Bearer {access_token}

### 11.2 签名规则

1. nonce: 32位以内随机字符串，不可重复
2. timestamp: 毫秒时间戳，需在有效时间内
3. sign: HMAC-SHA256(appSecret, signParams)

### 11.3 核心接口

| 接口 | 方法 | 说明 |
|------|------|------|
| POST /openapi/product/create | POST | 创建产品 |
| GET /openapi/product/list | GET | 查询产品列表 |
| POST /openapi/product/update | POST | 更新产品 |
| POST /openapi/inbound/create | POST | 创建入库单 |
| GET /openapi/inbound/list | GET | 查询入库单列表 |
| GET /openapi/inventory/list | GET | 查询库存列表 |
| POST /openapi/order/create | POST | 创建订单 |
| GET /openapi/warehouse/list | GET | 查询仓库列表 |
| GET /openapi/logistics-product/list | GET | 查询物流产品列表 |

### 11.4 测试数据样本

**认证信息**:
- AppKey: `ak_test_20240101`
- AppSecret: `sk_test_abcdef1234567890`
- BaseURL: `https://antuapi.siyuxq.com`

**仓库编码示例**:
| 仓库编码 | 名称 | 类型 |
|----------|------|------|
| BR01 | 巴西仓 | 标准 |
| MX01 | 墨西哥仓 | 标准 |

**入库单数据**:
```json
{
  "destinationWarehouse": "BR01",
  "receivingType": "1",
  "deliveryMethod": "1",
  "logisticsProduct": "1",
  "inboundOrderStatus": "1",
  "items": [{"sku": "SKU001", "inboundQuantity": "50"}]
}
```

**边界值数据**:
- productWeight最小值: 0
- quantity边界: 0, 1, 极大值（0应被拒绝）
- 无效枚举: 5, 999
- 超长字符串: >200字符
