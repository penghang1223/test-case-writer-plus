| 文档版本 | 产品 | 研发 | 测试 | 更新日志 | 修改时间 | 1.0 | 何雨龙 |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2026-3-6 | 1.1 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | 1、补充了订单同步的逻辑，其中对于【待揽收】订单同步判断逻辑进行了更新、对pid、vid取值逻辑做了补充2、补充了订单状态映射逻辑，以orderLineStatus为准3、补充了自动安排逻辑4、补充了分配规则逻辑5、补充了拆单订单判断 | 2026-3-16 | 1.2 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | 1、重写了acknowledge逻辑，订单在安排发货时同时调用acknowledge接口和安排订单接口（线下物流走线下物流逻辑）2、拆单逻辑调整3、Tracking url功能补充 | 2026-3-19 | 1.3 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | 1、优化了平台仓订单判断和平台仓订单同步逻辑 | 2026-3-19 | 2.0 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | 1、本期不进行CL站点对接，重新划分了需求重点
2、对订单状态映射进行了细化
3、对平台仓订单获取接口进行了补充 | 2026-3-20 | 2.1 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | 1、补充了安排发货的接口重试机制2、优化了地址信息存值逻辑3、补充了单号获取中接口重试机制 | 2026-3-24 | 2.2 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | Delivered订单移入已完成 | 2026-3-26 | 2.2.1 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | 订单进入【待打单】、【待揽收】时更新同步到新的取消产品，将整单打上禁用标识，不可处理。 | 2026-3-30 | 2.3 | 何雨龙 | 罗超、文强、志钢、超杰 | 陈乾、瑞华 | 1、安排发货逻辑调整2、待揽收状态映射调整 | 2026-4-2 |
文档版本

产品 

研发 

测试

更新日志

修改时间

1.0 

何雨龙

默认版本1.0，评审或开发过程中有修改，增加修改记录

2026-3-6

1.1

何雨龙

罗超、文强、志钢、超杰

陈乾、瑞华

1、补充了订单同步的逻辑，其中对于【待揽收】订单同步判断逻辑进行了更新、对pid、vid取值逻辑做了补充

2、补充了订单状态映射逻辑，以orderLineStatus为准

3、补充了自动安排逻辑

4、补充了分配规则逻辑

5、补充了拆单订单判断

2026-3-16

1.2

何雨龙

罗超、文强、志钢、超杰

陈乾、瑞华

1、重写了acknowledge逻辑，订单在安排发货时同时调用acknowledge接口和安排订单接口（线下物流走线下物流逻辑）

2、拆单逻辑调整

3、Tracking url功能补充

2026-3-19

1.3

何雨龙

罗超、文强、志钢、超杰

陈乾、瑞华

1、优化了平台仓订单判断和平台仓订单同步逻辑

2026-3-19

2.0

何雨龙

罗超、文强、志钢、超杰

陈乾、瑞华

1、本期不进行CL站点对接，重新划分了需求重点
2、对订单状态映射进行了细化
3、对平台仓订单获取接口进行了补充

2026-3-20

2.1

何雨龙

罗超、文强、志钢、超杰

陈乾、瑞华

1、补充了安排发货的接口重试机制

2、优化了地址信息存值逻辑

3、补充了单号获取中接口重试机制

2026-3-24

2.2

何雨龙

罗超、文强、志钢、超杰

陈乾、瑞华

Delivered订单移入已完成

2026-3-26

2.2.1

何雨龙

# 一、项目背景

## 背景介绍

Walmart作为MX市场目前仍未对接的几家平台中，流量和呼声最高的平台，UpSellerQ1计划对接

由于CL站点暂时无可满足测试的用户，本期仅对接mx站点

## 竞品调研/平台调研

# 二、项目概述

## 功能概述

（以下所有内容均默认两个站点，每个站点接口返回有差异需单独处理）

1. Walmart订单同步（单个、批量）
1. Walmart订单状态映射（包括拆单逻辑兼容）
1. 待审核确认订单及自动功能
1. Walmart平台仓订单识别及平台仓订单同步开关
1. Walmart订单履约（线上线下物流：安排发货、获取单号、面单）
1. 订单详情页
1. 订单取消标识及特殊处理（推送三方仓、打印拣货单、单品单数多品多数筛选）
1. 三方仓物流、三方物流映射
1. 自定义面单
1. Webhook
### Walmart订单功能流程图

![XipYd25Nhomr.png](images/XipYd25Nhomr.png)

