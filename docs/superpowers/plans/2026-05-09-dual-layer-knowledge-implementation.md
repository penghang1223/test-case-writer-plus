# 双层知识架构实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 建立原始数据层 + 知识层双层架构，改进 Step -1 知识上下文加载，解决知识库冗余、商品/产品概念混淆问题。

**Architecture:** 在项目根目录创建 `raw-knowledge/`（手动放入原始文档）和 `knowledge/`（LLM 自动维护精简知识），修改 `execution-engine.md` 的 Step -1 改为从 `knowledge/` 加载，同时更新 SKILL.md、CLAUDE.md、OPERATIONS.md 相关文档。

**Tech Stack:** Markdown, YAML, Python (辅助脚本)

---

## 文件结构

```
项目根目录/
├── raw-knowledge/                           # [新增] 原始数据层
│   ├── 01-product/
│   ├── 02-order/
│   ├── 03-procurement/
│   ├── 04-inventory/
│   ├── 05-customer-service/
│   ├── 06-data/
│   ├── 07-finance/
│   └── 99-common/
│
├── knowledge/                               # [新增] 知识层
│   ├── _index.yaml                          # 模块索引
│   ├── product.md                           # 产品模块知识（含 Product/SKU 分离）
│   ├── order.md                             # 订单模块知识
│   ├── procurement.md                       # 采购模块知识
│   ├── inventory.md                         # 库存模块知识
│   ├── customer-service.md                  # 客服模块知识
│   ├── data.md                              # 数据模块知识
│   ├── finance.md                           # 财务模块知识
│   ├── common.md                            # 通用知识
│   └── state-machines/
│       ├── product-states.md
│       ├── order-states.md
│       ├── procurement-states.md
│       └── inventory-states.md
│
├── test-case-writer-skill/
│   ├── references/system/
│   │   └── execution-engine.md              # [修改] Step -1 改为从 knowledge/ 加载
│   └── SKILL.md                             # [修改] 更新文档加载顺序和知识库章节
│
├── CLAUDE.md                                # [修改] 更新知识库相关章节
├── OPERATIONS.md                            # [修改] 新增 /update-knowledge 操作说明
```

---

## Task 1: 创建原始数据层目录

**Files:**
- Create: `raw-knowledge/01-product/` (placeholder)
- Create: `raw-knowledge/02-order/` (placeholder)
- Create: `raw-knowledge/03-procurement/` (placeholder)
- Create: `raw-knowledge/04-inventory/` (placeholder)
- Create: `raw-knowledge/05-customer-service/` (placeholder)
- Create: `raw-knowledge/06-data/` (placeholder)
- Create: `raw-knowledge/07-finance/` (placeholder)
- Create: `raw-knowledge/99-common/` (placeholder)

- [ ] **Step 1: 创建 raw-knowledge 目录结构**

每个模块目录下放一个 `.gitkeep` 文件，确保目录被 git 跟踪：

```bash
mkdir -p raw-knowledge/{01-product,02-order,03-procurement,04-inventory,05-customer-service,06-data,07-finance,99-common}
for dir in raw-knowledge/*/; do touch "$dir/.gitkeep"; done
```

- [ ] **Step 2: 验证目录结构**

运行 `ls -la raw-knowledge/` 确认 8 个子目录都已创建。

- [ ] **Step 3: 提交**

```bash
git add raw-knowledge/
git commit -m "feat: add raw-knowledge directory structure for original data layer"
```

---

## Task 2: 创建知识层目录和 _index.yaml

**Files:**
- Create: `knowledge/` (目录)
- Create: `knowledge/state-machines/` (目录)
- Create: `knowledge/_index.yaml`

- [ ] **Step 1: 创建 knowledge 目录**

```bash
mkdir -p knowledge/state-machines
```

- [ ] **Step 2: 创建 _index.yaml 模块索引**

```yaml
# knowledge/_index.yaml
# 模块索引文件 - 用于 Step -1 关键词快速匹配知识模块
# 更新方式: 运行 /update-knowledge 命令后自动更新

modules:
  product:
    keywords: [产品, 商品, product, sku, item, 美客多, mercadolivre, mercado libre, 虾皮, shopee, 亚马逊, amazon, 刊登, 配对, 产品配对, 商品同步, 变种, 变体, Family, UP, Item, ASIN, Catalog, listing_type, listing, 上架, 下架]
    file: knowledge/product.md
    state_machine: knowledge/state-machines/product-states.md
    description: "产品/商品管理，支持多平台（美客多/虾皮/亚马逊）"

  order:
    keywords: [订单, order, 下单, 取消订单, 退款, 订单同步, 订单编辑, 配对, 发货, 包裹, package, 物流, 面单, 子订单, order_item, 开票, invoice]
    file: knowledge/order.md
    state_machine: knowledge/state-machines/order-states.md
    description: "订单生命周期管理，包含配对、发货、开票等流程"

  procurement:
    keywords: [采购, procurement, purchase_order, 采购单, 供应商, 入库, 箱唛, shipping_mark, 到货, 质检]
    file: knowledge/procurement.md
    state_machine: knowledge/state-machines/procurement-states.md
    description: "采购管理，包含采购单、供应商、入库等流程"

  inventory:
    keywords: [库存, inventory, 库存同步, 占用, 释放, 扣减, 超卖, 仓库, warehouse, 三方仓, 流水, stock]
    file: knowledge/inventory.md
    state_machine: knowledge/state-machines/inventory-states.md
    description: "库存管理，包含可用/占用/在途库存和流水"

  customer_service:
    keywords: [客服, customer_service, 工单, ticket, 消息, message, 评价, review, 纠纷, dispute, 售后]
    file: knowledge/customer-service.md
    description: "客服管理，包含工单、消息、评价、纠纷等"

  data:
    keywords: [数据, data, 报表, report, 统计, statistics, 导出, export, 看板, dashboard, 分析, analytics]
    file: knowledge/data.md
    description: "数据管理，包含报表、统计、导出等"

  finance:
    keywords: [财务, finance, 对账, reconciliation, 结算, settlement, 佣金, commission, 汇率, exchange_rate, 退款, refund, 账单, bill]
    file: knowledge/finance.md
    description: "财务管理，包含对账、结算、汇率等"

  common:
    keywords: [通用, common, 认证, authentication, 权限, permission, 用户, user, 角色, role, 店铺授权, store_auth, 任务, task, 异步, async]
    file: knowledge/common.md
    description: "跨模块通用知识"
```

```bash
git add knowledge/
git commit -m "feat: add knowledge layer directory and module index"
```

---

## Task 3: 创建产品模块知识文件（含 Product/SKU 分离）

**Files:**
- Create: `knowledge/product.md`

这是最重要的模块，需要明确区分 Product（产品）和 SKU（商品）。内容从现有 `knowledgebase/01-业务实体/Product.md` 和 `_raw/` 中的产品相关文档提炼。

- [ ] **Step 1: 读取现有 Product.md 实体文件**

读取 `knowledgebase/01-业务实体/Product.md` 获取当前 Product 实体定义。

- [ ] **Step 2: 创建 knowledge/product.md**

```yaml
---
module: product
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Product.md
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
version: 1.0
---
```

```markdown
# Product 模块知识

## 1. 实体定义

### 1.1 Product（产品）

**定义**：产品是商品的抽象概念，描述一类商品的基本属性。在 UpSeller 中对应 Product/UP 实体。

**核心属性**：
- 关注产品本身的固有属性（分类、品牌、规格、属性）
- 不随销售渠道变化
- 一个 Product 下可以有多个 SKU

**各平台产品结构**：

| 平台 | 产品层 | 说明 |
|------|--------|------|
| 美客多 (Mercado Libre) | Family → UP | Family 为产品家族，UP 为具体产品信息（含 SKU 编码） |
| 虾皮 (Shopee) | Product | 产品层，包含分类、属性、图片等 |
| 亚马逊 (Amazon) | ASIN / Product | 以 ASIN 标识产品 |

### 1.2 SKU（商品）

**定义**：SKU 是可销售的最小单元，对应 Item/SKU 实体。

**与 Product 的关系**：
- 一个 Product 下有多个 SKU（变体/变种）
- SKU 关注销售属性（价格、库存、变体规格、销售渠道）
- 变体维度决定 SKU 数量（如颜色×尺码 = N 个 SKU）

**各平台 SKU 结构**：

| 平台 | SKU 层 | 标识 |
|------|--------|------|
| 美客多 | Item | SKU + 价格 + 库存 + 运输方式 + 保修 |
| 虾皮 | SKU Model | SKU + 价格 + 库存 + 变体属性 |
| 亚马逊 | SKU (Seller SKU) | Seller SKU + FBA 标识 + 价格 + 库存 |

### 1.3 美客多完整字段结构（Product.md 迁移）

#### Family 维度（Basic Information）

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| Family Name | string | Y | 产品家族名称 |
| 变种主题（Variants） | string | Y | 变种配置主题 |
| 分类（category） | string | Y | 商品分类（不可编辑） |
| 产品属性（Specification） | object | Y | 产品规格属性 |
| 状况（Condition） | enum | Y | 全新/二手 |
| 官方店铺（Official Store） | boolean | N | 是否官方店铺 |

#### UP 维度（Product Information）

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| SKU | string | Y | 商品 SKU 编码 |
| 库存(Inventory) | integer | Y | 可用库存数量 |
| 变种属性值（Variations） | object | N | 各变种的具体属性值 |
| 变种图片（Image） | array | N | 变种对应图片 |
| 条码（Barcode） | string | N | EAN/UPC/GTIN |
| 尺码表（Size Chart） | object | N | 与变种主题关联，不可编辑 |
| 包裹重量（Parcel Weight） | decimal | N | 包裹重量 |
| 包裹尺寸（Package Dimensions） | object | N | 长/宽/高 |

#### Item 维度（Sales Information）

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| 价格（Price） | decimal | Y | 销售价格 |
| 刊登类型（Listing Type） | enum | Y | 经典/优质 |
| 运输方式（Shipping Methods） | enum | Y | 配送方式配置 |
| 保修类型（Warranty Type） | enum | N | 保修类型 |
| 预购期（Pre-Order） | integer | N | 预购等待天数 |
| 描述（Description） | text | N | 商品描述 |
| 分期付款 | boolean | N | 根据店铺+分类决定 |
| 亲自取货 | boolean | N | 买家上门取货 |

### 1.4 常见测试场景

- UP 产品与 Catalog 产品互相转换
- 多变种产品批量编辑价格/库存
- 产品从平台同步后属性缺失处理
- Catalog 产品按条码搜索
- 产品配对（Product ↔ SKU 映射关系）
- 产品刊登到多平台的差异处理

## 2. 状态机

详见 [state-machines/product-states.md](state-machines/product-states.md)

**核心状态**：草稿 → 待审核 → 已上架 → 已下架 → 已删除

## 3. 历史业务规则

- [PROD-ML-001] Mercado 批量编辑限制：Family Name/库存/价格/SKU/条码可批量编辑；变种主题/分类/尺码表不可编辑
- [PROD-PAIR-001] 产品配对规则：一个 SKU 必须配对到一个产品，配对关系变更时触发库存同步
- [PROD-SYNC-001] 产品同步失败时保持本地数据不变，记录错误日志

## 4. 历史缺陷与坑

- 产品配对变更后库存未及时同步导致超卖（见 RC-006 状态流转未覆盖）
- 多变种产品批量编辑时部分变种的 SKU 编码丢失（见 RC-005 数据多样性未覆盖）
- 产品从平台同步后某些必填属性缺失，导致前端展示异常（见 RC-002 UP侧异常未覆盖）

## 5. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/product/list | GET | 产品列表查询 | page, size, keywords, platform |
| POST /api/product/pair | POST | 产品配对 | skuId, productId |
| POST /api/product/update | POST | 更新产品信息 | productId, fields |
| POST /api/product/batchUpdate | POST | 批量更新 | productIds, fields |
| POST /api/product/sync | POST | 从平台同步产品 | platform, storeId |
| GET /api/product/detail | GET | 产品详情 | productId |

## 6. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Inventory | 产品配对变更 → 触发库存同步；产品编辑库存/价格 → 更新对应 SKU 库存 |
| Order | 订单明细引用 Product SKU；订单创建时校验产品状态 |
| Procurement | 产品缺货 → 触发采购流程 |
| Promotion | 产品参与促销活动 → 产品价格/库存受活动约束 |

## 7. 平台差异矩阵

| 规则 | 美客多 | 虾皮 | 亚马逊 |
|------|--------|------|--------|
| 产品结构 | Family/UP/Item 三维 | Product/SKU 两层 | ASIN/SKU |
| 批量编辑 | 部分字段可编辑 | 支持批量 | 有限支持 |
| 变种 | 支持多变种 | 支持多变种 | 支持变体 |
| SKU 编码 | 自定义 + 条码 | 自定义 | Seller SKU |
```

