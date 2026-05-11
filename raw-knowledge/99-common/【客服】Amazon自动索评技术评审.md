⽂档作者：陈永逵

评审时间：2024-01-12

参与评审：陈永逵

---

## 1. 需求概述

2024年产品迭代计划，既对接Amazon订单、产品后，开始对接Amazon客服。自动索评作为Amazon客服模块对接的第一个功能，复杂度较低低，可以快速在1月上线并作为噱头来进行推广吸引用户

#### 1.2 需求⽂档

https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007261

#### 1.3 TAPD链接

https://www.tapd.cn/66310825/prong/stories/view/1166310825001041334?qy_private_corpid=

#### 1.4 影响范围

客服

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app、定时任务xxl-job

第三⽅：Amazon

#### 2.2 架构图/流程图/思维导图等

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

| GET /solicitations/v1/orders/{amazonOrderId} | https://developer-docs.amazon.com/sp-api/docs/solicitations-api-v1-reference | POST /solicitations/v1/orders/{amazonOrderId}/solicitations/productReviewAndSellerFeedback | https://developer-docs.amazon.com/sp-api/docs/solicitations-api-v1-reference |
GET /solicitations/v1/orders/{amazonOrderId}

https://developer-docs.amazon.com/sp-api/docs/solicitations-api-v1-reference

POST /solicitations/v1/orders/{amazonOrderId}/solicitations/productReviewAndSellerFeedback

https://developer-docs.amazon.com/sp-api/docs/solicitations-api-v1-reference

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

1.定时自动索评

## 5. 开发周期

#### 5.1 ⼈⼒和排期

| 职位 | 负责⼈ | 时间 | 产品 | 殷瑞 |  | 后端 | 陈永逵 |  | 前端 | 徐超杰 |  | 测试 | 温宝权 |  | 上线 | 温宝权 |  |
职位

负责⼈

时间

产品

殷瑞

后端

陈永逵

前端

徐超杰

测试

温宝权

上线

温宝权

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

