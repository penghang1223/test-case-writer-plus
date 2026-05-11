## 一、系统概述

### 1.1 背景介绍

### 1.2 技术调研

1.已验证prd中平台的状态都已在代码中定义过，无新增状态

### 1.3 名词解释

无

## 二、设计目标

商户自主控制shopee/amazon平台仓订单是否同步，及单独的shopee/amazon平台仓订单管理页面，便于管理。

## 三、总体设计

### 3.1 架构设计

无

### 3.2 服务流程交互

店铺的配置，交互的对接上还用ShopConfig.fullOrderSyncFlag字段

### 3.3 扩展性设计

### 3.4 接口设计

1.列表查询接口

/api/fulfillment-order/index

![UBDSdWyszo1o.png](images/UBDSdWyszo1o.png)

接口参数不变，和之前完全一致，platform和fulfillmentStatus传入新的参数

platform：shopee、amazon

amazon平台,fulfillmentStatus：

| 待发货 | 发票未确认 | 已发货 | 已取消 | 无法履约 | in_preparation | invoice_unconfirmed | shipped | canceled | unfulfillable |
待发货

发票未确认

已发货

已取消

无法履约

in_preparation

invoice_unconfirmed

shipped

canceled

unfulfillable

shopee平台,fulfillmentStatus：

| 待发货 | 已发货 | 已完成 | 已取消 | in_preparation | shipped | completed | canceled |
待发货

已发货

已完成

已取消

in_preparation

shipped

completed

canceled

具体筛选逻辑，按照prd，和美客多保持一致

2.full订单状态数量统计，之前的/api/fulfillment-order/mercado-status-count，只针对美客多

新增amazon和shopee的状态数量统计接口，传参方式和美客多一样

/api/fulfillment-order/amazon-status-count

http://dapi.meiyunji.net/project/743/interface/api/923491

![Xhjfdtakmoht.png](images/Xhjfdtakmoht.png)

/api/fulfillment-order/shopee-status-count

http://dapi.meiyunji.net/project/743/interface/api/923497

![HQX6dzSwPoMN.png](images/HQX6dzSwPoMN.png)

3.平台仓订单，状态映射不到兜底处理

1.shopee  平台要求开票，在同步订单时会将待发货设置未待开票，在查平台是否要求开票时再查一遍订单列表接口失败时，还保留待发货状态；

2.其他场景：如平台新增状态；

废弃方案：

没有映射到具体状态的订单会统计到全部里面，平台状态（这里的平台状态时转换后的状态）会用平台的状态字段兜底，前端取值fulfillmentStatus，若fulfillmentStatus为空直接用orderStatePlatform？兜底枚举派送异常

重新调整方案（需要评审时确认）：

参考美客多的逻辑，当平台状态无法映射时，映射到兜底枚举 “派送异常”

shopee,amazon也类似处理采用兜底枚举的方式，@产品给出用哪个兜底

结论：没有的话放到全部里面，不展示状态

4.Excel 导出接口

![MzgPdu6mQoMe.png](images/MzgPdu6mQoMe.png)

platform，fullfillment要传选中平台的，souceType不变还传2

### 3.5 Kafka设计

### 3.6 Mysql设计

AMAZON 订单同步，往t_order表中写fulfill_by_platform=1（后面列表查询需要使用到，Shopee之前有赋值）

![WS0xdoeOtoMm.png](images/WS0xdoeOtoMm.png)

订单同步时定义官方仓发货状态枚举赋值到t_order表中的fulfillment_status字段

Amazon平台

shopee平台

### 3.7 数据清洗

需求中要求需求上线前的近期订单也要展示在平台仓订单中。需要评审时确认是否需要刷数据

#### 目前缺失数据现状：

Shopee

t_order表代码上线前fulfillment_status未赋值，

t_shopee_order表中的order_status字段是平台的状态，可以用来反推fulfillment_status

Amazon

t_order表代码上线前fulfill_by_platform,fulfillment_status未赋值

t_amazon_order表中的fulfillment_channel ='AFN',来给fulfill_by_platform设置值

t_amazon_order表中的order_status字段是平台的状态，可以用来反推fulfillment_status

[画板/思维导图]

#### 分批，分页拉去数据，并更新数据

1.获取平台对应的puid集合：

shopService.getIdByPlatform(Lists.newArrayList(platform));

2.分批拉去近三个月的订单:

![YaiodaBokoKr.png](images/YaiodaBokoKr.png)

基于索引 (puid, platform, order_create_time) 拉「近三个月」数据的方案：外层按天切批，天内再分页。

a.时间范围

end = 当天 00:00:00（或「此刻」），start = end - 90 天。

每一天用半开区间：[dayStart, dayNext)，避免重复/遗漏。

b.外层：按天循环

对 d = startDate; d <= endDate; d += 1 day：

dayStart = d 00:00:00

dayEnd = d+1 00:00:00

每天执行「天内分页」查询（见下）。

这样：

- 条件始终带 puid = ? AND platform = ? AND order_create_time >= ? AND order_create_time < ?，可走 (puid, platform, order_create_time) 前缀索引。
- 单天数据量有上限，分页深度可控。
c 内层：天内分页

SELECT order_id,fulfill_by_platform、fulfillment_status

FROM t_order

WHERE puid = ?

  AND platform = ?

  AND order_create_time >= ?

  AND order_create_time < ?

ORDER BY order_create_time, id   -- id 保证同一天内顺序稳定

LIMIT ? OFFSET ?;

- pageSize 如 500～2000，按行宽与超时调整。
- 缺点：OFFSET 很大时会更慢（仍比不分天、跨三月扫描好得多）。
+订单状态是否是忽略，providerName是否 平台仓的渠道，线下explain一下

3.订单维度进行更新数据处理

a)t_order表fulfill_by_platform、fulfillment_status字段是否缺少

b)判断该订单是否是平台仓订单

c)分表查t_shopee_order、t_amazon_order,用已有数据更新fulfill_by_platform、fulfillment_status

#### Sql 分析

![UIPWdEWBKonb.png](images/UIPWdEWBKonb.png)

#### 刷数据触发接口

http://192.168.64.108/api/crontab/refresh-fulfillment-order-data?platform=shopee&puid=17&startTime=20250910&endTime=20250912

支持传入指定平台，指定puid，指定时间来刷数据

### 3.8 Redis设计

导出平台仓excel，redis key按照不同平台拼接不同的key

## 四、预期风险

## 五、部署方案

### 5.1 上线方案

1.公共的后端先上线->订单的后端->订单的前端

2.上线后在alpha环境刷数据（刷数据需要较长时间）

### 5.2 降级方案

### 5.3 灰度方案

## 六、排期

出测试用例时间：

前端联调时间：周三联调，提测等测试的自测用例

公共联调时间：问一下公共那边

提测时间：

