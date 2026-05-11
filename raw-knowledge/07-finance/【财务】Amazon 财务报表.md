## 一、系统概述

### 1.1 背景介绍

<阐述技术方案产生的原因，当前遇到的问题和瓶颈。可以链接上需求链接>

### 1.2 技术调研

<原则上A、S需求必须有，B+需求看情况，包括但不限于代码逻辑、数据接口、接口调用等等，以及问题分析和抽象>

#### 1.2.1、平台获取账单接口

接口文档（GET）：https://developer-docs.amazon.com/sp-api/docs/finances-api-v2024-06-19-reference

接口规格：

1、参数中账单发布开始时间和截止时间的间隔，不能大于180天，否则平台不会返回数据

2、接口QPS = [0.5,10]，限流阈值会在返回头中 【x-amzn-RateLimit-Limit】Usage Plans and Rate Limits

关键参数：

| 参数名 | 字段类型 | 示例 | 备注 | postedAfter | String | 2025-01-01 | 账单发布截止时间 | postedBefore | String | 2025-01-10 | 账单发布开始时间，开始时间到截止时间相隔不能大于180天 | transactionStatus | String | RELEASED | 账单状态，RELEASED-已结算 | nextToken | String | Atza|IwEBIB............. | 相同参数下，分批获取账单参数。第一次调用为空，后续调用取上一次调用返回的值 | relatedIdentifierName | String | ORDER_ID | 查询字段类型：FINANCIAL_EVENT_GROUP_ID、SHIPMENT_ID、SETTLEMENT_ID、ORDER_ID | relatedIdentifierValue | String | 701-*****-9781814 | 对应接口返回的relatedIdentifiers信息 |
参数名

字段类型

示例

备注

postedAfter

String

2025-01-01

账单发布截止时间

postedBefore

String

2025-01-10

账单发布开始时间，开始时间到截止时间相隔不能大于180天

transactionStatus

String

RELEASED

账单状态，RELEASED-已结算

nextToken

String

Atza|IwEBIB.............

相同参数下，分批获取账单参数。第一次调用为空，后续调用取上一次调用返回的值

relatedIdentifierName

String

ORDER_ID

查询字段类型：FINANCIAL_EVENT_GROUP_ID、SHIPMENT_ID、SETTLEMENT_ID、ORDER_ID

relatedIdentifierValue

String

701-*****-9781814

对应接口返回的relatedIdentifiers信息

返回值：

账单类型与拆分子类型：

https://doc.weixin.qq.com/sheet/e3_AWIArQYRAHwCNcHl0FqjhQaCUZSFG?scode=ABMAQQcHAAYL8CERxu

#### 1.2.2、账单同步现状

各个平台同步账单的逻辑都是独立的，没有交集，不会对也有逻辑造成影响

#### 1.2.3、生成订单利润现状

新增Amazon订单利润生成策略类 AmazonOrderProfitReportStrategy implements OrderProfitReportStrategy 商品成本复用Mercado商品成本取值逻辑，不做更改

#### 1.2.4、生成店铺利润现状

兼容Amazon平台的费用字段，详情见MySQL设计

#### 1.2.5、页面接口兼容

1、/api/profit-report/recalculate 成本重算

2、/api/profit-report/summary 订单利润汇总

3、/api/profit-report/export 订单利润导出

4、/api/profit-report/page 订单利润分页查询

5、/api/shop-profit-report/page 店铺费用分页查询

6、/api/shop-profit-report/summary 店铺费用汇总

7、/api/shop-profit-report/shop-cost/export 店铺分页导出

#### 1.2.6、Amazon SDK添加同步账单方法

GET: /finances/2024-06-19/transactions

#### 1.2.7、后台管理系统

信息查询支持订单维度同步账单

![AzP6dYWVlooN.png](images/AzP6dYWVlooN.png)

### 1.3 名词解释

<介绍技术方案中的术语、专业名词、缩略词>

账单返回结构中，有items时，取Items下的金额明细。否则取 breakdowns 下的明细

