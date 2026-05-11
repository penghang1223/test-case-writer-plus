⽂档作者：李永宝

评审时间：2024-12-23

参与评审：李永宝

---

## 1. 需求概述

Mercado Pack order 订单存续子订单，并支持子订单查询。

功能概述:

1. 近期订单、订单处理列、历史订单、Mercado Full、导出新增子订单查询
1. mercado 同步订单，存储子订单
#### 1.2 需求⽂档

https://www.tapd.cn/66310825/prong/stories/view/1166310825001049428

#### 1.3 TAPD链接

https://www.tapd.cn/66310825/prong/stories/view/1166310825001049428

#### 1.4 影响范围

1、近期订单、订单处理列；2、历史订单；3、Mercado Full；4、导出；5、同步订单

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot服务：app

#### 2.2 架构图/流程图/思维导图等

#### 2.3 数据库ER图

#### 2.4 数据库表设计

      SQL表现

#### 2.5 性能评估

预估对线上负载和性能的影响? 无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1、api/order/index、api/order-history/index、api/fulfillment-order/index 支持子订单查询，且三个接口返回参数新增 haveChild，是否存在子订单号 0：否 1：是

![GYf2dxVf9oS5.png](images/GYf2dxVf9oS5.png)

![ISQodcrY3okc.png](images/ISQodcrY3okc.png)

![ViGedikZ6oiL.png](images/ViGedikZ6oiL.png)

![IgVUdmbi2oCU.png](images/IgVUdmbi2oCU.png)

![Zc0EdyYHIo5W.png](images/Zc0EdyYHIo5W.png)

2、新增子订单查询接口

api/order/mercado-child-order POST

form-data:

orderId：列表里的Id

packId: 就是列表里的 orderId

![H0XedKnNPovc.png](images/H0XedKnNPovc.png)

![V7uPdizr1okP.png](images/V7uPdizr1okP.png)

![FDizdEqAHoHl.png](images/FDizdEqAHoHl.png)

3、同步订单 com/meiyunji/upseller/service/mercado/service/MercadoSyncService.java--processOrder

![Fk6JdlOhpoNa.png](images/Fk6JdlOhpoNa.png)

![FNicdElaPoLJ.png](images/FNicdElaPoLJ.png)

![Gnecd0b3YoSV.png](images/Gnecd0b3YoSV.png)

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

## 5. 开发周期

#### 5.1 ⼈⼒和排期

| 职位 | 负责⼈ | 时间 | 产品 | 张露 |  | 后端 | 李永宝 |  | 前端 | 邓全华 |  | 测试 | 李瑞华 |  | 上线 |  |  |
职位

负责⼈

时间

产品

张露

后端

李永宝

前端

邓全华

测试

李瑞华

上线

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

#### 6.2 权限配置

⽆

#### 6.3 上线服务和顺序

⽆

#### 6.4 定时任务

有

#### 6.5 执⾏脚本

无

## 7. 待办清单

无

