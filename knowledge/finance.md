---
module: finance
updated_at: 2026-05-11
source_files:
  - raw-knowledge/02-order/Order.md
  - raw-knowledge/03-procurement/Procurement.md
  - raw-knowledge/99-common/prd-summaries.md
  - raw-knowledge/99-common/User.md
  - raw-knowledge/07-finance/（新增扫描）
version: 1.1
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
| create_source | enum | 发票创建来源，区分内部创建与API创建 |
| puid-invoiceKey | unique | 异常发票去重唯一键 |

### 1.2 采购发票

**定义**：采购单关联的发票管理，支持巴西采购发票同步。

### 1.3 订单利润

**定义**：订单利润计算，包含平台费用、物流费用、商品成本等。

### 1.4 财务记账

**定义**：账户 + 应收 + 应付 管理（2026-03需求）。

**账户类型**：财务账户 / 银行账户 / 现金账户 / 其他

**应付账款状态机**：待付款 → 部分付款 → 已付款 / 已取消（支持分期付款）

**应收账款状态机**：待收款 → 部分收款 → 已收款 / 已取消 → 已逾期（支持分期收款）

**账户流水公式**：期初 + 本期收入 - 本期支出 = 期末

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
- [FIN-BR-TAX-006] MEI公司自动创建税种：CSOSN=102, CFOP=5102（州内）/6102（跨州），自动同步Webmania
- [FIN-BR-TAX-007] cbenef（税务优惠码）：CSOSN=103/300/400时必填，8-10位编码
- [FIN-BR-TAX-008] Crédito Presumido（ICMS推定抵免）：通过gCred字段控制
- [FIN-BR-TAX-009] FCP（Fundo de Combate à Pobreza）：全场景控制开关，拆分起始州FCP和目的州FCP
- [FIN-BR-TAX-010] 自定义ICMS税率：支持27州独立税率输入（0.00~100）
- [FIN-BR-TAX-011] DC-E：2026年4月6日全国强制实施，用于无NF-e的货物运输
- [FIN-BR-TAX-012] GNRE（DIFAL支付单）：vICMSUFDest/vST/vFCPSST/vFCPUFDest任意>0时自动生成
- [FIN-BR-TAX-013] 税种备注拼接顺序：ICMS → IPI → PIS → COFINS → IBS/CBS → 总备注
- [FIN-BR-TAX-014] 墨西哥开票前须签署manifiesto（宣言），对接Facturapi API

### 2.5 订单利润计算

- [FIN-PROFIT-001] Shopee利润字段结构变更（2026-01）
- [FIN-PROFIT-002] 订单利润计算时赠品不记录在产品销量表中
- [FIN-PROFIT-003] Mercado同步账单日接口（超限优化）
- [FIN-PROFIT-004] Amazon利润：新接口(2024-06-19)，每天拉前3天RELEASED账单
- [FIN-PROFIT-005] Amazon新增字段：平台仓收入/费用/运费
- [FIN-PROFIT-006] ML（Mercado Livre）分期费用：三字段联合判断逻辑
- [FIN-PROFIT-007] ML Flex运费：利润报表中独立展示
- [FIN-PROFIT-008] Shein利润：对接shein-sdk 3.0.17

### 2.6 财务记账

- [FIN-BOOKKEEPING-001] 支持账户管理
- [FIN-BOOKKEEPING-002] 支持应收管理
- [FIN-BOOKKEEPING-003] 支持应付管理
- [FIN-BOOKKEEPING-004] 初始余额创建后不可修改，停用账户须先转出余额
- [FIN-BOOKKEEPING-005] 应付账款支持分期付款
- [FIN-BOOKKEEPING-006] 应收账款支持分期收款，逾期状态自动流转
- [FIN-BOOKKEEPING-007] 账户流水：期初+本期收入-本期支出=期末

### 2.7 采购相关财务

- [FIN-PROCURE-001] 巴西采购发票同步和管理
- [FIN-PROCURE-002] 采购退票添加"其他信息补充"
- [FIN-PROCURE-003] 采购单部分发货、在途支持修改、增加收货金额字段

### 2.8 套餐财务

- [FIN-SUB-001] 套餐交易记录对用户隐藏"赠送""转移"类型的订单
- [FIN-SUB-002] 套餐购买方式：赠送/自行购买
- [FIN-SUB-003] 后台录入套餐增加"支付流水号"字段
- [FIN-SUB-004] 套餐支持多币种（最近一次交易币种）

### 2.9 发票管理高级规则