| 一级字段 | 二级字段 | 取值 | 说明 | 下单时间 |  | 取订单，t_order.create_order_time |  | 结算时间 |  | postedDate （是否需要转换时区） |  | 订单号 |  | 平台单号：t_order.order_idup单号：t_order.order_number |  | 平台回款 |  | 该订单对应的所有交易下的Amount
验证是否=收入+费用+退款+运费+调整 |  | 收入 | 产品销售收入 | transaction_type=Shipment中 OurPricePrincipal |  |  | 折扣 & 优惠券 | transaction_type=Shipment中OurPriceDiscount |  |  |  | transaction_type=ServiceFee中CouponParticipationFeeRollup +CouponPerformanceFeeRollup | 优惠券费用+优惠券抽成+优惠券佣金之和 |  | FBA清算收入 | transaction_type=Adjustment、RemovalShipment中RecommerceLiquidation之和 | FBA清算收入 |  | FBA相关收入&补贴 | transaction_type=FBAInventoryReimbursement中FBAInventoryReimbursement、
FBAReversedReimbursement、other之和 |  |  | 其他收入 | 除了上面列举的字段 返回的数值为正的字段值总和 |  | 费用 | 佣金 | transaction_type=ChargebackRefund、GuaranteeClaimRefund、Refund、Shipment中费用类型为Commission+RefundCommission+ShippingHB的值之和 | 销售订单产生的销售佣金、运费佣金、退货佣金之和 |  | 服务费 | transaction_type=Refund中DigitalServicesFee |  |  | 营销费用 | transaction_type=ProductAdsPayment、SellerDealPayment、SellerPoweredCoupon、ServiceFee中AdvertisingFee+VineEnrollmentFee+RunLightningDealFee | 广告费+Vine注册费+秒杀活动费 |  | 税费 | transaction_type=Shipment中
OurPriceTax | 订单税费和订单税费退款合计 |  |  | MarketplaceFacilitatorTax-Principal+MarketplaceFacilitatorTax-Shipping+MarketplaceFacilitatorVAT-Principal+MarketplaceFacilitatorVAT-Shipping+MarketplaceFacilitatorVAT-GiftWrap+WithheldTax+TaxOnRevenue+NetCoVATOwnershipTransfer | 平台商品税+平台商品增值税+平台礼品包装增值税+清算税费+平台代缴增值税；是否缺失父类型Shipment |  | FBA仓储费 | transaction_type=ServiceFee、StorageReservationBilling、ServiceFee - Correction、ServiceFee - Reversal中FBALongTermStorageFee+AWDStorageFees+StorageReservationBillingFee+FBAStorageFee | 拉取的订单中，只有ServiceFee中有仓储费 |  | FBA处理费 | transaction_type=ServiceFee中FBARemovalFee+FBADisposalFee+FBAInboundConvenienceFee+FBACustomerReturnPerUnitFee | FBA合仓费+FBA移除费+FBA处理费+FBA单位退货费之和 |  | 其他费用 | 除了上面列举的字段 返回的数值为负的字段值总和 |  | 退款 |  | transaction_type=refund、GuaranteeClaimRefund的amount明细为：1.订单退款金额；
transaction_type=refund、GuaranteeClaimRefund、ChargebackRefund中
OurPricePrincipal的值总和2.退款税费transaction_type=ChargebackRefund、GuaranteeClaimRefund、Refund、Shipment中
OurPriceTax+
ShippingTax3.退款运费：transaction_type=Refund中ShippingChargeback值之和4.退款佣金transaction_type=ChargebackRefund、GuaranteeClaimRefund、Refund中费用类型为Commission+RefundCommission+ShippingHB的值之和 |  | 调整 |  | transaction_type=Adjustment、MiscellaneousLedgerAdjustment中CrossAccountDebtAdjustment+MiscAdjustment+Adjustment-AmazonFees+Adjustment-Other+Adjustment-Tax | 平台调整费用项之和注意调整、服务费等，需要区分订单维度的调整(有订单号/物流单号/退货类单号) 店铺维度的调整不要 （需要找数据实例区分） | 运费 | 自发货运费 | 买家支付运费：transaction_type=Shipment、Refund中 ShippingPrincipal之和；卖家运费：transaction_type=Refund中ShippingChargeback值之和运费税费： |  |  | FBA配送费 | transaction_type=ServiceFee、Shipment中FBAPerUnitFulfillmentFee+HRRNonApparelRollup |  | 成本 |  | 复用Mercado商品成本取值逻辑 |  | 利润 |  |  |  | 利润率 |  |  |  |  | 店铺利润字段 |  |  | 收入 | 平台仓收入 | SUM(FBA相关收入&补贴 + FBA清算收入) | 店铺维度 |  | 其他收入 | SUM(其他收入) | 店铺维度 | 支出 | 税费 | SUM(税费) | 店铺维度 |  | 平台仓费用 | SUM(FBA仓储费 + FBA处理费) | 店铺维度 |  | 平台运费 | SUM(FBA配送费) | 店铺维度 |  |  |  |  |  | Amazon账单 |  |  | 已结算金额 |  | 账单维度的结算金额（transactions.totalAmount.currencyAmount） | 转换为用户币种 |
一级字段