# 三、需求说明

## 3.1 订单状态映射

Walmart订单状态说明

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

orderLineStatus一致（新订单同步）：

| Walmart订单状态（orderLineStatus） | UpSeller订单状态 | OnHold | 风控中 | Created（无TrackingNumber） | 待发货 |  |  | Created/Acknowledged有TrackingNumber | 待揽收 | Shipped | 已发货 | Delivered | 已完成 | Cancelled | 已取消 |
Walmart订单状态

（orderLineStatus）

UpSeller订单状态

OnHold

风控中

Created

（无TrackingNumber）

待发货

Created/Acknowledged

有TrackingNumber

待揽收

Shipped

已发货

Delivered

已完成

Cancelled

已取消

orderLineStatus一致（已有订单更新逻辑）：

| Walmart订单状态（orderLineStatus） | UpSeller订单状态 | OnHold | 风控中 | Created（无TrackingNumber） | 待发货 | Acknowledged（无TrackingNumber） | 待发货 | Created/Acknowledged有TrackingNumber | 待揽收 | Shipped | 待揽收 | Delivered | 已发货 | Cancelled | 已取消 |
Walmart订单状态

（orderLineStatus）

UpSeller订单状态

OnHold

风控中

Created

（无TrackingNumber）

待发货

Acknowledged

（无TrackingNumber）

待发货

Created/Acknowledged

有TrackingNumber

待揽收

Shipped

待揽收

Delivered

已发货

Cancelled

已取消

orderLineStatus不一致：

部分取消场景：（仅Cancelled和另一种状态）

1、部分orderLineStatus = Cancelled，且根据amount判断得出该产品为全部数量取消：

首次同步：

1）若订单同步至【风控中】【待分配】【待发货】，对Cancelled产品打上产品维度取消标识，针对Cancelled产品不进行库存占用
2）若订单同步至【待揽收】【已发货】，对Cancelled产品打上产品维度取消标识

同步更新：

该产品打上已取消标识，若已占用库存，对整个被取消产品进行库存释放

2、部分orderLineStatus = Cancelled，且根据amount判断得出该产品为部分数量取消：（仅Cancelled和另一种状态）
首次同步：

1）若订单同步至【风控中】【待分配】【待发货】，对Cancelled产品对应数量打上产品维度取消标识，针对对应数量Cancelled产品不进行库存占用，对剩余数量的该产品进行库存占用，前端分两行展示取消数量及未取消数量
2）若订单同步至【待揽收】【已发货】，对Cancelled产品对应数量打上产品维度取消标识，前端分两行展示取消数量及未取消数量

同步更新：

该产品打上已取消标识，若已占用库存，对对应数量被取消产品进行库存释放，前端分两行展示取消数量及未取消数量

3、拆单场景打上禁用标识：

禁用标识hover展示文案：

【该订单在平台处理过发货流程，请前往Walmart卖家中心完成履约】

3.1 新订单首次同步：

1、若订单有多个orderLine，且shipment中有1条信息，但未包含了所有的orderLine，则表示该订单在平台处理过拆单：

1）将该shipment中包含的所有orderLine处理为子订单，取其中第一个orderLine非取消状态的orderLineStatus.status进行子订单1的状态映射

2）剩余未进入shipment的orderLine（SKU），根据第一个orderLine非取消状态的orderLineStatus.status进行子订单2的状态映射

直接打上禁用标识

2、若订单有多个orderLine，且shipment中存在多条信息，则表示该订单在平台处理过拆单

1）将第一个shipment中包含的所有orderLine置于子订单1，将第二个shipment中包含的所有orderLine置于子订单2，依次类推...；均根据其中第一个orderLine的非取消状态orderLineStatus进行子订单状态映射

直接打上禁用标识

3.2 更新同步：

1）若订单进入【待分配】，更新订单拆包，旧订单释放该订单库存，更新产品信息，重新占用库存，作为子订单1；根据新订单首次同步逻辑生成新订单子订单2、3等，若已开启库存扣减，重新配对&占用库存

2）若订单进入【待发货】及之后状态，此时发现该订单用户在卖家中心拆包处理，直接打上【禁】标识

若订单更新时发现为拆包订单，打上禁用标识

3.3 不同orderLineStatus模式的场景：

过滤Cancelled状态产品后，对比剩余状态进行映射：

