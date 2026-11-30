# 业务系统 业务模型抽象层

## 目录
- [概览](#概览)
- [数据 Schema 层（AI 可执行）](#数据-schema-层ai-可执行)
- [操作层 Action 定义](#操作层-action-定义)
- [核心业务对象 Entity](#核心业务对象-entity)
- [核心业务状态机 State Machine](#核心业务状态机-state-machine)
- [核心业务关系 Relationship](#核心业务关系-relationship)
- [核心业务流程 Workflow](#核心业务流程-workflow)

---

## 概览

本文档定义 业务系统（软件业务SaaS）的核心业务对象、关系和语义，为测试用例生成提供**业务建模层**。

**⚠️ 重要提示**：
- 这是 AI 理解 业务系统 业务的**语义基础**
- 所有测试用例生成必须基于此业务模型
- 覆盖此模型中的所有对象、状态、关系

**🔥 升级说明**：
- L3: AI 可理解 → L5: AI 可执行生成测试
- 新增：数据 Schema 层、操作层 Action 定义、状态机精确约束

---

## 数据 Schema 层（AI 可执行）

### 🔥 核心定位

```yaml
SCHEMA_LAYER:
  purpose: |
    ❌ 之前：只有字段名，AI 无法生成边界值
    ✅ 现在：完整的字段定义，AI 可直接生成测试数据
    
  required_for:
    - "边界值测试（min/max/boundary）"
    - "异常值测试（invalid/null/overflow）"
    - "字段校验测试（required/type/format）"
```

### 1. Order（订单）Schema

```yaml
order:
  description: "平台订单实体"
  
  fields:
    order_id:
      type: string
      required: true
      format: "ORD-{timestamp}-{random}"
      unique: true
      description: "订单唯一标识"
      
    shop_id:
      type: string
      required: true
      ref: "Shop.shop_id"
      description: "所属店铺"
      
    status:
      type: enum
      required: true
      values: [PENDING_PAYMENT, PENDING_SHIPMENT, SHIPPED, COMPLETED, CANCELLED, REFUNDED, RETURNING]
      default: PENDING_PAYMENT
      description: "订单状态"
      
    amount:
      type: decimal
      required: true
      precision: 2
      min: 0.00
      max: 999999.99
      rounding: HALF_UP
      description: "订单总金额"
      
    item_total:
      type: decimal
      required: true
      precision: 2
      min: 0.00
      description: "商品总金额"
      
    shipping_fee:
      type: decimal
      required: false
      precision: 2
      min: 0.00
      default: 0.00
      description: "运费"
      
    discount:
      type: decimal
      required: false
      precision: 2
      min: 0.00
      default: 0.00
      description: "折扣金额"
      
    coupon:
      type: decimal
      required: false
      precision: 2
      min: 0.00
      default: 0.00
      description: "优惠券金额"
      
    currency:
      type: string
      required: true
      length: 3
      values: [CNY, USD, EUR, GBP, JPY, MYR, SGD, THB, VND, IDR, PHP]
      description: "货币代码"
      
    platform_order_id:
      type: string
      required: true
      description: "平台订单号"
      
    created_at:
      type: datetime
      required: true
      format: "ISO8601"
      description: "创建时间"
      
    updated_at:
      type: datetime
      required: true
      format: "ISO8601"
      description: "更新时间"
      
  computed_fields:
    payable_amount:
      formula: "item_total + shipping_fee - discount - coupon"
      precision: 2
      constraints:
        - ">= 0"
        - "<= item_total + shipping_fee"
      edge_cases:
        - "discount > item_total → error"
        - "coupon > payable_amount → error"
        
  business_rules:
    - rule: "订单金额 = 商品总金额 + 运费 - 折扣 - 优惠券"
      formula: "amount = item_total + shipping_fee - discount - coupon"
    - rule: "支付金额必须 >= 0"
      constraint: "amount >= 0"
    - rule: "已支付订单不可修改金额"
      condition: "status in [PENDING_SHIPMENT, SHIPPED, COMPLETED] → amount immutable"
```

### 2. Inventory（库存）Schema

```yaml
inventory:
  description: "库存实体"
  
  fields:
    inventory_id:
      type: string
      required: true
      unique: true
      description: "库存ID"
      
    sku_id:
      type: string
      required: true
      ref: "SKU.sku_id"
      description: "关联SKU"
      
    warehouse_id:
      type: string
      required: true
      ref: "Warehouse.warehouse_id"
      description: "所属仓库"
      
    stock:
      type: integer
      required: true
      min: 0
      max: 999999
      default: 0
      description: "可用库存"
      
    reserved:
      type: integer
      required: true
      min: 0
      default: 0
      description: "预占库存"
      
    locked:
      type: integer
      required: true
      min: 0
      default: 0
      description: "锁定库存"
      
    status:
      type: enum
      required: true
      values: [AVAILABLE, RESERVED, LOCKED, DEDUCTED, RELEASED, ROLLBACK]
      default: AVAILABLE
      description: "库存状态"
      
  computed_fields:
    total_stock:
      formula: "stock + reserved + locked"
      description: "总库存"
      
    available_stock:
      formula: "stock"
      description: "可销售库存"
      
  business_rules:
    - rule: "可用库存 >= 0"
      constraint: "stock >= 0"
    - rule: "预占库存 <= 总库存"
      constraint: "reserved <= total_stock"
    - rule: "锁定库存 <= 总库存"
      constraint: "locked <= total_stock"
    - rule: "并发扣减时库存不可为负"
      constraint: "stock - quantity >= 0 (concurrent)"
```

### 3. Payment（支付）Schema

```yaml
payment:
  description: "支付实体"
  
  fields:
    payment_id:
      type: string
      required: true
      unique: true
      description: "支付ID"
      
    order_id:
      type: string
      required: true
      ref: "Order.order_id"
      description: "关联订单"
      
    amount:
      type: decimal
      required: true
      precision: 2
      min: 0.01
      description: "支付金额"
      
    currency:
      type: string
      required: true
      length: 3
      description: "货币代码"
      
    method:
      type: enum
      required: true
      values: [ALIPAY, WECHAT, CREDIT_CARD, PAYPAL, BANK_TRANSFER, COD]
      description: "支付方式"
      
    status:
      type: enum
      required: true
      values: [PENDING, SUCCESS, FAILED, REFUNDED, CANCELLED]
      default: PENDING
      description: "支付状态"
      
    transaction_id:
      type: string
      required: false
      description: "第三方交易号"
      
    idempotency_key:
      type: string
      required: true
      unique: true
      description: "幂等性键值"
      
  business_rules:
    - rule: "支付金额 = 订单金额"
      constraint: "payment.amount = order.amount"
    - rule: "幂等性保证"
      constraint: "same idempotency_key → same result"
    - rule: "重复支付检测"
      constraint: "order_id + amount + method → unique payment"
```

---

## 操作层 Action 定义

### 🔥 核心定位

```yaml
ACTION_LAYER:
  purpose: |
    ❌ 之前：有状态，但不知道"谁触发了变化"
    ✅ 现在：完整的操作定义，AI 可生成测试步骤
    
  required_for:
    - "测试步骤生成（step-by-step）"
    - "接口调用链生成"
    - "前后置条件推导"
```

### 1. Order Actions

```yaml
order_actions:
  
  create_order:
    actor: user
    api: "POST /api/orders"
    input:
      - shop_id: string (required)
      - items: array (required)
        - sku_id: string
        - quantity: integer
      - shipping_address: object (required)
    effects:
      - "Order.status = PENDING_PAYMENT"
      - "Inventory.reserved += quantity"
      - "Inventory.stock -= quantity"
    preconditions:
      - "user authenticated"
      - "sku exists"
      - "stock >= quantity"
    postconditions:
      - "order created"
      - "inventory reserved"
    exceptions:
      - "stock_insufficient: {code: 400, message: '库存不足'}"
      - "sku_not_found: {code: 404, message: 'SKU不存在'}"
      
  pay_order:
    actor: payment_system
    api: "POST /api/payments"
    input:
      - order_id: string (required)
      - amount: decimal (required)
      - method: enum (required)
      - idempotency_key: string (required)
    effects:
      - "Order.status = PENDING_SHIPMENT"
      - "Payment.status = SUCCESS"
      - "Inventory.reserved -= quantity"
      - "Inventory.locked += quantity"
    preconditions:
      - "order exists"
      - "order.status = PENDING_PAYMENT"
      - "amount = order.amount"
    postconditions:
      - "payment success"
      - "inventory locked"
    exceptions:
      - "payment_failed: {code: 400, message: '支付失败'}"
      - "order_paid: {code: 400, message: '订单已支付'}"
      
  cancel_order:
    actor: user
    api: "DELETE /api/orders/{order_id}"
    input:
      - order_id: string (required)
      - reason: string (optional)
    effects:
      - "Order.status = CANCELLED"
      - "Inventory.reserved -= quantity"
      - "Inventory.stock += quantity"
    preconditions:
      - "order exists"
      - "order.status in [PENDING_PAYMENT, PENDING_SHIPMENT]"
    postconditions:
      - "order cancelled"
      - "inventory released"
    exceptions:
      - "order_shipped: {code: 400, message: '已发货订单不可取消'}"
      
  ship_order:
    actor: warehouse_system
    api: "POST /api/orders/{order_id}/ship"
    input:
      - order_id: string (required)
      - carrier_id: string (required)
      - tracking_no: string (required)
    effects:
      - "Order.status = SHIPPED"
      - "Inventory.locked -= quantity"
      - "Inventory.stock deducted"
      - "ShippingOrder created"
    preconditions:
      - "order exists"
      - "order.status = PENDING_SHIPMENT"
      - "inventory locked"
    postconditions:
      - "order shipped"
      - "inventory deducted"
    exceptions:
      - "order_not_found: {code: 404}"
```

### 2. Inventory Actions

```yaml
inventory_actions:
  
  reserve_stock:
    actor: order_system
    api: "POST /api/inventory/reserve"
    input:
      - sku_id: string (required)
      - warehouse_id: string (required)
      - quantity: integer (required)
      - order_id: string (required)
    effects:
      - "Inventory.stock -= quantity"
      - "Inventory.reserved += quantity"
    preconditions:
      - "sku exists"
      - "stock >= quantity"
    postconditions:
      - "stock reserved"
    exceptions:
      - "insufficient_stock: {code: 400, message: '库存不足'}"
      
  lock_stock:
    actor: payment_system
    api: "POST /api/inventory/lock"
    input:
      - sku_id: string (required)
      - warehouse_id: string (required)
      - quantity: integer (required)
      - order_id: string (required)
    effects:
      - "Inventory.reserved -= quantity"
      - "Inventory.locked += quantity"
    preconditions:
      - "stock reserved"
      - "reserved >= quantity"
    postconditions:
      - "stock locked"
      
  deduct_stock:
    actor: warehouse_system
    api: "POST /api/inventory/deduct"
    input:
      - sku_id: string (required)
      - warehouse_id: string (required)
      - quantity: integer (required)
      - order_id: string (required)
    effects:
      - "Inventory.locked -= quantity"
      - "Inventory.stock deducted"
    preconditions:
      - "stock locked"
      - "locked >= quantity"
    postconditions:
      - "stock deducted"
      
  release_stock:
    actor: order_system
    api: "POST /api/inventory/release"
    input:
      - sku_id: string (required)
      - warehouse_id: string (required)
      - quantity: integer (required)
      - order_id: string (required)
    effects:
      - "Inventory.reserved -= quantity"
      - "Inventory.stock += quantity"
    preconditions:
      - "stock reserved"
    postconditions:
      - "stock released"
```

### 3. Payment Actions

```yaml
payment_actions:
  
  create_payment:
    actor: user
    api: "POST /api/payments"
    input:
      - order_id: string (required)
      - amount: decimal (required)
      - method: enum (required)
      - idempotency_key: string (required)
    effects:
      - "Payment.status = PENDING"
      - "Payment.idempotency_key set"
    preconditions:
      - "order exists"
      - "order.status = PENDING_PAYMENT"
    postconditions:
      - "payment created"
    idempotency:
      - "same idempotency_key → return existing payment"
      
  process_payment:
    actor: payment_gateway
    api: "POST /api/payments/{payment_id}/process"
    input:
      - payment_id: string (required)
    effects:
      - "Payment.status = SUCCESS"
      - "Payment.transaction_id set"
      - "Order.status = PENDING_SHIPMENT"
    preconditions:
      - "payment exists"
      - "payment.status = PENDING"
    postconditions:
      - "payment success"
      - "order updated"
      
  refund_payment:
    actor: refund_system
    api: "POST /api/payments/{payment_id}/refund"
    input:
      - payment_id: string (required)
      - amount: decimal (required)
      - reason: string (required)
    effects:
      - "Payment.status = REFUNDED"
      - "Refund created"
      - "Inventory.stock += quantity"
    preconditions:
      - "payment exists"
      - "payment.status = SUCCESS"
      - "amount <= payment.amount"
    postconditions:
      - "payment refunded"
      - "inventory restored"
```

---

### 1. 主数据对象

| 对象 | 英文 | 核心属性 | 业务含义 |
|------|------|---------|---------|
| **店铺** | Shop | shop_id, platform, region, status | 跨区域平台店铺（CHANNEL_B/CHANNEL_C/CHANNEL_D/CHANNEL_E） |
| **商品** | Product | product_id, sku_code, name, category | 商品主数据 |
| **SKU** | SKU | sku_id, sku_code, stock, price | 商品规格（颜色/尺码等） |
| **仓库** | Warehouse | warehouse_id, name, region, capacity | 仓储位置 |
| **供应商** | Supplier | supplier_id, name, region, credit_level | 供货商 |

---

### 2. 交易对象

| 对象 | 英文 | 核心属性 | 业务含义 |
|------|------|---------|---------|
| **订单** | Order | order_id, shop_id, status, amount, items | 平台订单 |
| **退款** | Refund | refund_id, order_id, amount, reason | 退款单 |
| **发货单** | ShippingOrder | shipping_id, order_id, carrier, tracking_no | 发货记录 |
| **采购单** | PurchaseOrder | po_id, supplier_id, items, status | 采购记录 |
| **调拨单** | TransferOrder | transfer_id, from_warehouse, to_warehouse | 库存调拨 |

---

### 3. 财务对象

| 对象 | 英文 | 核心属性 | 业务含义 |
|------|------|---------|---------|
| **账单** | Bill | bill_id, type, amount, status | 应收/应付账单 |
| **结算** | Settlement | settlement_id, order_id, amount, status | 订单结算 |
| **对账单** | Reconciliation | recon_id, platform, period, amount | 平台对账 |
| **汇率** | ExchangeRate | currency_pair, rate, effective_date | 汇率配置 |

---

### 4. 物流对象

| 对象 | 英文 | 核心属性 | 业务含义 |
|------|------|---------|---------|
| **物流商** | Carrier | carrier_id, name, region, api_endpoint | 物流服务商 |
| **物流单** | LogisticsOrder | logistics_id, carrier_id, tracking_no | 物流运单 |
| **面单** | ShippingLabel | label_id, logistics_id, format, url | 发货面单 |

---

## 二、核心业务状态机（State Machine）

### 🔥 状态机约束规范

```yaml
STATE_MACHINE_CONSTRAINT:
  purpose: |
    ❌ 之前：只有"非法状态转换"描述，AI 会猜
    ✅ 现在：明确定义 valid/invalid transitions，AI 可穷举
    
  required_for:
    - "非法路径测试（invalid transitions）"
    - "状态回滚测试（reverse transitions）"
    - "并发状态冲突测试"
```

### 1. 订单状态机

```
[待付款] → [待发货] → [已发货] → [已完成] → [已评价]
    ↓          ↓          ↓
 [已取消]  [已退款]   [退货中]
```

**状态定义**：

| 状态 | 英文 | 触发条件 | 业务规则 |
|------|------|---------|---------|
| 待付款 | PENDING_PAYMENT | 订单创建 | 库存预占 |
| 待发货 | PENDING_SHIPMENT | 支付成功 | 库存锁定 |
| 已发货 | SHIPPED | 物流揽收 | 库存扣减 |
| 已完成 | COMPLETED | 确认收货 | 订单归档 |
| 已取消 | CANCELLED | 用户取消/超时 | 库存释放 |
| 已退款 | REFUNDED | 退款成功 | 库存回滚 |
| 退货中 | RETURNING | 用户申请退货 | 状态锁定 |

**🔥 精确状态转换约束**：

```yaml
order_state_machine:
  valid_transitions:
    PENDING_PAYMENT: [PENDING_SHIPMENT, CANCELLED]
    PENDING_SHIPMENT: [SHIPPED, CANCELLED, REFUNDED]
    SHIPPED: [COMPLETED, RETURNING]
    RETURNING: [REFUNDED, SHIPPED]
    COMPLETED: []
    CANCELLED: []
    REFUNDED: []
    
  invalid_transitions:
    - from: SHIPPED
      to: PENDING_PAYMENT
      reason: "已发货不可回到待付款"
      
    - from: COMPLETED
      to: PENDING_SHIPMENT
      reason: "已完成不可回到待发货"
      
    - from: CANCELLED
      to: SHIPPED
      reason: "已取消不可发货"
      
    - from: REFUNDED
      to: PENDING_SHIPMENT
      reason: "已退款不可恢复"
      
    - from: COMPLETED
      to: CANCELLED
      reason: "已完成不可取消"
      
    - from: PENDING_PAYMENT
      to: SHIPPED
      reason: "未支付不可发货"
      
  concurrent_conflicts:
    - scenario: "同时支付和取消"
      states: [PENDING_PAYMENT]
      actions: [pay_order, cancel_order]
      expected: "只有一个成功"
      
    - scenario: "同时发货和退款"
      states: [PENDING_SHIPMENT]
      actions: [ship_order, refund_order]
      expected: "只有一个成功"
      
  test_generation_rules:
    - "遍历所有 valid_transitions → 正向测试"
    - "遍历所有 invalid_transitions → 异常测试"
    - "测试所有 concurrent_conflicts → 并发测试"
```

**测试重点**：
- 状态转换路径（Happy Path）
- 非法状态转换（状态机异常）
- 并发状态变更（状态冲突）
- 状态回滚（事务一致性）

---

### 2. 库存状态机

```
[可用] → [预占] → [锁定] → [扣减]
           ↓         ↓
        [释放]    [回滚]
```

**状态定义**：

| 状态 | 英文 | 触发条件 | 业务规则 |
|------|------|---------|---------|
| 可用 | AVAILABLE | 初始状态 | 可销售 |
| 预占 | RESERVED | 下单 | 等待支付 |
| 锁定 | LOCKED | 支付成功 | 等待发货 |
| 扣减 | DEDUCTED | 发货成功 | 库存减少 |
| 释放 | RELEASED | 取消订单 | 库存恢复 |
| 回滚 | ROLLBACK | 退款 | 库存恢复 |

**🔥 精确状态转换约束**：

```yaml
inventory_state_machine:
  valid_transitions:
    AVAILABLE: [RESERVED]
    RESERVED: [LOCKED, RELEASED]
    LOCKED: [DEDUCTED, ROLLBACK]
    DEDUCTED: []
    RELEASED: [AVAILABLE]
    ROLLBACK: [AVAILABLE]
    
  invalid_transitions:
    - from: AVAILABLE
      to: LOCKED
      reason: "必须先预占才能锁定"
      
    - from: AVAILABLE
      to: DEDUCTED
      reason: "必须先预占锁定才能扣减"
      
    - from: RESERVED
      to: DEDUCTED
      reason: "必须先锁定才能扣减"
      
    - from: LOCKED
      to: RESERVED
      reason: "锁定后不能回到预占"
      
    - from: DEDUCTED
      to: LOCKED
      reason: "扣减后不能恢复"
      
  concurrent_conflicts:
    - scenario: "并发预占同一库存"
      states: [AVAILABLE]
      actions: [reserve_stock, reserve_stock]
      constraint: "stock >= sum(reservations)"
      expected: "预占成功数量 <= 库存数量"
      
    - scenario: "并发扣减同一库存"
      states: [LOCKED]
      actions: [deduct_stock, deduct_stock]
      expected: "只有一个成功或按顺序执行"
      
  test_generation_rules:
    - "遍历所有 valid_transitions → 正向测试"
    - "遍历所有 invalid_transitions → 异常测试"
    - "测试所有 concurrent_conflicts → 超卖测试"
```

**测试重点**：
- 库存并发扣减（超卖）
- 库存预占超时释放
- 库存回滚一致性
- 多仓库库存同步

---

### 3. 退款状态机

```
[待审核] → [审核通过] → [退款中] → [退款成功]
               ↓
           [审核拒绝]
```

**状态定义**：

| 状态 | 英文 | 触发条件 | 业务规则 |
|------|------|---------|---------|
| 待审核 | PENDING | 用户申请 | 订单状态锁定 |
| 审核通过 | APPROVED | 人工审核 | 生成退款单 |
| 审核拒绝 | REJECTED | 审核不通过 | 订单状态恢复 |
| 退款中 | PROCESSING | 提交退款 | 调用支付渠道 |
| 退款成功 | SUCCESS | 退款成功 | 库存回滚 |

**🔥 精确状态转换约束**：

```yaml
refund_state_machine:
  valid_transitions:
    PENDING: [APPROVED, REJECTED]
    APPROVED: [PROCESSING]
    PROCESSING: [SUCCESS, FAILED]
    SUCCESS: []
    REJECTED: []
    FAILED: [PROCESSING]  # 重试
    
  invalid_transitions:
    - from: PENDING
      to: SUCCESS
      reason: "必须先审核通过"
      
    - from: REJECTED
      to: PROCESSING
      reason: "审核拒绝后不能退款"
      
    - from: SUCCESS
      to: PROCESSING
      reason: "退款成功后不能重复退款"
      
    - from: SUCCESS
      to: REJECTED
      reason: "退款成功后不能改为拒绝"
      
  concurrent_conflicts:
    - scenario: "同时审核通过和拒绝"
      states: [PENDING]
      actions: [approve, reject]
      expected: "只有一个成功"
      
    - scenario: "并发退款（幂等性）"
      states: [PROCESSING]
      actions: [process_refund, process_refund]
      expected: "幂等，只退款一次"
```

**测试重点**：
- 退款金额计算（订单金额-优惠券-折扣）
- 退款库存回滚
- 部分退款场景
- 退款失败重试

---

## 三、核心业务关系（Relationship）

### 1. 对象关系图

```
Shop (店铺) 1 --- * Order (订单)
Order 1 --- * OrderItem (订单明细)
OrderItem * --- 1 SKU (商品)
SKU * --- 1 Product (商品)
SKU * --- 1 Warehouse (仓库)
Order 1 --- 0..1 Refund (退款)
Order 1 --- 0..1 ShippingOrder (发货单)
ShippingOrder 1 --- 1 LogisticsOrder (物流单)
Shop 1 --- 1 Platform (平台)
```

---

### 2. 跨对象关联测试点

| 关系 | 测试场景 | 风险点 |
|------|---------|--------|
| Shop ↔ Order | 多店铺订单隔离 | 店铺映射错乱 |
| Order ↔ SKU | 订单商品映射 | SKU 映射错误 |
| Order ↔ Inventory | 订单库存扣减 | 库存超卖/不同步 |
| Order ↔ Payment | 订单支付状态 | 支付状态不一致 |
| Order ↔ Refund | 订单退款关联 | 退款金额错误 |
| Order ↔ Logistics | 订单物流追踪 | 物流状态延迟 |
| SKU ↔ Warehouse | 库存仓库关联 | 多仓库存不一致 |
| Order ↔ Platform | 平台订单同步 | 订单重复拉取 |

---

## 四、核心业务流程（Workflow）

### 1. 订单全流程

```
[平台下单] → [拉单入库] → [库存预占] → [支付成功] → [库存锁定] 
    → [仓库拣货] → [发货出库] → [物流揽收] → [签收完成]
```

**关键测试点**：

| 阶段 | 操作对象 | 测试重点 | 风险场景 |
|------|---------|---------|---------|
| 平台下单 | Order | 订单拉取 | 重复拉单、漏单 |
| 库存预占 | Inventory | 库存占用 | 并发预占、超时释放 |
| 支付成功 | Payment | 支付回调 | 回调丢失、重复回调 |
| 库存锁定 | Inventory | 库存锁定 | 并发锁定、死锁 |
| 发货出库 | ShippingOrder | 库存扣减 | 扣减不一致 |
| 物流揽收 | LogisticsOrder | 物流同步 | 状态延迟、丢失 |

---

### 2. 库存同步流程

```
[业务系统库存变更] → [同步至平台] → [平台库存更新] → [回写业务系统]
```

**关键测试点**：

| 场景 | 测试重点 | 风险场景 |
|------|---------|---------|
| 库存扣减同步 | 业务系统→平台一致性 | 同步延迟、失败 |
| 平台售出同步 | 平台→业务系统一致性 | 漏同步、重复同步 |
| 多平台同步 | 多平台库存一致性 | 平台间库存不一致 |
| 并发同步 | 同一SKU多渠道同步 | 数据覆盖、丢失 |

---

### 3. 退款流程

```
[用户申请] → [平台审核] → [创建退款单] → [库存回滚] → [退款成功]
```

**关键测试点**：

| 场景 | 测试重点 | 风险场景 |
|------|---------|---------|
| 退款金额计算 | 金额准确性 | 优惠券扣除、折扣扣除 |
| 库存回滚 | 库存恢复 | 回滚失败、重复回滚 |
| 退款状态同步 | 平台↔业务系统状态一致 | 状态不一致 |

---

## 五、跨平台集成（Integration）

### 1. 平台适配层

| 平台 | 平台代码 | 接口类型 | 同步频率 |
|------|---------|---------|---------|
| CHANNEL_B | CHANNEL_B | REST API | 实时/5分钟 |
| CHANNEL_C | CHANNEL_C | MWS API | 15分钟 |
| CHANNEL_D | CHANNEL_D | Open API | 5分钟 |
| CHANNEL_E | CHANNEL_E | Open API | 实时 |
| 速卖通 | ALIEXPRESS | Open API | 10分钟 |

---

### 2. 平台同步测试点

| 场景 | 测试重点 | 风险场景 |
|------|---------|---------|
| 订单拉取 | 平台订单 → 业务系统 | 重复拉取、漏单、格式解析错误 |
| 订单状态同步 | 业务系统 ↔ 平台 | 状态不一致、延迟 |
| 库存同步 | 业务系统 → 平台 | 同步失败、覆盖、延迟 |
| 物流回写 | 业务系统 → 平台 | 物流单号错误、回写失败 |
| 商品同步 | 业务系统 → 平台 | SKU 映射错误、字段丢失 |

---

## 六、核心风险场景（Risk Scenarios）

### 1. 高频缺陷模式

| 风险类型 | 典型场景 | 测试重点 |
|---------|---------|---------|
| **库存不同步** | CHANNEL_B 售出，业务系统 库存未更新 | 库存同步延迟、失败重试 |
| **订单重复拉取** | 同一订单多次拉取 | 幂等性校验、去重机制 |
| **状态不一致** | 平台已取消，业务系统 待发货 | 状态同步、冲突处理 |
| **金额计算误差** | 汇率转换、折扣计算 | 精度验证、四舍五入 |
| **多店铺映射错乱** | SKU 映射到错误店铺 | 店铺隔离、映射校验 |
| **并发超卖** | 多渠道同时购买同一SKU | 库存锁、并发控制 |
| **物流状态延迟** | 物流单号未及时回写 | 重试机制、超时处理 |
| **退款库存未回滚** | 退款成功但库存未恢复 | 事务一致性、回滚机制 |

---

### 2. 数据一致性风险

| 场景 | 涉及对象 | 一致性要求 |
|------|---------|-----------|
| 订单-库存一致性 | Order ↔ Inventory | 订单状态 ↔ 库存状态 |
| 订单-支付一致性 | Order ↔ Payment | 订单状态 ↔ 支付状态 |
| 订单-物流一致性 | Order ↔ Logistics | 订单状态 ↔ 物流状态 |
| 平台-业务系统 一致性 | Platform ↔ 业务系统 | 双向状态同步 |
| 多仓库库存一致性 | Warehouse A ↔ Warehouse B | 库存调拨一致性 |

---

## 七、业务规则抽象（Business Rules）

### 1. 库存规则

```
规则1: 库存预占超时 = 30分钟
规则2: 库存并发扣减 = 乐观锁（version字段）
规则3: 库存不足 = 订单创建失败
规则4: 多仓库调拨 = 先扣后增（事务保证）
```

### 2. 订单规则

```
规则1: 订单金额 = 商品金额 + 运费 - 优惠 - 折扣
规则2: 订单超时取消 = 未支付订单30分钟自动取消
规则3: 订单拆单 = 库存不足时部分发货
规则4: 订单合并 = 同一买家多订单合并发货
```

### 3. 退款规则

```
规则1: 退款金额 = 实付金额 - 已退款金额
规则2: 部分退款 = 最多退订单明细项数
规则3: 退款库存 = 退款成功后立即回滚
规则4: 退款超时 = 7天未处理自动通过
```

---

## 八、测试场景映射表

### 从业务对象到测试场景

| 业务对象 | 正向场景 | 异常场景 | 边界场景 | 并发场景 |
|---------|---------|---------|---------|---------|
| Order | 正常下单支付 | 库存不足、支付失败 | 最小/最大金额 | 并发下单 |
| Inventory | 正常扣减回滚 | 库存不足、回滚失败 | 库存=0、库存=Max | 并发扣减 |
| Refund | 正常退款 | 退款失败、超时 | 部分退款 | 并发退款 |
| SKU | 正常映射 | 映射失败、映射错误 | 多SKU映射 | 并发映射 |
| Shop | 正常授权 | 授权失败、授权过期 | 多店铺切换 | 多店铺并发 |
| Logistics | 正常发货 | 物流失败、回写失败 | 多物流商 | 并发发货 |

---

## 使用指南

### AI 生成用例时的业务建模流程

1. **识别业务对象**：从需求中提取涉及的 Entity（订单、库存、退款等）
2. **分析状态机**：识别对象的状态流转路径
3. **分析关联关系**：识别对象间的关联和依赖
4. **识别业务流程**：分析涉及的端到端流程
5. **识别风险场景**：对照高频缺陷模式，补充风险用例
6. **应用业务规则**：验证业务规则的正确性和完整性

---

## 注意事项

- 本文档是 业务系统 业务测试的**语义基础**
- 所有测试用例生成必须基于此业务模型
- 优先覆盖核心业务对象和状态机
- 重点测试跨对象关联和数据一致性
- 结合 [risk-patterns.md](../patterns/risk-patterns.md) 补充缺陷驱动用例