- [ ] **Step 3: 提交**

```bash
git add knowledge/product.md
git commit -m "feat: add product module knowledge with Product/SKU separation"
```

---

## Task 4: 创建产品状态机文件

**Files:**
- Create: `knowledge/state-machines/product-states.md`

- [ ] **Step 1: 创建 product-states.md**

```yaml
---
entity: product
module: product
updated_at: 2026-05-09
---
```

```markdown
# Product 状态机

## 1. 状态列表

| 状态 | 标识 | 说明 | 可见性 |
|------|------|------|--------|
| 草稿 | draft | 产品创建初始状态 | 仅创建者可见 |
| 待审核 | pending_review | 提交审核后等待平台审核 | 内部可见 |
| 已上架 | listed | 产品已在平台上线销售 | 买家可见 |
| 已下架 | delisted | 产品已下架 | 内部可见 |
| 已删除 | deleted | 产品已删除（软删除） | 内部不可见 |

## 2. 状态转换矩阵

| 源状态 | 目标状态 | 触发条件 | 前置条件 | 后置条件 |
|--------|----------|----------|----------|----------|
| 草稿 | 待审核 | 用户提交审核 | 必填字段完整、图片已上传 | 状态变更为待审核 |
| 待审核 | 草稿 | 审核被驳回 | - | 状态变更为草稿，记录驳回原因 |
| 待审核 | 已上架 | 审核通过 | 平台审核通过 | 状态变更为已上架，同步到平台 |
| 已上架 | 已下架 | 用户手动下架/平台强制下架 | - | 状态变更为已下架，停止销售 |
| 已下架 | 已上架 | 用户重新上架 | 产品信息完整 | 状态变更为已上架，恢复销售 |
| 草稿 | 已删除 | 用户删除 | 产品未提交审核 | 状态变更为已删除 |
| 已下架 | 已删除 | 用户删除 | 无关联订单/库存占用 | 状态变更为已删除 |

## 3. 禁止转换场景

| 源状态 | 目标状态 | 禁止原因 | 预期错误 |
|--------|----------|----------|----------|
| 已上架 | 已删除 | 已上架产品不能直接删除（需先下架） | "请先下架产品后再删除" |
| 待审核 | 已上架 | 不能跳过审核直接上架 | "必须通过平台审核" |
| 已删除 | 任意状态 | 已删除产品不可恢复（软删除不可逆） | "产品已删除，不可操作" |
| 已上架 | 草稿 | 已上架产品不能回退到草稿 | "请先下架产品" |

## 4. 平台状态差异

| 状态 | 美客多 | 虾皮 | 亚马逊 |
|------|--------|------|--------|
| 草稿 | 支持 | 支持 | 支持（Inactive） |
| 待审核 | 支持（pending） | 支持 | 不支持（直接上架） |
| 已上架 | Active | Active | Active |
| 已下架 | Inactive | Inactive | Inactive |
| 已删除 | Deleted（不可恢复） | Deleted（不可恢复） | Deleted（可恢复） |
```

- [ ] **Step 2: 提交**

```bash
git add knowledge/state-machines/product-states.md
git commit -m "feat: add product state machine knowledge file"
```

---

## Task 5: 创建订单模块知识文件

**Files:**
- Create: `knowledge/order.md`

- [ ] **Step 1: 读取现有 Order.md 实体文件**

读取 `knowledgebase/01-业务实体/Order.md` 获取当前订单实体定义。

- [ ] **Step 2: 创建 knowledge/order.md**

```yaml
---
module: order
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Order.md
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
version: 1.0
---
```

```markdown
# Order 模块知识

## 1. 实体定义

### Order（订单）

**定义**：买家在平台下单产生的交易记录，包含订单明细、物流、开票等信息。

**关键字段**：
- idStr: 订单ID
- orderState: 订单主状态
- subState: 子状态
- invoiceStatus: 开票状态
- isOurInvoice: 是否我方开票（integer）
- warehouseId: 仓库ID
- forbiddenState: 禁用标识
- forbiddenReason: 禁用原因
- isEdit: 是否编辑过
- createTime: 创建时间
- platformOrderId: 平台订单ID
- storeId: 店铺ID

### OrderItem（订单明细）

**定义**：订单中的每个商品明细项。

**关键字段**：
- id: 明细ID
- orderId: 所属订单ID
- skuId: SKU ID
- productId: 产品ID（配对后）
- quantity: 数量
- price: 单价
- pairStatus: 配对状态（未配对/已配对）
- pairTime: 配对时间

## 2. 状态机

详见 [state-machines/order-states.md](state-machines/order-states.md)

**核心状态**：待处理 → 已确认 → 已开票 → 已发货 → 已完成（可取消 → 已取消）

## 3. 历史业务规则

- [ORDER-EDIT-001] 订单编辑权限校验：只有特定角色可编辑
- [ORDER-INVENTORY-001] 编辑配对时校验新配对商品库存充足
- [ORDER-INVOICE-001] 开票状态校验：invoiceStatus == "issued" && isOurInvoice == 1 时禁止编辑；编辑配对后重新触发开票校验
- [ORDER-PAIR-001] 订单创建时 SKU 可能未配对，需要在后续步骤配对
- [ORDER-SYNC-001] 订单从平台同步时，处理重复订单的场景

## 4. 历史缺陷与坑

- 编辑配对时库存未释放导致超卖（见 RC-006 状态流转未覆盖）
- 开票状态变更后未通知订单模块（见 RC-003 第三方依赖异常）
- 批量编辑订单时并发锁冲突（见 RC-008 并发幂等未覆盖）

## 5. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/order/list | GET | 订单列表 | page, size, status, platform, dateRange |
| POST /api/order/pair | POST | 订单配对 | orderId, orderItems[{skuId, productId}] |
| POST /api/order/update | POST | 更新订单信息 | orderId, fields |
| POST /api/order/sync | POST | 从平台同步订单 | platform, storeId, orderIds |
| GET /api/order/detail | GET | 订单详情 | orderId |
| POST /api/order/ship | POST | 发货 | orderId, packageId |
| POST /api/order/cancel | POST | 取消订单 | orderId, reason |

## 6. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Inventory | 订单创建 → 占用库存；订单取消 → 释放库存；编辑配对 → 释放旧库存+占用新库存 |
| Product | 订单明细配对引用 Product；产品状态变更影响订单可编辑性 |
| Procurement | 订单缺货 → 触发采购单创建 |
| Warehouse | 订单发货 → 推送仓库 |
| Finance | 订单完成 → 触发结算 |

## 7. 跨实体高风险链路

| 链路 | 风险 | 测试重点 |
|------|------|----------|
| 订单创建 → 库存占用 | 并发超卖 | 并发扣减一致性 |
| 订单编辑配对 → 库存释放/占用 | 中间状态不一致 | 原子性校验 |
| 订单发货 → 库存扣减 | 重复扣减 | 幂等性校验 |
```