- [FIN-ADV-001] 发票号跨月使用防护：优先复用当月未使用的发票号，否则取最大号+1
- [FIN-ADV-002] 批量作废发票号：开票失败需批量作废，非本账号标记"已处理"
- [FIN-ADV-003] 发票设置脱离Webmania：创建/编辑不再调用Webmania API，切开票时再同步
- [FIN-ADV-004] 发票导出限制：最大31天范围；支持XML批量查询；Excel按CNPJ+10万条拆分sheet
- [FIN-ADV-005] 取消发票保留回执：销售发票取消、采购退票取消、退票取消均保留回执
- [FIN-ADV-006] 发票号跳号自助排查：新增任务创建/检查/重试/刷新流程
- [FIN-ADV-007] 异常发票重复检测：通过puid-invoiceKey唯一键去重
- [FIN-ADV-008] 异常发票自动取消：一天执行两次；退票一天一次
- [FIN-ADV-009] 发票对外API与UP内部逻辑隔离：通过Token关联，区分create_source字段
- [FIN-ADV-010] KWAI平台：开启"含买家运费开票"功能

### 2.10 AI NCM推荐

- [FIN-AI-NCM-001] 使用Qwen3-8b模型，Top3准确率89.1%，响应时间0.3s/次
- [FIN-AI-NCM-002] 入口覆盖：订单税务管理/开票弹窗/商品管理/采购退票
- [FIN-AI-NCM-003] 每日免费额度按套餐分级（5~50次），超出后UpCoin 2Coin/次

### 2.11 发票API服务收费

- [FIN-INVOICE-FEE-001] 按张计费：CNY 0.05/张，CNY ¥50/1000张
- [FIN-INVOICE-FEE-002] 有效期1年（372天），过期清零
- [FIN-INVOICE-FEE-003] 单次购买1~999张
- [FIN-INVOICE-FEE-004] 扣减策略：优先消耗最早购买且状态为Active的额度

## 3. 平台发票同步

| 平台 | 发票要求 | 说明 |
|------|----------|------|
| Mercado(巴西) | 必须 | 发货前必须上传DANFE发票 |
| AMAZON | 支持同步 | AMAZON平台发票同步（SP-API接口） |
| Magalu | 支持同步 | Magalu平台发票同步 |
| KWAI | 含运费开票 | 开启"含买家运费开票"功能 |

## 4. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| POST /api/order/batch-invoice | POST | 批量开票 | orderIds[] |
| GET /api/order/invoice-status | GET | 查询开票状态 | orderId |
| POST /api/invoice/create | POST | 创建发票 | orderId, items[] |
| POST /api/invoice/upload | POST | 上传发票到平台 | orderId, invoiceFile |
| POST /api/invoice/cancel | POST | 取消发票 | invoiceId |
| POST /api/invoice/batch-void | POST | 批量作废发票 | invoiceIds[] |
| GET /api/invoice/gap-check | GET | 发票号跳号检查 | dateRange |
| GET /api/invoice/magalu-sync | GET | Magalu发票同步 | orderId |
| GET /api/finance/profit | GET | 查询订单利润 | orderId, dateRange |
| GET /api/finance/account | GET | 查询账户信息 | accountId |
| GET /api/finance/receivable | GET | 查询应收账款 | customerId |
| GET /api/finance/payable | GET | 查询应付账款 | supplierId |
| GET /api/finance/procure-invoice | GET | 查询采购发票 | procureId |
| GET /api/finance/account-flow | GET | 账户流水查询 | accountId, dateRange |
| POST /api/finance/payable/create | POST | 创建应付账款 | supplierId, amount |
| POST /api/finance/receivable/create | POST | 创建应收账款 | customerId, amount |
| POST /api/finance/payment | POST | 登记付款 | payableId, amount |
| POST /api/finance/receipt | POST | 登记录入收款 | receivableId, amount |
| GET /api/finance/amazon-bill | GET | Amazon账单查询 | dateRange |
| DC-E create | POST | 创建DC-E | transportData |
| DC-E cancel | POST | 取消DC-E | dceId |
| DC-E status | GET | 查询DC-E状态 | dceId |
| DC-E service-status | GET | DC-E服务状态查询 | — |
| Amazon createInvoicesExport | POST | 创建发票导出任务 | — |
| Amazon getInvoicesExport | GET | 查询发票导出状态 | exportId |
| Amazon getInvoicesDocument | GET | 获取发票文档 | documentId |
| Amazon getInvoice | GET | 获取单张发票 | invoiceId |
| Amazon getInvoicesAttributes | GET | 获取发票属性 | — |
| Mercado批量下载发票 | POST | 批量下载ML发票 | orderIds[] |

## 5. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| **Order** | 订单完成→触发结算；订单利润计算；发票状态回写订单 |
| **Procurement** | 采购结算；巴西采购发票同步；采购金额计入应付账款；采购退票NCM推荐 |
| **Inventory** | 库存成本核算；采购入库金额影响库存成本 |
| **Subscription** | 套餐交易记录；支付流水号管理；退款处理；套餐分级影响NCM免费额度 |
| **Platform Sync** | 发票上传到平台；账单同步（Amazon SP-API/ML/Magalu） |
| **AI Service** | NCM推荐（Qwen3-8b）；NCM免费额度与套餐关联 |