| orderLineStatus | UP状态 | 备注 | 部分为OnHold其余包含Created/Acknowledged | 风控中 |  | Created、Acknowledged | 待发货 |  | 部分为Shipped其余的包含OnHold、Created、Acknowledged | 待揽收 | 打上禁用标识 | 部分为Delivered其余的包含OnHold、Created、Acknowledged | 待揽收 | 打上禁用标识 | 部分为Delievered，其余为Shipped | 已发货 |  | 部分为Shipped，其余为Delivered | 已发货 |  |
orderLineStatus

UP状态

备注

部分为OnHold

其余包含Created/Acknowledged

风控中

Created、Acknowledged

待发货

部分为Shipped

其余的包含OnHold、Created、Acknowledged

待揽收

打上禁用标识

部分为Delivered

其余的包含OnHold、Created、Acknowledged

待揽收

打上禁用标识

部分为Delievered，其余为Shipped

已发货

部分为Shipped，其余为Delivered

已发货

1）映射到UpSeller【待分配】【待开票】（后续mx开票做准备）【待发货】的订单，若有trackingNumber，直接流转至待揽收

2）若订单有多个Shipment信息，代表该订单为拆单订单，订单状态为【待分配】【待开票】【待发货】【待打单】【待揽收】时打上禁用标识

3）订单进入【待打单】、【待揽收】时更新同步到新的取消产品，将整单打上禁用标识，不可处理。

## 3.2 同步订单

订单同步接口：

| Get all orders | https://marketplace.walmartapis.com/v3/orders | 最多获取过去180天数据，每次最多10000个订单该接口支持通过传单个订单号同步单个订单该接口可获取订单详情 | https://developer.walmart.com/us-marketplace/docs/get-all-orders | An item | https://marketplace.walmartapis.com/v3/items/{id} | 同步订单产品的id数据、变种主题 |  |
Get all orders

https://marketplace.walmartapis.com/v3/orders

最多获取过去180天数据，每次最多10000个订单

该接口支持通过传单个订单号同步单个订单

该接口可获取订单详情

https://developer.walmart.com/us-marketplace/docs/get-all-orders

An item

https://marketplace.walmartapis.com/v3/items/{id}

同步订单产品的id数据、变种主题

![MCS5dRzNKohv.png](images/MCS5dRzNKohv.png)

1）店铺首次授权后，第一次同步成功过去15天数据；后续，增量同步，往前推2小时同步；

2）订单更新状态变更：

- 订单状态=待分配、待发货时
  同步订单状态变更为 Cancelled，订单移入 【其他】，释放占用库存（如有）；
  同步订单状态变更为Acknowledged，此时调用获取面单接口Get Label订单移入【待发货】；
  同步订单状态变更为Shipped ，订单移入【已发货】，扣减占用库存（如有）；
  同步订单状态变更为Delivered，订单移入【已完成】，扣减占用库存（如有）；
- 订单状态=待打单、待揽收时
订单状态=待打单，同步订单状态变更为Cancelled，订单不移走，仅带 【Cancelled】标识；
订单状态=待揽收，同步订单状态变更为 Cancelled，订单移入【揽收异常】；
订单状态=待打单、待揽收，同步订单状态变更为Shipped，订单移入【已发货】；
订单状态=待打单、待揽收，同步订单状态变更为Delivered，订单移入【已完成】；

4）新订单同步：

- MX站点未安排的订单物流方式默认展示Walmart Logistics，当做线上物流，可走自动安排流程；使用线上物流安排后展示Create WPS Shipping Label接口返回的物流名称及运单号
- CL站点:
- 若同步回已安排订单，则展示同步接口返回的物流方式及运单号
① 同步订单时，使用GEThttps://marketplace.walmartapis.com/v3/items/{sku}接口根据订单同步接口返回的sku数据查询其wpid和variantGroupId（若为多变种则有值），存在订单产品表中，用来实现订单产品生产商品功能及配对唯一指引

单变种：wpid作为产品id，变种id；取groupingAttributes中的value作为变种值，若有多个用逗号拼接

多变种：variantGroupId作为产品Id，wpId作为变种Id；取groupingAttributes中的value作为变种值，若有多个用逗号拼接

② 特殊场景讨论：

1、首次同步订单，获取sku后调用同步产品接口报错（在线产品已被删除），重试两次该接口，若仍报错，则该订单产品的pid、vid储存sku作为兜底逻辑

2、更新订单，不再次调用同步产品接口，仅以第一次同步结果为准

### 
MX站点

订单同步接口文档：https://developer.walmart.com/mx-marketplace/reference/getallorders

批量同步使用createdStartDate来对同步范围进行定义

单个订单同步传purchaseOrderId

#### 返回参数参考

| Walmart参数 | 对应UP字段（重点关注） | 备注 | purchaseOrderId | 平台订单号 | 平台订单号 | customerOrderId | - | 客户订单号 | customerEmailId | 可作为客户ID使用 | 客户邮箱号 | orderDate | 下单时间、付款时间 | 下单时间 | shippingInfo← |  |  | phone | 手机号 |  | estimatedDeliveryDate |  | 预计发货时间 | postalAddress← |  |  | name |  |  | address1 | address1-3使用英文逗号拼接，储存在地址1address4-6使用英文逗号拼接，储存在地址2 |  | address2 |  |  | address3 |  |  | address4 |  |  | address5 |  |  | address6 |  |  | city | 城市 |  | state | 州 |  | postalCode | 邮编 |  | country | 国家（二字码） |  | billingInfo← |  |  | phone |  | 可不存 | postalAddress← |  | 可不存 | totalLines |  | SKU个数 | totalQuantity |  | 总产品数量 | orderLines← |  | 订单产品信息 | primeLineNumber |  | 主订单行 | coLineNumber |  | 子订单行（用于拆包判断） | item← |  |  | upc |  | 订单产品的ID | productName | 订单产品标题 |  | sku | 订单产品sku |  | condition |  | 状态 | imageUrl | 图片url |  | unitPrice← |  |  | currency | 币种MXN=墨西哥比索CLP=智利货币 |  | amount | 单价 |  | commission← |  | 该SKU的佣金 | unitPriceWithoutTax← |  | 税后单价（unitprice） | charges← |  | 订单的各种其他收费 | chargeType |  | 收费类型（SHIPPING、DISCOUNT、PRODUCT） | chargeName | SHIPPING：买家运费
DISCOUNT：当做折扣先存 | 收费名称（SHIPPING_CH、COUPON_DISC、SHIP_DISC、ItemPrice） | chargeAmount← |  | 对应的金额 | orderLineQuantity← |  | 产品数量 | unitOfMeasurement |  | 单位 | amount | 订单产品数量 |  | orderLineStatus← |  | 订单产品状态 | status | 订单产品状态 | 若是取消状态，需要在订单产品维度增加取消标识 | statusCode |  |  | statusQuantity← | 该状态的数量 | 可用来判断订单产品部分取消数量 | cancellationReason | 取消原因 | hover订单产品的取消标识展示取消原因 | statusDate |  | 时间 | intentToCancel |  | 买家希望取消订单标识 | shippingMethod |  | 物流方式 | soPrimeLineSubLineNo |  |  | promiseDeliveryDate | 最晚发货时间 |  | isMSIEnabled |  |  | seller← |  | 卖家信息 | id |  | 卖家id | name |  | 店铺名称 | shipNodeType |  | Marketplace若所有orderLine的shipNodeType不唯一，该订单打上禁用标识 | shipments← |  |  | shipmentLines← |  |  | primeLineNo |  | 主订单行（用来定位订单产品） | shipmentLineNo |  | 运输id | shipFromCountry |  | 发货地国家 | quantity← |  | 数量 | shipmentNo |  | 运输id | status | 订单状态 |  | packageNo |  | 包裹id | isSellerOwnedShipment | 判断是否该订单是卖家自发货订单 | 若是卖家自发货订单，同步回来在待揽收、已发货无法获取面单 | shipDateTime |  | 订单实际发货时间，是指平台返回的包裹出库的时间 | carrier |  | 承运商 | methodCode |  | ？ | carrierMethodCode |  | 承运商编码 | trackingNumber | 运单号（若拆包可能返回多个） | 订单维度运单号 | trackingUrl |  | 追踪链接 | shipmentAdditionalDate← |  |  | shipmentActualCreatedDate | 下单时间（待确认与上方的orderDate的区别） | 订单进入到Created的时间 | expectedShipmentACKDate |  | 平台要求卖家最晚确认订单的时间 | shipmentACKDate |  | 卖家实际确认订单的时间 | expectedShipmentShippedDate |  | 平台要求卖家最晚发货的时间 | shipmentShippedDate |  | 订单实际发货时间 | shipmentPackages← |  |  | trackingNumber | 运单号 | 包裹维度运单号 | trackingURL |  | 追踪链接 | orderTotal← |  | 订单总金额 | currency | 货币单位 |  | amount | 订单总金额 |  | rfc | 墨西哥的纳税人税号 |  | paymentMethod |  |  | cfdi | 墨西哥电子发票 |  |
Walmart参数

