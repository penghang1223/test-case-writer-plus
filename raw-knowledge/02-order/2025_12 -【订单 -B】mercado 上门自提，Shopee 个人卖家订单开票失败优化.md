# 一、需求背景

1、反馈人：王鑫淼 小智小群

2、用户账号：59747

3、站点：

4、平台：ml

5、店铺/公司：

6、订单号/单据号/发票key：UP1TB3081375

7、问题描述：ml后台有cpf，同步不到，无法开票，麻烦看一下

![RLNgdjjyuoMk.png](images/RLNgdjjyuoMk.png)

![WTdYd1hvfozL.png](images/WTdYd1hvfozL.png)

问题1：上门自提的订单，接口不会返回买家税号 和 买家地址信息，而开票必传；

目前订单若用户设置按全部订单开票，订单会走待开票流程，但是因无法开票导致订单不能正常处理；

1、反馈人：曹成龙

2、用户账号： 137326

3、站点： BR

4、平台：  虾皮

5、店铺：          

6、产品ID/订单号/单据号：UP463E050279 UP463E050273

7、问题描述：卖家是CPF个人，订单不需要开票，Shopee 平台为保护买家信息返回 买家税号 和 收件人地址 加密；这种数据无法开票；

![CYQndE4r0oc0.png](images/CYQndE4r0oc0.png)

![Ml8bdA7RBoCX.png](images/Ml8bdA7RBoCX.png)

预期目标

1、Mercado 上门自提订单，跳过开票流程;

2、Shopee 物流名称含“CPF” ，跳过开票流程;

保障订单正常处理，减少不必要用户咨询；

# 二、需求概述

订单进入【待开票】路径1：订单同步

判断订单是否需要开票，目前规则:  开票范围：按全部订单开票 > 平台状态对应；

![MbywdnMBYonh.png](images/MbywdnMBYonh.png)

改动点：

1、若开票范围：按全部订单开票：

- 当平台订单状态映射到UP 待分配状态时，判断mercado 订单属于上门自提类型，订单分配状态 = 待发货；
- 当平台订单状态映射到UP 待分配状态时，判断Shopee 订单，物流名称如下， 订单分配状态 = 待发货；
比如Shopee Xpress CPF || Correios （已实现，补充物流）

1. 订单进入【待开票】路径2：
切换开票范围设置（从按平台开票 - 全部订单开票），影响【待安排】和【安排失败】状态 且 未开票的订单，是否移入【待开票】。

1、过滤 mercado 上门自提类型的订单

2、过滤 Shopee 物流名称含“CPF” 的订单

![WmpZdWCRyoqM.png](images/WmpZdWCRyoqM.png)

3、打回待开票，

1、过滤 mercado 上门自提类型的订单，报错 {[orderNumber]}: In-store pickup orders for MercadoLibre cannot be backed to [Pending Invoicing] because the platform does not provide buyer address data.

2、过滤 Shopee 物流名称含“CPF” 的订单，报错 {[orderNumber]}: these orders cannot be backed to [Pending Invoicing] status,  because for CPF sellers, the platform does not provide buyer address data.

![UK3KdfJBLoPQ.png](images/UK3KdfJBLoPQ.png)

文案翻译：

https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH85KKm62G1SwyH6gDgxi?scode=ABMAQQcHAAYnaZNQsyAAMA9AbzAH8&version=5.0.2.6008&platform=win&tab=BB08J2

![XoXgdjpljoat.png](images/XoXgdjpljoat.png)

