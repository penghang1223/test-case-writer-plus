# 需求链接

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001057852

# 功能点

1.br站点 ，同步订单时，temu 原表需要增加标识去识别是 call单，还是自发货。需判断标识call单:RESTRICT_SELF_SHIPPING,``自发货:RESTRICT_CALL_SHIPPING,【没写反】），这里需要确认是拿parentOrderMap里面的，而不是orderList O单里面的?

2.br站点 同步订单时，需要额外调取获取地址接口（目前只调需求第一个接口bg.order.shippinginfo.v2.get）。存taxCode字段到地址表里面。（br站点取cpf作为买家id，若无取mail,t——temu_order表里面有buyer_id，是否要用）

![IbmPdRJyPoRv.png](images/IbmPdRJyPoRv.png)

3.br站点同步订单时，需要调订单金额接口。(订单列表和详情展示)

4.br站点同步订单时，判断是否开票:

- 是否开票判断顺序：平台要求（Temu仅线上物流订单要求） > 开票范围设置 > 三方仓物流/第三方物流 开票设置
- 新订单，优先判断用户是否设置开票范围 = 全部订单开票，若是，不管发票状态，订单直接进入【待开票】
5.分仓规则物流:同6，要不分配物流。

6.分配物流校验:

a.若订单为fulfillmentWarning = RESTRICT_SELF_SHIPPING，待分配物流时分配到非temu物流或手动上传单号，报错,

b.若订单为fulfillmentWarning = RESTRICT_CALL_SHIPPING，待分配物流时分配到temu物流时，报错.

7.获取有效物流，下单接口，重新下单接口（重新下单接口bg.logistics.shipment.update需要在confirmAcceptance字段传SUCCESSFUL_RETRY后才能重新安排），获取单号接口都需要传invoiceAccessKey

![IW2SdRW60oOX.png](images/IW2SdRW60oOX.png)

【获取单号接口，invoiceAccessKey是传回来的，不是请求参数】

![DwsVdDsN5oLm.png](images/DwsVdDsN5oLm.png)

8.开票店铺，开票范围，自动开票支持temu br站点。

9.17Track支持Br站点物流追踪

10.订单导出新增金额信息。

11.temu br自定义面单设置

12.sdk新增接口(bg.order.amount.query,其他接口需要新增字段)

# 订单正向流程

!image

# 表结构:

