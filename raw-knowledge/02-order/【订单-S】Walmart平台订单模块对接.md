## 一、系统概述

### 1.1 背景介绍

Walmart作为MX市场目前仍未对接的几家平台中，流量和呼声最高的平台，UpSellerQ1计划对接由于MX和CL两个站点

### 1.2 技术调研

#### 1.2.1 订单同步

接口API

| Get all orders | https://marketplace.walmartapis.com/v3/orders | 最多获取过去180天数据，每次最多10000个订单该接口支持通过传单个订单号同步单个订单该接口可获取订单详情 | https://developer.walmart.com/us-marketplace/docs/get-all-orders | An item | https://marketplace.walmartapis.com/v3/items/{id} | 同步订单产品的id数据 |  |
Get all orders

https://marketplace.walmartapis.com/v3/orders

最多获取过去180天数据，每次最多10000个订单

该接口支持通过传单个订单号同步单个订单

该接口可获取订单详情

https://developer.walmart.com/us-marketplace/docs/get-all-orders

An item

https://marketplace.walmartapis.com/v3/items/{id}

同步订单产品的id数据

![Q4QGdThv9ofz.png](images/Q4QGdThv9ofz.png)

同步订单接口：

https://marketplace.walmartapis.com/v3/orders

获取流程：

[画板/思维导图]

1、查询是否存在

2、订单状态映射 

新增 WalmartUtil 处理状态映射等公共逻辑

3、订单属性值设置，订单字段信息，物流类型，订单取消标识及特殊处理，单品单数多品多数等等

4、订单数据（保存/更新），订单产品，原始订单产品数据，用户地址

5、订单配对关系（配对关系暂定已返回的sku查询variantGroupId和wpId作为唯一key）

6、订单分仓

7、订单库存占用（根据库存开关处理）

8、订单状态流转

订单产品配对设置字段，参考amazon订单设置

orderItem表中 productId，productSku，variationId，variationSku

![ARMjdBjrXosV.png](images/ARMjdBjrXosV.png)

##### 1.2.1 订单分仓规则

1、首次同步订单若状态至【待审核】，此时不走分配规则；

2、首次同步订单若状态映射至【未配对】，此时走分配规则；若未命中任何规则且仓库id、物流id为空，完全配对后进入【缺货】状态再走分配规则

3、首次同步订单若状态至【待分配】（待审核、未配对除外）、【待发货】，此时走分配规则

与现有逻辑一致，可以沿用，不需要改动

#### 1.2.2 订单确认

订单确认，Walmart订单需要主动主动确认才能进入履约流程，针对订单状态为Created的订单，需要新增待确认标签字段

新增批量/单个确认订单接口

遗漏：设置表增加开关字段，默认开启

订单，订单历史表需要增加订单确认标记字段confirm_flag

确定订单的方案：

Kakfa

订单自动确认开关开启时，存量的数据是否批量操作？若需要批量操作，是全部数据还是最近多少天的数据？待审核全部

#### 1.2.3 订单产品状态判断/拆单逻辑

根据接口返回的orderLineStatus，amount 来结合判断

接口返回结构：

![XTT0doV7Ooi7.png](images/XTT0doV7Ooi7.png)

订单产品部分取消、已配对库存释放，未配对库存配对占用逻辑处理

拆包逻辑判断:

情况1：当返回订单数据中 shipments 数组 > 1 需要拆单，并且每个shipments数组中的shipmentLines代表这个包裹的产品SKU信息

情况2：当返回订单数据中 shipments 数组 = 1时，并且shipments数组中的shipments数据是比totalLines要小时，说明这个时候已拆包发货了，当前只发了部分订单产品SKU包裹

根据这两种情况判断是否需要拆包，并且使用每个shipments数组元素中的shipmentLines数据来关联订单产品数据

先拆包，将拆的订单产品和运单号关联，orderIndex 字段作为拆包数量标记，联合库中orderId唯一索引，因此拆包之后平台的orderId字段不会变

取消显示：已有需求优化取消显示数量，不需要在新加字段，但是还没上线，将代码合并过来即可

流程：

[画板/思维导图]

拆单流程可参考Falabella的，完成订单数据的拆单之后逻辑大概一样

#### 1.2.4 线下物流安排发货流程

修改包裹尺寸接口：

改动点：

![FBBTdofo6oNZ.png](images/FBBTdofo6oNZ.png)

平台物流实现 processOnlineLogisticsHandler 方法 Walmart 策略类实现安排发货接口调用

三方仓，三方物流 com.meiyunji.upseller.service.order.service.OrderService#uploadTrackingNumber 中增加 Walmart 上传运单号逻辑

安排接口主要参考temu的安排发货

walmart无论线上还是线下发货，都需要产品包装尺寸，若包裹重量尺寸为空，优先取配对商品重量尺寸，后续产品模块上线可优化若前者均为空，再取产品表数据

订单同步获取包裹尺寸数据储存

PlatformOrderStrategy

arrangeShipmentValidate方法的子类重写，三方物流，三方仓物流校验，前置设置物流映射参数等

platformArrangeValidate方法的子类重写，校验填写的运单号参数，平台发货参数等。

offlineSaveShipmentInfo方法的子类重写，保存发货包装尺寸。

手动上传物流单号

processOnlineLogisticsHandler方法的子类重新，如果是直接移入已发货，就是需要调用Shipping Updates接口

如果没有勾选移入已发货，则进入待揽收，待揽收标记已发货调用Shipping Updates接口

平台物流则调用 Create WPS Shipping Label接口

temu的处理，walmart和这个类似

![BAQodIbjboZk.png](images/BAQodIbjboZk.png)

未命中分仓规则时，MX站点默认使用平台物流发货自动安排发货，初始化平台物流渠道，参考 Amazon DBA 发货方式的取值和初始化

![CkpedDu7boMz.png](images/CkpedDu7boMz.png)

CL站点默认全部不支持线上物流发货，全部走线下发货逻辑，参考Amazon的线下发货设置字段值

![RVNqdQG4movx.png](images/RVNqdQG4movx.png)

#### 1.2.5 线下物流映射

t_logistics_channel_auth 表中 platform_shipping_map 增加映射关系

![LO44dwL3Eoad.png](images/LO44dwL3Eoad.png)

类似temu订单发货处理

![UJe5d7JodovU.png](images/UJe5d7JodovU.png)

Walmart线下物流推送三方仓是否支持？是

FlagUtil.OFFLINE_LOGISTICS_SUPPORT_PLATFORM 集合添加walmart平台

#### 1.2.6 面单

MX的面单只返回png格式面单，获取原始面单时需要转换为pdf，打印面单参考mercado的mx站点面单打印格式

参考 mercado 墨西哥 10 * 20 面单打印格式

![JrUqd391Qocc.png](images/JrUqd391Qocc.png)

![DbBmd2Vntol4.png](images/DbBmd2Vntol4.png)

实现逻辑

#### 1.2.7 订单Webhook

数据库表 + Job消费，防止消息丢失

#### 1.2.8 改动/新增功能点

1、新增平台订单同步

2、平台物流（WPS）安排发货（executeArrangeShipment）

3、平台物流下载面单（downShippingLabel）

4、上传运单号（uploadTrackingNumber）

5、确认发货（orderShipped）

6、新增确认订单（Kafka，如果确认失败，告警信息？）

7、打印面单

8、库存同一个SKU的部分释放与占用，若订单中的SKU取消了部分，需要释放这部分库存

9、订单自动安排设置开关

10、面单设置

11、订单自动安排

12、三方仓，三方物流映射

13、订单禁用逻辑

14、扫描发货逻辑

### 1.3 名词解释

订单状态映射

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

缺少待揽收逻辑，是否会造成重新打单发货？

## 二、设计目标

目标：接入Walmart平台，商家用户能够正确在UP上处理订单，响应市场流量和呼声。

## 三、总体设计

### 3.1 架构设计

[画板/思维导图]

### 3.2 服务流程交互

无

### 3.3 扩展性设计

[画板/思维导图]

MX、CL站点策略模式获取订单列表内容，因两个站点返回的数据结构差异较大，所以使用策略模式分开组装订单信息

### 3.4 接口设计

1. APP服务
   1.1 Walmart确认订单
   1.2 列表操作确认Walmart订单
2. APP服务
   2.1 批量确认订单
   2.2 列表勾选批量确认Walmart订单

### 3.5 Kafka设计

订单确认流程通过kafka来完成。

订单同步 —> 授权打开自动确认订单 —> 投递Kafka —> 消费完成订单确认

Walmart自动确认开关由关闭打开 —> 库中的存量待确认订单批量确认？

### 3.6 Mysql设计

Malmart原始订单表：

Walmart订单产品表：

Walmart订单地址表

### 3.7 数据清洗

无

### 3.8 Redis设计

无

## 四、预期风险

无

## 五、部署方案

### 5.1 上线方案

<补充上线方案链接，>

### 5.2 降级方案

回滚代码

### 5.3 灰度方案

无

