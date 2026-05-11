## 1.背景描述

背景描述：UP模型的产品对应多个ITEM在线产品，每个在线产品会配对1个商品，每个商品库存不一样，每次同步会导致UP产品库存不一致。
需求文档：https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001053559

## 2.产品配对模型改造

产品配对由ITEM配对商品，改为UP产品维度配对商品。

![UJIedv2T3occ.png](images/UJIedv2T3occ.png)

2个表新增1个字段, 4个字段存值修改

![BZMsdzUFzoNq.png](images/BZMsdzUFzoNq.png)

产品不同类型的存储设计不同

- 非UP单品产品的主表 t_mercado_product_fa_fb
- 多变种产品的主表 t_mercado_product_fa_fb, 明细表 t_mercado_variation_fa_fb
- UP产品的主表 t_mercado_user_product_fa_fb, 明细表 t_mercado_product_fa_fb
## 3.配对改造接口整理

[嵌入表格]

## 4.接口设计

### 处理存量数据任务脚本

新增接口 /api/crontab/handle-userproduct-map-data

1. 获取UP产品配对map记录
1. 根据user_product_id分组处理
根据列表中的map_status分别处理
- 包含已配对(1)的
- 无已配对(未配对或配对异常),删除(t_mercado_product_map_sku_fa_fb)所有明细
t_sku_relation判断并删除?
### 配对产品列表接口

1.现有逻辑分析

![UTeidNELVo4Z.png](images/UTeidNELVo4Z.png)

目前采用全量扫表的方式在内存进行分页方式(较为粗暴)

- 单品以产品维度展示数据(t_mercado_product_fa_fb维度)
- UP产品以item维度展示数据(和单品同样处理逻辑)
- 多变种以子变种维度展示数据(t_mercado_variation_fa_fb 维度)
- 全量t_mercado_product_fa_fb数据,根据has_variation字段针对单品和多变种分组处理
- 案例 [P1,P2,P3,P4,P5,P6,V1,V2,V3,V4,V5 ......], 在内存分页
入参修改

1. 改动点说明
- 单品分组列表中筛选 item_type=1 并以user_product_id分组,UP产品单独分组处理,ID值为user_product_id
- [P1,P2,P3,P4,P5,P6,V1,V2,V3,V4,V5 ......, U1,U2,U3]
- 根据U前缀标识,组装数据
3.根据User Product ID 筛选

![NZyMdGD7botA.png](images/NZyMdGD7botA.png)

匹配t_mercado_product_fa_fb.user_product_id 获取对应id列表

### 检测配对

/product-map-sku/map-detect

1.up产品配对重复检测，需要把重复的删除 com.meiyunji.upseller.service.product.map.service.ProductMapSkuService#syncDelete

2.需要根据产品的类型新写一个查询up产品信息的接口，且UP产品都是单品t_mercado_user_product 表结构

3.生成up产品配对映射需要新增一个根据UP的查询接口

com.meiyunji.upseller.service.product.map.service.ProductMapSkuService#syncAddProductInfo

![OMAodxGg1oNX.png](images/OMAodxGg1oNX.png)

### 订单同步配对

链路

com.meiyunji.upseller.service.mercado.service.MercadoSyncService#syncOrderId

com.meiyunji.upseller.service.warehouse.service.OrderItemRelationService#saveOrderItemRelation(com.meiyunji.upseller.service.order.entity.OrderItem, java.lang.Integer, java.lang.String, com.meiyunji.upseller.service.order.entity.UserConfig)

### 订单配对

/api/sku-order/use-to

t_order_item_fa_fb.product_id 记录的是 t_mercado_product_fa_fb.item_id,需要获取产品内容根据item_type判断处理

## 5.数据库设计