二级字段

取值

说明

下单时间

取订单，t_order.create_order_time

结算时间

postedDate （是否需要转换时区）

订单号

平台单号：t_order.order_id

up单号：t_order.order_number

平台回款

该订单对应的所有交易下的Amount
验证是否=收入+费用+退款+运费+调整

收入

产品销售收入

transaction_type=Shipment中 OurPricePrincipal

![R6C9dsFdnoga.png](images/R6C9dsFdnoga.png)

折扣 & 优惠券

transaction_type=Shipment中

OurPriceDiscount

![AtVadrI6boHw.png](images/AtVadrI6boHw.png)

transaction_type=ServiceFee中

CouponParticipationFeeRollup +

CouponPerformanceFeeRollup

![FIOXdw5EvoEH.png](images/FIOXdw5EvoEH.png)

优惠券费用+优惠券抽成+优惠券佣金之和

FBA清算收入

transaction_type=Adjustment、RemovalShipment中

RecommerceLiquidation之和

FBA清算收入

![LjmSdxEVboh6.png](images/LjmSdxEVboh6.png)

FBA相关收入&补贴

transaction_type=FBAInventoryReimbursement中

FBAInventoryReimbursement、
FBAReversedReimbursement、other

之和

![ZPFRdkGxQoD4.png](images/ZPFRdkGxQoD4.png)

其他收入

除了上面列举的字段 返回的数值为正的字段值总和

费用

佣金

transaction_type=ChargebackRefund、GuaranteeClaimRefund、Refund、Shipment中

费用类型为Commission+RefundCommission+ShippingHB的值之和

销售订单产生的销售佣金、运费佣金、退货佣金之和

![VWWGd5r1JoIp.png](images/VWWGd5r1JoIp.png)

![QT5jdigfkoM4.png](images/QT5jdigfkoM4.png)

![YybeduL4Do6K.png](images/YybeduL4Do6K.png)

![CX2LdbYCco4y.png](images/CX2LdbYCco4y.png)

服务费

## 二、设计目标

<阐述技术方案实施的目标、价值、意义，尽量量化>

用户能在UPSeller对Amazon平台的订单进行财务对账

## 三、总体设计

### 3.1 架构设计

<通过架构图描述涉及模块、系统边界、系统分层>

![XjCPdAP6soh2.png](images/XjCPdAP6soh2.png)

### 3.2 服务流程交互

<描述业务流程、用户场景（正向场景、逆向场景、异常场景等），包括服务流程图、用例图等等；说明技术方案的依赖和影响，比如前端与服务端、业务上下游等等>

同步策略：

①、每天拉前三天状态为RELEASED的账单。平台接口有限流，同步账单的代码需要做流控

②、店铺失效 || 60天未登录系统的不同步账单

![BR3OdLBCwoBX.png](images/BR3OdLBCwoBX.png)

### 3.3 扩展性设计

