⽂档作者：曾嘉梁

评审时间：2024-10-14

参与评审：曾嘉梁

---

## 1. 需求概述

1. 新增手动同步，按店铺维度同步支持价格建议的产品；
1. 单个/勾选同步，新增同步自动调价状态逻辑；
1. 列表页支持筛选价格建议 / 自动调价不同状态的产品；
1. 手动获取产品的价格建议，并展出接口返回的对应结果；
1. 支持查看30天内自动调价的历史记录 新增支持设置产品的自动调价，以及查看自动调价的历史记录；
#### 1.2 需求⽂档

https://www.tapd.cn/66310825/prong/stories/view/1166310825001046624?qy_private_corpid= 

#### 1.4 影响范围

1、mercado在线列表、mercado在线列表-编辑价格2、catalog在线列表、catalog在线列表-编辑价格

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

同步逻辑-自动调价状态同步

![XzC3dHwHKoAP.png](images/XzC3dHwHKoAP.png)

同步店铺下支持价格建议的产品

![GQEJdigFpo7S.png](images/GQEJdigFpo7S.png)

#### 2.3 数据库ER图

#### 2.4 数据库表设计

| 表名 | 新增字段 | 数据结构 | 描述 | t_mercado_product | price_suggestiont_status | smallint | 价格建议：0-不支持 1-支持 | t_mercado_product | auto_price_adjustment_status | smallint | 自动调价状态：0-不支持 1-未开启 2-进行中 3-已暂停 | t_mercado_product | adjustment_max_price | double | 自动调价设置的最高价格 | t_mercado_product | adjustment_min_price | double | 自动调价设置的最低价格 | t_mercado_product | adjustment_err_message | double | 自动调价错误信息 |
表名

新增字段

数据结构

描述

t_mercado_product

price_suggestiont_status

smallint

价格建议：0-不支持 1-支持

t_mercado_product

auto_price_adjustment_status

smallint

自动调价状态：0-不支持 1-未开启 2-进行中 3-已暂停

t_mercado_product

adjustment_max_price

double

自动调价设置的最高价格

t_mercado_product

adjustment_min_price

double

自动调价设置的最低价格

t_mercado_product

adjustment_err_message

double

自动调价错误信息

#### 2.5 性能评估

预估对线上负载和性能的影响?

无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1、同步店铺下支持价格建议的产品。

2、获取价格建议详情。

3、单个/勾选同步，新增自动调价资格接口。

4、增、删、改、查产品自动调价。

5、自动调价历史记录

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

1、mercadoAPI

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

无

#### 4.3 定时任务

无

## 5. 开发周期

#### 5.1 ⼈⼒和排期

开发时间：2024-10-15~2024-10-18

测试时间：2024-10-21

上线时间：2024-10-24

| 职位 | 负责⼈ | 时间 | 产品 | 黄承武 |  | 后端 | 曾嘉梁 |  | 前端 | 田洪杰 |  | 测试 | 方良果 |  | 上线 | 方良果 |  |
职位

负责⼈

时间

产品

黄承武

后端

曾嘉梁

前端

田洪杰

测试

方良果

上线

方良果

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

