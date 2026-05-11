API文档地址：https://developer.walmart.com/glo  

# 一、通过Walmart API文档分析Walmart 业务流程和API接口过程

### 第一步：确定站点以及对应接口

- 不同站点业务会有差异，我们对接的市场有BR、MX、CO、AR、PE、CL，确定这些站点使用的接口是全球接口还是单独站点的接口
### 第二步：阅读Guide

- 把Guide通读一遍，整理出属于产品模块的信息。
示例：通过通读，我认为Advertising、Assortment Recommendations、Feed、Insight、Inventory、Item、Lag Time、ON-request Reports属于产品模块，需要重点阅读。

- 确定目标，二次阅读整理出业务逻辑以及涉及API。
示例：我当前目标是实现Walmart在线产品对接，用户可以在ERP平台进行同步Walmart产品，上下架、修改库存价格，首先需要理清楚Walmart产品业务架构，比如通过Item>Get my item details and insights>Setting up multiple variants of an item（见以下引用内容）可知，

- 1个产品有2个尺寸和6种颜色，一共有12个Item，这12个Item是相互独立的，通过variantGroupId把他们组合在一起。
- 若Walmart电商平台买家进入到买家端前端页面，默认展示的图片是由isPrimaryVariant 控制的，即主商品
- 变体组最多可以有3个属性。
Sellers can set up multiple variants of a single item using the variant parameters in the POST Bulk Item Setup and Maintenance by Product Type call. The variant group attributes defined in the POST Bulk Item Setup and Maintenance calls can be utilized to create new variant groups or update existing groups.

Each item in a variant group should be set up as a separate item. For example, a curtain set that comes in two sizes and six colors should have a total of 12 individual items (MPItems), and they can all be included in the same submission. Each item should include the same variant group ID and also include the relevant variant group information (for example, the attribute on which the variant is based).

Variant group attributes include:

- variantGroupId: Identifies all the items in a variant group. Different variant groups should have different variant group IDs.
- isPrimaryVariant: Defines the default item on the Walmart.com item page. This is usually the top-selling item or the item with the most inventory. Only one item in a variant group should be selected as the primary item.
- variantAttributeNames: Indicates which attributes vary within the group. Variant groups can vary by up to three attributes, such as size, color, and count per pack.
NOTE: Make sure that the selected variant attribute is also present in the Visibleattribute section. Submissions of variantAttributeNames which do not have the attribute present in the visible section will fail.
### 第三步：阅读API Reference

- 将API Reference通读一遍，整理出属于产品模块的API以及API作用说明，按Wamlmart API文档里分模块信息整理模版如下：
示例：通过通读，我认为Advertising、Assortment Recommendations Overview、Feed Management、Insights Management、Inventory Management、Item Mangement、Notifications Management、Price Management、Promotin Management等属于产品需要调用的API，那么我会将Advertising、Assortment Recommendations Overview相关API信息整理成不同的表格展示，表格信息如下：

| Item Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | Get Item Associations | 获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。 | Global | https://marketplace.walmartapis.com/v3/items/associations | https://developer.walmart.com/global-marketplace/reference/getitemassociations | Bulk Item Setup (Multiple) | 批量创建/更新接口 |  | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/itembulkuploads | All items | 同步商品列表 | Global | https://marketplace.walmartapis.com/v3/items | https://developer.walmart.com/global-marketplace/reference/getallitems | An item | 单个同步 | Global | https://marketplace.walmartapis.com/v3/items/{id} | https://developer.walmart.com/global-marketplace/reference/getanitem | Item Search | 获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。 | Global | https://marketplace.walmartapis.com/v3/items/walmart/search | https://developer.walmart.com/global-marketplace/reference/getsearchresult | Taxonomy | 获取分类 | US | https://marketplace.walmartapis.com/v3/items/taxonomy | https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2 | Get item count by groups | 获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码） | Global | https://marketplace.walmartapis.com/v3/items/groups/count | https://developer.walmart.com/global-marketplace/reference/getvariantcount | Get items count by status | 此API可检索按特定状态（如已发布或未发布）筛选的项目总数。 | Global | https://marketplace.walmartapis.com/v3/items/count | https://developer.walmart.com/global-marketplace/reference/getcountbystatus | Retire an item | 下架产品（永久性下架） | Global | https://marketplace.walmartapis.com/v3/items/{sku} | https://developer.walmart.com/global-marketplace/reference/retireanitem |
Item Managementi接口

接口作用说明

支持站点

API

Document url

Get Item Associations

获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。

Global

https://marketplace.walmartapis.com/v3/items/associations

https://developer.walmart.com/global-marketplace/reference/getitemassociations

Bulk Item Setup (Multiple)

批量创建/更新接口

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/itembulkuploads

All items

同步商品列表

Global

https://marketplace.walmartapis.com/v3/items

https://developer.walmart.com/global-marketplace/reference/getallitems

An item

单个同步

Global

https://marketplace.walmartapis.com/v3/items/{id}

https://developer.walmart.com/global-marketplace/reference/getanitem

Item Search

获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。

Global

https://marketplace.walmartapis.com/v3/items/walmart/search

https://developer.walmart.com/global-marketplace/reference/getsearchresult

Taxonomy

获取分类

US 

https://marketplace.walmartapis.com/v3/items/taxonomy

https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2

Get item count by groups

获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码）

Global

https://marketplace.walmartapis.com/v3/items/groups/count

https://developer.walmart.com/global-marketplace/reference/getvariantcount

Get items count by status

此API可检索按特定状态（如已发布或未发布）筛选的项目总数。

Global

https://marketplace.walmartapis.com/v3/items/count

https://developer.walmart.com/global-marketplace/reference/getcountbystatus

Retire an item

下架产品（永久性下架）

Global

https://marketplace.walmartapis.com/v3/items/{sku}

https://developer.walmart.com/global-marketplace/reference/retireanitem

| Inventory Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | Inventory | sku获取库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/getinventory | Update inventory | 更新库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem | Bulk Item Inventory Update | 批量更新库存 | Global | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/updatebulkinventory |
Inventory Managementi接口

接口作用说明

支持站点

API

Document url

Inventory

sku获取库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/getinventory

Update inventory

更新库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem

Bulk Item Inventory Update

批量更新库存

Global

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/updatebulkinventory

| Settings接口 | 接口作用说明 | 支持站点 | API | Document url | Get all fulfillment centers | 获取仓库信息 |  | https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes | https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters |
Settings接口

接口作用说明

支持站点

API

Document url

Get all fulfillment centers

获取仓库信息

https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes

https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters

- 确定目标，二次阅读整理出目标API相关信息，并指出为了实现目标，需要指出调用接口哪些接口，调用接口的先后关系、以及关联关系。
调用接口示例：通过阅读，目标是实现Walmart在线产品对接，用户可以在ERP平台进行同步Walmart产品，上下架、修改库存价格，需要调用的接口按以下表格形式展示出来。

| Item Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | 需要对接 | Get Item Associations | 获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。 | Global | https://marketplace.walmartapis.com/v3/items/associations | https://developer.walmart.com/global-marketplace/reference/getitemassociations | 否 | Bulk Item Setup (Multiple) | 批量创建/更新接口 |  | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/itembulkuploads | 否 | All items | 同步商品列表 | Global | https://marketplace.walmartapis.com/v3/items | https://developer.walmart.com/global-marketplace/reference/getallitems | 是 | An item | 单个同步 | Global | https://marketplace.walmartapis.com/v3/items/{id} | https://developer.walmart.com/global-marketplace/reference/getanitem | 是 | Item Search | 获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。 | Global | https://marketplace.walmartapis.com/v3/items/walmart/search | https://developer.walmart.com/global-marketplace/reference/getsearchresult | 否 | Taxonomy | 获取分类 | US | https://marketplace.walmartapis.com/v3/items/taxonomy | https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2 | 否 | Get item count by groups | 获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码） | Global | https://marketplace.walmartapis.com/v3/items/groups/count | https://developer.walmart.com/global-marketplace/reference/getvariantcount | 否 | Get items count by status | 此API可检索按特定状态（如已发布或未发布）筛选的项目总数。 | Global | https://marketplace.walmartapis.com/v3/items/count | https://developer.walmart.com/global-marketplace/reference/getcountbystatus | 否 | Retire an item | 下架产品（永久性下架） | Global | https://marketplace.walmartapis.com/v3/items/{sku} | https://developer.walmart.com/global-marketplace/reference/retireanitem | 是 |
Item Managementi接口

接口作用说明

支持站点

API

Document url

需要对接

Get Item Associations

获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。

Global

https://marketplace.walmartapis.com/v3/items/associations

https://developer.walmart.com/global-marketplace/reference/getitemassociations

否

Bulk Item Setup (Multiple)

批量创建/更新接口

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/itembulkuploads

否

All items

同步商品列表

Global

https://marketplace.walmartapis.com/v3/items

https://developer.walmart.com/global-marketplace/reference/getallitems

是

An item

单个同步

Global

https://marketplace.walmartapis.com/v3/items/{id}

https://developer.walmart.com/global-marketplace/reference/getanitem

是

Item Search

获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。

Global

https://marketplace.walmartapis.com/v3/items/walmart/search

https://developer.walmart.com/global-marketplace/reference/getsearchresult

否

Taxonomy

获取分类

US 

https://marketplace.walmartapis.com/v3/items/taxonomy

https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2

否

Get item count by groups

获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码）

Global

https://marketplace.walmartapis.com/v3/items/groups/count

https://developer.walmart.com/global-marketplace/reference/getvariantcount

否

Get items count by status

此API可检索按特定状态（如已发布或未发布）筛选的项目总数。

| Inventory Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | 需要对接 | Inventory | sku获取库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/getinventory | 是 | Update inventory | 更新库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem | 是 | Bulk Item Inventory Update | 批量更新库存 | Global | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/updatebulkinventory | 是 |
Inventory Managementi接口

接口作用说明

支持站点

API

Document url

需要对接

Inventory

sku获取库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/getinventory

是

Update inventory

更新库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem

是

Bulk Item Inventory Update

批量更新库存

Global

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/updatebulkinventory

是

| Settings接口 | 接口作用说明 | 支持站点 | API | Document url | 需要对接 | Get all fulfillment centers | 获取仓库信息 | US、MX、CL | https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes | https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters | 是 |
Settings接口

接口作用说明

支持站点

API

Document url

需要对接

Get all fulfillment centers

获取仓库信息

US、MX、CL

https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes

https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters

是

调用接口先后关联关系示例：

单个修改库存：

第一步：获取仓库信息，调用Get all fulfillment centers接口，响应shipNodeName和shipNode信息，存入数据表里。

第二步：获取仓库对应的库存信息，调用Inventory接口，响应shipNode  inputQty availToSellQty reservedQty信息，存入数据表里。

第三步：通过以上信息，可以将shipNodeName对应的  inputQty availToSellQty reservedQty 展示出来。

第四步：修改仓库对应的库存信息，调用Update inventory接口，传入inputQty字段进行修改。

# 二、Walmart API文档 产品模块 生成文档模版

1. Walmart产品业务架构
内容：

- 1个产品有2个尺寸和6种颜色，一共有12个Item，这12个Item是相互独立的，通过variantGroupId把他们组合在一起。
- 若Walmart电商平台买家进入到买家端前端页面，默认展示的图片是由isPrimaryVariant 控制的，即主商品
- 变体组最多可以有3个属性。
URL：https://developer.walmart.com/global-marketplace/docs/setting-up-multiple-variants-of-an-item

