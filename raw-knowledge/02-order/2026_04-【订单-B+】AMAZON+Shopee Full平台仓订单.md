| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 边缘 |  |  |  | 2026-03-024 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

边缘

2026-03-024

# 一、项目背景

目前，full订单同步会占用用户套餐额度，很多卖家反馈其不依靠UpSeller使用Full订单功能，希望不再同步full订单，节约其套餐额度开支，所以配套做了FULL订单开关，订单同步，以及利润统计相关功能，由用户选择是否同步full订单，选择同步则可以使用相关的订单跟进以及利润统计相关功能。

# 二、项目概述

1、Amazon  Full订单订单展示

# 三、需求说明(AMAZON Full)

### 3.1 平台仓订单新增AMAZON Full订单 

1、添加位置：订单>>>平台仓订单>>>Amazon Full

![HnBrdNQtkojj.png](images/HnBrdNQtkojj.png)

![RAKWd3X17oiM.png](images/RAKWd3X17oiM.png)

### 3.2 AMAZON Full平台仓订单列表来源

所有同步的Amazon订单“FulfillmentChannel ”字段的值为“AFN”的订单即为AmazonFull订单，并且

- 此类订单同时展示在【平台仓订单>Amazon Full】列表中，以及近期订单的“其他”状态中
- 店铺的平台仓订单是否同步，需要根据新增的店铺授权中平台仓订单同步开关控制
- 历史数据：功能上线时，需要在Amazon Full列表展示历史3个月的数据
- 近期订单的“其他”状态中已有平台仓订单不变，且上线后继续展示新订单（授权开关开启的时候）
### 3.3 Amazon Full平台仓订单状态

平台订单状态包含：Pending Unshipped PartiallyShipped Shipped Canceled Unfulfillable InvoiceUnconfirmed PendingAvailability；

对应的列表展示状态如下

| 状态名 | 平台状态 | 说明 | key(已有) | 英文 | 葡语 | 西语 | 全部 |  | 所有平台状态的FULL订单 |  |  |  |  | 待发货 | PendingAvailability /pending/Unshipped/InvoiceUnconfirmed | 付款没授权/没有到发货时间/未发货的订单 | Order.Pick_Task.Pending | Pending | Pendente | Pendiente | 已发货 | Shipped /PartiallyShipped | 订单中的所有商品均已发货/部分发货。 | Orders.Shipped | Shipped | Enviado | Enviado | 已取消 | Canceled | 订单已取消 | Order.Invoice.Canceled | Cancelled | Cancelado | Cancelado | 无法履约 | Unfulfillable | 该订单无法履行。此状态仅适用于由亚马逊配送但并非在亚马逊零售网站上下单的订单。 | Unfulfillable | Unfulfillable | Não atendível | No puede cumplirse |
状态名

平台状态

说明

key(已有)

英文

葡语

西语

全部

所有平台状态的FULL订单

待发货

PendingAvailability /pending/Unshipped/InvoiceUnconfirmed

付款没授权/没有到发货时间/未发货的订单

Order.Pick_Task.Pending

Pending

Pendente

Pendiente

已发货

Shipped /PartiallyShipped 

订单中的所有商品均已发货/部分发货。

Orders.Shipped

Shipped

Enviado

Enviado

已取消

Canceled 

订单已取消

Order.Invoice.Canceled

Cancelled

Cancelado

Cancelado

无法履约

Unfulfillable 

该订单无法履行。此状态仅适用于由亚马逊配送但并非在亚马逊零售网站上下单的订单。

Unfulfillable

Unfulfillable

Não atendível

No puede cumplirse

### 3.4 筛选，列表字段，导出

1）筛选：表结构详情    （具体字段均与Mercado Full的筛选项一致）

| 字段名 | 对应字段 | 类型 | 订单号/平台订单号 | order_id/amazon_order_id | 输入框 |  |  |  | 收件人姓名 | name |  | 下单时间 | purchase_date | 时间筛选器 | 付款时间 | 不展示此字段 |  | 送达时间 | 不展示此字段 |  | 全部店铺 |  | 下拉框
有全部，可多选下拉框包含此账号授权的所有AMAZON店铺名称 |
字段名

对应字段

类型

订单号/平台订单号

order_id/amazon_order_id

输入框

收件人姓名

name

下单时间

purchase_date

时间筛选器

付款时间

不展示此字段

送达时间

不展示此字段

全部店铺

下拉框
有全部，可多选

下拉框包含此账号授权的所有AMAZON店铺名称

3）列表字段：  （具体字段均与Mercado Full订单列表一致，取值与订单管理中当前字段的取值一致）

- 其中平台状态：展示此订单对应的平台状态的值Pending（待处理） Unshipped（未发货） PartiallyShipped（部分发货） Shipped（已发货） Canceled（已取消） Unfulfillable （无法履行）InvoiceUnconfirmed（发票未确认） PendingAvailability（待发货状态）
- 示例：列表状态为待发货tab，其中包含的订单数据的平台状态为待处理/未发货/待发货状态
- 操作：详情，更多（客服备注）
5）详情页：

与Mercado Full的订单详情弹窗一致，

![OVaydRyhpoPY.png](images/OVaydRyhpoPY.png)

6）导出：

导出弹窗与字段与Mercado Full的导出一致

# 二、项目概述

1、Shopee  FBA订单订单展示

虾皮订单状态：

UNPAID/READY_TO_SHIP/PROCESSED/SHIPPED/COMPLETED/IN_CANCEL/CANCELLED/INVOICE_PENDING

![XRJUdNAgloH2.png](images/XRJUdNAgloH2.png)

# 三、需求说明(Shopee Full)

### 3.1 平台仓订单新增Shopee Full订单 

1、添加位置：订单>>>平台仓订单>>>Shopee Full

![XKg0dSP8foZO.png](images/XKg0dSP8foZO.png)

![Hpy0dviMQo8Y.png](images/Hpy0dviMQo8Y.png)

### 3.2 Shopee Full平台仓订单列表来源

所有同步的Shopee订单“fulfillment_flag”字段的值为“fulfilled_by_shopee”的订单即为ShopeeFull订单，并且

- 上线后：此类订单同时展示在【平台仓订单>Shopee Full】列表中，以及近期订单的“其他”状态中；
- 店铺的平台仓订单是否同步，需要根据新增的店铺授权中平台仓订单同步开关控制
- 历史数据：功能上线时，需要在Amazon Full列表展示历史3个月的数据；
- 近期订单的“其他”状态中已有平台仓订单不变，且上线后继续展示新订单（授权开关开启的时候）
### 3.3 Shopee Full平台仓订单状态

平台订单状态包含：

UNPAID/READY_TO_SHIP/PROCESSED/SHIPPED/COMPLETED/IN_CANCEL/CANCELLED/INVOICE_PENDING；

对应的列表展示状态如下

| 状态名 | 平台状态 | key(已有) | 英文 | 葡语 | 西语 | 全部 | 所有平台状态的FULL订单 |  |  |  |  | 待发货 | UNPAID/READY_TO_SHIP/PROCESSED/INVOICE_PENDING | SAC.Manage_Returns.Ready_to_Ship | Ready To Ship | Para Enviar | Por Enviar | 已发货 | SHIPPED | Orders.Shipped | Shipped | Enviado | Enviado | 已完成 | COMPLETED | Orders.Completed | Completed | Concluído | Completado | 已取消 | IN_CANCEL/CANCELLED | Order.Invoice.Canceled | Cancelled | Cancelado | Cancelado |
状态名

平台状态

key(已有)

英文

葡语

西语

全部

所有平台状态的FULL订单

待发货

UNPAID/READY_TO_SHIP/PROCESSED/INVOICE_PENDING

SAC.Manage_Returns.Ready_to_Ship

Ready To Ship

Para Enviar

Por Enviar

已发货

SHIPPED

Orders.Shipped

Shipped

Enviado

Enviado

已完成

COMPLETED

Orders.Completed

Completed

Concluído

Completado

已取消

IN_CANCEL/CANCELLED

Order.Invoice.Canceled

Cancelled

Cancelado

Cancelado

### 3.4 筛选，列表字段，导出

| 字段名 | 对应字段 | 类型 | 订单号/平台订单号 | order_id/order_sn | 输入框 | 运单号 | 不展示此字段 |  | 收件人姓名 | buyer_username |  | 下单时间 | order_create | 时间筛选器 | 付款时间 | pay_time |  | 送达时间 | 不展示此字段 |  | 全部店铺 |  | 下拉框
有全部，可多选下拉框包含此账号授权的所有Shopee店铺名称 |
字段名

对应字段

类型

订单号/平台订单号

order_id/order_sn

输入框

运单号

不展示此字段

收件人姓名

buyer_username

下单时间

order_create

时间筛选器

付款时间

pay_time

送达时间

不展示此字段

全部店铺

下拉框
有全部，可多选

下拉框包含此账号授权的所有Shopee店铺名称

3）列表字段：  （具体字段均与Mercado Full订单列表一致，取值与订单管理中当前字段的取值一致）

- 其中平台状态：展示此订单对应的平台状态的值UNPAID（未付款）READY_TO_SHIP（待发货）PROCESSED（处理中）SHIPPED（运输中）COMPLETED（已完成）IN_CANCEL（取消中）CANCELLED（已取消）INVOICE_PENDING（发票未确认）
- 示例：列表状态为待发货tab，其中包含的订单数据的平台状态为待处理/未发货/待发货状态
- 操作：详情，更多（客服备注）
5）详情页：

与Mercado Full的订单详情弹窗一致，

![Bg7odN81Jo6L.png](images/Bg7odN81Jo6L.png)

6）导出：

导出弹窗与字段与Mercado Full的导出一致

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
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

否

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

