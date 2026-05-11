## 一、系统概述

### 1.1 背景介绍

### 1.2 技术调研

### 1.3 名词解释

## 二、设计目标

发货时留存发货证据（拍照，视频），避免卖家恶意退货。

## 三、总体设计

### 3.1 架构设计

### 3.2 服务流程交互

1.扫描查询订单、运单号

2.保存并发货

保存时将空间id（固定值）+图片id+当前用户的时区时间传给图片空间

3.保存、修改发货留证配置、备注配置

4.web/app订单详情展示逻辑

当订单所有场景需要触发发货时，将本次新增的t_order_ship_proof表中的发货时间同步触发更新，发货时间后续展示和筛选需要使用

发货时间、运单号的更新，若发货时间、运单号的更新不是在发货留证的保存阶段完成的，由定时job每隔1h进行一次将t_order表pick_up_time

[画板/思维导图]

![XRZXdkCLioL3.png](images/XRZXdkCLioL3.png)

根据权益判断是否展示免费用户/V1 V2当前时间减35天，V3及以上当前时间减65天，看更新时间是否大于减法后的起始时间。

### 3.3 扩展性设计

扫描订单、执行发货流程，复用之前的扫描发货的流程。

### 3.4 接口设计

#### 1.扫描订单号、运单号，返回订单及上次留证记录接口

yapi:http://dapi.meiyunji.net/project/743/interface/api/930434

扫描接口：/api/mobile/order-ship-proof/scan-ship-proof-order

request

response

分三种情况，1.扫描不到订单；2.扫描到订单无历史留证记录；3扫描到订单有历史留证据记录；需要前端根据值是否为空来处理。

扫描不到订单的错误码同扫描查单的，前端根据错误码调整一下文案

![RHJbdS2s3oDp.png](images/RHJbdS2s3oDp.png)

#### 2.订单发货留证保存接口（支持更新）

yapi:http://dapi.meiyunji.net/project/743/interface/api/930429

保存发货留证数据：/api/mobile/order-ship-proof/save-ship-proof

request

response

错误码同扫描发货的，前端根据错误码调整一下文案（当statusCode=2时前端要取shipFailMessage字段进行文案拼接）

![Rj8Kd0UkjooN.png](images/Rj8Kd0UkjooN.png)

#### 3.查询用户维度发货留证的订单记录

分页查询发货留证记录：/api/mobile/order-ship-proof/page-query-ship-proof

yapi:http://dapi.meiyunji.net/project/743/interface/api/930433

1.这里的查询范围是这个用户有权限的所有店铺的数据；

2.前端需要实现滑动屏幕分页；

3.按照发货人检索，是如何检索的；

此处扫描订单号要支持up订单号（up单号的检索可以参考以up开头进行匹配）

request，每页条数不能大于50

拍照时间必选

response

发货时间、拍照时间，数据库中存的是utc时间，接口返回时需要转换为用户时区时间

#### 4.查询、保存发货留证设置页数据

保存、更新配置接口：/api/mobile/order-ship-proof/save-config

yapi:http://dapi.meiyunji.net/project/743/interface/api/930426

request

查询配置接口：/api/mobile/order-ship-proof/query-config

yapi:http://dapi.meiyunji.net/project/743/interface/api/930422

request:无，直接从上下文拿uid、pid

response:

#### 5.查询、保存发货留证常用备注数据

保存更新常用备注接口：/api/mobile/order-ship-proof/save-common-remark

yapi:http://dapi.meiyunji.net/project/743/interface/api/930428

查询常用备注接口：/api/mobile/order-ship-proof/query-common-remark

yapi:http://dapi.meiyunji.net/project/743/interface/api/930427

直接返回常用备注的list

#### 6.web端->订单日志->发货留证

（权益等级的处理还是后端处理）

/api/order-track/query-ship-proof

yapi:http://dapi.meiyunji.net/project/743/interface/api/930421

![GnyFdMK3ho3r.png](images/GnyFdMK3ho3r.png)

#### 7.移动端订单详情->新增发货留证查询

状态是每次点击保存并发货时当时的订单状态，时间点击保存并发货的最新时间

在已有接口上新增字段/api/mobile/order/detail

yapi:http://dapi.meiyunji.net/project/743/interface/api/928524

![IA4Ud4ndNo83.png](images/IA4Ud4ndNo83.png)

### 3.5 Kafka设计

无

### 3.6 Mysql设计

1.设置页发货留证用户配置存储（分库不分表，用puid去分库）

2.用户常用照片备注（分库不分表，数据按照27w个用户每人10条记录评估）

3.发货留证订单维度的记录数据（分库分表）

### 3.7 数据清洗

1.定时job清理t_order_ship_proof表，proof_update_time留证更新时间90日以外的数据（时间可配置，job先不开，上线后）；

2.删除店铺时要联动删除t_order_ship_proof、t_order_ship_proof_media表对应的数据；

### 3.8 Redis设计

无

## 四、预期风险

<描述技术方案的风险点及预案，如果没有可以忽略>

## 五、部署方案

### 5.1 上线方案

<补充上线方案链接，>

### 5.2 降级方案

<说明上线后出现问题或者故障的回滚方案，比如回滚代码、关闭开关等等>

### 5.3 灰度方案

<说明上线的灰度方案，比如平台、用户等等>

PS：适用范围，A、S级需求必须有，B+灵活把控

