需求链接：

### 一、项目概述

1. 背景与目标
- 业务背景：用户对于某一个订单流转状态存疑的场景，然而目前排查问题需要客服联系技术，技术查询后端日志，其排查问题链路之长，消耗时间之久，大大降低了客服及技术同学的工作效率。
- 目标：跟踪订单轨迹，提效。
### 二、需求分析

#### 2.1、定时任务梳理

1. 同步订单：OrderService#syncOrder
1. 自动开票（cron）：autoOpenInvoiceIssuingJob  
1. 自动开票（cron）：invoiceFailRetryJob
1. 执行开票中（cron）：checkInvoiceSuccessJob
1. 上传发票（cron）：checkInvoiceUploadingJob
1. 上传发票（cron）：checkSheinInvoiceUploadingJob
1. 上传发票（cron）：orderProcessFailRetryByErrorMsgJob
1. 自动安排（cron）：autoOpenArrangeShipmentJob
1. 自动安排（cron）：autoOpenArrangeShipmentShopeeJob
1. 获取单号（cron）：checkGettingJob
1. 获取面单（cron）：checkCreatingJob
1. 获取面单（cron）：checkSheinCreatingJob
1. 推送三方仓（cron）：checkPushingJob                   
1. 上传单号（cron）：uploadTplOrderTrackingNumberJob  
1. checkShippingJob 
#### 2.2、接口梳理 23接口

1. 同步订单：/api/order/sync-id    改14个地方，传操作人。
1. 同步订单：/api/order/sync   1处地方，14个位置。
1. 取消订单：/cancel-order，调用同步订单方法。
1. 店铺授权：/auth/shein/auth-redirect                                      
1. 配对商品：/api/sku-order/add-relation    3个地方。仅配对，库存占用成功/失败。
1. 更改配对：/api/sku-order/update-relation  3个地方。
1. 手动占用库存：/allocate-Stock
1. 修复订单配对状态：/update-order-allocated   OrderProcessUtil#processLockStockResult
1. 清除shein订单配对：/shein-order-sku-relation
1. 添加入库单 /api/warehouse-inout-list/add-in
1. 添加出库单：/api/warehouse-inout-list/add-out
1. 添加出库单 /api/mobile/warehouse-inout-list/add-out        1
1. 添加入库单 /api/mobile/warehouse-inout-list/add-in             1
1. 审批列表 /examine-list                                                     1
1. 审批列表 /batch-examine-list 异步返回                   1
1. 添加调拨入库单 /api/transfer/add-transfer                  1
1. 清除shein订单配对 /shein-order-sku-relation            1
1. 修复订单配对状态 /update-order-allocated                   1
1. 更换仓库：/api/sku-order/batch-update-warehouse  
1. 切换仓库 /api/sku-order/update-warehouse
1. 应用到待分配订单/应到新订单 /api/sku-order/use-to                         1
1. 分配物流/手动上传单号：/api/sku-order/update-logistics-channel  修改成功4处，失败1处。
1. 手动开票：/api/order/popup-invoice  
1. 手动开票：/api/order/issue-invoice
1. 手动上传发票：/api/order/batch-upload-invoice      1
1. 手动上传发票 xml
1. 安排发货：/api/order/arrange-shipment
1. 获取单号：/batch-tracking-number               1
1. 获取单号：/tracking-number                        1
1. 获取面单：/api/order/create-label                1
1. 打印面单：/api/print-label
1. 打印拣货单：/custom-list
1. 发货：/api/order/batch-to-pickup
1. 推送三方仓：/api/order/again-push                   1                
1. 撤回三方仓：/api/order/withdraw-push            1
1. 同步三方仓状态 
1. 撤回三方仓：/batch-withdraw-push  1
1. 上传单号：/api/order/tracking-no/batch-upload             待安排手动需要，待揽收的上传单号不需要。  
1. 标记发货：/api/order/shipped                              
1. 打回待开票：/api/order/back-issue
1. 搁置订单：/api/order/void-order
1. 还原订单 
1. 订单退货退款管理：/api/order-return/sync   调用了同步订单方法
1. webhook ：shopeeMsgJob，shopee消息处理，调用订单同步接口。
1. /confirm-split shein确认是否拆包            同步，2个地方。
1. mark-batch-to-pickup 批量移入待揽收     
1. /mark-print 标记拣货单打印       
1. /batch-update-logistics-channel   批量更新订单物流
1. /batch-print-pick 批量打印拣货单
1. /api/pick/list
1. /merge-print
1. /order-cancel 取消手工订单
1. /api/physical/add  添加手工订单
#### 2.3、订单状态梳理

[嵌入表格]

### 三、技术方案

bigseller方案设计如下：

