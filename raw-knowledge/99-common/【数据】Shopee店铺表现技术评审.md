⽂档作者：陈永逵

评审时间：2024-01-19

参与评审：陈永逵

---

## 1. 需求概述

产品规划需求，功能作用主要是可实现多店铺的账号健康监控，观察店铺的整体运营表现，

帮助卖家提前发现店铺存在的风险并采取相应改进措施，以保障店铺的安全运营。

#### 1.2 需求⽂档

【数据】shopee店铺表现-Upseller-TAPD平台

#### 1.3 TAPD链接

https://www.tapd.cn/66310825/markdown_wikis/SHOW/?qy_private_corpid=#1166310825001007271

#### 1.4 影响范围

客服

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app、定时任务xxl-job

第三⽅：Shopee

#### 2.2 架构图/流程图/思维导图等

![GSHddv59Yo2N.png](images/GSHddv59Yo2N.png)

#### 2.3 数据库ER图

#### 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响? 

无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

无

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

接口1：店铺扣分，惩罚数据

https://open.shopee.com/documents/v2/v2.account_health.shop_penalty?module=103&type=1 

/api/v2/account_health/shop_penalty

接口2：店铺各维度表现数据

https://open.shopee.com/documents/v2/v2.account_health.shop_performance?module=103&type=1 /api/v2/account_health/shop_performance

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

1.定时同步店铺表现任务

## 5. 开发周期

#### 5.1 ⼈⼒和排期

| 职位 | 负责⼈ | 时间 | 产品 | 殷瑞 |  | 后端 | 陈永逵 |  | 前端 | 邓全华 |  | 测试 | 李赛辉 |  | 上线 | 李赛辉 |  |
职位

负责⼈

时间

产品

殷瑞

后端

陈永逵

前端

邓全华

测试

李赛辉

上线

李赛辉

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

