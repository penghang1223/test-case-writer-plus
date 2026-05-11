1.需求链接: https://www.tapd.cn/66310825/prong/stories/view/1166310825001050835

2.功能点:

- 同步订单信息
- 支持TEMU订单安排发货（三方物流模式处理）
- TEMU订单作为三方物流配置
- 列表详情页字段回显
- 销售报表统计 
- 其他影响点
- TEMU自定义面单（按照三方物流自定义面单处理）
### 订单流程

https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007975

### 拆包流程

![ILTEdr2hHopJ.png](images/ILTEdr2hHopJ.png)

### 平台订单状态

|  |  | Status | 枚举值 | PENDING | 1 | UN_SHIPPING | 2 | PARTIAL SHIPPED | 41 | PARTIAL RECEIPTED | 51 | SHIPPED | 4 | RECEIPTED | 5 | CANCELED | 3 |
Status

枚举值

PENDING

1

UN_SHIPPING

2

PARTIAL SHIPPED

41

PARTIAL RECEIPTED

51

SHIPPED

4

RECEIPTED

5

CANCELED

3

### 新订单状态对应

| ParentOrderStatus | orderStatus | UpSeller状态 | PENDING | - | 风控中 | UN_SHIPPING | - | 待发货 | PARTIAL SHIPPED | UN_SHIPPING | PO单下同packageSn子单合并，待发货 | SHIPPED | PO单下同packageSn子单合并，已发货 |  | PARTIAL RECEIPTED | UN_SHIPPING | PO单下同packageSn子单合并，待发货 | SHIPPED | PO单下同packageSn子单合并，已发货 |  | RECEIPTED | PO单下同packageSn子单合并，已完成 |  | SHIPPED | - | 已发货 | RECEIPTED | - | 已完成 | CANCELED | - | 其他 |
ParentOrderStatus

orderStatus

UpSeller状态

PENDING

-

风控中

UN_SHIPPING

-

待发货

PARTIAL SHIPPED

UN_SHIPPING

PO单下同packageSn子单合并，待发货

SHIPPED

PO单下同packageSn子单合并，已发货

PARTIAL RECEIPTED

UN_SHIPPING

PO单下同packageSn子单合并，待发货

SHIPPED

PO单下同packageSn子单合并，已发货

RECEIPTED

PO单下同packageSn子单合并，已完成

SHIPPED

-

已发货

RECEIPTED

-

已完成

CANCELED

-

其他

安排发货流程:

![UHobd8idtoS6.png](images/UHobd8idtoS6.png)

安排发货流程图:

https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007975

第三方物流映射

temu第三方物流表关系梳理

![CRFZdqB2XoXA.png](images/CRFZdqB2XoXA.png)

![VgOHdZE3woQZ.png](images/VgOHdZE3woQZ.png)

### Temu API 接口

| 功能 | 接口 | 备注 | 查询支持的物流商并获取预估运费 | bg.logistics.shippingservices.get | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=faf297e439f841009d417aabe52b7999 | 安排发货 | bg.logistics.shipment.create | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=0af17643465346f9b72bd7478b2a8254 | 获取面单 | bg.logistics.shipment.document.get | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=f7190502aaf2433d94877589beefa31f | 订单列表查询 | bg.order.list.get | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=b10222f251484d4ea40a5ed345040de8 | 订单详情 | bg.order.detail.get | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=db4c12ce0e4d49fa8138bc7d4bcf56a3 | 订单地址查询 | bg.order.shippinginfo.get | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=5b330e64d4dd422b9a5cb6fe38971306 | 订单金额查询 | bg.order.amount.query | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=ba20da993f7d4605909dd49a5c186c21 | 物流公司查询 | bg.logistics.companies.get | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=2b0c4fc8bf2b4a74969df538f4dadb88 | 产品单价查询 | bg.local.goods.sku.list.price.query | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=94c62a5e74ee427cb114609026aad12d | 包裹查询（获取运单号） | bg.logistics.shipment.result.get | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=122ba56121114e4ba72292fafe0ff509 | Webhook | bg.tmc.message.update | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=6e5817f037534093ba2dd91399aeff46 |
功能

接口

备注

查询支持的物流商并获取预估运费

bg.logistics.shippingservices.get

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=faf297e439f841009d417aabe52b7999

安排发货

bg.logistics.shipment.create

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=0af17643465346f9b72bd7478b2a8254

获取面单

bg.logistics.shipment.document.get

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=f7190502aaf2433d94877589beefa31f

订单列表查询

bg.order.list.get

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=b10222f251484d4ea40a5ed345040de8

订单详情

bg.order.detail.get

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=db4c12ce0e4d49fa8138bc7d4bcf56a3

订单地址查询

bg.order.shippinginfo.get

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=5b330e64d4dd422b9a5cb6fe38971306

订单金额查询

bg.order.amount.query

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=ba20da993f7d4605909dd49a5c186c21

物流公司查询

bg.logistics.companies.get

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=2b0c4fc8bf2b4a74969df538f4dadb88

产品单价查询

bg.local.goods.sku.list.price.query

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=94c62a5e74ee427cb114609026aad12d

包裹查询（获取运单号）

bg.logistics.shipment.result.get

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=122ba56121114e4ba72292fafe0ff509

Webhook

bg.tmc.message.update

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=6e5817f037534093ba2dd91399aeff46

### SDK

少数接口没有，要新增

- bg.order.amount.query:订单金额查询
- bg.local.goods.sku.list.price.query:产品单价查询
### Webhook

- 在upseller-webhook-server项目中新增temu消息接收；
- 创建新表保存数据，如下；
- 新增定时任务处理推送消息；
### SQL

temu订单表

订单地址表

![DMuPdznB9oRV.png](images/DMuPdznB9oRV.png)

加密问题？

### 数据统计

业绩概览、销售业绩、产品销量、客户分布  需要新增平台

### 三方物流安排发货流程改造

![K1DPdLbScoBE.png](images/K1DPdLbScoBE.png)

先将订单置为安排中，后续再对三方物流的订单进行验证处理，通过验证订单按照线上物流逻辑流转订单为获取单号中，调用三方物流接口 获取单号，成功后流转为申请面单中（需要关注三方物流的返回参数，在申请面单时是否能正常获取，若不能临时解决方案为在申请单号时同时获取面单）

重要问题：分仓规则的三方物流会不会对同步到待揽收的订单生效

额外影响点：

      流程影响 ： 三方仓推送、预约发货、移至已发货，手工订单复制、自动安排、分配规则

      库存影响 ：库存占用与释放、配对

      日志影响 :   同步订单、安排日志记录、获取面单日志

      其他影响 ：订单导出

