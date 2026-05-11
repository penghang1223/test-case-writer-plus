---
module: inventory
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Inventory.md
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
  - raw-knowledge/04-inventory/Inventory.md
  - raw-knowledge/04-inventory/Warehouse.md
  - raw-knowledge/04-inventory/warehouse-thirdparty.md
version: 1.1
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
| Procurement | 采购入库 → 库存增加（flowType=采购入库） |

## 7. Warehouse 仓库实体

### 7.1 仓库定义

**定义**：仓库实体管理商品的仓储信息，支持自有仓和三方仓两种模式。

### 7.2 Temu 物流规则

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

## 8. 三方仓实体（Warehouse-3PL）

### 8.1 字段定义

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

### 8.2 状态机

```
已启用 → 禁用 → 已启用
已启用 → 删除（仅当无授权时）
```

### 8.3 业务规则

- [WMS-001] wms_type 必须在白名单 (1,2,3,4,5,6,7,8,9,10,11,12) 内，否则物流配置不展示
- [WMS-002] 存在授权的供应商不可直接删除
- [WMS-003] 禁用供应商后，APP端不再展示
- [WMS-004] 三方仓授权支持新增授权、重新授权、删除授权
- [WMS-005] 授权信息有效性校验（账号&密码、appkey、apptoken等）

### 8.4 三方仓测试场景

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

## 9. 安兔海外仓 API

### 9.1 认证方式

- **接口**: POST /openapi/oauth/token
- **签名算法**: HMAC-SHA256
- **签名参数**: `appKey={appKey}&nonce={nonce}&timestamp={timestamp}`
- **请求头**: X-App-Key, X-Timestamp, X-Nonce, X-Sign, X-Sign-Type
- **Token传递**: Authorization: Bearer {access_token}

### 9.2 签名规则

1. nonce: 32位以内随机字符串，不可重复
2. timestamp: 毫秒时间戳，需在有效时间内
3. sign: HMAC-SHA256(appSecret, signParams)

### 9.3 核心接口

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

### 9.4 测试数据样本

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
