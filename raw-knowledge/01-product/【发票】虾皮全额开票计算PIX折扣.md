| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 边缘 |  |  |  | 2026-01-26 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

边缘

2026-01-26

# 一、项目背景

## 背景介绍

用户反馈虾皮订单使用pix支付会有折扣，我们的全额开票没有计算这部分

![DA6BdB1ACoSU.png](images/DA6BdB1ACoSU.png)

![DoJZdhz4ZoPS.png](images/DoJZdhz4ZoPS.png)

# 二、需求说明

## 平台优惠折扣增加pix优惠的金额

订单详情中：平台优惠折扣“discount_from_voucher_shopee”字段，按订单下所有产品平台优惠券折扣之和 展示。 调整计算方式为=订单所有产品平台优惠券折扣之和+ pix_discount

![B6bCdPHa2oxf.png](images/B6bCdPHa2oxf.png)

Pix 取值接口：/api/v2/payment/get_escrow_detail

取值： pix discount

![LHdOdwb4Zoi2.png](images/LHdOdwb4Zoi2.png)

## pix_discount扣减计算规则

pix_discount需要分摊到已有的item discount（产品维度）中；

pix_discount分摊计算使用价格分摊方法：（产品价格*数量）/所有产品总价*pix_discount；最后一个产品用减法

产品的vDesc的值增加pix_discount（分摊计算后）

例如：
产品A的vprod为10元*2，产品B的vprod为8*3元，pix_discount为3元，A的折扣为5元，B的折扣为3元

计算结果如下：

A分摊的pix_discount=10*2/44*3=1.36

A 折扣=5+1.36=6.36 （2位小数）  

B分摊的pix_discount=3-1.36=1.64

B折扣=3+1.64=4.64（2位小数）

如果有配对商品，则使用计算后的A折扣金额6.36和B折扣金额4.64进行折扣分摊的计算

## 历史数据的处理

历史数据的处理：上线后要跑虾皮平台近期订单所有待开票（子状态）以及待开票之前状态的“discount_from_voucher_shopee”字段的值，以及产品折扣值的计算。

# 三、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

是

统计需求

否

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限变更

否

店铺授权范围变更

否

撰写帮助文档

否

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

