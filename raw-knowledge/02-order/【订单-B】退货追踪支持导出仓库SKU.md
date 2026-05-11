## 一、系统概述

### 1.1 背景介绍

## 二、总体设计

#### 1.退货单产品数据匹配到配对的仓库SKU

复用现有工具类OrderReturnService.getOrderItemReturnRelation

获取仓库SKU流程：

step1:

使用订单号查t_order_return及关联的t_order_item_return表数据(获取退货单产品信息，一个退货单有多条退货单产品)

step2:

使用订单号查t_order_item_relation_snapshot表，获得原订单的配对关系（需要过滤出已配对的数据）

step3:

将step2中获取的t_order_item_relation_snapshot数据按照order_item_id字段分组进行遍历

step4：

在step3的遍历中根据order_item_id查询t_order_item/t_order_item_history(数据合并)

step5:

t_order_item拿到唯一key：product_id、variation_id(shein只有variation_id，非shein product_id+variation_id)，从而获取

key为唯一key，value为t_order_item_relation_snapshot表数据的map

step6:

使用step1得到的t_order_item_return product_id、variation_id匹配step5获得的map，从而获得退货单产品对应的仓库sku（sku、num字段）

#### 2.excel输出数据（和前端对接）

[画板/思维导图]

接口：/api/order-return/export

@前端 

1.heads（内部新增表头）、传addSkuHeadFlag=1，代表表头中包含本次需求需要增加的仓库sku表头

yapi:http://dapi.meiyunji.net/project/743/interface/api/920154

![F3CGd4a9ooVS.png](images/F3CGd4a9ooVS.png)

## 三、部署方案

### 3.1 上线方案

先部署后端=》再部署前端

