# 业务实体知识库索引

## 实体关系图谱

```mermaid
graph TB
    Order[订单 Order]
    OrderItem[订单明细 OrderItem]
    Product[商品 Product]
    Inventory[库存 Inventory]
    Promotion[促销活动 Promotion]
    PurchaseOrder[采购单 PurchaseOrder]
    Warehouse[仓库 Warehouse]
    
    Order -->|包含| OrderItem
    OrderItem -->|配对| Product
    Product -->|管理| Inventory
    Order -->|触发| Inventory
    Product -->|参与| Promotion
    PurchaseOrder -->|入库| Inventory
    Warehouse -->|存放| Inventory
    Order -->|推送| Warehouse
    Warehouse -->|三方仓| Antu[安兔海外仓]
    Antu -->|同步| Inventory
    Antu -->|入库| InboundOrder[入库单]
```

## 实体清单

| 实体 | 文件 | 核心业务 | 关联实体 | 主要风险 |
|------|------|----------|----------|----------|
| [Order](order.md) | order.md | 订单生命周期、配对、发货 | OrderItem, Product, Inventory, Warehouse | 状态流转、库存超卖、并发编辑 |
| [Inventory](inventory.md) | inventory.md | 库存管理、占用释放、同步 | Product, Order, PurchaseOrder, Warehouse | 并发扣减、三方同步、负库存 |
| [Promotion](promotion.md) | promotion.md | 促销活动、自动延续 | Product, VIP Subscription | 时间边界、状态流转、VIP权益 |
| [Warehouse-3PL](warehouse-3pl.md) | warehouse-3pl.md | 三方仓对接、入库单、订单拦截 | Product, Order, Inventory, Logistics | 状态映射、库存同步、截单逻辑 |

## 实体属性对比

### 状态字段对比

| 实体 | 状态字段 | 状态值 | 特殊规则 |
|------|----------|--------|----------|
| Order | orderState | pending, invoice_pending, shipped, completed, cancelled | 开票后不可编辑 |
| Order | subState | 未配对, 缺货, 待开票等 | 子状态不影响主流程 |
| Inventory | flowType | 占用, 释放, 扣减, 回滚 | 流水记录不可修改 |
| Promotion | activity_status | 0=未开启, 1=生效中, 2=已结束 | 支持自动延续 |
| Promotion | status | 1=生效中, 2=手动结束, 3=执行完成 | 执行中不可修改 |

### 时间字段对比

| 实体 | 时间字段 | 业务含义 | 约束 |
|------|----------|----------|------|
| Order | createTime | 订单创建时间 | 不可修改 |
| Order | payTime | 付款时间 | 由支付回调更新 |
| Order | shipTime | 发货时间 | 物流回调更新 |
| Promotion | begin_time | 活动开始 | 必须>当前时间 |
| Promotion | end_time | 活动结束 | 必须>开始时间 |
| Promotion | renew_end_time | 延续截止 | 最长3年 |

## 跨实体业务规则

### 订单-库存联动

```yaml
场景: 创建订单
流程:
  1. 校验商品库存充足
  2. 占用库存（可用↓ 占用↑）
  3. 创建订单记录
  4. 生成库存流水

场景: 订单发货
流程:
  1. 扣减占用库存（占用↓）
  2. 扣减总库存（总库存↓）
  3. 更新订单状态为 shipped
  4. 生成库存流水

场景: 取消订单
流程:
  1. 释放占用库存（占用↓ 可用↑）
  2. 更新订单状态为 cancelled
  3. 生成库存流水

场景: 编辑配对
流程:
  1. 释放旧配对库存
  2. 校验新配对库存充足
  3. 占用新配对库存
  4. 更新配对快照
  5. 生成库存流水（释放+占用）
```

### 商品-促销联动

```yaml
场景: 创建促销活动
流程:
  1. 校验产品是否符合平台规则
  2. 校验产品价格合法性
  3. 发布到TikTok平台
  4. 创建活动记录

场景: 自动延续
流程:
  1. 活动结束前1.5h触发
  2. 复制父活动配置
  3. 创建新活动
  4. 发布产品到平台
  5. 记录延续结果
```

## 通用字段规范

### 通用状态值

| 值 | 含义 | 适用实体 |
|----|------|----------|
| 0 | 未开启/禁用/否 | 多个实体 |
| 1 | 生效中/启用/是 | 多个实体 |
| 2 | 已结束/手动结束 | Promotion |
| 3 | 执行完成 | Promotion |

### 通用时间格式

```yaml
datetime_format: "YYYY-MM-DD HH:mm:ss"
timezone: "Asia/Shanghai"
special_values:
  - "2099-12-31 23:59:59"  # 长期有效
  - "1970-01-01 00:00:00"  # 无时间限制
```

### 通用 ID 格式

| 类型 | 格式 | 示例 |
|------|------|------|
| 订单ID | 字符串 | "ORD20241201001" |
| SKU | 字符串 | "SKU-0001-0001" |
| 活动ID | 字符串 | "ACT_20241201_001" |

## 实体风险矩阵

| 实体 | 高风险操作 | 风险等级 | 关联根因 |
|------|-----------|----------|----------|
| Order | 编辑配对 | P0 | RC-008 并发、RC-006 状态流转 |
| Order | 开票后编辑 | P0 | RC-006 状态流转 |
| Order | 三方仓订单拦截 | P0 | RC-006 状态流转、RC-003 第三方依赖 |
| Inventory | 并发扣减 | P0 | RC-008 并发、RC-001 边界值 |
| Inventory | 三方仓同步 | P1 | RC-003 第三方依赖 |
| Warehouse-3PL | 入库单状态同步 | P0 | RC-006 状态流转 |
| Warehouse-3PL | 库存超卖防护 | P0 | RC-008 并发、RC-001 边界值 |
| Promotion | 自动延续 | P0 | RC-001 时间边界、RC-006 状态流转 |
| Promotion | VIP权益校验 | P1 | RC-002 空指针 |

---

**说明**: 本文档汇总所有业务实体的关联关系和通用规则  
**维护**: 每次新增实体时需更新此索引