对应UP字段（重点关注）

备注

purchaseOrderId

平台订单号

平台订单号

customerOrderId

-

客户订单号

customerEmailId

可作为客户ID使用

客户邮箱号

orderDate

下单时间、付款时间

下单时间

shippingInfo←

phone

手机号

estimatedDeliveryDate

预计发货时间

postalAddress←

name

address1


address1-3使用英文逗号拼接，储存在地址1

address4-6使用英文逗号拼接，储存在地址2

address2

address3

address4

address5

address6

city

城市

### CL站点

订单同步接口文档：https://developer.walmart.com/cl-marketplace/reference/getallorders

批量同步使用createdStartDate来对同步范围进行定义

单个订单同步传purchaseOrderId

#### 返回参数参考（和mx一致）

| Walmart参数 | 对应UP字段 | 备注 | purchaseOrderId | 平台订单号 | 平台订单号 | customerOrderId | 客服订单号 | 客户订单号 | customerEmailId | 可作为客户ID使用 | 客户邮箱号 | orderDate | 下单时间 |  | shippingInfo← |  |  | phone | 手机号 |  | estimatedDeliveryDate |  | 预计发货时间 | postalAddress← |  |  | name |  |  | address1 | address1-6使用逗号拼接，储存在地址1 |  | address2 |  |  | address3 |  |  | address4 |  |  | address5 |  |  | address6 |  |  | city | 城市 |  | state | 州 |  | postalCode | 邮编 |  | country | 国家（二字码） |  | billingInfo← |  |  | phone |  | 可不存 | postalAddress← |  | 可不存 | totalLines |  | SKU个数 | totalQuantity |  | 总产品数量 | orderLines← |  | 订单产品信息 | primeLineNumber |  | 主订单行 | coLineNumber |  | 子订单行（用于拆包判断） | item← |  |  | upc |  | 订单产品的ID | productName | 订单产品标题 |  | sku | 订单产品sku |  | condition |  | 状态 | imageUrl | 图片url |  | unitPrice← |  |  | currency | 币种MXN=墨西哥比索CLP=智利货币 |  | amount | 单价 |  | commission← |  | 该SKU的佣金 | unitPriceWithoutTax← |  | 税后单价（unitprice） | charges← |  | 订单的各种其他收费 | chargeType |  | 收费类型（SHIPPING、DISCOUNT、PRODUCT） | chargeName |  | 收费名称（SHIPPING_CH、COUPON_DISC、SHIP_DISC、ItemPrice） | chargeAmount← |  | 对应的金额 | tax← |  | 税金信息 | taxName |  |  | taxAmount← |  |  | orderLineQuantity← |  | 产品数量 | unitOfMeasurement |  | 单位 | amount | 订单产品数量 |  | orderLineStatus← |  | 订单产品状态 | status | 订单产品状态 | 若是取消状态，需要在订单产品维度增加取消标识 | statusCode |  |  | statusQuantity← | 该状态的数量 | 可用来判断订单产品部分取消数量 | cancellationReason | 取消原因 | hover订单产品的取消标识展示取消原因 | statusDate |  | 时间 | intentToCancel |  | 买家希望取消订单标识 | shippingMethod |  | 物流方式 | soPrimeLineSubLineNo |  |  | promiseDeliveryDate | 最晚发货时间 |  | isMSIEnabled |  |  | seller← |  | 卖家信息 | id |  | 卖家id | name |  | 店铺名称 | shipNodeType |  | Marketplace | shipments← |  |  | shipmentLines← |  |  | primeLineNo |  | 主订单行（用来定位订单产品） | shipmentLineNo |  | 运输id | shipFromCountry |  | 发货地国家 | quantity← |  | 数量 | shipmentNo |  | 运输id | status | 订单状态 |  | packageNo |  | 包裹id | isSellerOwnedShipment | 判断是否该订单是卖家自发货订单 | 若是卖家自发货订单，同步回来在待揽收、已发货无法获取面单 | shipDateTime |  | 订单实际发货时间，是指平台返回的包裹出库的时间 | carrier |  | 承运商 | methodCode |  | ？ | carrierMethodCode |  | 承运商编码 | trackingNumber | 运单号（若拆包可能返回多个） | 订单维度运单号 | trackingUrl |  | 追踪链接 | shipmentAdditionalDate← |  |  | shipmentActualCreatedDate | 下单时间（待确认与上方的orderDate的区别） | 订单进入到Created的时间 | expectedShipmentACKDate |  | 平台要求卖家最晚确认订单的时间 | shipmentACKDate |  | 卖家实际确认订单的时间 | expectedShipmentShippedDate |  | 平台要求卖家最晚发货的时间 | shipmentShippedDate |  | 订单实际发货时间 | shipmentPackages← |  |  | trackingNumber | 运单号 | 包裹维度运单号 | trackingURL |  | 追踪链接 | orderTotal← |  | 订单总金额 | currency | 货币单位 |  | amount | 订单总金额 |  | rfc | 墨西哥的纳税人税号 |  | paymentMethod |  |  | cfdi | 墨西哥电子发票 |  |
Walmart参数

