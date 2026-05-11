## 1. 需求概述

1. 认领
1. 列表页展示，搜索以及筛选
1. 产品数量展示
1. 在线产品数量展示
1. 复制新产品
1. 详情页
1. 编辑保存
1. 单个发布更新/批量发布
1. 单个/批量删除产品
1. 批量编辑价格
1. 批量编辑库存
1. 单个/批量上下架
1. 重新配对列表
1. 重新配对保存
1. Ai生成标题描述
#### 1.2 需求⽂档

【【产品】magalu刊登对接】https://www.tapd.cn/66310825/prong/stories/view/1166310825001044845

#### 1.4 影响范围

magalu同步产品，ai生成标题描述

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot服务：app

#### 2.2 架构图/流程图/思维导图等

【【产品】magalu刊登对接】

![TfMgdVrGgown.png](images/TfMgdVrGgown.png)

#### 2.3 数据库ER图

#### 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?

无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝     

| 接口描述 | url | 请求方式 | 请求参数 | 列表页，筛选和搜索 | /api/magalu/product/index | post | {"shopIds":"","shopId":null,"state":"draft","productState":"","searchType":null,"searchValue":"","sortName":0,"sortValue":0,"dateType":null,"startDate":"","endDate":"","minPrice":null,"maxPrice":null,"minSalePrice":null,"maxSalePrice":null,"minStock":null,"maxStock":null,"minVariationStock":null,"maxVariationStock":null,"stockStatus":null} | 在线产品数量 | /api/magalu/product/index | post | {"shopIds":"","shopId":null,"state":"draft","productState":"","searchType":null,"searchValue":"","sortName":0,"sortValue":0,"dateType":null,"startDate":"","endDate":"","minPrice":null,"maxPrice":null,"minSalePrice":null,"maxSalePrice":null,"minStock":null,"maxStock":null,"minVariationStock":null,"maxVariationStock":null,"stockStatus":null} | 主状态产品数量展示 | /api/magalu/get-product-count | post | 无 | 复现新产品 | /api/magalu/copy | post | {"id":"","shopCountVoList":[]} | 详情页 | /api/magalu/edit | get | id | 详情页编辑，保存，发布，更新 | /api/magalu/add | post | {"id":null,"shopId":null,"siteId":"","itemId":"","code":"","state":"","productStatus":"","brand":"","nbmOrigin":"","nbmNumber":"","title":"","description":"","mainImage":"","hasVariation":null,"currency":"","price":null,"maxPrice":null,"salePrice":null,"maxSalePrice":null,"quantity":null,"minVariationStock":null,"stockStatus":null,"categories":"","height":null,"width":null,"length":null,"weight":null,"warrantyTime":null,"attributes":"","marketplaceStructures":"","createTime":null,"updateTime":null,"idStr":"","variationList":[]} | 单个/批量发布 | /api/magalu/batch-publish | post | ids | 单个/批量删除产品 | /api/magalu/batch-delete | post | ids | 批量编辑价格 | /api/magalu/batch-price | post | {"type":null,"calculation":null,"value":null,"saleValue":null,"idList":[]} | 批量编辑库存 | /api/magalu/batch-stock | post | {"type":null,"calculation":null,"value":null,"idList":[]} | 单个/批量上下架 | /api/magalu/batch-stock | post | {"productIds":[],"productId":null,"flag":null} | 重新配对列表 | /api/magalu/get-variant-mapping | get | id | 重新配对保存 | /api/magalu/save-variant-mapping | post | {"productId":null,"variantTheme":{}} |
接口描述

url

请求方式

请求参数

列表页，筛选和搜索

/api/magalu/product/index

post

{"shopIds":"","shopId":null,"state":"draft","productState":"","searchType":null,"searchValue":"","sortName":0,"sortValue":0,"dateType":null,"startDate":"","endDate":"","minPrice":null,"maxPrice":null,"minSalePrice":null,"maxSalePrice":null,"minStock":null,"maxStock":null,"minVariationStock":null,"maxVariationStock":null,"stockStatus":null}

在线产品数量

/api/magalu/product/index

post

{"shopIds":"","shopId":null,"state":"draft","productState":"","searchType":null,"searchValue":"","sortName":0,"sortValue":0,"dateType":null,"startDate":"","endDate":"","minPrice":null,"maxPrice":null,"minSalePrice":null,"maxSalePrice":null,"minStock":null,"maxStock":null,"minVariationStock":null,"maxVariationStock":null,"stockStatus":null}

主状态产品数量展示

/api/magalu/get-product-count

post

无

复现新产品

/api/magalu/copy

post

{"id":"","shopCountVoList":[]}

详情页

/api/magalu/edit

get

id

详情页编辑，保存，发布，更新

/api/magalu/add

post

{"id":null,"shopId":null,"siteId":"","itemId":"","code":"","state":"","productStatus":"","brand":"","nbmOrigin":"","nbmNumber":"","title":"","description":"","mainImage":"","hasVariation":null,"currency":"","price":null,"maxPrice":null,"salePrice":null,"maxSalePrice":null,"quantity":null,"minVariationStock":null,"stockStatus":null,"categories":"","height":null,"width":null,"length":null,"weight":null,"warrantyTime":null,"attributes":"","marketplaceStructures":"","createTime":null,"updateTime":null,"idStr":"","variationList":[]}

单个/批量发布

/api/magalu/batch-publish

post

ids

单个/批量删除产品

/api/magalu/batch-delete

post

ids

批量编辑价格

/api/magalu/batch-price

post

{"type":null,"calculation":null,"value":null,"saleValue":null,"idList":[]}

批量编辑库存

/api/magalu/batch-stock

post

{"type":null,"calculation":null,"value":null,"idList":[]}

单个/批量上下架

/api/magalu/batch-stock

post

{"productIds":[],"productId":null,"flag":null}

重新配对列表

/api/magalu/get-variant-mapping

无

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

发布产品
Product POST /api/Product http://api.integracommerce.com.br/api/Product
更新产品
Product PUT /api/Product/ http://api.integracommerce.com.br/api/Product
发布Sku
Sku POST /api/Sku http://api.integracommerce.com.br/api/Sku
更新Sku
Sku PUT /api/Sku/{id} http://api.integracommerce.com.br/api/Sku
上下架
Product PUT /api/Product/ http://api.integracommerce.com.br/api/Product
Sku PUT /api/Sku/{id} http://api.integracommerce.com.br/api/Sku

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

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

t_magalu_product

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

