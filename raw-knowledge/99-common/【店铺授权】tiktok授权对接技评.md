⽂档作者：曾嘉梁

评审时间：2024-11-15

参与评审：曾嘉梁

---

## 1. 需求概述

1. 对接tiktok平台卖家店铺授权
1. 对接刷新token接口
1. 存储店铺关键信息
#### 1.2 需求⽂档

https://www.tapd.cn/66310825/prong/stories/view/1166310825001048492?qy_private_corpid=

#### 1.4 影响范围

1、设置-店铺授权-tiktok。

2、t_shop表有字段新增。

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

Tiktok授权方式：

![FncLdfNyfocE.png](images/FncLdfNyfocE.png)

tiktok授权交互图：

![GPbPdz4BuoeD.png](images/GPbPdz4BuoeD.png)

![WrdnduREmonx.png](images/WrdnduREmonx.png)

![DmHtdhONioUk.png](images/DmHtdhONioUk.png)

获取店铺详情接口：

id：平台店铺id

name：平台店铺名

region：店铺所属站点

seller_type：卖家类型（LOCAL：本地卖家、CROSS_BORDER：跨境卖家）

（注：本地卖家与跨界卖家部分使用不同的接口）

cipher：店铺密码永久不变，大多数接口调用都需要该参数

疑问：

1、一个shein账号只能有一个本地店铺吗？

2、cipher需要入库存储，是否需要新增字段？本地有无可用字段进行存储？

3、根据token可获取多个店铺详细信息，如何确认哪个是我们授权的店铺？

#### 2.3 数据库ER图

## 2.4 数据库表设计

[嵌入表格]

#### 2.5 性能评估

预估对线上负载和性能的影响?

无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1、tiktok授权回调接口。

2、应用市场授权认证接口。

#### 3.2 内部服务接⼝

tiktok jar包:

1、通过授权码auth_code获取token接口。

2、刷新token接口。

3、获取店铺信息详情接口。

#### 3.3 第三⽅接⼝

1、titok sdk

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

无

#### 4.3 定时任务

无

## 5. 开发周期

#### 5.1 ⼈⼒和排期

开发时间：2024-11-22~2024-11-26

测试时间：2024-11-26~2024-11-28

上线时间：2024-11-28

[嵌入表格]

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

1、t_shop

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

