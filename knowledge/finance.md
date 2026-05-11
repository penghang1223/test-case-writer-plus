---
module: finance
updated_at: 2026-05-09
source_files:
  - raw-knowledge/02-order/Order.md
  - raw-knowledge/03-procurement/Procurement.md
  - raw-knowledge/99-common/prd-summaries.md
  - raw-knowledge/99-common/User.md
version: 1.0
---

# Finance 模块知识

## 1. 实体定义

### 1.1 发票（Invoice）

**定义**：订单开票管理，巴西站点DANFE发票为核心业务。

**订单开票相关字段**：
| 字段名 | 类型 | 说明 |
|--------|------|------|
| invoiceStatus | enum | issued(已开票) / pending(待开票) / none(未开票) |
| isOurInvoice | integer | 0=否, 1=是 |

### 1.2 采购发票

**定义**：采购单关联的发票管理，支持巴西采购发票同步。

### 1.3 订单利润

**定义**：订单利润计算，包含平台费用、物流费用、商品成本等。

### 1.4 财务记账

**定义**：账户 + 应收 + 应付 管理（2026-03需求）。

## 2. 核心业务规则

### 2.1 开票规则

- [FIN-INVOICE-001] 已开票订单禁止编辑配对（`invoiceStatus == "issued" && isOurInvoice == 1`）
- [FIN-INVOICE-002] 编辑配对后重新触发开票校验
- [FIN-INVOICE-003] 赠品不计入开票金额（巴西站点可选择开票，开票金额为0）
- [FIN-INVOICE-004] 批量开票时过滤不需要开票的赠品

### 2.2 发票分摊规则

- [FIN-SPLIT-001] 单品配对：商品价格为产品价格
- [FIN-SPLIT-002] 多品配对且均有成本价：按成本价计算分摊
- [FIN-SPLIT-003] 非全部有成本价：按商品数量计算分摊
- [FIN-SPLIT-004] 赠品开票金额、折扣、运费均为0，不参与其他商品开票的分摊金额计算

### 2.3 赠品规则（财务视角）

- [FIN-GIFT-001] 赠品产品价格按0处理
- [FIN-GIFT-002] 不影响订单总金额
- [FIN-GIFT-003] 不同步给平台（部分平台安排发货时不同步赠品）
- [FIN-GIFT-004] 不展示在产品销量表中

### 2.4 巴西税务规则

- [FIN-BR-TAX-001] 巴西站点必须发货前开票（DANFE）
- [FIN-BR-TAX-002] 新增税种：IBS、CBS、IS
- [FIN-BR-TAX-003] 巴西DC-E对接税局系统
- [FIN-BR-TAX-004] 西语用户不展示巴西发票相关收费项目权益
- [FIN-BR-TAX-005] 巴西订单推送三方仓需确认是否传发票

### 2.5 订单利润计算

- [FIN-PROFIT-001] Shopee利润字段结构变更（2026-01）
- [FIN-PROFIT-002] 订单利润计算时赠品不记录在产品销量表中
- [FIN-PROFIT-003] Mercado同步账单日接口（超限优化）

### 2.6 财务记账

- [FIN-BOOKKEEPING-001] 支持账户管理
- [FIN-BOOKKEEPING-002] 支持应收管理
- [FIN-BOOKKEEPING-003] 支持应付管理

### 2.7 采购相关财务

- [FIN-PROCURE-001] 巴西采购发票同步和管理
- [FIN-PROCURE-002] 采购退票添加"其他信息补充"
- [FIN-PROCURE-003] 采购单部分发货、在途支持修改、增加收货金额字段

### 2.8 套餐财务

- [FIN-SUB-001] 套餐交易记录对用户隐藏"赠送""转移"类型的订单
- [FIN-SUB-002] 套餐购买方式：赠送/自行购买
- [FIN-SUB-003] 后台录入套餐增加"支付流水号"字段
- [FIN-SUB-004] 套餐支持多币种（最近一次交易币种）

## 3. 平台发票同步

| 平台 | 发票要求 | 说明 |
|------|----------|------|
| Mercado(巴西) | 必须 | 发货前必须上传DANFE发票 |
| AMAZON | 支持同步 | AMAZON平台发票同步 |
| Magalu | 支持同步 | Magalu平台发票同步 |

## 4. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| POST /api/order/batch-invoice | POST | 批量开票 | orderIds[] |
| GET /api/order/invoice-status | GET | 查询开票状态 | orderId |
| POST /api/invoice/create | POST | 创建发票 | orderId, items[] |
| POST /api/invoice/upload | POST | 上传发票到平台 | orderId, invoiceFile |
| GET /api/finance/profit | GET | 查询订单利润 | orderId, dateRange |
| GET /api/finance/account | GET | 查询账户信息 | accountId |
| GET /api/finance/receivable | GET | 查询应收账款 | customerId |
| GET /api/finance/payable | GET | 查询应付账款 | supplierId |
| GET /api/finance/procure-invoice | GET | 查询采购发票 | procureId |

## 5. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| **Order** | 订单完成→触发结算；订单利润计算；发票状态回写订单 |
| **Procurement** | 采购结算；巴西采购发票同步；采购金额计入应付账款 |
| **Inventory** | 库存成本核算；采购入库金额影响库存成本 |
| **Subscription** | 套餐交易记录；支付流水号管理；退款处理 |
| **Platform Sync** | 发票上传到平台；账单同步 |

## 6. 历史缺陷与坑

- [FIN-DEF-001] 编辑配对后开票分摊金额计算错误
- [FIN-DEF-002] 赠品计入开票金额导致财务错误
- [FIN-DEF-003] Mercado同步账单日接口超限导致无法同步
- [FIN-DEF-004] 巴西税局新增税种未兼容
- [FIN-DEF-005] 异常发票未自动取消（2026-03需求优化）

## 7. 常见测试场景

### 7.1 开票场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 正常开票流程 | P0 | 发票生成、状态回写 |
| 已开票订单编辑拦截 | P0 | invoiceStatus==issued && isOurInvoice==1 |
| 编辑后重新开票校验 | P0 | 配对变更后重触发 |
| 赠品开票（巴西） | P0 | 开票金额为0 |
| 批量开票过滤赠品 | P0 | 赠品过滤正确 |
| 发票分摊规则 | P0 | 单品/多品/成本价/数量分摊 |
| 异常发票自动取消 | P1 | 异常状态检测 |

### 7.2 财务场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 订单利润计算 | P0 | Shopee字段结构正确 |
| 赠品不记录在销量表 | P0 | 赠品过滤 |
| 账户/应收/应付 | P0 | 记账准确性 |
| 采购发票同步 | P0 | 巴西采购发票同步 |
| 套餐交易记录隐藏 | P1 | 赠送/转移类型隐藏 |

### 7.3 税务场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 巴西DC-E对接税局 | P0 | 税局接口调用 |
| 新税种IBS/CBS/IS | P0 | 税种计算正确 |
| 西语用户不展示巴西发票项目 | P1 | 语言+地区权限 |
| 巴西订单传发票确认 | P0 | 三方仓推送验证 |
