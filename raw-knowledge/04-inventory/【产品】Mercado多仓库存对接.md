## 1. 需求概述

1. 店铺授权时增加获取店铺tag， 同步多仓库信息
1. 列表页支持展示多仓库（草稿箱、发布失败、在线、catalog、批量编辑页），涉及库存展示的页面（促销-折扣价、活动列表、产品列表，问答...）
1. 创建编辑产品带多仓库
1. 批量编辑页， 批量操作，库存单个编辑支持多仓库
1. 采集、搬家、复制、适配
#### 1.2 需求⽂档

【【产品】多仓库库存对接】https://www.tapd.cn/66310825/prong/stories/view/1166310825001046524

#### 1.4 影响范围

## 2. 技术⽅案

1.再授权店铺后，同步店铺仓库信息

2.在同步产品时，根据是否开启多仓库，同步多仓库库存信息

3.发布更新时，根据店铺+产品是否开启多仓，发布/更新到多仓库信息

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot服务：app

#### 2.2 架构图/流程图/思维导图等

#### 2.3 数据库ER图

## 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1.接口api(仓库信息,创建产品加仓库，更新产品仓库，获取产品仓库)

2.店铺授权后 保存 tags ，同步店铺仓库信息

3.warehouse_management 时，物流不支持ME1，线下物流 ，列表页回显多仓标签

4.创建 回显仓库信息，发布产品带多仓库

5.在线更新，更新仓库信息

6.列表页更新库存，

7.搬家:同平台同站点：库存全部复制，

不同站点？？ 不同平台？？

8.复制：同平台同站点：库存全部复制，

不同站点？？

9.采集 ?

10.同步产品时，同步多仓库存，回显总数量，缺货标识

无

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

https://developers.mercadolibre.com.mx/es_ar/stock-multi-origen

| GET https://api.mercadolibre.com/users/$USER_ID |  | 店铺信息，判断是否支持管理多仓库 | GET https://api.mercadolibre.com/users/1008002397/stores/search?tags=stock_location |  | 店铺的仓库信息，network_node_id为仓库id。（不支持查看到默认仓库） | POST --'https://api.mercadolibre.com/items/multiwarehouse | https://developers.mercadolibre.com.mx/es_ar/stock-multi-origen | 创建产品，时增加传参，来设置库存 "stock_locations": [        {            "store_id": "0001",            "network_node_id": "MXP123451",            "quantity": 10        },        {             "store_id": "0002",            "network_node_id": "MXP571615",                  "quantity": 5        }    ] | PUT https://api.mercadolibre.com/user-products/$USER_PRODUCT_ID/stock/type/seller_warehouse |  | 新旧产品，设置库存，传UP_id | GET https://api.mercadolibre.com/user-products/$USER_PRODUCT_ID/stock |  | 拿该UP维度下的库存 |
GET https://api.mercadolibre.com/users/$USER_ID

店铺信息，判断是否支持管理多仓库

GET https://api.mercadolibre.com/users/1008002397/stores/search?tags=stock_location

店铺的仓库信息，network_node_id为仓库id。（不支持查看到默认仓库）

POST --'https://api.mercadolibre.com/items/multiwarehouse

https://developers.mercadolibre.com.mx/es_ar/stock-multi-origen

创建产品，时增加传参，来设置库存 "stock_locations": [        {            "store_id": "0001",            "network_node_id": "MXP123451",            "quantity": 10        },        {             "store_id": "0002",            "network_node_id": "MXP571615",                  "quantity": 5        }    ]

PUT https://api.mercadolibre.com/user-products/$USER_PRODUCT_ID/stock/type/seller_warehouse

新旧产品，设置库存，传UP_id

GET https://api.mercadolibre.com/user-products/$USER_PRODUCT_ID/stock

拿该UP维度下的库存

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

## 5. 开发周期

#### 5.1 ⼈⼒和排期

| 职位 | 负责⼈ | 时间 | 产品 | 殷瑞 |  | 后端 | 赵强 |  | 前端 | 田洪杰 |  | 测试 | 张超 |  | 上线 | 张超 |  |
职位

负责⼈

时间

产品

殷瑞

后端

赵强

前端

田洪杰

测试

张超

上线

张超

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

#### 6.2 权限配置

⽆

#### 6.3 上线服务和顺序

⽆

#### 6.4 定时任务

无

#### 6.5 执⾏脚本

无

## 7. 待办清单

无

