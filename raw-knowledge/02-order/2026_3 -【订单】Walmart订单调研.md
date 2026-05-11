# 一、调研文档

1. Order management API overview 订单管理概览简介：
https://developer.walmart.com/global-marketplace/docs/order-management-api-overview
1. Choose an orders API 订单流程选项解读：
https://developer.walmart.com/global-marketplace/docs/choose-an-orders-api-mp
1. MX站点订单WFS订单自配送流程解读：
https://developer.walmart.com/mx-marketplace/docs/order-management-api-overview

1. MX站点自行发货说明文档：
https://developer.walmart.com/mx-marketplace/docs/provide-your-own-shipping-option

# 二、调研备注

- 订单基础信息：
- Purchase order ID：Walmart订单号
- Fulfillment option：seller-fulfilled or Walmart Fulfillment Services，判断是否为平台仓订单（WFS）
- orderLines：Walmart订单产品的意思，即最小单元的SKU，每个SKU有一个line number
- WPS：Walmart Provided Shipping，线上发货，类似美客多的线上物流，由平台指定物流并分配面单
- SWW：Ship with Walmart，同样线上发货，但需要卖家在平台和物流商签约，并自己选择物流
- 墨西哥站点特殊能力：
1、支持一个item拆分成多个包裹发货

2、Ready to Ship能力

- Walmart订单流程：
![Jc23ddsdBoQC.png](images/Jc23ddsdBoQC.png)

![VlLQd3um1oxZ.png](images/VlLQd3um1oxZ.png)

- 订单周期及订单、订单产品状态：
MX站点订单处理流程

![AYO4dVH5aoqs.png](images/AYO4dVH5aoqs.png)

订单状态

| 订单状态 | 中文翻译 | 描述 | OnHold | 未付款/风控中 | 未付款/风控中，Walmart要求买家三天内付款 | Created | 已下单 | 结束风控或付款后的状态 | Acknowledged | 已确认 | 买家确认后订单状态变更为"已确认” | Shipped | 已发货 | 物流商或卖家其中之一确认订单已发货即流转状态 | Delivered | 已签收 | 物流商确认订单已签收 | Cancelled | 已取消 | 风控中、已下单状态订单可被取消 |
订单状态

中文翻译

描述

OnHold

未付款/风控中

未付款/风控中，Walmart要求买家三天内付款

Created

已下单

结束风控或付款后的状态

Acknowledged

已确认

买家确认后订单状态变更为"已确认”

Shipped

已发货

物流商或卖家其中之一确认订单已发货即流转状态

Delivered

已签收

物流商确认订单已签收

Cancelled

已取消

风控中、已下单状态订单可被取消

订单产品状态

| 订单产品状态 | 中文翻译 | 描述 | OnHold | 未付款/风控中 | 未付款/风控中 | Created | 新订单 | 新订单，但未被确认 | Acknowledged | 已确认 | 已确认的订单，可以准备发货 | Shipped | 已发货 | 标记已发货并且上传了物流信息 | Shipped ：Ready to ship | 待发货（仅mx站点支持） | 订单产品已经准备发货，但仍未标记发货 | Canceled | 已取消 | 订单已取消 | Delivered | 已签收（仅mx站点） | 订单已签收 |
订单产品状态

中文翻译

描述

OnHold

未付款/风控中

未付款/风控中

Created 

新订单

新订单，但未被确认

Acknowledged

已确认

已确认的订单，可以准备发货

Shipped 

已发货

标记已发货并且上传了物流信息

Shipped ：Ready to ship

待发货（仅mx站点支持）

订单产品已经准备发货，但仍未标记发货

Canceled 

已取消

订单已取消

Delivered

已签收（仅mx站点）

订单已签收

- WFS 订单的状态
![HLOtdY6Z6oj3.png](images/HLOtdY6Z6oj3.png)

| Created | 这是订单进入卖家中心时的默认状态，此时付款已完成/欺诈检查已解除/通过。 |  |  | Shipped | 已发货 | Delivered | 订单已签收 | Cancelled | 订单已取消 |
Created

这是订单进入卖家中心时的默认状态，此时付款已完成/欺诈检查已解除/通过。

Shipped

已发货

Delivered

订单已签收

Cancelled

订单已取消

# 三、接口汇总