- [ ] **Step 3: 提交**

```bash
git add knowledge/order.md
git commit -m "feat: add order module knowledge file"
```

---

## Task 6: 创建订单状态机文件

**Files:**
- Create: `knowledge/state-machines/order-states.md`

- [ ] **Step 1: 创建 order-states.md**

```yaml
---
entity: order
module: order
updated_at: 2026-05-09
---
```

```markdown
# Order 状态机

## 1. 状态列表

| 状态 | 标识 | 说明 |
|------|------|------|
| 待处理 | pending | 订单刚创建，等待处理 |
| 已确认 | confirmed | 订单已确认，准备发货 |
| 已开票 | invoice_pending | 开票完成（如需开票） |
| 已发货 | shipped | 已发货，等待收货 |
| 已完成 | completed | 买家确认收货，订单完成 |
| 已取消 | cancelled | 订单已取消 |

## 2. 状态转换矩阵

| 源状态 | 目标状态 | 触发条件 | 前置条件 | 后置条件 |
|--------|----------|----------|----------|----------|
| 待处理 | 已确认 | 确认订单 | 库存已占用、配对已完成 | 状态变更 |
| 待处理 | 已取消 | 取消订单 | 订单未发货 | 释放库存占用 |
| 已确认 | 已开票 | 开票完成 | isOurInvoice == 1 | 更新 invoiceStatus |
| 已确认 | 已发货 | 直接发货（无需开票） | isOurInvoice != 1 | 扣减库存 |
| 已开票 | 已发货 | 发货 | 包裹已创建 | 扣减库存 |
| 已发货 | 已完成 | 确认收货 | 物流签收 | 触发结算 |
| 已取消 | - | 终态 | - | - |
| 已完成 | - | 终态 | - | - |

## 3. 禁止转换场景

| 源状态 | 目标状态 | 禁止原因 | 预期错误 |
|--------|----------|----------|----------|
| 已发货 | 已取消 | 已发货订单不能取消 | "订单已发货，不可取消" |
| 已完成 | 任意 | 已完成订单不可变更 | "订单已完成" |
| 已开票 → 已确认 | 回退 | 状态不可回退 | "状态不可回退" |
| 待处理 → 已发货 | 跳过确认 | 必须先确认订单 | "请先确认订单" |
```

- [ ] **Step 2: 提交**

```bash
git add knowledge/state-machines/order-states.md
git commit -m "feat: add order state machine knowledge file"
```

---

## Task 7: 创建库存、采购、通用模块知识文件

**Files:**
- Create: `knowledge/inventory.md`
- Create: `knowledge/procurement.md`
- Create: `knowledge/customer-service.md`
- Create: `knowledge/data.md`
- Create: `knowledge/finance.md`
- Create: `knowledge/common.md`
- Create: `knowledge/state-machines/inventory-states.md`
- Create: `knowledge/state-machines/procurement-states.md`

- [ ] **Step 1: 创建 inventory.md**

```yaml
---
module: inventory
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Inventory.md
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
version: 1.0
---
```

```markdown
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
- [INV-CONCURRENT-001] 并发库存扣减安全

### InventoryLog（库存流水）

**定义**：每次库存变更产生的流水记录。

## 2. 状态机

详见 [state-machines/inventory-states.md](state-machines/inventory-states.md)

## 3. 历史业务规则

- [INV-SYNC-001] 库存从平台同步时，本地库存与平台库存差异处理
- [INV-OCCUPY-001] 订单创建时占用库存，库存不足时拦截
- [INV-RELEASE-001] 订单取消时释放占用库存

## 4. 历史缺陷与坑

- 并发超卖：两个订单同时扣减最后 1 个库存（见 RC-008）
- 负库存：库存为 0 时仍可创建订单（见 RC-001）
- 库存流水导出上限：导出大量流水时性能问题（见 RC-001）

## 5. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/inventory/list | GET | 库存列表 | page, size, skuId, warehouseId |
| POST /api/inventory/sync | POST | 库存同步 | platform, storeId |
| POST /api/inventory/occupy | POST | 占用库存 | skuId, warehouseId, quantity |
| POST /api/inventory/release | POST | 释放库存 | skuId, warehouseId, quantity |
| GET /api/inventory/log | GET | 库存流水 | skuId, warehouseId, dateRange |

## 6. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Order | 订单创建 → 占用；订单取消 → 释放；编辑配对 → 释放旧+占用新 |
| Product | 产品配对变更 → 库存同步 |
| Procurement | 采购入库 → 库存增加 |
| Warehouse | 库存按仓库维度管理 |
```

- [ ] **Step 2: 创建 procurement.md**

```yaml
---
module: procurement
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Procurement.md
version: 1.0
---
```

```markdown
# Procurement 模块知识

## 1. 实体定义

### Procurement / PurchaseOrder（采购单）

**定义**：供应商采购产生的采购单，包含采购明细、入库、质检等信息。

**关键字段**：
- id: 采购单ID
- supplierId: 供应商ID
- status: 采购单状态
- items: 采购明细（SKU、数量、单价）
- warehouseId: 入库仓库

## 2. 状态机

详见 [state-machines/procurement-states.md](state-machines/procurement-states.md)

## 3. 历史业务规则

- [PO-CREATE-001] 采购单创建时校验供应商有效性
- [PO-RECEIVE-001] 入库数量不能超过采购数量
- [PO-QC-001] 入库质检不合格的处理流程

## 4. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/procurement/list | GET | 采购单列表 | page, size, status |
| POST /api/procurement/create | POST | 创建采购单 | supplierId, items |
| POST /api/procurement/receive | POST | 入库 | purchaseOrderId, receivedQty |
| GET /api/procurement/detail | GET | 采购单详情 | purchaseOrderId |

## 5. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Inventory | 采购入库 → 库存增加 |
| Order | 订单缺货 → 触发采购单创建 |
| Warehouse | 入库到指定仓库 |
```