对应UP字段

备注

purchaseOrderId

平台订单号

平台订单号

![FnOrdzSneon5.png](images/FnOrdzSneon5.png)

customerOrderId

客服订单号

客户订单号

![QdjBdRXR0oHQ.png](images/QdjBdRXR0oHQ.png)

customerEmailId

可作为客户ID使用

客户邮箱号

orderDate

下单时间

shippingInfo←

phone

手机号

estimatedDeliveryDate

预计发货时间

postalAddress←

name

address1


address1-6使用逗号拼接，储存在地址1

address2

address3

address4

address5

address6

city

城市

#### 

## 3.3 待审核确认订单逻辑 （方案调整）

由于Walmart订单需要卖家确认后才能进入发货流程，本期添加Walmart订单确认订单逻辑

确认订单接口：https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/acknowledge

文档：https://developer.walmart.com/global-marketplace/reference/acknowledgeorders

![Orb5dCdEUoLB.png](images/Orb5dCdEUoLB.png)

2）详情按钮，新增【确认订单】，置于同步和客服备注之间

3）批量操作下拉菜单，新增【确认订单】

![UYMcdOghkoDI.png](images/UYMcdOghkoDI.png)

4）订单设置页新增配置项，支持用户开启自动确认订单，位于Buffering订单下方

![JnrQdXvI9oJu.png](images/JnrQdXvI9oJu.png)

![L5HHdoBZWoEE.png](images/L5HHdoBZWoEE.png)

## 3.3 确认订单逻辑 NEW

新订单不映射到待审核，而是在用户点击安排发货时优先调用acknowledge接口，确认订单

确认订单接口报错，订单流转至【安排失败】

## 3.4 平台仓订单处理

#### 平台仓订单校验

所有从All Orders接口里获取的订单均为非WFS订单

WFS订单需要从All WFS Orders接口获取：

https://marketplace.walmartapis.com/v3/orders/wfsorders

#### 平台仓订单同步开关（需要公共组同学参与）

![UO1kdWcSdoJk.png](images/UO1kdWcSdoJk.png)

![OoBFd9LT6oUw.png](images/OoBFd9LT6oUw.png)

![Ul2cdpEp2orj.png](images/Ul2cdpEp2orj.png)

1）仅在授权店铺弹窗（非重新授权弹窗）、设置弹窗，新增【平台仓订单同步】开关，默认开启

2）若店铺关闭了平台仓订单同步开关，则在列表页店铺下方展示提示【已关闭平台仓订单同步功能 了解更多>>】了解更多跳转至帮助文档（待上线前运营补充）

3）关闭开关，弹出二次确认弹窗，点击跳转帮助文档单同步开关，则在列表页店铺下方展示提示【已关闭平台仓订单同步功能 了解更多>>】了解更多跳转至帮助文档（待上线前运营补充）

![Itztdrn67okX.png](images/Itztdrn67okX.png)

4）当关闭平台仓订单同步功能时，对于平台仓订单不再储存或展示数据，重新开启开关不重跑数据

5）仅重新授权弹窗展示顶部提示banner

6）操作日志

[嵌入表格]

## 3.5 分配规则逻辑

1、首次同步订单若状态至【风控中】，此时不走分配规则；

2、首次同步订单若状态映射至【未配对】，此时走分配规则；若未命中任何规则且仓库id、物流id为空，完全配对后进入【缺货】状态再走分配规则

3、首次同步订单若状态至【待分配】（待审核、未配对除外）、【待发货】，此时走分配规则

## 3.6 订单详情页

