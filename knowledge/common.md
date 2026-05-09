---
module: common
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
  - knowledgebase/02-API模式/upseller-apis.md
  - knowledgebase/05-缺陷根因/defect-root-causes.md
version: 1.0
---

# Common 通用知识

## 1. API 通用模式

### 通用接口模式
- 列表查询: GET/POST /api/{module}/list, 分页(page/size), 响应{total,pages,records}
- 详情查询: GET /api/{module}/detail, 参数id
- 创建/更新: POST /api/{module}/create|update
- 删除: POST /api/{module}/delete|remove, 参数id或ids[]
- 同步: POST /api/{module}/sync, 参数 platform, storeId

### UpSeller 模块命名对照

| 模块 | 英文名 | 示例路径 |
|------|--------|----------|
| 订单 | order | /api/order/detail |
| 库存 | inventory | /api/inventory/query |
| 商品 | product/sku | /api/sku/list |
| 采购 | procure | /api/procure/create |
| 促销 | promotion | /api/promotion/create |
| 仓库 | warehouse | /api/warehouse/list |

### 操作命名对照

| 操作 | 英文名 | HTTP方法 | 示例 |
|------|--------|----------|------|
| 查询 | query/detail/list | GET | /api/order/detail |
| 创建 | create | POST | /api/order/create |
| 更新 | update/edit | POST/PUT | /api/order/update |
| 删除 | delete/remove | POST/DELETE | /api/order/delete |
| 保存 | save | POST | /api/sku-order/save |

### 响应状态码
| code | 含义 | 处理建议 |
|------|------|----------|
| 0 | 成功 | 正常处理 |
| 400 | 请求参数错误 | 检查参数合法性 |
| 401 | 未授权 | 检查登录状态 |
| 403 | 无权限 | 检查用户权限 |
| 404 | 资源不存在 | 检查ID是否正确 |
| 500 | 服务器错误 | 重试或联系开发 |
| 503 | 服务暂不可用 | 稍后重试 |

### 分页测试边界
- page=0(边界), page=1(正常), page=最大值
- size=0(边界), size=100(最大), size=101(超限)
- sort=不存在字段, order=非法值(非asc/desc)
- 无筛选条件、单个条件、多个条件组合、条件值为空/null

## 2. 字段命名规范

| 业务含义 | 字段名 | 类型 | 示例 |
|----------|--------|------|------|
| 订单ID | orderId | string | "ORD20241201001" |
| SKU | skuId | string | "SKU-0001-0001" |
| 产品ID | itemId | string | "ITEM123456" |
| 仓库ID | warehouseId | string | "WH001" |
| 数量 | quantity | integer | 10 |
| 价格 | price/amount | decimal | 99.99 |
| 状态 | status/state | integer/enum | 1 |
| 创建时间 | createTime | datetime | "2025-04-10 14:30:00" |
| 更新时间 | updateTime | datetime | "2025-04-10 14:30:00" |
| 开始时间 | beginTime/startTime | datetime | "2025-04-10 14:30:00" |
| 结束时间 | endTime | datetime | "2025-04-10 14:30:00" |

## 3. 缺陷根因模式（RC-001 ~ RC-009）

| ID | 根因类别 | 风险 | 写用例时必须覆盖 |
|----|---------|------|----------------|
| RC-001 | 边界值未覆盖 | P0 | 库存流水导出上限、字段超长 |
| RC-002 | UP侧异常未覆盖 | P0 | 空指针、undefined |
| RC-003 | 第三方依赖异常 | P1 | 同步失败、API错误 |
| RC-004 | 逆向操作未覆盖 | P1 | 重复点击、顺序反转 |
| RC-005 | 数据多样性未覆盖 | P1 | 多变种重复、跨平台 |
| RC-006 | 状态流转未覆盖 | P1 | 二次编辑、配对变更 |
| RC-007 | 数据兼容未覆盖 | P1 | 历史数据+新逻辑 |
| RC-008 | 并发幂等未覆盖 | P0 | 重复提交、线程池 |
| RC-009 | 回归资产缺失 | P2 | 同类问题反复出现 |

## 4. 实体关系图谱

| 实体 | 风险等级 | 核心场景 | 关联实体 |
|------|----------|----------|----------|
| Order | P0 | 订单生命周期、配对、发货 | OrderItem, Product, Inventory, Warehouse |
| Inventory | P0 | 库存管理、占用释放、同步 | Product, Order, PurchaseOrder, Warehouse |
| Promotion | P1 | 促销活动、自动延续 | Product, VIP |
| PurchaseOrder | P1 | 采购单管理、入库 | Inventory, Warehouse |
| Product | P1 | 商品管理、SKU配对 | Inventory, Order, Promotion |
| Warehouse | P1 | 仓库管理、发货 | Inventory, Order |
| Invoice | P1 | 开票管理 | Order |
| Package | P2 | 包裹物流 | Order |

### 跨实体高风险链路

| 链路 | 风险 | 测试重点 |
|------|------|----------|
| 订单创建 → 库存占用 | 并发超卖 | 并发扣减一致性 |
| 订单编辑配对 → 库存释放/占用 | 中间状态不一致 | 原子性校验 |
| 订单发货 → 库存扣减 | 重复扣减 | 幂等性校验 |
| 促销自动延续 → 产品发布 | 时间边界 | 时间边界测试 |
| 采购入库 → 库存增加 | 入库数量错误 | 入库数量校验 |

## 5. 平台不变性约束

- [订单] 订单编辑权限校验
- [订单] 开票状态校验
- [库存] 库存数量非负约束
- [库存] 并发库存扣减安全
- [促销] 促销活动自动延续
- [库存] 库存不能为负数 (availableQty >= 0, occupiedQty >= 0)
- [库存] totalQty = availableQty + occupiedQty
- [促销] end_time 必须 > start_time
- [促销] 延续截止时间最长3年

## 6. 通用测试方法论

### TDD 原则
- 先写测试用例，再实现功能
- 覆盖 P0/P1/P2/P3 优先级
- 关注边界值、异常值、并发场景

### 测试数据准备
- 每个模块准备足够的测试数据
- 测试数据应覆盖正常、异常、边界场景
- 测试数据应与生产数据隔离
