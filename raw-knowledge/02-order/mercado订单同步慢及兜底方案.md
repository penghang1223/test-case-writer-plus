同步慢问题

1、调用接口多

2、没有批量接口

3、接口出现超限需要多次重试 并且还存在状态丢失问题

4、在页面勾选多个店铺同步时，其中有单量大的店铺其他店铺也需要等待 

目前存在接口

按照更新时间同步订单列表

orders/search?seller=

通过packID查询 当前订单下的多个子单

packs/+packId

通过orderId查询 订单详情

orders/ + orderId

通过orderId查询 获取订单折扣

orders/ + orderId + /discounts

通过shipmentId查询订单发货信息

shipments/+shipmentId  （重要接口/与映射状态相关）

通过shipmentId查询订单开票状态 （待确认）

users/ + userId + /invoices/shipments/ +shipmentId  （已上传发票是通过订单详情invoice_authorized）

通过shipmentId查询订单发货时间

/shipments/ + shipmentId + /history

通过shipmentId查询订单剩余发货时间 及区分物流类型

shipments/+ shipmentId + /sla

通过shipmentId查询订单运费

/shipments/+ shipmentId + /costs

通过billingInfoId查询税号信息及买家姓名

orders/billing-info/ siteId + / + billingInfoId查询税号信息及买家姓名

通过itemId查询订单产品图片  （此接口可改为批量 查产品 或确定接口是否直接返回）

items/ +itemId+?include_attributes=all  

 发送付款关怀???? 需要确定异步是否生效 

/packs/" + packId + "/sellers/

第一次同步进来

按照状态区分顺序

除平台状态待开票之前的 滞后同步信息

1、折扣 运费 

已发货同步    订单发货时间

还存在9个接口

通过列表查询后

查询是否在我们这边存在

订单更新的情况

可以不packID查询  通过查询数据库订单

存在即可不调用

折扣、运费、订单发货时间、剩余发货时间、买家姓名、订单产品图片

//若接口未返回 放入待审核

通过shipmentId查询订单发货信息

shipments/+shipmentId  （重要接口/与映射状态相关） 

通过shipmentId查询订单开票状态 （待确认）

users/ + userId + /invoices/shipments/ +shipmentId  （已上传发票是通过订单详情invoice_authorized）

对接口失败再进行单独尝试

