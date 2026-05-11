# 需求背景

![GEUHdnJHxo1u.png](images/GEUHdnJHxo1u.png)

问题1：Mercado 纠纷表当前逻辑，仅同步"related entities = return"时，才往客服模块的退货管理插入数据；

同时纠纷表未存储该字段【related entities】，而订单的退货管理表是每日定时同步一次，导致两边数据不一致；

问题2：mercado 退货审核接口平台变更，我们需对接

![MtD5dz0X4oMY.png](images/MtD5dz0X4oMY.png)

# 功能概述

1、纠纷表claim_type = return 取值逻辑更新；

2、Mercado 退货审核接口平台更新

接口地址：

https://developers.mercadolivre.com.br/pt_br/gerenciar-devolucoes

# 需求描述

1、纠纷表claim_type = return 取值逻辑更：

同步纠纷时，判断type = return 或 related entities = return ，二者条件满足其一，即纠纷表claim_type = Returns

![T0Kadz3p1owH.png](images/T0Kadz3p1owH.png)

![Y4pAdGTYNoMy.png](images/Y4pAdGTYNoMy.png)

2、Mercado 退货审核接口平台更新：

原逻辑：卖家收到退货后，审核货物是否送达（是，否）原来是2个接口，本次合并成1个接口

【【客服】Mercado 退货管理签收后支持审核货物是否送达】

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001046960

合并成1个接口：

![SbmudV389okD.png](images/SbmudV389okD.png)

![BXP5dV7Ejopl.png](images/BXP5dV7Ejopl.png)

