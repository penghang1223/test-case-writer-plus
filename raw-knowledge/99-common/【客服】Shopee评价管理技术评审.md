⽂档作者：陈永逵

评审时间：2023-01-03

参与评审：陈永逵

---

## 1. 需求概述

当前的自动回评功只能查看已触发自动回评的评价。无法满足用户，查看管理全部评价。跟具shopee客服迭代计划，增加评价列表，以便用户更全面的管理 shopee评价

#### 1.2 需求⽂档

https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007235

#### 1.3 TAPD链接

https://www.tapd.cn/66310825/prong/stories/view/1166310825001041017

#### 1.4 影响范围

客服-评价管理

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app、定时任务xxl-job

第三⽅：Shopee

#### 2.2 架构图/流程图/思维导图等

![NOPzdeb2ooMe.png](images/NOPzdeb2ooMe.png)

# 2.3 数据库ER图

![BDNWdFtGnoR5.png](images/BDNWdFtGnoR5.png)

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

| v2/product/get_comment | https://open.shopee.com/documents/v2/v2.product.get_comment?module=89&type=1 | v2/product/reply_comment | https://open.shopee.com/documents/v2/v2.product.reply_comment?module=89&type=1 |
v2/product/get_comment

https://open.shopee.com/documents/v2/v2.product.get_comment?module=89&type=1

v2/product/reply_comment

https://open.shopee.com/documents/v2/v2.product.reply_comment?module=89&type=1

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

1、新增数据库字段is_auto，默认值为1，历史数据统一按自动回复处理

#### 4.3 定时任务

1.定时同步评价列表

## 5. 开发周期

#### 5.1 ⼈⼒和排期     

| 职位 | 负责⼈ | 时间 | 产品 | 殷瑞 | 2023-01-03 | 后端 | 陈永逵 | 2023-01-03 | 前端 | 徐超杰 | 2023-01-03 | 测试 | 温宝权 | 2023-01-03 | 上线 | 温宝权 | 2023-01-03 |
职位

负责⼈

时间

产品

殷瑞

2023-01-03

后端

陈永逵

2023-01-03

前端

徐超杰

2023-01-03

测试

温宝权

2023-01-03

上线

温宝权

2023-01-03

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

t_shopee_reply_record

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