- [ ] **Step 3: 创建 customer-service.md、data.md、finance.md、common.md**

```yaml
---
module: customer_service
updated_at: 2026-05-09
source_files: []
version: 1.0
---

# Customer Service 模块知识

> 待补充。放入原始文档到 raw-knowledge/05-customer-service/ 后执行 /update-knowledge customer-service 自动生成。
```

```yaml
---
module: data
updated_at: 2026-05-09
source_files: []
version: 1.0
---

# Data 模块知识

> 待补充。放入原始文档到 raw-knowledge/06-data/ 后执行 /update-knowledge data 自动生成。
```

```yaml
---
module: finance
updated_at: 2026-05-09
source_files: []
version: 1.0
---

# Finance 模块知识

> 待补充。放入原始文档到 raw-knowledge/07-finance/ 后执行 /update-knowledge finance 自动生成。
```

```yaml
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

### 响应状态码
| code | 含义 |
|------|------|
| 0 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 无权限 |
| 404 | 资源不存在 |
| 500 | 服务器错误 |
| 503 | 服务暂不可用 |

### 分页测试边界
- page=0(边界), page=1(正常), page=最大值
- size=0(边界), size=100(最大), size=101(超限)
- sort=不存在字段, order=非法值(非asc/desc)

## 2. 字段命名规范

| 业务含义 | 字段名 | 类型 |
|----------|--------|------|
| 订单ID | orderId | string |
| SKU | skuId | string |
| 产品ID | itemId | string |
| 仓库ID | warehouseId | string |
| 数量 | quantity | integer |
| 价格 | price/amount | decimal |
| 状态 | status/state | integer/enum |
| 创建时间 | createTime | datetime |
| 更新时间 | updateTime | datetime |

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

### 跨实体高风险链路

| 链路 | 风险 | 测试重点 |
|------|------|----------|
| 订单创建 → 库存占用 | 并发超卖 | 并发扣减一致性 |
| 订单编辑配对 → 库存释放/占用 | 中间状态不一致 | 原子性校验 |
| 订单发货 → 库存扣减 | 重复扣减 | 幂等性校验 |
| 促销自动延续 → 产品发布 | 时间边界 | 时间边界测试 |
| 采购入库 → 库存增加 | 入库数量错误 | 入库数量校验 |
```

- [ ] **Step 4: 创建 inventory-states.md 和 procurement-states.md**

```yaml
---
entity: inventory
module: inventory
updated_at: 2026-05-09
---
```

```markdown
# Inventory 状态机

## 1. 库存操作事件

库存没有传统的"状态"，而是通过操作事件产生变更：

| 操作 | 标识 | availableQty | occupiedQty | totalQty |
|------|------|--------------|-------------|----------|
| 创建 | create | 0 | 0 | 0 |
| 入库 | receive | +N | 不变 | +N |
| 占用 | occupy | -N | +N | 不变 |
| 释放 | release | +N | -N | 不变 |
| 扣减(发货) | deduct | 不变 | -N | -N |
| 调整 | adjust | +/-N | 不变 | +/-N |

## 2. 约束规则

- [INV-001] availableQty >= 0（可用库存不能为负）
- [INV-002] occupiedQty >= 0（占用库存不能为负）
- [INV-003] totalQty = availableQty + occupiedQty（恒等式）
- [INV-004] 占用时 availableQty 必须 >= 占用数量
- [INV-005] 释放时 occupiedQty 必须 >= 释放数量
- [INV-006] 扣减时 occupiedQty 必须 >= 扣减数量

## 3. 异常场景

| 场景 | 预期行为 |
|------|----------|
| 可用库存不足时占用 | 拦截并返回错误 |
| 并发占用同一库存 | 加锁或 CAS 保证一致性 |
| 占用后释放超过占用量 | 拦截并返回错误 |
| 入库数量为负 | 拦截并返回错误 |
```

```yaml
---
entity: procurement
module: procurement
updated_at: 2026-05-09
---
```

```markdown
# Procurement 状态机

## 1. 状态列表

| 状态 | 标识 | 说明 |
|------|------|------|
| 草稿 | draft | 采购单创建初始状态 |
| 待审核 | pending_review | 提交审核 |
| 已审核 | approved | 审核通过，等待发货 |
| 部分入库 | partially_received | 部分货物已到 |
| 全部入库 | fully_received | 全部货物入库完成 |
| 已取消 | cancelled | 采购单已取消 |

## 2. 状态转换矩阵

| 源状态 | 目标状态 | 触发条件 | 前置条件 | 后置条件 |
|--------|----------|----------|----------|----------|
| 草稿 | 待审核 | 提交审核 | 采购明细完整 | - |
| 待审核 | 已审核 | 审核通过 | 审核人审批 | - |
| 待审核 | 草稿 | 审核驳回 | - | - |
| 已审核 | 部分入库 | 入库操作 | 入库数量 < 采购数量 | 库存增加 |
| 已审核 | 全部入库 | 入库操作 | 入库数量 = 采购数量 | 库存增加 |
| 部分入库 | 全部入库 | 入库操作 | 累计入库 = 采购数量 | 库存增加 |
| 草稿 | 已取消 | 取消操作 | 未提交审核 | - |
| 已审核 | 已取消 | 取消操作 | 未入库 | 不增加库存 |

## 3. 禁止转换场景

| 源状态 | 目标状态 | 禁止原因 | 预期错误 |
|--------|----------|----------|----------|
| 全部入库 | 已取消 | 已入库不能取消 | "采购单已入库，不可取消" |
| 部分入库 | 草稿 | 状态不可回退 | "状态不可回退" |
| 已取消 → 任意 | 终态不可恢复 | - | "采购单已取消" |
```

- [ ] **Step 5: 提交**

