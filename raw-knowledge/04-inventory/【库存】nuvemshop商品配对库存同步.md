## 1.需求文档

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001053799

## 2.技术方案

### 2.1 时序图

![B36KdMsNbokB.png](images/B36KdMsNbokB.png)

## 2.2 技术要点

### nuvemshop产品变种结构与配对关系

![OWVOdGabuohP.png](images/OWVOdGabuohP.png)

nuvemshop是多变种接口，变种表里面一定有数据。配对使用pid + vid +shopId + itemId

### nevemshop只支持在线产品，在线或者以下架的产品进行配对管理检测

### 2.3 核心接口梳理

配对检测、自动配对接口流程图

![OtYrdlcckoRs.png](images/OtYrdlcckoRs.png)

备注改造点：

- 查询产品映射新增nuvemshop-map结构查询
- 新增查询nuvemshop产品（单品和多变种查询）
- 新增产品和sku配对规则设置
配对异常检测

![YgdGdsdq9otX.png](images/YgdGdsdq9otX.png)

在线产品生成商品

![Q8itdWUIioIe.png](images/Q8itdWUIioIe.png)

库存同步联动队列生产

![YzqfdZQzQoIo.png](images/YzqfdZQzQoIo.png)

备注改造点：

- 查询配对与产品的关系结构，需要关注在线和下架以外的产品生产异常库存同步记录。
- 重点在于产品和商品配对关系
库存联动队列消费

![OvCyd8u5iop6.png](images/OvCyd8u5iop6.png)

- 需要对接平台接口，同步平台库存SDK对接
- 需要关注多仓对接同步规则 - nuvenmshop 使用默认仓库进行对接，总数，覆盖更新。
- 需要关注配对和产品关系结构。配对关系尤其重要
库存同步数量计算规则

![OotidK5UBoU3.png](images/OotidK5UBoU3.png)

### 2.4 改造涉及接口

[嵌入表格]

### 2.5 数据库设计

配对关系列表： t_sku_relation.platform_product_id, t_sku_relation.platform_variants_id

[嵌入表格]