## 6. 历史缺陷与坑

- [FIN-DEF-001] 编辑配对后开票分摊金额计算错误
- [FIN-DEF-002] 赠品计入开票金额导致财务错误
- [FIN-DEF-003] Mercado同步账单日接口超限导致无法同步
- [FIN-DEF-004] 巴西税局新增税种未兼容
- [FIN-DEF-005] 异常发票未自动取消（2026-03需求优化）
- [FIN-DEF-006] **发票API隔离运费计算事故(2026-04-13)**：vFrete参数丢失，影响2809用户/35643订单
- [FIN-DEF-007] 发票号跨月使用错误：影响报税+跳号检查脏数据
- [FIN-DEF-008] Webmania超限：创建账号失败
- [FIN-DEF-009] FCP隐藏逻辑：用户关闭开关仍被计算（FIN-BR-TAX-009相关）
- [FIN-DEF-010] 取消回执不一致：影响月度报税
- [FIN-DEF-011] 导出大数据压力：大用户3个月100万发票导出性能问题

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
| 异常发票自动取消 | P1 | 异常状态检测，一天两次 |
| 发票号跨月复用 | P1 | 复用当月未用发票号，否则最大号+1 |
| 批量作废发票 | P1 | 非本账号标记"已处理" |
| 发票号跳号自查 | P2 | 创建/检查/重试/刷新流程 |
| 异常发票去重 | P1 | puid-invoiceKey唯一键 |
| 发票设置不调Webmania | P1 | 创建/编辑不调API，开票时再同步 |
| 发票导出31天限制 | P2 | 时间范围校验、Excel拆分sheet |
| 取消保留回执 | P1 | 销售/采购退票/退票取消均保留 |

### 7.2 财务场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 订单利润计算 | P0 | Shopee字段结构正确 |
| 赠品不记录在销量表 | P0 | 赠品过滤 |
| 账户/应收/应付 | P0 | 记账准确性 |
| 采购发票同步 | P0 | 巴西采购发票同步 |
| 套餐交易记录隐藏 | P1 | 赠送/转移类型隐藏 |
| Amazon利润新接口 | P0 | 每天拉前3天RELEASED账单、平台仓字段 |
| ML分期费用计算 | P1 | 三字段联合判断逻辑 |
| ML Flex运费展示 | P2 | 利润报表独立展示 |
| Shein利润对接 | P1 | shein-sdk 3.0.17 |
| 账户初始余额不可修改 | P1 | 创建后锁定、停用须转出余额 |
| 应付分期付款 | P1 | 待付款→部分付款→已付款 |
| 应收分期收款+逾期 | P1 | 待收款→部分收款→已收款→已逾期 |
| 账户流水公式 | P0 | 期初+收入-支出=期末 |

### 7.3 税务场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 巴西DC-E对接税局 | P0 | 税局接口调用 |
| 新税种IBS/CBS/IS | P0 | 税种计算正确 |
| 西语用户不展示巴西发票项目 | P1 | 语言+地区权限 |
| 巴西订单传发票确认 | P0 | 三方仓推送验证 |
| MEI公司自动税种创建 | P0 | CSOSN=102, CFOP=5102/6102, Webmania同步 |
| cbenef税务优惠码 | P1 | CSOSN=103/300/400必填，8-10位 |
| Crédito Presumido抵免 | P1 | gCred字段控制 |
| FCP全场景开关 | P0 | 起始州/目的州FCP拆分 |
| 自定义ICMS税率 | P1 | 27州独立税率输入(0.00~100) |
| DC-E强制实施(2026-04-06) | P0 | 无NF-e货物运输场景 |
| GNRE自动生成 | P0 | DIFAL支付单，任一金额>0触发 |
| 税种备注拼接 | P2 | ICMS→IPI→PIS→COFINS→IBS/CBS→总备注 |
| 墨西哥manifiesto签署 | P0 | 签署后才可开票，Facturapi对接 |
| AI NCM推荐 | P1 | Qwen3-8b Top3准确率、0.3s响应、多入口 |
| NCM免费额度分级 | P1 | 套餐5~50次/天，UpCoin 2Coin/次超限 |
| 发票API收费 | P1 | CNY 0.05/张，372天有效，优先消耗最早额度 |

### 7.4 发票隔离与API场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 对外API与UP逻辑隔离 | P0 | Token关联、create_source区分 |
| KWAI含运费开票 | P1 | 买家运费计入发票金额 |
| Amazon SP-API发票导出 | P1 | createInvoicesExport→getInvoicesExport→getInvoicesDocument链路 |
| Mercado批量下载发票 | P1 | 批量下载接口调用 |
