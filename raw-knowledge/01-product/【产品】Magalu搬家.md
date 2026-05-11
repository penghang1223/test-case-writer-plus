## 1. 需求概述

1. 增加Magalu产品搬家入口，搬家列表页，
1. 支持单个和批量搬家
1. 支持整店搬家
1. 搬家记录
#### 1.2 需求⽂档

【【产品】Magalu搬家】https://www.tapd.cn/66310825/prong/stories/view/1166310825001049335 

#### 1.4 影响范围

magalu列表页

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

![EiGUdwnOFokA.png](images/EiGUdwnOFokA.png)

#### 2.3 数据库ER图

#### 2.4 字段处理

t_magalu_product 

| 字段 | 说明 | 处理方式 | item_id | 平台产品id | 清空 | code | erp中的产品代码 | 清空 | state | 产品主状态 | 给值草稿箱 | product_status | 产品在线状态 | 清空 | publish_status | 发布状态 | 清空 | nbm_origin | nbm_origin | 同平台保留 | nbm_number | nbm_number | 同平台保留 | categories | 分类 | 清空 | warranty_time | 保修时间 | 同平台给值，不同平台清空 | attributes | 属性 | 同平台给值，magalu到其他平台清空，其他平台到magalu自定义属性 | marketplace_structures | 接口返回信息 | 清空 | err_msg | 报错信息 | 清空 | create_source | 创建来源 | 给值搬家 | publish_time | 发布时间 | 清空 |
字段

说明

处理方式

item_id

平台产品id

清空

code

erp中的产品代码

清空

state

产品主状态

给值草稿箱

product_status

产品在线状态

清空

publish_status

发布状态

清空

nbm_origin

nbm_origin

同平台保留

nbm_number

nbm_number

同平台保留

categories

分类

清空

warranty_time

保修时间

同平台给值，不同平台清空

attributes

属性

同平台给值，magalu到其他平台清空，其他平台到magalu自定义属性

marketplace_structures

接口返回信息

清空

err_msg

报错信息

清空

create_source

创建来源

给值搬家

publish_time

发布时间

清空

t_magalu_variation   

| 字段 | 说明 | 处理方式 | status | 变种状态 | 清空 | variant_sku | sku | 同平台店铺清空，其他照搬 | ean | ean | 其他平台到magalu判断8或13给值，搬到其他平台给值 | code_ncm | code_ncm | 同平台给值，不同平台清空 | code_nbm | code_nbm | 同平台给值，不同平台清空 | relation_state | 变种值配对状态0正常，1异常 | 根据实际变种主题配对状态给值 |
字段

说明

处理方式

status

变种状态

清空

variant_sku

sku

同平台店铺清空，其他照搬

ean

ean

其他平台到magalu判断8或13给值，搬到其他平台给值

code_ncm

code_ncm

同平台给值，不同平台清空

code_nbm

code_nbm

同平台给值，不同平台清空

relation_state

变种值配对状态0正常，1异常

根据实际变种主题配对状态给值

## 2.4 数据库表设计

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

UPDATE t_magalu_product SET move_time =update_time

#### 4.3 定时任务

无

## 5. 开发周期

#### 5.1 ⼈⼒和排期

| 职位 | 负责⼈ | 时间 | 产品 | 黄承武 |  | 后端 | 康谱华 |  | 前端 | 杨尘立 |  | 测试 | 方良果 |  | 上线 | 方良果 |  |
职位

负责⼈

时间

产品

黄承武

后端

康谱华

前端

杨尘立

测试

方良果

上线

方良果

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