1. 产品模块相关接口
| Item Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | Get Item Associations | 获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。 | Global | https://marketplace.walmartapis.com/v3/items/associations | https://developer.walmart.com/global-marketplace/reference/getitemassociations | Bulk Item Setup (Multiple) | 批量创建/更新接口 |  | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/itembulkuploads | All items | 同步商品列表 | Global | https://marketplace.walmartapis.com/v3/items | https://developer.walmart.com/global-marketplace/reference/getallitems | An item | 单个同步 | Global | https://marketplace.walmartapis.com/v3/items/{id} | https://developer.walmart.com/global-marketplace/reference/getanitem | Item Search | 获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。 | Global | https://marketplace.walmartapis.com/v3/items/walmart/search | https://developer.walmart.com/global-marketplace/reference/getsearchresult | Taxonomy | 获取分类 | US | https://marketplace.walmartapis.com/v3/items/taxonomy | https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2 | Get item count by groups | 获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码） | Global | https://marketplace.walmartapis.com/v3/items/groups/count | https://developer.walmart.com/global-marketplace/reference/getvariantcount | Get items count by status | 此API可检索按特定状态（如已发布或未发布）筛选的项目总数。 | Global | https://marketplace.walmartapis.com/v3/items/count | https://developer.walmart.com/global-marketplace/reference/getcountbystatus | Retire an item | 下架产品（永久性下架） | Global | https://marketplace.walmartapis.com/v3/items/{sku} | https://developer.walmart.com/global-marketplace/reference/retireanitem |
Item Managementi接口

接口作用说明

支持站点

API

Document url

Get Item Associations

获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。

Global

https://marketplace.walmartapis.com/v3/items/associations

https://developer.walmart.com/global-marketplace/reference/getitemassociations

Bulk Item Setup (Multiple)

批量创建/更新接口

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/itembulkuploads

All items

同步商品列表

Global

https://marketplace.walmartapis.com/v3/items

https://developer.walmart.com/global-marketplace/reference/getallitems

An item

单个同步

Global

https://marketplace.walmartapis.com/v3/items/{id}

https://developer.walmart.com/global-marketplace/reference/getanitem

Item Search

获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。

Global

https://marketplace.walmartapis.com/v3/items/walmart/search

https://developer.walmart.com/global-marketplace/reference/getsearchresult

Taxonomy

获取分类

US 

https://marketplace.walmartapis.com/v3/items/taxonomy

https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2

Get item count by groups

获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码）

Global

https://marketplace.walmartapis.com/v3/items/groups/count

https://developer.walmart.com/global-marketplace/reference/getvariantcount

Get items count by status

此API可检索按特定状态（如已发布或未发布）筛选的项目总数。

Global

https://marketplace.walmartapis.com/v3/items/count

https://developer.walmart.com/global-marketplace/reference/getcountbystatus

Retire an item

下架产品（永久性下架）

Global

https://marketplace.walmartapis.com/v3/items/{sku}

https://developer.walmart.com/global-marketplace/reference/retireanitem

| Inventory Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | Inventory | sku获取库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/getinventory | Update inventory | 更新库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem | Bulk Item Inventory Update | 批量更新库存 | Global | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/updatebulkinventory |
Inventory Managementi接口

接口作用说明

支持站点

API

Document url

Inventory

sku获取库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/getinventory

Update inventory

更新库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem

Bulk Item Inventory Update

批量更新库存

Global

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/updatebulkinventory

| Settings接口 | 接口作用说明 | 支持站点 | API | Document url | Get all fulfillment centers | 获取仓库信息 |  | https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes | https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters |
Settings接口

接口作用说明

支持站点

API

Document url

Get all fulfillment centers

获取仓库信息

https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes

https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters

1. 完成目标需要涉及的接口以及关联关系
| Item Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | 需要对接 | Get Item Associations | 获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。 | Global | https://marketplace.walmartapis.com/v3/items/associations | https://developer.walmart.com/global-marketplace/reference/getitemassociations | 否 | Bulk Item Setup (Multiple) | 批量创建/更新接口 |  | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/itembulkuploads | 否 | All items | 同步商品列表 | Global | https://marketplace.walmartapis.com/v3/items | https://developer.walmart.com/global-marketplace/reference/getallitems | 是 | An item | 单个同步 | Global | https://marketplace.walmartapis.com/v3/items/{id} | https://developer.walmart.com/global-marketplace/reference/getanitem | 是 | Item Search | 获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。 | Global | https://marketplace.walmartapis.com/v3/items/walmart/search | https://developer.walmart.com/global-marketplace/reference/getsearchresult | 否 | Taxonomy | 获取分类 | US | https://marketplace.walmartapis.com/v3/items/taxonomy | https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2 | 否 | Get item count by groups | 获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码） | Global | https://marketplace.walmartapis.com/v3/items/groups/count | https://developer.walmart.com/global-marketplace/reference/getvariantcount | 否 | Get items count by status | 此API可检索按特定状态（如已发布或未发布）筛选的项目总数。 | Global | https://marketplace.walmartapis.com/v3/items/count | https://developer.walmart.com/global-marketplace/reference/getcountbystatus | 否 | Retire an item | 下架产品（永久性下架） | Global | https://marketplace.walmartapis.com/v3/items/{sku} | https://developer.walmart.com/global-marketplace/reference/retireanitem | 是 |
Item Managementi接口

接口作用说明

支持站点

API

Document url

需要对接

Get Item Associations

获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。

Global

https://marketplace.walmartapis.com/v3/items/associations

https://developer.walmart.com/global-marketplace/reference/getitemassociations

否

Bulk Item Setup (Multiple)

批量创建/更新接口

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/itembulkuploads

否

All items

同步商品列表

Global

https://marketplace.walmartapis.com/v3/items

https://developer.walmart.com/global-marketplace/reference/getallitems

是

An item

单个同步

Global

https://marketplace.walmartapis.com/v3/items/{id}

https://developer.walmart.com/global-marketplace/reference/getanitem

是

Item Search

获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。

Global

https://marketplace.walmartapis.com/v3/items/walmart/search

https://developer.walmart.com/global-marketplace/reference/getsearchresult

否

Taxonomy

获取分类

US 

https://marketplace.walmartapis.com/v3/items/taxonomy

https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2

否

Get item count by groups

获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码）

Global

https://marketplace.walmartapis.com/v3/items/groups/count

https://developer.walmart.com/global-marketplace/reference/getvariantcount

否

Get items count by status

此API可检索按特定状态（如已发布或未发布）筛选的项目总数。

| Inventory Managementi接口 | 接口作用说明 | 支持站点 | API | Document url | 需要对接 | Inventory | sku获取库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/getinventory | 是 | Update inventory | 更新库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem | 是 | Bulk Item Inventory Update | 批量更新库存 | Global | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/updatebulkinventory | 是 |
Inventory Managementi接口

接口作用说明

支持站点

API

Document url

需要对接

Inventory

sku获取库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/getinventory

是

Update inventory

更新库存

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem

是

Bulk Item Inventory Update

批量更新库存

Global

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/updatebulkinventory

是

| Settings接口 | 接口作用说明 | 支持站点 | API | Document url | 需要对接 | Get all fulfillment centers | 获取仓库信息 | US、MX、CL | https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes | https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters | 是 |
Settings接口

接口作用说明

支持站点

API

Document url

需要对接

Get all fulfillment centers

获取仓库信息

US、MX、CL

https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes

https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters

是

调用接口关系示例：

1. 单个修改库存：
第一步：获取仓库信息，调用Get all fulfillment centers接口，响应shipNodeName和shipNode信息，存入数据表里。

第二步：获取仓库对应的库存信息，调用Inventory接口，响应shipNode  inputQty availToSellQty reservedQty信息，存入数据表里。

第三步：通过以上信息，可以将shipNodeName对应的  inputQty availToSellQty reservedQty 展示出来。

第四步：修改仓库对应的库存信息，调用Update inventory接口，传入inputQty字段进行修改。

