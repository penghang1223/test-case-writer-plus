# 一、需求背景

Shopify，Nuvemshop 独立站，兼容线下上门自提业务，一般这种支付方式是货到付款，即买家到店取货，再付款；但卖家是需要提前备货，需正常处理订单

这部分订单付款状态 = Unpaid , UpSeller 状态 = 未付款，这类订单卖家在UpSeller 无法处理也无法扣减库存；

| 1、反馈人：黄前峰2、用户账号：1613603、站点：4、平台：5、店铺/公司：6、订单号/单据号/发票key：UP4XJG0131887、问题描述：161360=AR  TN Nuvenshop 货到付款的订单无法在我系统扣库存。原因是单子会一直卡在未付款，到了收货后单子就已完成了。用户目前这种单子要手动扣库存。手工单还扣他订单额度，怪亏的，也会导致其他销量数据不准我就没建议他搞手工单了。 |
1、反馈人：黄前峰

2、用户账号：161360

3、站点：

4、平台：

5、店铺/公司：

6、订单号/单据号/发票key：UP4XJG013188

7、问题描述：161360=AR  TN Nuvenshop 货到付款的订单无法在我系统扣库存。原因是单子会一直卡在未付款，到了收货后单子就已完成了。

用户目前这种单子要手动扣库存。手工单还扣他订单额度，怪亏的，也会导致其他销量数据不准我就没建议他搞手工单了。

![D07Ldpw71oWN.png](images/D07Ldpw71oWN.png)

# 二、功能概述

Shopify, Nuvemshop 订单货到付款订单，进入UpSeller 正常处理流程

名词解释：

COD：Cash on Delivery，货到付款

# 三、需求描述

Nuvemshop

1、新增货到付款标识：通过gateway = offline; 列表页正常回显

2、同步订单，若payment_status = pending / authorized,  且 gateway = offline， 对应UpSeller 【To Ship】；

若BR店铺，开票范围为【全部订单】开票，即进入【Pending Invoice】

![FAAQdLuIqoDJ.png](images/FAAQdLuIqoDJ.png)

Shopify -POS订单

1、新增POS标签：sourceName = pos

2、通过displayFinancialStatus = Pending , sourceName = pos; 对应UpSeller 【To Ship】；若BR店铺，开票范围为【全部订单】开票，即进入【Pending Invoice】

![N923dGSseoc0.png](images/N923dGSseoc0.png)

![AXAwd0mwSoQb.png](images/AXAwd0mwSoQb.png)

