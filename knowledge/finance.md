---
module: finance
updated_at: 2026-05-11
source_files:
  - raw-knowledge/02-order/Order.md
  - raw-knowledge/03-procurement/Procurement.md
  - raw-knowledge/99-common/prd-summaries.md
  - raw-knowledge/99-common/User.md
  - raw-knowledge/07-finance/（新增扫描）
  - requirements/REQ-012-财务记账应收应付/extracted/prd.md
version: 1.2
tags:
  - knowledge/finance
  - module/erp
  - knowledge/invoice
  - knowledge/reconciliation
aliases:
  - 财务模块
  - Finance
  - 税务合规
  - 对账
  - 利润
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

**定义**：账户 + 应收 + 应付 + 账户流水 管理（2026-03需求，MVP版本）。

**业务范围**：纯ERP内虚拟记账，不触碰真实资金/银行接口；不做角色权限划分。

**账户（Account）字段**：
| 字段名 | 类型 | 约束 |
|--------|------|------|
| 账户名称 | string(100) | 必填，唯一，不可重名 |
| 账户类型 | enum | 现金账户/银行账户/财务账户/支票账户/储蓄账户/钱包账户/其他（7种），创建后不可修改 |
| 初始余额 | decimal | 必填，仅支持数字，创建后永久不可修改 |
| 账户描述 | string(400) | 选填 |
| 状态 | enum | 启用(默认)/停用 |
| 默认标识 | boolean | 首个账户自动设为默认，支持手动切换 |

**账户限制**：最多50个；停用前须检查是否有未处理应收/应付账单；不支持删除和账户间转账。

**应付账款（Payable）字段**：
| 字段名 | 类型 | 约束 |
|--------|------|------|
| 应付单号 | string | 自动生成，P+规则，全局唯一 |
| 收款方 | string | 必填，可选已有供应商或手动新增 |
| 收支类型 | enum | 从财务设置选择 |
| 单据号 | string | 选填，关联采购单/结算单 |
| 应付金额 | decimal | 仅正数，不可为0 |
| 票据金额 | decimal | 选填 |
| 付款账户 | account_id | 默认选中默认账户 |
| 付款方式 | enum | 下拉预设值 |
| 立账日期 | date | 默认当前日期 |
| 应付日期 | date | 最晚付款日期 |
| 发生频率 | enum | 单次/多次-分期/固定频率(每周/每月/每季/每年) |
| 备注 | string(400) | 选填 |
| 附件 | files | PDF/Word/图片，单文件≤10MB，≤5个 |

**应收账款（Receivable）**：结构与应付对称，替换字段名（付款方/应收单号R+/收款账户/收款方式/应收金额/应收日期/收款日期）。

**付款计算**：实付金额 = 应付金额 - 折扣 + 手续费 + 罚款 + 其他；实付≠应付时多余金额记入"其他"。
**收款计算**：实收金额 = 应收金额 - 折扣 + 手续费 + 违约金 + 其他。

**账户流水规则**：收款记正，付款记负；仅来源于应收/应付的收付款操作；不支持手动添加。
**流水汇总公式**：期末余额 = 期初金额 + 资金净变动（仅日期筛选时成立）；收入/支出随所有筛选变化。

**本期不做**：真实银行接口、角色权限、部分收付款、批量操作、到期提醒、数据导入、财务报表、多币种。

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

### 2.6 财务记账 - 账户管理

- [FIN-ACCOUNT-001] 账户名称唯一（租户维度），100字符以内
- [FIN-ACCOUNT-002] 账户类型7种：现金/银行/财务/支票/储蓄/钱包/其他，创建后不可修改
- [FIN-ACCOUNT-003] 初始余额创建后永久不可修改，后续余额仅通过收付款流水联动
- [FIN-ACCOUNT-004] 最多创建50个账户
- [FIN-ACCOUNT-005] 首个账户自动设为默认，支持手动切换
- [FIN-ACCOUNT-006] 停用前校验：存在未处理应收/应付账单则阻止停用
- [FIN-ACCOUNT-007] 停用后禁止所有收付款交易
- [FIN-ACCOUNT-008] 本期不做：删除账户、账户间转账

### 2.7 财务记账 - 应付账款

- [FIN-PAYABLE-001] 应付单号格式：P+生成规则（参考订单号），全局唯一
- [FIN-PAYABLE-002] 应付金额仅正数，不可为0
- [FIN-PAYABLE-003] 收款方支持引用已有供应商或手动新增（保存为新供应商）
- [FIN-PAYABLE-004] 发生频率：单次/分期/固定频率(周/月/季/年)，非单次创建多个应付单
- [FIN-PAYABLE-005] 附件：PDF/Word/图片，单文件≤10MB，≤5个
- [FIN-PAYABLE-006] 状态机：新建→未付款→已付款；未付款→已逾期(超期自动)；未付款/已逾期→已取消
- [FIN-PAYABLE-007] 已付款状态禁止编辑/取消/作废，不支持重复付款
- [FIN-PAYABLE-008] 实付金额 = 应付金额 - 折扣 + 手续费 + 罚款 + 其他
- [FIN-PAYABLE-009] 实付≠应付时，多余金额记入"其他"字段
- [FIN-PAYABLE-010] 付款后：扣减账户余额、生成出账流水、状态→已付款
- [FIN-PAYABLE-011] 并发付款同一应付单：仅一次扣款成功（幂等保护）

### 2.8 财务记账 - 应收账款

- [FIN-RECEIVABLE-001] 应收单号格式：R+生成规则，全局唯一
- [FIN-RECEIVABLE-002] 应收金额仅正数，不可为0
- [FIN-RECEIVABLE-003] 付款方支持引用已有客户或手动新增
- [FIN-RECEIVABLE-004] 状态机与应付对称：新建→未收款→已收款；未收款→已逾期；未收款/已逾期→已取消
- [FIN-RECEIVABLE-005] 已收款状态禁止编辑/取消/作废
- [FIN-RECEIVABLE-006] 实收金额 = 应收金额 - 折扣 + 手续费 + 违约金 + 其他
- [FIN-RECEIVABLE-007] 收款后：增加账户余额、生成入账流水（正数）、状态→已收款
- [FIN-RECEIVABLE-008] 巴西本地化：支持打印财务收据（含交易双方信息、金额、日期、单据号）

### 2.9 财务记账 - 账户流水

- [FIN-FLOW-001] 流水仅来源于应收/应付的收付款操作，不支持手动添加
- [FIN-FLOW-002] 收款记正，付款记负
- [FIN-FLOW-003] 汇总公式（仅日期筛选）：期末余额 = 期初金额 + 资金净变动
- [FIN-FLOW-004] 期初/期末不随其他筛选条件变化；收入/支出随所有筛选变化
- [FIN-FLOW-005] 流水字段：账户、交易日期、业务类型、单据号、收付款方、交易金额、票据金额、备注

### 2.10 财务记账 - 财务设置

- [FIN-SETTING-001] 收支类型：预设列表 + 用户自定义，独立于利润报表费用科目
- [FIN-SETTING-002] 支付方式：预设列表，创建收付款时可选
- [FIN-SETTING-003] 操作日志：所有财务操作记录到「财务→财务管理」分类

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
| 采购发票同步 | P0 | 巴西采购发票同步 |
| 套餐交易记录隐藏 | P1 | 赠送/转移类型隐藏 |
| Amazon利润新接口 | P0 | 每天拉前3天RELEASED账单、平台仓字段 |
| ML分期费用计算 | P1 | 三字段联合判断逻辑 |
| ML Flex运费展示 | P2 | 利润报表独立展示 |
| Shein利润对接 | P1 | shein-sdk 3.0.17 |

### 7.2.1 财务记账场景（REQ-012）

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 账户创建-名称唯一校验 | P0 | 重名拒绝，100字符上限 |
| 账户创建-7种类型枚举 | P1 | 类型创建后不可修改 |
| 账户创建-初始余额锁定 | P0 | 创建后永久不可修改 |
| 账户创建-50个上限 | P0 | 第50个成功，第51个拒绝 |
| 账户停用-账单未处理阻止 | P0 | 存在应收/应付账单则不可停用 |
| 账户默认切换 | P1 | 首个自动默认，支持手动切换 |
| 应付创建-金额>0 | P0 | 0值拒绝，0.01最小值通过 |
| 应付创建-分期/固定频率 | P0 | 非单次频率创建多个应付单 |
| 应付创建-附件限制 | P1 | ≤10MB×5，PDF/Word/图片 |
| 应付状态机流转 | P0 | 未付款→已付款/已逾期→已取消 |
| 付款-额外费用计算 | P0 | 实付=应付-折扣+手续费+罚款+其他 |
| 付款-差额记入其他 | P0 | 实付>应付时多余记入"其他" |
| 付款-余额联动+流水 | P0 | 扣减余额，生成出账流水 |
| 付款并发幂等 | P0 | 同一应付单仅一次扣款 |
| 应收创建与状态机 | P0 | 结构同应付，R+单号 |
| 收款-余额增加+流水 | P0 | 增加余额，生成入账流水(正数) |
| 账户流水公式验证 | P0 | 期末=期初+净变动(仅日期筛选) |
| 账户流水-收款正付款负 | P0 | 金额符号规则 |
| 账户流水-不支持手动添加 | P1 | 无手动添加入口 |
| 收支类型独立于费用科目 | P2 | 两套数据不合并 |
| 操作日志完整性 | P1 | 创建/付款/收款/编辑/停用全记录 |
| 巴西财务收据打印 | P2 | 含双方信息、金额、日期、单据号 |
| 余额精度到分 | P1 | 小数点后两位 |
| 应付/应收单号全局唯一 | P0 | 多租户并发创建无冲突 |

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
