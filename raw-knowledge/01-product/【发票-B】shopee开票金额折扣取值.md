# 一、需求背景

单价Vprod基本统一：

 - 订单产品金额

 - mercado、shein减去佣金

 - 乘以 税收比例percentage

如果全配对：

1、 组合

- 根据成本价分摊 sku ： price * (costPrice * skuNum / totalCost)
- 根据数量分摊 : sku: price * skuNum / totalNum
2、 非组合 ： price

折扣：

如果全配对：（magalu、MERCADO、shein、shopee、temu）

1、 组合

- 根据成本价分摊 sku ： discount * (costPrice * skuNum / totalCost)
- 根据数量分摊 : sku: discount * skuNum / totalNum
2、 非组合 ： discount

运费：

如果全配对：

1、 组合

- 根据成本价分摊 sku ： vFrete * (costPrice * skuNum / totalCost)
- 根据数量分摊 : sku: vFrete * skuNum / totalNum
2、 非组合 ： vFrete

折扣：

产品维度：Magalu、Shopee、Mercado、Temu、Shein

订单维度：Nuvemshop、physical

运费：

产品维度：Magalu（v1）、Amazon、Temu

订单维度：Magalu（v0）、Shopee、Mercado、Tiktok Shop、Shopify、Nuvemshop、physical

| XML 取值 |  |  |  |  | 平台 | vProd取值 | 折扣vdesc取值 | vfrete运费取值 | 订单返回信息 | Magalu |  | t_magalu_order_product ： discount（item） | v1：t_magalu_order_product ： freight （item）v0：t_magalu_order_product ： freight * price * quantity / totalPrice （分摊） |  | Shopee |  | t_shopee_order_item ： discountFromVoucherSeller * percentage
低开时， 折扣为0(item) | t_shopee_order： buyerPaidShippingFee * 单品占总价比例(分摊) |  | Mercado | t_mercado_order_item:(orderItem)price - saleFee(佣金) | t_mercado_order_item ： couponDiscount(item) | t_mercado_order ： receiverCost * 单品占总价比例（分摊） |  | Amazon |  | 无 | t_amazon_order_item：shippingPrice
单品返回运费（item） |  | Tiktok Shop |  | 无 | t_tiktok_order ： shippingFee * 单品占总价比例（分摊） |  | Shopify |  | 无 | t_shopify_order ： totalShippingPrice * 单品占总价比例（分摊） |  | Temu |  | t_temu_order_item：discountSeller * percentage（item） | t_temu_order_item：shipAmountTotal 单品返回运费（item） |  | AliExpress |  | 无 | 无 |  | Kwai |  | 无 | 无 |  | Nuvemshop |  | t_nuvemshop_order ： discount * percentage * 单品占总价比例（分摊） | t_nuvemshop_order： shippingCostCustomer * 单品占总价比例（分摊） |  | Shein | t_shein_order_item:estimatedIncome | t_shopee_order_item ： discountFromVoucherSeller * percentage
低开时， 折扣*比例(item) | 无 |  | physical |  | orderDiscount * percentage * 单品占总价比例
(分摊) | shippingFee * price * productCount / totalPrice 
（分摊） |  |
XML 取值

平台

vProd取值

折扣vdesc取值

vfrete运费取值

订单返回信息

Magalu

t_magalu_order_product ： discount

（item）

v1：t_magalu_order_product ： freight （item）

v0：t_magalu_order_product ： freight * price * quantity / totalPrice （分摊）

Shopee

t_shopee_order_item ： discountFromVoucherSeller * percentage
低开时， 折扣为0

(item)

t_shopee_order： buyerPaidShippingFee * 单品占总价比例

(分摊)

Mercado

t_mercado_order_item:

(orderItem)price - saleFee(佣金)

t_mercado_order_item ： couponDiscount

(item)

t_mercado_order ： receiverCost * 单品占总价比例

（分摊）

Amazon

无

t_amazon_order_item：shippingPrice
单品返回运费

（item）

Tiktok Shop

无

t_tiktok_order ： shippingFee * 单品占总价比例

（分摊）

Shopify

无

t_shopify_order ： totalShippingPrice * 单品占总价比例

（分摊）

Temu

t_temu_order_item：discountSeller * percentage

（item）

t_temu_order_item：shipAmountTotal 单品返回运费

（item）

AliExpress

无

无

# 二、需求描述

## 2.1 订单侧改动

接口：已有接口 

GET/api/v2/payment/get_escrow_detail

说明： 增加字段存储： item维度：discount_from_voucher_shopee

![WWkcdjbT1o7k.png](images/WWkcdjbT1o7k.png)

说明： 
在订单详情页增加平台 优惠券折扣 字段， 按 订单下所有产品 平台优惠券折扣之和 展示。 hover解释：订单中所有产品的平台优惠券折扣总额。 

## 2.2 shopee开票逻辑更新后取值整理

vdesc 取值改动， 产品单品多数维度voucher_seller + voucher_shopee之和， 低开时开票不含 折扣节点

-  组合：
- 都有成本价时：vprod,vdesc，vfrete 按成本价分摊。
- 无成本价或部分无成本价时：vprod,vdesc，vfrete 按数量分摊
- 非组合：
- vprod, vdesc 皆为 单品多数维度不用摊
- vfrete 按vprod摊
