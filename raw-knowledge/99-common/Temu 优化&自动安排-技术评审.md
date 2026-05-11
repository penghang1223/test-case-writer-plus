# 需求链接

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001059057

# 功能点

1.物流合并

a.物流表 t_logistics_provider，需要复制一份，provider_logistics_type =1，providerType不变。

![Xyh2dGcKnoEO.png](images/Xyh2dGcKnoEO.png)

b.使用temu的这个方法要加个参数provider_logistics_type =1

c.物流授权表 t_logistics_provider_auth 不用复制数据，平台物流不用插入该数据。

![EByjd1c6foMo.png](images/EByjd1c6foMo.png)

改动点：之前店铺授权，会插入，可以去掉该方法。 删除店铺时，也会去删除该数据，可以去掉该方法。

d.物流表t_logistics_channel，复制t_logistics_channel，并且合并

provider_id 要用复制新的provider表的id

![MKiCdGCwAol0.png](images/MKiCdGCwAol0.png)

![JuTVde9DhoPI.png](images/JuTVde9DhoPI.png)

逻辑： 上线后，新同步的物流 假如是上面两条，此时logistics_channel表里面只会加一条数据。

shipCompanyId 存到 tpl_platform_service_id

shippingCompanyName + shipLogisticsType  存到 tpl_platform_carrier_name

tpl_platform_carrier_id存第一个的物流id。

logistics_type 全部为 线上物流1.

影响点： 安排发货弹框，那里实时去拿平台返回的有效物流，然后相同的shipCompanyId+shipLogistics，取最便宜的channelId 然后 和 找到映射authId,安排发货的时候，将这个channel_id存到订单表里。后续与平台交互时，就传这个值过去。

改动范围： temu物流同步，获取temu有效物流，安排发货(shipmentCreateOnline)，重试(shipmentUpdateOnline),手动上传单号（confirmSingleOrderItems）

e.复制 t_logistics_channel_auth，数据，获取最新的provider_id,channel_id，赋值

![J0xPdkW89o5i.png](images/J0xPdkW89o5i.png)

2.打印面单

逻辑：将之前的所有用户的t_logistics_channel_auth temu物流数据全部复制一份

# 订单正向流程

![MjpjdGrKEop6.png](images/MjpjdGrKEop6.png)

# 表结构:

