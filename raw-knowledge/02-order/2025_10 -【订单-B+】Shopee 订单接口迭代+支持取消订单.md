# 一、需求背景

平台Shopee 正在推动 Open API 发货效率提升：

1. 提升 Open API 接入率：完成发货相关核心接口对接，以服务各类发货场景。
1. 优化 Ship Order API 调用成功率：针对高频报错优化调用逻辑，提升发货成功率。
[附件: 【UpSeller ERP】Open API 发货效率提升合作方案(1).docx]

# 二、需求概述

1、Shopee 订单同步接口变更(状态映射更新）

2、支持Shopee 卖家安排发货前，在ERP进行取消订单

3、卖家在发货前收到买家取消申请的场景，支持在ERP内进行处理；

# 三、需求描述

https://open.shopee.com/developer-guide/229

![CYaldSkd8oQs.png](images/CYaldSkd8oQs.png)

### 3.1 订单同步逻辑变更

#### 3.1.1 新订单状态映射（红色为新增）

| 平台订单状态 | UP状态 | UNPAID | UnPaid | READY_TO_SHIP | To ship | INVOICE_PENDING | Pending Invoice | PROCESSED | To pickup | RETRY_SHIP | Pickup Failed | SHIPPED / TO_CONFIRM_RECEIVE | Shipped | TO_RETURN | Shipped，新增标识【退货申请中】发货后，买家提交退货申请待处理 | IN_CANCEL | Other, 新增标识【取消中】安排发货后已发货前，买家申请取消 | CANCELLED | Other, 同时加上标识【已取消】 | COMPLETED | Completed |
平台订单状态

UP状态

UNPAID

UnPaid

READY_TO_SHIP

To ship

INVOICE_PENDING

Pending Invoice

PROCESSED

To pickup

RETRY_SHIP

Pickup Failed

SHIPPED / TO_CONFIRM_RECEIVE

Shipped

TO_RETURN

Shipped，新增标识【退货申请中】

发货后，买家提交退货申请待处理

IN_CANCEL

Other, 新增标识【取消中】

安排发货后已发货前，买家申请取消

CANCELLED

Other, 同时加上标识【已取消】

COMPLETED

Completed

#### 3.1.2 更新订单状态

1、若平台订单状态 （任一）变更为 TO_RETURN，订单状态更新为【Shipped】，仅新增标识【退货申请中】

2、若平台订单状态 （任一）变更为 IN_CANCEL，订单状态不变，仅新增标识【取消中】

#### 3.1.3 待开票状态接口更新

待确认：POST/api/v2/order/search_package_list 传参

![TibxdG4xqo8o.png](images/TibxdG4xqo8o.png)

### 3.2 安排发货

1、若安排报错“This package has already been arranged shipment and you can't call this API again.” ，即视为已安排，移入到【申请单号中】走获取运单号流程；

2、上传失败报错“Wrong parameters, detail: Upload invoice failed. Upload is not accepted after shipment is arranged.”，也按成功处理，不拦截

![SH3gdEm1ioNC.png](images/SH3gdEm1ioNC.png)

### 3.3 【取消中】订单涉及影响点

1. 单个/批量【打印面单】报错：“In cancel or cancelled status orders can't be printed label”
1. 单个/批量【预约发货】报错：“In cancel or cancelled status orders can't be shipped”
1. 单个/批量【标记为已发货】报错：“In cancel or cancelled status orders can't mark as shipped”
1. 打印拣货单 / 汇总单 ，带有取消中标识的订单统计为失败
![S6JQdMNznoAj.png](images/S6JQdMNznoAj.png)

1. 创建拣货任务，过滤取消中订单，并报错“Orders with created tasks, orders with printed pick shlist or label, and in cancel, cancelled or disabled orders , do not support creating tasks.”
1. 三方仓推送，不支持推送【取消中】订单，移入【推送失败】，报错“[{orderNumber}] In cancel orders do not push it to the third party warehouse，please click   [More > Handle Cancellation Request] to process first.”
1. 扫描校验报错"[{orderNumber}] In cancel or cancelled status orders can not be checkout"
1. 扫描发货报错“In cancel or cancelled status orders can't be shipped”
文案翻译：

https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH8ROZzSRGkSye48Rr2oo?scode=ABMAQQcHAAY2swFqO5AMgA5wb9ANA&tab=i4hbuz
https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH8nbjuPF4iRh6OGSyWMv?scode=ABMAQQcHAAYvdUIwEW&tab=c6wwnl
https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH8ROZzSRGkSye48Rr2oo?scode=ABMAQQcHAAY2swFqO5AMgA5wb9ANA&tab=g2564g

### 3.4 取消订单

![UAKad3M0do77.png](images/UAKad3M0do77.png)

![J4IDdBEBaomL.png](images/J4IDdBEBaomL.png)

- 主状态 【待分配】【待开票】【待发货】非中间状态， 针对Shopee订单，新增单个操作【取消订单】操作 （搁置订单上方）
- 点击【Cancel Order】，显示确认二次弹窗，确认后请求接口POST/api/v2/order/cancel_order，必传参数cancel_reason =OUT_OF_STOCK；
- 调用取消接口成功后，走同步订单逻辑；
### 3.5 处理买家发起的取消订单请求

![IZamdkHQuoj3.png](images/IZamdkHQuoj3.png)

![BvW8dAXTBosG.png](images/BvW8dAXTBosG.png)

- 范围：安排发货后发货成功前，买家申请取消，出现In Cancel 状态的订单（即申请单号失败，待打单，待揽收）
- 同步：当订单状态 = In Cancel, 订单上新增标识【取消中】
- 入口：仅针对Shopee 订单且带有【In Cancel】标识，单个操作，[More > Handle Cancellation Request] , 位置放在internal note 上面；
- 操作：点击【Handle Cancellation】，显示二次确认弹窗，支持同意/拒绝，点击【Confirm】请求接口
POST/api/v2/order/handle_buyer_cancellation ， 调用取消接口成功后，走同步订单逻辑，按订单状态映射处理

#### 3.6 操作日志（强制）

[嵌入表格]

#### 3.7 订单列表-高级筛选

高级筛选 支持【取消中，退货申请中】状态筛选

![HP02dze5Soul.png](images/HP02dze5Soul.png)

# 四、参考资料

| 接口 | 说明 | v2.order.search_package_listhttps://open.shopee.com/documents/v2/v2.order.search_package_list?module=94&type=1 | 待开票订单取值 | POST/api/v2/order/cancel_orderhttps://open.shopee.com/documents/v2/v2.order.cancel_order?module=94&type=1 | 取消订单 | POST/api/v2/order/handle_buyer_cancellationhttps://open.shopee.com/documents/v2/v2.order.handle_buyer_cancellation?module=94&type=1 | 卖家处理买家申请取消订单 |
接口

说明

v2.order.search_package_list

https://open.shopee.com/documents/v2/v2.order.search_package_list?module=94&type=1

待开票订单取值

POST/api/v2/order/cancel_order

https://open.shopee.com/documents/v2/v2.order.cancel_order?module=94&type=1

取消订单

POST/api/v2/order/handle_buyer_cancellation

https://open.shopee.com/documents/v2/v2.order.handle_buyer_cancellation?module=94&type=1

卖家处理买家申请取消订单

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 | 记录用户xx操作 | 统计需求 | 否 | 是否有埋点的需求以及后端的统计标识 | 导入/导出字段变化 | 否 | 增加xxx字段，减少xxx字段 | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 | 每天定时同步一次 | VIP功能限制 | 否 | VIP2及以上用户可用 | 权限变更 | 否 | 增加xx权限设置 | 店铺授权范围变更 | 否 | 需要xxx权限，用户需要重新授权 | 撰写帮助文档 | 否 | 若是，备注是新增/更新，并@【赵朴】 | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 | 资损场景：
1、【产品/库存】涉及更改价格、折扣价、库存；2、【订单】涉及订单产品/商品【个数】，导致多发/少发/错发：3、【发票】涉及发票金额计算 | 运营推广 | 否 |  | 灰度测试 | 否 | 随机抽取10%用户 |
需求项

是/否

具体说明

系统日志

是

记录用户xx操作

统计需求

否

是否有埋点的需求以及后端的统计标识

导入/导出字段变化

否

增加xxx字段，减少xxx字段

重跑数据/追溯数据

否

定时任务

否

每天定时同步一次

VIP功能限制

否

VIP2及以上用户可用

权限变更

否

增加xx权限设置

店铺授权范围变更

否

需要xxx权限，用户需要重新授权

撰写帮助文档

否

若是，备注是新增/更新，并@【赵朴】

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

资损场景：
1、【产品/库存】涉及更改价格、折扣价、库存；

- 在线产品更改价格，库存，折扣价
- 营销活动
- 库存同步等
2、【订单】涉及订单产品/商品【个数】，导致多发/少发/错发：

- 订单产品数量取值；
- 订单金额，商品金额，折扣价，运费
- 配对关系
- 全局改动面单：打印数据正确等
3、【发票】涉及发票金额计算

运营推广

否

灰度测试

否

随机抽取10%用户