![MrE7d0jtxo3u.png](images/MrE7d0jtxo3u.png)

1）买家运费取订单同步ChargeType=SHIPPING的下方amount值，若未返回则展示为-

2）买家姓名展开栏回显买家姓名及买家ID，买家ID取customerEmailId

3）下单时间和付款时间均取orderDate

4）无最晚发货时间，本期不展示

5）变种值展示

## 3.7 线上物流安排发货

目前仅mx站点支持线上物流发货

api：https://marketplace.walmartapis.com/v3/orders/labels/wps/create
文档：https://developer.walmart.com/mx-marketplace/reference/postcreatewpsshippinglabel

若订单为Walmart Logistics或已同步到平台物流方式：

待安排：

单个安排

![N4ladjXdko60.png](images/N4ladjXdko60.png)

1）单个订单安排时，优先取订单的包裹重量尺寸回填安排弹窗里的重量、尺寸信息，若无取配对商品信息按照包裹计算公式回填。

其中重量最高支持填写6位数字，不支持小数

尺寸支持填写4位整数和一位小数

超过限制前端自动回显最大值

保存时若仍超过限制，toast报错【尺寸最大值为9999.9】或【重量最大值为999999】，若均超过报重量超限

2）点击安排发货走Acknowledge接口，Acknowledge接口报错/成功：

① 订单无运单号：走Create WPS Shipping Label接口，若报错，置于安排失败且列表页展示CreateWPS接口报错；若成功，订单置于单号申请中，若该接口返回了运单号，置于获取面单中调用Get Label接口；若该接口10分钟内未返回单号，置于单号申请失败，重试重新调用该接口；

若Get Label接口成功获取到面单，则置于待打单-待打单。

若Get Label接口失败，置于获取面单失败。

② 订单同步已返回运单号：安排发货将该订单直接置于单号申请中，定时任务将该订单移入获取面单中时走Get Label接口，若报错，置于获取面单失败失败并展示接口报错，若成功获取到面单将订单置于待打单。

3）记录Acknowledge错误日志

4）若CreateWPS接口未返回运单号，订单在获取单号中重试Create接口，若此时仍无运单号，将订单置于单号获取失败。

批量安排：

![PMLsdFNUGoVc.png](images/PMLsdFNUGoVc.png)

1）批量勾选Walmart同平台同站点订单才可以使用批量安排，否则报错

2）批量安排弹窗如上，第三方物流记录勾选订单中使用线下发货订单数量，购买Walmart面单发货统计物流名称为Walmart Logistics或存在平台物流名称的订单数量

3）若第三方物流订单数量为0，或线上物流订单数量为0，则该勾选框置灰

4）点击【选择卖家自发货】按钮，切换到批量安排线下物流订单的弹窗

![GKdgdvhUHoyP.png](images/GKdgdvhUHoyP.png)

入参：

1）packageType固定传CUSTOM_PACKAGE，需要传包裹重量尺寸，单位为CM和KG，传sku信息及订单号

2）若包裹重量尺寸为空，优先取配对商品重量尺寸，后续产品模块上线可优化若前者均为空，再取产品表数据

出参：

1）存trackingNo作为运单号展示

2）存carrierFullName作为物流方式（待确认carrierName）

3）shippingDocuments中有面单信息，需存

4）若Create接口未返回面单，调用Get Label接口重试，若仍无面单，订单置于【待打单-获取面单失败】

待揽收：

待打单线上订单进入待揽收时，在【上传单号中】状态走平台标发接口https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/shipping

## 3.8 线下物流安排发货

mx、cl站点均支持线下上传单号模式履约

声明发货接口：（注意两个站点传参的差异）

https://marketplace.walmartapis.com/v3/orders/{purchaseOrderId}/shipping

mx：https://developer.walmart.com/mx-marketplace/reference/shippingupdates

cl：https://developer.walmart.com/cl-marketplace/reference/shippingupdatescl

注意：若用户选择第三方物流或三方仓物流，安排时若未创建映射，置于安排失败并报错：

Tracking url：

若用户填写的Tracking url在任何地方（映射、手动上传单号）包括#TrackingNumber#，将运单号替换该占位符后传给平台

#### mx站点

1）手动上传单号：

![Ckjid59NQooY.png](images/Ckjid59NQooY.png)

![R7g9dyzE9okU.png](images/R7g9dyzE9okU.png)

点击安排发货订单走上传单号接口声明发货。

![YMoIdjndKomV.png](images/YMoIdjndKomV.png)

