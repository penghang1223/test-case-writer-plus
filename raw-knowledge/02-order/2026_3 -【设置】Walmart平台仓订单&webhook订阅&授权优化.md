| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 何雨龙 |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2026-3-23 | 1.1 | 何雨龙 | 文强、志钢 | 瑞华 | 1、补充首次授权同步订单、产品逻辑2、本期暂不对接webhook | 2026-3-27 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

何雨龙

默认版本1.0，评审或开发过程中有修改，增加修改记录

2026-3-23

1.1

何雨龙

文强、志钢

瑞华

1、补充首次授权同步订单、产品逻辑

2、本期暂不对接webhook

2026-3-27

# 一、项目背景

## 背景介绍

Walmart授权需要添加平台仓订单开关，及下线智利站点授权入口，在店铺授权后对webhook进行统一订阅，本期针对这三个优化统一开展

## 竞品调研/平台调研

无

# 二、项目概述

## 功能概述

1、Walmart授权、设置页添加平台仓订单同步开关，默认开启

2、下线智利站点授权

3、授权后webhook订阅及订阅失败重试逻辑

4、新授权店铺需要同步订单、产品信息

# 三、需求说明

平台仓订单授权兼容：

#### 平台仓订单同步开关

![Ar2Bdvdt0o6E.png](images/Ar2Bdvdt0o6E.png)

![LOFVdp0uyoIe.png](images/LOFVdp0uyoIe.png)

![QpGcdPcvzobg.png](images/QpGcdPcvzobg.png)

1）仅在授权店铺弹窗（非重新授权弹窗）、设置弹窗，新增【平台仓订单同步】开关，默认开启

2）若店铺关闭了平台仓订单同步开关，则在列表页店铺下方展示提示【已关闭平台仓订单同步功能 了解更多>>】了解更多跳转至帮助文档（待上线前运营补充）

3）关闭开关，弹出二次确认弹窗，点击跳转帮助文档单同步开关，则在列表页店铺下方展示提示【已关闭平台仓订单同步功能 了解更多>>】了解更多跳转至帮助文档（待上线前运营补充）

![M93IdcXtco0P.png](images/M93IdcXtco0P.png)

4）当关闭平台仓订单同步功能时，对于平台仓订单不再储存或展示数据，重新开启开关不重跑数据

5）仅重新授权弹窗展示顶部提示banner

6）操作日志

[嵌入表格]

#### 授权去除智利站点

1、授权弹窗下拉选项中，仅保留mx站点选项，不再展示智利站点

#### webhook订阅 （本期暂不支持）

文档：

https://developer.walmart.com/global-marketplace/reference/geteventtypes

目前订单支持的所有事件：

[附件: eventType.txt]

当新店铺授权后，进行事件订阅，本期订单侧订阅的事件包括：

1、订单状态变更事件

 {

            "resourceName": "ORDER",

            "eventType": "ORDER_STATUS_UPDATE",

            "eventVersion": "V1",

            "description": "Event to get Order status updates for MCS Orders"

        },

2、新订单事件：

       {

            "resourceName": "ORDER",

            "eventType": "PO_CREATED",

            "eventVersion": "V1",

            "description": "Notification for new purchase order created"

        },

3、订单自动取消事件：

   {

            "resourceName": "ORDER",

            "eventType": "PO_LINE_AUTOCANCELLED",

            "eventVersion": "V1",

            "description": "Notification for purchase order line auto-cancelled"

        },

产品侧订阅所有webhook权限

（添加验证逻辑，报错重新授权，支持重新订阅，falabella逻辑）

若订阅接口报错，授权时toast提示【缺少部分权限，请重新授权】

#### 

#### 新店铺授权同步订单产品信息

对于首次授权到UpSeller的店铺，需要同步其在线产品的订单数据，触发首次同步机制。

订单：首次同步普通订单过去15天数据、同步平台仓订单过去15天数据

产品：同步所有产品数据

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

