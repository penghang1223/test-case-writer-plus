⽂档作者：康谱华

评审时间：2024-04-28

参与评审：康谱华

---

## 1. 需求概述

1. 增加Kwai产品搬家入口，搬家列表页，
1. 支持单个和批量搬家
1. 支持整店搬家
1. 搬家记录
#### 1.2 需求⽂档

https://www.tapd.cn/66310825/prong/stories/view/1166310825001042926

#### 1.4 影响范围

kwai列表页

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

![NNeydpkzuoc0.png](images/NNeydpkzuoc0.png)

![Zm3Jdqs5LoDs.png](images/Zm3Jdqs5LoDs.png)

#### 2.3 数据库ER图

#### 2.4 字段处理

| 字段 | 说明 | 处理方式 | item_id | 平台产品id | 清空 | category_id | 分类id | 同站点保留，其他情况有配对关系给值，无清空 | is_relation | 配对状态 | 同站点保留，其他情况有配对关系给值2，无给值0 | state | 产品主状态 | 给值草稿箱 | product_status | 产品在线状态 | 清空 | audit_status | 审核状态 | 清空 | platform_active_status | 平台产品状态 | 清空 | logistics_type | 物流类型 | 清空 | express_fee_type | 运费类型 | 默认给值3，不免运费 | detail_url | 前台跳转地址 | 清空 | platform_audit_detail | 平台审核原因 | 清空 |
字段

说明

处理方式

item_id

平台产品id

清空

category_id

分类id

同站点保留，其他情况有配对关系给值，无清空

is_relation

配对状态

同站点保留，其他情况有配对关系给值2，无给值0

state

产品主状态

给值草稿箱

product_status

产品在线状态

清空

audit_status

审核状态

清空

platform_active_status

平台产品状态

清空

logistics_type

物流类型

清空

express_fee_type

运费类型

默认给值3，不免运费

detail_url

前台跳转地址

清空

platform_audit_detail

平台审核原因

清空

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

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

搬家时间默认给值更新时间

#### 4.3 定时任务

无

## 5. 开发周期

#### 5.1 ⼈⼒和排期

| 职位 | 负责⼈ | 时间 | 产品 | 黄承武;殷瑞; |  | 后端 | 康谱华 |  | 前端 | 洪杰 |  | 测试 | 张超 |  | 上线 | 张超 |  |
职位

负责⼈

时间

产品

黄承武;殷瑞;

后端

康谱华

前端

洪杰

测试

张超

上线

张超

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

 字段已存在，无需添加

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

