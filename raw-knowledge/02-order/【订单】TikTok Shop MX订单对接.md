### Shopify API 接口

1. 订单列表：# Get Order List  /order/202309/orders/search
     - page_size 默认20 可取1-100   因id最多50 默认50

     - 按照更新时间获取  update_time_ge

1. 订单详情：  # Get Order Detail  /order/202309/orders    按照 id 获取 ，最多50  
1. 获取揽收方式：  # Get Package Handover Time Slots          /fulfillment/202309/packages/{package_id}/handover_time_slots
1. 安排发货：  # Ship Package    /fulfillment/202309/packages/{package_id}/ship       
1. 批量安排:     # Batch Ship Packages   /fulfillment/202309/packages/ship   (待定)
1. 获取面单:      # Get Package Shipping Document   /fulfillment/202309/packages/{package_id}/shipping_documents
1. webhook：# Update Shop Webhook   /event/202309/webhooks    
### SDK

- 对接API接口
### Webhook

   未测试，按接口说明需订阅webhook才能调用Order Api，如果是就订阅ORDER_STATUS_CHANGE

- 在upseller-webhook-server项目中新增tiktok消息接收；
- 创建新表保存数据，如下；
- 新增定时任务处理推送消息；
### 店铺授权

已有，已上线

### SQL

### 订单流程

![RMx5ddIPCo8h.png](images/RMx5ddIPCo8h.png)

### 平台订单状态

![XrA4dA62conz.png](images/XrA4dA62conz.png)

### 新订单状态对应

| 平台状态 | UpSeller状态 | 备注 | UNPAID | 未付款 |  | ON_HOLD | 风控中 | US有，但MX待确定 | AWAITING_SHIPMENT | 待发货 |  | PARTIALLY_SHIPPING | 待揽收 |  | AWAITING_COLLECTION | 待揽收 |  | IN_TRANSIT | 已发货 |  | DELIVERED | 已完成 |  | COMPLETED | 已完成 |  | CANCELLED | 其他 |  |
平台状态

UpSeller状态

备注

UNPAID

未付款

ON_HOLD

风控中

US有，但MX待确定

AWAITING_SHIPMENT

待发货

PARTIALLY_SHIPPING

待揽收

AWAITING_COLLECTION

待揽收

IN_TRANSIT

已发货

DELIVERED

已完成

COMPLETED

已完成

CANCELLED

其他

### 数据统计

业绩概览、销售业绩、产品销量、客户分布  需要新增平台

额外影响点：

      流程影响 ： 三方仓推送、预约发货、移至已发货，手工订单复制、自动安排、分配规则

      库存影响 ：库存占用与释放、配对

      日志影响 :   同步订单、安排日志记录、获取面单日志

      其他影响 ：订单导出