| 接口名称 | 支持站点 | API | 备注 | Document url | 本期是否支持 | 获取订单（包括详情）Get all orders | Global | https://marketplace.walmartapis.com/v3/orders | 最多获取过去180天数据，每次最多10000个订单 | https://developer.walmart.com/us-marketplace/docs/get-all-orders | 是 | 获取单个订单详情Get an order | CLMX不支持 | https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId} | 获取订单详情信息 | https://developer.walmart.com/global-marketplace/reference/getanorder | 否 | 确认订单Acknowledge an order | MX、CL | https://marketplace.walmartapis.com/v3/orders/{purchaseOrderID}/acknowledgeLines | 在订单创建后的四小时内确认新订单已接收到并准备对其进行履约，本接口是订单产品维度的，每确认一个产品需要完全确认，不支持该SKU部分数量确认 | https://developer.walmart.com/global-marketplace/docs/acknowledge-an-order |  | 线上物流安排发货Ship Order Lines | Global
MX站点传参特殊（可不传） | https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/shipping | 将订单更新为 “已发货” 状态，并触发向客户收取费用的操作，成功下单后响应订单详情和已发货的商品清单订单需要被确认后（acknowledged）才能被确认发货 | https://developer.walmart.com/global-marketplace/reference/shippingupdates |  | 取消订单Cancel Order Lines | Global | https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/cancel | 卖家取消订单，站点取消的原因不一致，具体见文档 | https://developer.walmart.com/global-marketplace/reference/cancelorderlines |  | 获取面单Get Shipping Label | CL、MX | https://marketplace.walmartapis.com/v3/orders/label/{trackingNumber} | 使用运单号获取面单MX站点仅支持PNG格式面单CL站点仅支持PDF面单 | https://developer.walmart.com/global-marketplace/reference/printshippinglabel-1 | 是 | 批量下载面单Download Bulk Shipping Label | CL、MX | https://marketplace.walmartapis.com/v3/orders/labels | 批量下载面单 | https://developer.walmart.com/global-marketplace/reference/printbulkshippinglabels-1 |  | 创建面单Create label |  | https://marketplace.walmartapis.com/v3/shipping/labels |  | https://developer.walmart.com/global-marketplace/reference/createlabel |  | 声明发货接口Shipping Updates | CL | https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/shipping | 传运单号物流商信息声明发货，后续订单会流转为Shipped | https://developer.walmart.com/cl-marketplace/reference/shippingupdatescl |  |
接口名称

支持站点

API

备注

Document url

本期是否支持

获取订单（包括详情）

Get all orders

Global

https://marketplace.walmartapis.com/v3/orders

最多获取过去180天数据，每次最多10000个订单

https://developer.walmart.com/us-marketplace/docs/get-all-orders

是

获取单个订单详情

Get an order

CL

MX不支持

https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}

获取订单详情信息

https://developer.walmart.com/global-marketplace/reference/getanorder

否

确认订单

Acknowledge an order

MX、CL

https://marketplace.walmartapis.com/v3/orders/{purchaseOrderID}/acknowledgeLines

在订单创建后的四小时内确认新订单已接收到并准备对其进行履约，

本接口是订单产品维度的，每确认一个产品需要完全确认，不支持该SKU部分数量确认

https://developer.walmart.com/global-marketplace/docs/acknowledge-an-order

线上物流安排发货

Ship Order Lines

Global
MX站点传参特殊（可不传）

https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/shipping

将订单更新为 “已发货” 状态，并触发向客户收取费用的操作，成功下单后响应订单详情和已发货的商品清单

订单需要被确认后（acknowledged）才能被确认发货

https://developer.walmart.com/global-marketplace/reference/shippingupdates

取消订单

Cancel Order Lines

Global

https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/cancel

卖家取消订单，站点取消的原因不一致，具体见文档

https://developer.walmart.com/global-marketplace/reference/cancelorderlines

获取面单

Get Shipping Label

CL、MX

https://marketplace.walmartapis.com/v3/orders/label/{trackingNumber}

使用运单号获取面单

MX站点仅支持PNG格式面单

CL站点仅支持PDF面单

https://developer.walmart.com/global-marketplace/reference/printshippinglabel-1

是

批量下载面单

Download Bulk Shipping Label

CL、MX

https://marketplace.walmartapis.com/v3/orders/labels

批量下载面单

https://developer.walmart.com/global-marketplace/reference/printbulkshippinglabels-1

创建面单

Create label