1. 只针对同步订单这一个定时任务的状态变更，发送kafka。
1. 用户操作的，和不涉及到状态变更的，打印面单双写到数据库。
1. 其他定时任务，如推送三方仓不会记录。
![S44bdBE7Do0R.png](images/S44bdBE7Do0R.png)

我们的场景如下：

- 定时任务。如开票中，面单获取中。
- 用户手动操作导致状态变更。比如发货，配对。
- 用户手动操作没导致状态变更的，比如打印面单。
- 用户手动操作和定时任务共一块代码。比如同步订单。
- 对脚本触发修复的状态变更。
和bigseller相比，我们复杂很多

1. 很多定时任务需要记录状态。
1. 很多口子可以变更订单状态。
1. 用户操作的定时任务共存的，如果用户操作需要记录用户。
方案一：双写+kafka投递。

1. 针对定时任务，订单状态一旦变更发送kafka。
1. 用户手动操作的，双写。
1. 用户手动和定时任务共存的，改造service，通过传参区分手动还是定时，都统一发送kafka。
1. 提供消费者，处理订单变更数据。
1. 提供查询订单轨迹数据。
1. 每三个月归档一次数据。
缺点：耦合所有业务场景，改动大。需要找到所有平台的所有自动触发手动触发的入口。开发复杂，维护困难。就一个分配就有很多口子。累计统计超过10个接口，5个定时任务。同步订单每个平台就是一个入口。

优点：链路简单，出问题能简单定位问题。

方案二：利用腾讯云同步至 Kafka对投递消息处理。

1. 运维配置，将订单表变更投递到Ckafka。配置只关注几个状态数据的才推送消息。
1. 定时任务触发，kafka监听解决。
1. 用户手动操作的
1. 不涉及订单状态的，不涉及定时任务。如打印面单，拣货单。双写解决。
1. 涉及到了订单状态变更，不涉及到定时任务的。如安排发货。kafka监听解决。这里在额外记录一条用户操作记录。因为用户操作的需要记录下来，采用kafka监听无法感知到操作者。所以需要额外数据库存储一条数据。这就需要改交互显示了，产品定义下？
1. 涉及到和定时任务同一块代码的，更改订单状态的。订单状态通过kafka监听解决（这里无法区分自动还是手动），用户手动操作的记录一条操作日志。
   缺点：双写和kafka监听共存。用户操作和订单状态变更割裂，无法和方案一能够记录一条数据上。另外资费较高，目前我们有8个实例，引入kafka同步的话，一月需要8*179=1432（优惠后）。打听过是否可以监听td-sql这一个实例，因为是从库不行。

   优点：解耦，不在需要关注全部的入口，只需要关注用户手动的即可。后续有相关需求以及聚合表同步如货架位这种需求可以直接引入。

![LGq6dXY7FodO.png](images/LGq6dXY7FodO.png)

## 问题

1. 用户点击了同步订单，这个时候订单状态变更，判定为用户手动操作还是自动操作的？是否需要记录用户行为？不用管。
1. 用户反复打印面单，反复记录？反复记录。批量打印只记录成功，
1. 数据量评估，一天峰值400万。正向流程20个状态。平常有8000万日志，2048个库，平均每个库约384万数据，占据2GB空间，每个表每天3万条数据。是否减少流程，或者归档时间讨论下。
规格：https://cloud.tencent.com/document/product/571/18736#.E6.95.B0.E6.8D.AE.E8.BF.81.E7.A7.BB.E8.AE.A1.E8.B4.B9.E8.AF.A6.E6.83.85

sdk：https://cloud.tencent.com/document/product/571/101685

支持能力：https://cloud.tencent.com/document/product/571/104905

监控：https://cloud.tencent.com/document/product/571/105137

日均订单：300万，峰值400万。

同步订单数据量：暂时无法统计。

### 四、数据模型与接口设计

create table t_order_operate_xx_xx

(

    id                    bigint auto_increment comment '主键'      primary key,

    puid                  int                                      not null comment '商户uid',

    uid                   int                                      not null comment '操作人id',

    user_name             varchar(64)                              null comment '操作人',

    order_id              bigint                                   not null comment '订单id',

    shop_id               bigint                                   not null comment '店铺id',

    content_key           varchar(128)                             not null comment '操作内容多语言key',

    order_status          varchar(32)                              not null comment '订单状态',

    old_order_status      varchar(32)                              null comment '旧订单状态',

    platform_order_status varchar(32)                              null comment '平台订单状态',

    operate_type          tinyint(2)                               null comment '操作类型',

    operate_date          datetime(3)                              not null comment '时间',

    create_time           datetime(3) default CURRENT_TIMESTAMP(3) null comment '创建时间',

    update_time           datetime(3) default CURRENT_TIMESTAMP(3) null comment '更新时间',

    extra                 varchar(1024)                            null comment '额外信息'

)comment '订单操作日志表';

### 五、部署与运维方案

### 六、风险评估与应对