<业务流程和业务能力抽象，针对多场景、多渠道等变化的适应性设计，比如设计模式、流程编排、规则引擎/规范配置、松耦合等等>

订单利润生成类图

![K3kIdXkqaozE.png](images/K3kIdXkqaozE.png)

### 3.4 接口设计

<http接口定义、入参/出参、错误码、容量qps/预估qps，粘贴Yapi链接>
1. APP服务

数据展示维度：订单号 + 交易号 + 结算号

![FBkodOifIoST.png](images/FBkodOifIoST.png)

| 参数名 | 参数类型 | 示例 | 备注 | shopIdList | Array | [3388990601595] | 店铺ID集合 | dateType | Int | 2 | 时间参数类型 1-订单创建时间，2-订单结算时间 | beginDate | String | 2026-02-01 | 数据开始时间（yyyy-MM-dd） | endDate | String | 2026-02-28 | 数据结束时间（yyyy-MM-dd） | billTypes | Array | ["Shipment"] | Amazon账单类型 | sortName |  |  |  | sortValue | Int | 0 | 升降序类型 0-降序，1-升序 | searchType | Int | 1 | 0-交易号 1-UpSeller订单号 2-平台订单号，3-结算号 | searchValue | String | UP41GS010952 |  |
参数名

参数类型

示例

备注

shopIdList

Array

[3388990601595]

店铺ID集合

dateType

Int

2

时间参数类型 1-订单创建时间，2-订单结算时间

beginDate

String

2026-02-01

数据开始时间（yyyy-MM-dd）

endDate

String

2026-02-28

数据结束时间（yyyy-MM-dd）

billTypes

Array

["Shipment"]

Amazon账单类型

sortName

sortValue

Int

0

升降序类型 0-降序，1-升序

searchType

Int

1

0-交易号 1-UpSeller订单号 2-平台订单号，3-结算号

searchValue

String

UP41GS010952

1.1 Amazon账单分页查询（POST） /api/amazon/bill/page

Param:

   Result:

1.2 Amazon账单汇总（POST） /api/amazon/bill/summary

Param:

   Result：

1.3 Amazon账单导出（POST） /api/amazon/bill/export

Param:

   1.4 Amazon账单详情（GET） /api/amazon/bill/getProductDetail?id=9114470359614499

金额字段后面补

产品价格汇总 ：产品销售收入 transaction_type=Shipment中 OurPricePrincipal

佣金：transaction_type=ChargebackRefund、GuaranteeClaimRefund、Refund、Shipment中

费用类型为Commission+RefundCommission+ShippingHB的值之和

名称、图片信息取 t_amazon_product（desc SELECT * FROM upseller_f0.t_amazon_product_ba_bb WHERE puid=40420 AND asin in ('B0C4FXY1BQ','B0D2JYWN58')）如果一个ASIN匹配了多个在线产品，数据怎么取？

1、产品信息的取值来源

2、费用项的字段以及翻译

![CCt9dAKNqomU.png](images/CCt9dAKNqomU.png)

### 3.5 Kafka设计

<包括所属服务、topic、group、topic、实体，说明使用原因>

不涉及

### 3.6 Mysql设计

<Mysql存储层的设计，包括ER图、表结构，说明原因>

Amazon账单表

订单利润表新增字段

店铺利润新增字段

### 3.7 数据清洗

<历史数据清洗的内容、规则，说明使用原因>

新需求，不涉及历史数据

### 3.8 Redis设计

<Redis等存储层的设计，包括使用的集群、key定义、数据类型、过期时间，说明使用原因>

不涉及

## 四、预期风险

<描述技术方案的风险点及预案，如果没有可以忽略>

不涉及

## 五、部署方案

### 5.1 上线方案

<补充上线方案链接，>

### 5.2 降级方案

<说明上线后出现问题或者故障的回滚方案，比如回滚代码、关闭开关等等>

### 5.3 灰度方案

<说明上线的灰度方案，比如平台、用户等等>

后端：3.23提测

前端：3.17提测

测试：3.26开始测

上线：4.7

PS：适用范围，A、S级需求必须有，B+灵活把控

