| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 张露 |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2026-1-26 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

张露

默认版本1.0，评审或开发过程中有修改，增加修改记录

2026-1-26

# 一、项目背景

## 背景介绍

配合巴西国际订单业务模式，由巴西本土发货到Shopee自营仓，再由Shopee发往拉美其它国家。

仅区分巴西本土订单 or  巴西国际订单

https://open.shopee.com/documents/v2/v2.order.get_order_detail?module=94&type=1

![JTU6dxdHOo1d.png](images/JTU6dxdHOo1d.png)

![MYvCdRd3Rokp.png](images/MYvCdRd3Rokp.png)

# 二、项目概述

## 功能概述

1、同步订单区分国际订单，国际订单由shopee开票，跳过【待开票】流程

2、筛选区分【国际订单】

文案翻译：https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH8ROZzSRGkSye48Rr2oo?scode=ABMAQQcHAAY2swFqO5AMgA5wb9ANA&tab=no0ld5

# 三、需求说明

1. 同步/更新订单，当is_international = ture, 即展示【国际】标识，当订单状态 = ready to ship, 且能从invoice pending 列表接口查出数据，都需要进入【待发货】状态；
![PciBdfSzXoiJ.png](images/PciBdfSzXoiJ.png)

1. 开票范围，从按平台开票 - 按全部订单开票，原逻辑：将待安排&安排失败订单 且未开票得Shopee 移回待开票，新增逻辑过滤Shopee【国际订单】
![GULUdbmzioFX.png](images/GULUdbmzioFX.png)

1. 安排失败指定报错“Pending invoice data, can not arrange shipment”，会自动移回待开票，过滤【国际订单】
1. 待安排，安排失败，申请单号失败，获取面单失败等状态，支持打回待开票，针对【国际订单】报错“shopee国际订单由Shopee开票，不支持打回【待开票】状态”
![NqBmdLeyNooZ.png](images/NqBmdLeyNooZ.png)

![VJIDdsvCuoK3.png](images/VJIDdsvCuoK3.png)

1. 高级筛选项，新增Shopee 订单类型，展开【全部，正常订单，国际订单】
![OScpdP0vYolV.png](images/OScpdP0vYolV.png)

1. 不处理历史数据
# 四、参考资料

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

否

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