```bash
git add knowledge/inventory.md knowledge/procurement.md knowledge/customer-service.md knowledge/data.md knowledge/finance.md knowledge/common.md knowledge/state-machines/inventory-states.md knowledge/state-machines/procurement-states.md
git commit -m "feat: add inventory, procurement, customer-service, data, finance, common knowledge files and state machines"
```

---

## Task 8: 修改 execution-engine.md 的 Step -1

**Files:**
- Modify: `test-case-writer-skill/references/system/execution-engine.md:43-85`

- [ ] **Step 1: 替换 Step -1 部分**

将 `execution-engine.md` 的第 43-85 行（Step -1 整个章节）替换为：

```markdown
## Step -1: 知识上下文注入

### 目的
在需求分析前，从知识层（knowledge/）中加载相关模块知识、状态机、缺陷模式，
为后续所有步骤提供结构化业务上下文。避免"临时拼凑答案"。

### 知识来源

| 优先级 | 来源 | 说明 |
|--------|------|------|
| 1 | `knowledge/_index.yaml` | 模块索引，用于关键词匹配 |
| 2 | `knowledge/{module}.md` | 模块知识文件 |
| 3 | `knowledge/state-machines/{entity}-states.md` | 状态机文件 |
| 4 | `knowledgebase/` | 历史归档（手动查阅用，不自动加载） |

### 执行流程

```yaml
knowledge_context_injection:
  step_1_extract_keywords:
    source: "prd.json metadata.title + business_objects"
    action: "提取需求关键词（业务实体名、平台、操作类型）"

  step_2_match_index:
    action: "用关键词匹配 knowledge/_index.yaml"
    method: |
      1. 从 prd.json metadata.title 提取关键词
      2. 遍历 _index.yaml 各模块的 keywords 列表
      3. 匹配度最高的 1-3 个模块
    output: "matched_modules list with scores"

  step_3_load_knowledge:
    action: "加载匹配的知识层文件"
    extract:
      - 实体定义、状态机引用、业务规则、缺陷根因
      - API 列表、模块间交互、平台差异
    example: |
      PRD 涉及"产品"、"美客多" → 加载 product.md + state-machines/product-states.md
      PRD 涉及"订单"、"配对" → 加载 order.md + state-machines/order-states.md

  step_4_chain_related:
    action: "加载关联模块知识（从模块间交互部分获取）"
    max_additional: 1  # 最多额外加载 1 个关联模块

  step_5_load_defect_patterns:
    action: "从 knowledge/common.md 加载缺陷根因模式（RC-001~RC-009）"

  step_6_inject:
    action: "将知识注入 execution_context.knowledge"
    output:
      - execution_context.knowledge 填充完成
      - knowledge_report.md: 列出加载的知识文件及匹配得分
```

### 冲突处理规则

在生成用例过程中，如果发现知识层内容与 PRD/技术方案 冲突：

```yaml
conflict_resolution:
  rule: "以 PRD/技术方案 为准"
  action: |
    1. 记录冲突项到 output/knowledge-conflicts.md
    2. 以 PRD 描述为准生成测试用例
    3. 在用例生成完成后，提示用户是否需要更新知识层
  conflict_report_format: |
    | 知识文件 | 冲突内容 | PRD 描述 | 处理结果 |
    |----------|----------|----------|----------|
    | product.md | 产品可直接删除 | PRD 规定需先下架 | 以 PRD 为准，记录待更新 |
```

### 输出
- execution_context.knowledge 填充完成
- knowledge_report.md: 列出加载的知识文件及匹配得分
- output/knowledge-conflicts.md（如有冲突）: PRD 与知识层的差异项

---
```

- [ ] **Step 2: 验证修改后文件完整性**

读取修改后的 `execution-engine.md` 确认 Step -1 已正确替换，且后续 Step 0 章节未受影响。

- [ ] **Step 3: 提交**

```bash
git add test-case-writer-skill/references/system/execution-engine.md
git commit -m "refactor: update Step -1 to load knowledge from knowledge/ layer instead of knowledgebase/"
```

---

## Task 9: 更新 SKILL.md

**Files:**
- Modify: `test-case-writer-skill/SKILL.md`

需要更新两处：
1. "文档加载顺序"章节（第 279-288 行附近）
2. "知识库"章节（第 336-345 行附近）

- [ ] **Step 1: 更新"文档加载顺序"章节**

将 SKILL.md 中 "文档加载顺序" 章节修改为：

```markdown
## 文档加载顺序

执行时按以下顺序加载文档：

1. **execution-engine.md** — 执行入口，读取执行流程
2. **pattern-registry.md** — 获取 Pattern 路由和冲突解决规则
3. **quality-checks.md** — 加载4项强制校验规则
4. **knowledge/_index.yaml** — 加载模块索引（Step -1 知识上下文）
5. **knowledge/{module}.md** — 加载匹配模块的知识文件（按 PRD 关键词匹配）
6. **knowledge/state-machines/{entity}-states.md** — 加载状态机文件
7. **risk-patterns.md** — 加载风险模式（Level 1）
8. **api-test-patterns.md** / **business-test-patterns.md** — 按输入类型加载（Level 2）
9. **error-patterns.md** — 加载错误模式（Level 3）
10. **deduplicate-guide.md** / **normalize-guide.md** — 加载去重和规范化规则

> **注意**：`knowledgebase/` 作为历史归档保留，不再自动加载。如需查阅历史知识，可手动访问。
```

- [ ] **Step 2: 更新"知识库"章节**

将 SKILL.md 中 "知识库（Knowledge Base）" 章节替换为：

```markdown
### 双层知识架构

| 层级 | 路径 | 职责 |
|------|------|------|
| **原始数据层** | `raw-knowledge/` | 手动放入业务知识文档（按模块分目录） |
| **知识层** | `knowledge/` | LLM 自动维护的精简知识（AI 生成用例时参考） |

**知识层文件**：
| 文件 | 职责 |
|------|------|
| [_index.yaml](../../knowledge/_index.yaml) | 模块索引（关键词匹配） |
| [product.md](../../knowledge/product.md) | 产品/商品知识（含 Product vs SKU 分离） |
| [order.md](../../knowledge/order.md) | 订单模块知识 |
| [procurement.md](../../knowledge/procurement.md) | 采购模块知识 |
| [inventory.md](../../knowledge/inventory.md) | 库存模块知识 |
| [state-machines/](../../knowledge/state-machines/) | 状态机文件 |
| [common.md](../../knowledge/common.md) | 通用知识（API 模式、缺陷根因） |

**历史知识库**：`knowledgebase/` 保留为历史归档，不再自动加载。
```

- [ ] **Step 3: 更新"数据流架构"章节中的目录图**

将 SKILL.md 中 "数据流架构" 部分的两层架构图更新，在 `input/` 和 `requirements/` 上方加入 `raw-knowledge/` 和 `knowledge/`：

```markdown
### 三层架构

```
raw-knowledge/                           # 原始知识数据层（手动放入）
└── {module}/                            # 按模块分目录

knowledge/                               # 知识层（LLM 自动维护）
├── _index.yaml                          # 模块索引
├── {module}.md                          # 模块知识文件
└── state-machines/                      # 状态机文件

input/                                   # 原始数据层（用户手动存放）
├── prd/                                 # PRD文档
├── tech-design/                         # 技术设计文档
└── images/                              # 相关图片

requirements/                            # 需求目录（AI自动生成）
└── REQ-XXX-需求名称/
    ├── input/                           # 复制的原始文档
    ├── extracted/                       # 提取的结构化数据
    └── output/                          # 最终输出
```
```

- [ ] **Step 4: 更新执行流程图**

将 SKILL.md 中 "执行流程（9步+验证：Step 0-8）" 的执行流程图上方加入 Step -1 的知识层加载说明：

将：
```
输入 → Step0:数据提取 → Step0.5:需求验证 → Step1:输入分类 → ...
```

修改为：
```
知识层加载(Step -1) → 输入 → Step0:数据提取 → Step0.5:需求验证 → ...
```

- [ ] **Step 5: 提交**

```bash
git add test-case-writer-skill/SKILL.md
git commit -m "docs: update SKILL.md with dual-layer knowledge architecture"
```

---

## Task 10: 更新 CLAUDE.md

**Files:**
- Modify: `CLAUDE.md`

更新以下章节：
1. "核心执行约束"中的知识相关约束
2. "文档加载顺序"章节
3. "数据流架构"中的目录结构
4. "注意事项"中的图片处理案例

- [ ] **Step 1: 更新"文档加载顺序"章节**

将 CLAUDE.md 中 "文档加载顺序" 章节的开头修改为：

```markdown
执行时按以下顺序加载文档：

1. **execution-engine.md** — 执行入口，读取9步执行流程
2. **knowledge/_index.yaml** — 加载模块索引（Step -1）
3. **knowledge/{module}.md** — 加载匹配模块的知识文件
4. **knowledge/state-machines/{entity}-states.md** — 加载状态机文件
5. **pattern-registry.md** — 获取Pattern路由和冲突解决规则
6. **quality-checks.md** — 加载4项强制校验规则
7. **risk-patterns.md** — 加载风险模式（Level 1，强制应用）
8. **api-test-patterns.md** / **business-test-patterns.md** — 按输入类型加载（Level 2）
9. **error-patterns.md** — 加载错误模式（Level 3）
10. **generation-engine.md** — 加载用例生成规则
11. **coverage-engine.md** / **priority-engine.md** — 加载验证和优先级规则
12. **deduplicate-guide.md** / **normalize-guide.md** — 加载去重和规范化规则
13. **modes-config.md** — 加载工作模式配置

> **注意**：`knowledgebase/` 保留为历史归档，不再在 Step -1 中自动加载。
```

- [ ] **Step 2: 更新"数据流架构"中的目录结构**

将 CLAUDE.md 中 "目录结构" 部分，在最前面加入 `raw-knowledge/` 和 `knowledge/`：

```markdown
### 目录结构

```
raw-knowledge/                           # 原始知识数据层（手动放入）
├── 01-product/                          # 产品模块原始数据
├── 02-order/                            # 订单模块原始数据
├── 03-procurement/                      # 采购模块原始数据
├── 04-inventory/                        # 库存模块原始数据
├── 05-customer-service/                 # 客服模块原始数据
├── 06-data/                             # 数据模块原始数据
├── 07-finance/                          # 财务模块原始数据
└── 99-common/                           # 通用知识

knowledge/                               # 知识层（LLM 自动维护）
├── _index.yaml                          # 模块索引
├── product.md                           # 产品模块知识
├── order.md                             # 订单模块知识
├── state-machines/                      # 状态机文件
└── ...

test-case-writer-skill/
├── references/                          # 技能参考文档（静态规则）
...
```
```

- [ ] **Step 3: 更新"输入来源优先级"**

在 CLAUDE.md 的"输入来源优先级"前加入知识层优先级说明：

```markdown
### 知识输入优先级

1. **`knowledge/{module}.md`** — Step -1 加载（关键词匹配模块知识）
2. **`knowledge/state-machines/{entity}-states.md`** — 状态机文件
3. **`knowledge/common.md`** — 通用知识（API 模式、缺陷根因）
4. **`knowledgebase/`** — 历史归档（手动查阅）

### 输入来源优先级

1. **`extracted/prd.json`** — 首选（结构化数据）
2. **`extracted/prd.md`** — 次选（完整文本，含图片引用）
3. **`extracted/images-content.md`** — 图片分析结果（如PRD含图片）
4. **`input/prd/*.docx`** — 备选（原始Word，需提取）

**技术方案输入优先级**：
1. **`extracted/tech-design-api.yaml`** — 首选（详细接口定义）
2. **`extracted/tech-design.md`** — 次选（技术方案文本）
3. **`input/tech-design/*.docx`** — 备选（原始技术方案）

**冲突处理**：知识层与 PRD/技术方案 冲突时，以 PRD/技术方案 为准。
```

- [ ] **Step 4: 提交**

```bash
git add CLAUDE.md
git commit -m "docs: update CLAUDE.md with dual-layer knowledge architecture"
```

---

## Task 11: 更新 OPERATIONS.md

**Files:**
- Modify: `OPERATIONS.md`

新增 `/update-knowledge` 操作说明章节。

- [ ] **Step 1: 在 OPERATIONS.md 末尾追加以下内容**

在 `OPERATIONS.md` 文件末尾追加：

```markdown
---

## 知识层管理（/update-knowledge）

### 背景

系统采用双层知识架构：
- `raw-knowledge/` — 原始数据层，你手动放入业务知识文档
- `knowledge/` — 知识层，由 LLM 从原始数据层自动提炼

### 使用流程

**步骤 1**：把业务知识文档放入原始数据层

```bash
# 将文档放入对应模块目录
cp "美客多产品需求.docx" raw-knowledge/01-product/
cp "订单技术方案.docx" raw-knowledge/02-order/
```

**步骤 2**：触发知识层更新

```
/update-knowledge product          # 更新产品模块知识
/update-knowledge order            # 更新订单模块知识
/update-knowledge all              # 更新所有模块知识
```

**步骤 3**：AI 执行以下操作
1. 读取 raw-knowledge/ 下指定模块的所有文档
2. 提取业务逻辑、状态机、API定义、平台差异
3. 更新对应的 knowledge/{module}.md 文件
4. 输出变更摘要报告

### 变更报告格式

```
## 知识层更新报告 - product 模块

### 新增
- [PROD-ML-002] 美客多产品支持箱唛信息（来源：美客多产品需求.docx）

### 变更
- 产品状态机：新增"审核中→已驳回"状态转换（来源：订单技术方案.docx）

### 废弃
- ~~[PROD-OLD-001] 旧版批量编辑规则~~（DEPRECATED: 2026-05-09 由 美客多产品需求.docx 废弃）

### 统计
- 新增规则: 2 条
- 变更规则: 1 条
- 废弃规则: 1 条
- 更新时间: 2026-05-09
```

### 支持的模块

| 模块命令 | 对应目录 | 知识文件 |
|----------|----------|----------|
| `/update-knowledge product` | raw-knowledge/01-product/ | knowledge/product.md |
| `/update-knowledge order` | raw-knowledge/02-order/ | knowledge/order.md |
| `/update-knowledge procurement` | raw-knowledge/03-procurement/ | knowledge/procurement.md |
| `/update-knowledge inventory` | raw-knowledge/04-inventory/ | knowledge/inventory.md |
| `/update-knowledge customer-service` | raw-knowledge/05-customer-service/ | knowledge/customer-service.md |
| `/update-knowledge data` | raw-knowledge/06-data/ | knowledge/data.md |
| `/update-knowledge finance` | raw-knowledge/07-finance/ | knowledge/finance.md |
| `/update-knowledge all` | 所有目录 | 所有知识文件 |
```

- [ ] **Step 2: 提交**

```bash
git add OPERATIONS.md
git commit -m "docs: add /update-knowledge operation guide to OPERATIONS.md"
```

---

## Task 12: 自审与最终验证

- [ ] **Step 1: 验证目录结构**

运行以下命令确认所有目录和文件已创建：

```bash
find raw-knowledge knowledge -type d | sort
find knowledge -type f | sort
```

期望输出：
```
raw-knowledge/
raw-knowledge/01-product/
raw-knowledge/02-order/
raw-knowledge/03-procurement/
raw-knowledge/04-inventory/
raw-knowledge/05-customer-service/
raw-knowledge/06-data/
raw-knowledge/07-finance/
raw-knowledge/99-common/
knowledge/
knowledge/state-machines/
knowledge/_index.yaml
knowledge/common.md
knowledge/customer-service.md
knowledge/data.md
knowledge/finance.md
knowledge/inventory.md
knowledge/order.md
knowledge/procurement.md
knowledge/product.md
knowledge/state-machines/inventory-states.md
knowledge/state-machines/order-states.md
knowledge/state-machines/product-states.md
knowledge/state-machines/procurement-states.md
```

- [ ] **Step 2: 验证 YAML 语法**

```bash
python -c "import yaml; yaml.safe_load(open('knowledge/_index.yaml'))"
```

- [ ] **Step 3: 验证 Markdown frontmatter**

```bash
python -c "
import yaml
files = [
    'knowledge/product.md', 'knowledge/order.md', 'knowledge/procurement.md',
    'knowledge/inventory.md', 'knowledge/customer-service.md', 'knowledge/data.md',
    'knowledge/finance.md', 'knowledge/common.md',
    'knowledge/state-machines/product-states.md', 'knowledge/state-machines/order-states.md',
    'knowledge/state-machines/inventory-states.md', 'knowledge/state-machines/procurement-states.md'
]
for f in files:
    with open(f) as fh:
        content = fh.read()
        # 检查 frontmatter 是否存在
        if content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) >= 3:
                yaml.safe_load(parts[1])
                print(f'{f}: OK')
            else:
                print(f'{f}: MISSING FRONTMATTER')
        else:
            print(f'{f}: NO FRONTMATTER')
"
```

- [ ] **Step 4: 检查 execution-engine.md 修改完整性**

读取 `test-case-writer-skill/references/system/execution-engine.md` 确认：
- Step -1 已更新为从 knowledge/ 加载
- Step 0 ~ Step 9 未受影响

- [ ] **Step 5: 最终提交（如果有遗漏）**

```bash
git status
# 确认所有修改都已提交
```

---

## 自审

### 1. Spec 覆盖检查

| Spec 章节 | 对应 Task | 状态 |
|-----------|-----------|------|
| 一、目录结构（raw-knowledge/） | Task 1 | 覆盖 |
| 一、目录结构（knowledge/） | Task 2 | 覆盖 |
| 二、知识层文件格式 | Task 3-7 | 覆盖 |
| 二、状态机文件 | Task 4, 6, 7 | 覆盖 |
| 二、模块索引（_index.yaml） | Task 2 | 覆盖 |
| 三、知识层更新流程 | Task 11（OPERATIONS.md） | 覆盖 |
| 四、与用例生成流程集成（Step -1） | Task 8（execution-engine.md） | 覆盖 |
| 五、商品与产品概念分离 | Task 3（product.md） | 覆盖 |
| 历史知识库处理 | Task 10（CLAUDE.md 中保留 knowledgebase/） | 覆盖 |

### 2. Placeholder 扫描

- 无 "TBD"、"TODO" 章节
- customer-service.md、data.md、finance.md 标记为"待补充"，但这是设计意图（原始数据层为空时知识层标记待补充），不是真正的 placeholder

### 3. 类型一致性

- 所有知识文件使用相同 frontmatter 格式（module, updated_at, source_files, version）
- 所有状态机文件使用相同 frontmatter 格式（entity, module, updated_at）
- _index.yaml 中 keywords 类型一致为 array

### 4. 范围检查

本计划覆盖 12 个 Task，每个 Task 包含具体的文件路径、代码内容和提交命令。范围适合分步执行。
