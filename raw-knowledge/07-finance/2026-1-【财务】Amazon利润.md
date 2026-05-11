# 需求背景

1.较多用户希望UpSeller支持展示Amazon平台的利润

2.Amazon财务旧接口8月弃用，直接对接新接口

![FONFds9R8oOo.png](images/FONFds9R8oOo.png)

# 需求概述

1.Amazon订单利润（订单+账单）

2.Amazon店铺利润

# 需求说明

# 一、Amazon后台情况

## 卖家中心：

可以导出excel进行费用的查看核对：

![Postd92VYoC6.png](images/Postd92VYoC6.png)

![GjlodEzacoZ5.png](images/GjlodEzacoZ5.png)

![VPdNdZ9y5oTN.png](images/VPdNdZ9y5oTN.png)

## 1.交易一览Transaction View：

以订单/退款单/运费 交易为维度（交易类型包括：订单相关的 订单付款、退款、运费等，以及与订单无关的卖家还款、订阅服务费等）

![MN4Ud3u0aoNY.png](images/MN4Ud3u0aoNY.png)

![DEWrd5gjNoLX.png](images/DEWrd5gjNoLX.png)

## 2.所有结算All Statement：

以结算记录为维度的表。按结算周期分类，展示每个周期的  销售额、支出、净收入、打款金额 等。

![YpcAdSZVloZc.png](images/YpcAdSZVloZc.png)

![OBRLdL76Soc6.png](images/OBRLdL76Soc6.png)

## 3.报告库Reports Repository:

日期维度明细报表。每日每笔已收取的销售税、销售费用、其他交易费用(运费收费、运输扣留金）销售税、代收费用、与订单无关的交易金额（包含sku）。

![AsyMdexOTouQ.png](images/AsyMdexOTouQ.png)

![VvRsd23RfoJT.png](images/VvRsd23RfoJT.png)

卖家计算利润的方式：

订单利润：用[日期维度明细报表]或者[交易一览]提取订单编号，关联的营收-平台费用-成本(采购仓储运输）

店铺利润：用[结算一览]净收入-成本。

# 二、其他项目参考

## 店小秘字段

原字段：

![Nogwdc6gmoib.png](images/Nogwdc6gmoib.png)

![DzQPd9cI1o90.png](images/DzQPd9cI1o90.png)

![Hz5ndLMiuosf.png](images/Hz5ndLMiuosf.png)

![CrEddqv5colt.png](images/CrEddqv5colt.png)

对接新接口后字段调整：

![VfeednPIroqV.png](images/VfeednPIroqV.png)

![XvP6dBremohl.png](images/XvP6dBremohl.png)

![WIN9d3QbTol6.png](images/WIN9d3QbTol6.png)

![PYjsdfbEvoFE.png](images/PYjsdfbEvoFE.png)

![XO3rd9iIiofj.png](images/XO3rd9iIiofj.png)

![GbeydYMXuoAG.png](images/GbeydYMXuoAG.png)

## 赛狐：

![VpyXd7ojRoAV.png](images/VpyXd7ojRoAV.png)

![YhdYdZ5CIobg.png](images/YhdYdZ5CIobg.png)

更详细的费用在 其他里面，其他收入、其他退款等，导出就会进行展示：

![AnJXd2A8Sor7.png](images/AnJXd2A8Sor7.png)

![Ho05dsBJYoSc.png](images/Ho05dsBJYoSc.png)

![OxjCd6UhMoeJ.png](images/OxjCd6UhMoeJ.png)

![OJRvdSEeCoUD.png](images/OJRvdSEeCoUD.png)

![AtKsdMudNoF7.png](images/AtKsdMudNoF7.png)

![DJfodncI6oiZ.png](images/DJfodncI6oiZ.png)

## 马帮：

![HfPzdCOX4oaW.png](images/HfPzdCOX4oaW.png)

![ECstdch4Zoux.png](images/ECstdch4Zoux.png)

![Qj98dtEMRoid.png](images/Qj98dtEMRoid.png)

![ZeePdLG61oq6.png](images/ZeePdLG61oq6.png)

![R7JWduDLMoWg.png](images/R7JWduDLMoWg.png)

![ViWCdI227o3Q.png](images/ViWCdI227o3Q.png)

## 领星：

订单+MSKU维度，字段

![EVCCdah5EoSt.png](images/EVCCdah5EoSt.png)

![XAaNdACphodS.png](images/XAaNdACphodS.png)

# 二、Amazon接口情况

## 1.接口

- 接口：https://sellingpartnerapi-na.amazon.com/finances/2024-06-19/transactions
返回给定时间范围内的财务交易(可能不包括过去48小时内的订单)

文档详情：https://developer-docs.amazon.com/sp-api/docs/finances-api-v2024-06-19-reference

     限制：https://developer-docs.amazon.com/sp-api/docs/usage-plans-and-rate-limits

- 接口请求 传参：建议传国家和时间即可；接口响应200即成功，
## 2.数据获取策略

- 获取策略：获取策略：每天拉前三天状态为RELEASED的账单（店小秘拉了全部 但是只展示RELEASED）
![IUFBd1IrNoKE.png](images/IUFBd1IrNoKE.png)

# 三、Amazon的接口返回字段分类

## 1.按交易 transaction返回

![YpfGdOW0zoOl.png](images/YpfGdOW0zoOl.png)

## 2.交易(账单)示例

这是一个订单类型交易的事件（transaction=shipment ）：

订单号701-6371337-3954659：asin：B0C2KHGZ8W  

销售收入78  支出：亚马逊平台费-佣金支出，其中包含基础费用-8.31  税费-1.05

![Uu6RdlvrlonU.png](images/Uu6RdlvrlonU.png)

![UOP2dJfRPoxO.png](images/UOP2dJfRPoxO.png)

![WecvdB9fTooU.png](images/WecvdB9fTooU.png)

![D32bdJDXSoSJ.png](images/D32bdJDXSoSJ.png)

费用项目的实际类型： 是通过transactiontype（交易类型）和breakdowntype（明细类型）区分的。

- breakdowntype会有多层，例如以上例子：
按产品去看，breakdowntype分为：

product charges——ourPricePrincipal

amazon fee——commission

按订单去看，breakdowntype分为两类 每类多层：

sales——product charges  

expenses——amazon fee——commission，而commission又分为base和tax 

- transactionType和breakdowntype是多对多关系，比如订单交易Shipment和退款Refund都会有Commission、tax、AmazonFees
## 3.交易类型transactionType:

[嵌入表格]

## 4.明细类型breakdownType：

[嵌入表格]

# 四、利润统计范围

## 1.共识

范围：

状态：只展示已结算状态的订单 RELEASED

类型：店铺、账户级别的费用，仅在账单表展示，不展示在订单利润和店铺利润的统计中，不做分摊

展示形式：分为三表：账单、订单、店铺 三张表

## 2.交易表

### 列表：

![QXJ6drX3AoJc.png](images/QXJ6drX3AoJc.png)

#### (1)字段及其取值：

[嵌入表格]

导出：

![Ku8xdphtgoq0.png](images/Ku8xdphtgoq0.png)

#### (2)汇总气泡统计：

总收入 总支出 取currency amount的正负 不用取收支类型去取

#### (3)维度：

列表以交易（transaction）为维度，展示所有交易，数据库存值以(交易+明细类型+sku)为维度。

        一个账单有多个费用项时，也展示为一条数据，但点击详情icon 后展示多个细项(售价、佣金等)

#### (4)范围：

展示所有结算交易、除订单相关的交易外，收取的店铺和账户维度的费用也进行展示

#### (5)查询、筛选

查询：

按订单号/平台单号

按交易号

按结算号

筛选：

按店铺、时间、交易类型(具体各类型看3.3 transactionType表)

### 详情：

![YCFjdJqsOof2.png](images/YCFjdJqsOof2.png)

#### (1)入口

![WkDGdDeWKoVO.png](images/WkDGdDeWKoVO.png)

包含产品的交易(有item)才展示 该入口进入详情，没有包含的不展示

#### (2)字段依据

主要展示各item及各类breakdownType的字段的对应金额（具体各类型看3.4   BreakdownType表）

transactionType-BreakdownType-费用名称的映射关系：

详情包含的费用类型当前整理如下：

相同名称的费用类型需要进行合并（如：退货佣金-本金 和 退货佣金-税费 合并成 退货佣金 展示 ）

出现新的费用类型，直接展示其breakdowntype1-breakdowntype2--breakdowntype3（需要监控新的类型出现）

[嵌入表格]

## 3.订单利润表

![YkOJdZmXIoAp.png](images/YkOJdZmXIoAp.png)

#### (1)字段及其取值：

表结构：

[嵌入表格]

导出：

![FYmvd3t7voeG.png](images/FYmvd3t7voeG.png)

![AQJxdZKjEoPx.png](images/AQJxdZKjEoPx.png)

以订单为维度，一个订单可能有购买、退货、调整等多笔交易（但这笔交易必须），但只显示一条数据。

| 一级字段 | 二级字段 | 取值 | 说明 | 下单时间 |  | 取订单下单时间 |  | 结算时间 |  | 取postedDate |  | 订单号 |  | 平台单号：取order_idup单号：取订单表up号 |  | 平台回款 |  | 该订单对应的所有交易下的Amount总和
测试需要验证是否=收入+费用+退款+运费+调整 |  | 收入 | 产品销售收入 | transaction_type=Shipment中的
ProductCharges + Expenses_ProductCharges + Sales_ProductCharges |  |  | 折扣 & 优惠 | transaction_type=Shipment中PromoRebates  + Expenses_PromoRebates  +Sales_PromoRebates | 针对售价的折扣 |  |  | transaction_type=ServiceFee中CouponParticipationFeeRollup +CouponPerformanceFeeRollup |  |  | FBA清算收入 | transaction_type=Adjustment、RemovalShipment中RecommerceLiquidation之和 | FBA清算收入 |  | FBA相关收入 | transaction_type=FBAInventoryReimbursement（亚马逊库存物流补偿）的Amount总和FBAInventoryReimbursement、
FBAReversedReimbursement、other+transaction_type=Adjustment、RemovalShipment中RecommerceLiquidation之和 | FBA丢货赔偿款 |  | 其他收入 | 除去列表统计的字段，其他属于收入类型的项（大于0）的总和 |  | 费用 | 佣金 | transaction_type=Shipment中AmazonFees_Commission+Expenses_AmazonFees_Commission +Sales_AmazonFees_Commission | 销售订单产生的销售佣金之和 |  | 服务费 | transaction_type=ServicesFee的Amount总和+
transaction_type=Shipment的
DigitalServicesFee + Expenses_DigitalServicesFee + Sales_DigitalServicesFee+

transaction_type=Shipment的
AmazonFees + Expenses_AmazonFees  + Sales_AmazonFees   减去transaction_type=Shipment和ServicesFee 下的：
(AmazonFees/Expenses_AmazonFees/ Sales_AmazonFees) 下的FBAPerUnitFulfillmentFee 和AFNShippingChargeback和 MFNShippingChargebackShippingChargeback 和Commission
简而言之 这里就是减去Shipment和ServicesFee下的 可能多算的佣金、运费(这些都被记载在amazonfee下面，所以可能会被多算一次)

 Refund中DigitalServicesFee | Amazon收取的数字服务费、服务账单调整费、货代单操作费、礼品包装费、客户服务账单调整费等各项服务类费用 |  | 营销 | transaction_type=ProductAdsPayment、SellerDealPayment、SellerPoweredCoupon、ServiceFee中AdvertisingFee+VineEnrollmentFee+RunLightningDealFee | 广告费+Vine注册费+秒杀活动费（需要看营销费是否挂在订单上 如果没有挂则不录入） |  | 税费 | transaction_type=Shipment中 Tax +  sales_Tax  +   Expenses_Tax 之和 | 订单税费 |  |  | MarketplaceFacilitatorTax-Principal+MarketplaceFacilitatorTax-Shipping+MarketplaceFacilitatorVAT-Principal+MarketplaceFacilitatorVAT-Shipping+MarketplaceFacilitatorVAT-GiftWrap+WithheldTax+TaxOnRevenue+NetCoVATOwnershipTransfer | 平台商品税+平台商品增值税+平台礼品包装增值税+清算税费+平台代缴增值税； |  | FBA仓储费 | transaction_type=ServiceFee、StorageReservationBilling、ServiceFee - Correction、ServiceFee - Reversal中FBALongTermStorageFee+AWDStorageFees+StorageReservationBillingFee+FBAStorageFee |  |  | FBA相关费用 | transaction_type=RemovalShipment的总和transaction_type=ServiceFee中FBARemovalFee+FBADisposalFee+FBAInboundConvenienceFee+FBACustomerReturnPerUnitFee | FBA移货费等 |  | 其他费用 | transaction_type=Shipment的other+Expenses_other+Sales_other +transaction_type=Retrocharge的total_Amount+
除去列表统计的字段，其他属于费用类型的项（小于0）的总和 | 其他费用及补扣费用 | 退款 |  | transaction_type=refund、
GuaranteeClaimRefund、
ChargebackRefund 中
total_Amount的值总和

transaction_type=refund、GuaranteeClaimRefund的amount明细为：1.订单退款金额；
transaction_type=refund、GuaranteeClaimRefund、ChargebackRefund中
OurPricePrincipal的值总和2.退款税费transaction_type=ChargebackRefund、GuaranteeClaimRefund、Refund、Shipment中
OurPriceTax+
ShippingTax3.退款运费：transaction_type=Refund中ShippingChargeback值之和4.退款佣金transaction_type=ChargebackRefund、GuaranteeClaimRefund、Refund中费用类型为Commission+RefundCommission+ShippingHB的值之和 | 买家退款、拒付退款、保障索赔退款等 | 调整 |  | transaction_type=Adjustment、MiscellaneousLedgerAdjustment中的total_amount总和CrossAccountDebtAdjustment+MiscAdjustment+Adjustment-AmazonFees+Adjustment-Other+Adjustment-Tax | 平台对之前交易进行的修正调整 | 运费 | 自发货运费 | 当fulfillmentNetwork=MFN时的：transaction_type=Shipment和ServiceFee中的：Shipping_ShippingPrincipal  +  Sales_Shipping  + Expenses_Shipping之和 +AmazonFees_ShippingChargeback +AmazonFees_MFNShippingChargeback | 自发货运费及运费扣款(不包括shippingHB) |  | FBA配送费 | 当fulfillmentNetwork=AFN时的：
transaction_type=Shipment和ServiceFee中的Shipping_ShippingPrincipal  +  Sales_Shipping  + Expenses_Shipping之和 +AmazonFees_FBAPerUnitFulfillmentFee +
AmazonFees_ShippingChargeback+AmazonFees_AFNShippingChargeback | FBA运费履约费及运费扣款(不包括shippingHB) | 成本 |  |  |  | 利润 |  |  |  | 利润率 |  |  |  |
一级字段

二级字段

取值

说明

下单时间

取订单下单时间

结算时间

取postedDate

订单号

平台单号：取order_id

up单号：取订单表up号

平台回款

该订单对应的所有交易下的Amount总和
测试需要验证是否=收入+费用+退款+运费+调整

收入

产品销售收入

transaction_type=Shipment中的
ProductCharges + Expenses_ProductCharges + Sales_ProductCharges

折扣 & 优惠

transaction_type=Shipment中

PromoRebates  + Expenses_PromoRebates  +Sales_PromoRebates

针对售价的折扣

transaction_type=ServiceFee中

CouponParticipationFeeRollup +

CouponPerformanceFeeRollup

FBA清算收入

transaction_type=Adjustment、RemovalShipment中

RecommerceLiquidation之和

FBA清算收入

FBA相关收入

transaction_type=FBAInventoryReimbursement（亚马逊库存物流补偿）的Amount总和

FBAInventoryReimbursement、
FBAReversedReimbursement、other

+transaction_type=Adjustment、RemovalShipment中

RecommerceLiquidation之和

FBA丢货赔偿款 

其他收入

除去列表统计的字段，其他属于收入类型的项（大于0）的总和

费用

佣金

transaction_type=Shipment中

AmazonFees_Commission+

Expenses_AmazonFees_Commission +

Sales_AmazonFees_Commission

销售订单产生的销售佣金之和

服务费

讨论：

1.退款佣金放在退款里，还是放在佣金里（放退款）

2.FBA的费用，单独展示还是合并（推荐合并 自发货用户可以自定义列不展示）

#### (2)汇总气泡统计：

不变

#### (3)维度：

列表以订单为维度 一个订单多个交易也只显示一条数据。

#### (4)范围：

展示所有结算交易 自发货订单+ FBA订单

#### (5)查询、筛选

查询：

按订单号/平台单号

筛选：

按店铺、时间、是否退款

## 4.店铺利润表：

![Xka2dEQmqo3S.png](images/Xka2dEQmqo3S.png)

#### (1)字段及其取值：

[嵌入表格]

![DtgTdnluhoI2.png](images/DtgTdnluhoI2.png)

#### (2)汇总气泡统计：

不变

#### (3)维度：

列表以店铺为维度 一个店铺一条数据。

#### (4)范围：

展示所有结算交易 自发货+平台仓数据 

#### (5)查询、筛选

查询：

按店铺

筛选：

按店铺、时间

其他的讨论：

- 店铺级费用、sku费用是否分摊——不分摊
1.不分摊，不展示，仅在账单表展示（目前shein是这样的）

2.不分摊，在账单处提示可以自动 加到自定义收入和自定义支出去计算（相当于帮卖家手动添加，我们帮用户)

2.分摊到订单(店小秘和赛狐)

- 店铺费用是否放店铺利润里面——不放
- 交易类型下多层子类，需要调较多数据实例 判断主流大类的费用类型取第几层的breakdown Type展示——技术方案确认
![SyLfdUD2GowY.png](images/SyLfdUD2GowY.png)

- 费用类型太多了，需要拉目前比较多的用户数据进行类型判断  永远有未知的新类型——是否只翻译常见的 并且带英语原文？新字段的定期监控
- FBA : 目前只展示自发货   FBA的账单是否先存，还是订单接了之后再存 ，FBA有很多专门的费用字段
- 本次是否加一下 自定义费用和自定义收入——本次暂不加
第一阶段：

1.需要技术拉巴西墨西哥本土用户数据 列出已有的type——便于后续翻译 后续还可能加字段

2.确认breakdown Type层级取值

3.新的type监测机制

https://doc.weixin.qq.com/sheet/e3_AWIArQYRAHwCNcHl0FqjhQaCUZSFG?scode=ABMAQQcHAAY01zKx2Y

## 其他非功能需求

- 上线后跑数据：按量确定
- 隐藏上线（店铺利润 订单利润 重算补录 导出等都隐藏Amazon的入口和店铺下拉选项）后续FBA对接后展示
[嵌入表格]

## 