![G19IdvBhXoy5.png](images/G19IdvBhXoy5.png)

注意：若物流商选择Other，保存时进行Tracking URL必填校验，若未填飘红Tracking url输入框并toast报错【Walmart物流商选择Other，Tracking url必填】

3）第三方物流新增物流映射项Walmart（MX），选项写死（按照上述内容）

![ZyrDdIstLoQj.png](images/ZyrDdIstLoQj.png)

![HozjdtSUZodz.png](images/HozjdtSUZodz.png)

注意：若物流商选择Other，保存时进行Tracking URL必填校验，若未填飘红Tracking url输入框并toast报错【Walmart物流商选择Other，Tracking url必填】

#### cl站点（本期不做）

1）手动上传单号：

![WP1gdomGPo2M.png](images/WP1gdomGPo2M.png)

若用户选择手动上传单号的模式履约，物流方式下拉写死MailAmericas，默认回显MailAmericas

运单号、Tracking url必填

若物流方式选择Other，则Tracking url必填，若安排或保存时未填toast报错【Walmart物流商选择Other，Tracking url必填】

![KHrYdvERVoDW.png](images/KHrYdvERVoDW.png)

点击安排发货订单走上传单号接口声明发货。

2）三方仓物流新增物流映射项Walmart（CL））（根据已授权站点回显），选项写死（按照上述内容），默认回显物流商为MaliAmericas

![Dd0Zd6XjsoAJ.png](images/Dd0Zd6XjsoAJ.png)

![RuHkda7hDoiN.png](images/RuHkda7hDoiN.png)

注意：若物流商选择MaliAmericas，保存时进行Tracking URL必填校验，若未填飘红Tracking url输入框并toast报错【Walmart物流商选择MaliAmericas，Tracking url必填】

3）第三方物流新增物流映射项Walmart（CL），选项写死（按照上述内容），默认回显物流商为MaliAmericas

![SF1mdbmQRozg.png](images/SF1mdbmQRozg.png)

![B1XydJipAouy.png](images/B1XydJipAouy.png)

注意：若物流商选择MaliAmericas，保存时进行Tracking URL必填校验，若未填飘红Tracking url输入框并报错【Walmart物流商选择MaliAmericas，Tracking url必填】

## 3.9 MX自定义面单

![DYAkdOWQwo7i.png](images/DYAkdOWQwo7i.png)

墨西哥站点面单格式为PNG格式（上图），需特殊处理支持自定义面单功能

![WrkxdKkQGoTb.png](images/WrkxdKkQGoTb.png)

支持的自定义内容包括：

1）10x20cm、A4格式切换

2）加打拣货信息、拣货信息排序、加打订单备注（订单备注仅支持客服备注）

3）字体大小调整

![Mx0PdZvjTooo.png](images/Mx0PdZvjTooo.png)

## 3.10 Webhook

文档：

https://developer.walmart.com/global-marketplace/reference/geteventtypes

目前支持的所有事件：

[附件: eventType.txt]

当新店铺授权后，进行事件订阅，本期订阅的事件包括：

1、订单状态变更事件

 {

            "resourceName": "ORDER",

            "eventType": "ORDER_STATUS_UPDATE",

            "eventVersion": "V1",

            "description": "Event to get Order status updates for MCS Orders"

        },

2、新订单事件：

       {

            "resourceName": "ORDER",

            "eventType": "PO_CREATED",

            "eventVersion": "V1",

            "description": "Notification for new purchase order created"

        },

3、订单自动取消事件：

   {

            "resourceName": "ORDER",

            "eventType": "PO_LINE_AUTOCANCELLED",

            "eventVersion": "V1",

            "description": "Notification for purchase order line auto-cancelled"

        },

（添加验证逻辑，报错重新授权，支持重新订阅，falabella逻辑）

若订阅接口报错，授权时toast提示【缺少部分权限，请重新授权】

## 3.11 自动安排

仅MX站点支持自动安排，仅对已授权MX站点的卖家展示本设置项

![ETPrdFsHRouO.png](images/ETPrdFsHRouO.png)

1、Walmart自动安排仅保留【全部渠道】

2、若用户开启了自动安排，对于新同步进来的物流名称为Walmart Logistics的物流进行自动安排

# 四、参考资料

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 是 | 撰写订单授权帮助文档 | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

否

统计需求

否

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限变更

否

店铺授权范围变更

否

撰写帮助文档

是

撰写订单授权帮助文档

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

