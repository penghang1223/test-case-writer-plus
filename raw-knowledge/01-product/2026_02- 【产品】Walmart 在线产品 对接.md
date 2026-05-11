| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 宋新月 | 后端：陆朝基 |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2025-06-02 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

宋新月

后端：陆朝基

默认版本1.0，评审或开发过程中有修改，增加修改记录

2025-06-02

# 一、项目背景

## 背景介绍

为了实现拉新，吸引新用户注册或迁移到系统，扩大用户基数，因此对接Walmart平台在线产品。

## 平台调研

### Walmart API 接口

API文档地址：

https://developer.walmart.com/glo                bal-marketplace/reference/getanitem

范围：

同步在线产品、修改库存、修改价格（接口调不同，暂时不做）、下架

相关接口：

| 平台文档接口名称 | 接口说明 | 支持站点 | API | Document url | 本期是否支持 | Catalog Search |  | Global | https://marketplace.walmartapis.com/v3/items/catalog/search | https://developer.walmart.com/global-marketplace/reference/getcatalogsearch | 否 | Get Item Associations | 获取商品关联信息接口：检索商品SKU相关联的配送模板和配送中心信息。 | Global | https://marketplace.walmartapis.com/v3/items/associations | https://developer.walmart.com/global-marketplace/reference/getitemassociations | 否 | Bulk Item Setup (Multiple) | 批量创建/更新接口 |  | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/itembulkuploads | 否 | All items | 同步商品列表 | Global | https://marketplace.walmartapis.com/v3/items | https://developer.walmart.com/global-marketplace/reference/getallitems | 是 | An item | 单个同步 | Global | https://marketplace.walmartapis.com/v3/items/{id} | https://developer.walmart.com/global-marketplace/reference/getanitem | 是 | Item Search | 获取沃尔玛公开商品信息，目的帮助卖家进行市场调研。 | Global | https://marketplace.walmartapis.com/v3/items/walmart/search | https://developer.walmart.com/global-marketplace/reference/getsearchresult | 否 | Taxonomy | 获取分类 | US ❌️ | https://marketplace.walmartapis.com/v3/items/taxonomy | https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2 | 否 | Get item count by groups | 获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码） | Global | https://marketplace.walmartapis.com/v3/items/groups/count | https://developer.walmart.com/global-marketplace/reference/getvariantcount | 否 | Get items count by status | 此API可检索按特定状态（如已发布或未发布）筛选的项目总数。 | Global | https://marketplace.walmartapis.com/v3/items/count | https://developer.walmart.com/global-marketplace/reference/getcountbystatus | 否 | Retire an item | 下架产品（永久性下架） | Global | https://marketplace.walmartapis.com/v3/items/{sku} | https://developer.walmart.com/global-marketplace/reference/retireanitem | 是 | Update pricing for a single item | 单个更新价格 | MX、CL | https://marketplace.walmartapis.com/v3/price | https://developer.walmart.com/global-marketplace/reference/updateprice | 是 | Update bulk prices Multiple | 批量更新价格 | Global | https://marketplace.walmartapis.com/v3/feeds?feedType=PRICE_AND_PROMOTION | https://developer.walmart.com/global-marketplace/reference/priceandpromotionbulkuploads | 否 | Inventory | 获取库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/getinventory | 是 | Update inventory | 更新库存 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem | 是 | Bulk Item Inventory Update | 批量更新库存 | Global | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/updatebulkinventory | 否 |
平台文档接口名称

接口说明

支持站点

API

Document url

本期是否支持

Catalog Search

Global

https://marketplace.walmartapis.com/v3/items/catalog/search

https://developer.walmart.com/global-marketplace/reference/getcatalogsearch

否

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

US ❌️

https://marketplace.walmartapis.com/v3/items/taxonomy

https://developer.walmart.com/global-marketplace/reference/gettaxonomyresponse-2

否

Get item count by groups

获取变体数量，比如“1个男士纯棉T恤”这个变体组里，包含了 2个具体的商品SKU（例如：红色S码、红色M码）

需要确认：

1）产品的生命周期有：在售、已停售、已归档。下架产品接口文档说明是 永久性下架，无法判断商品会扭转到哪个生命周期，对接，参考下店小秘。

2）是否对接产品同步webhook？ 对接。

All items返回信息：

说明：

以变种维度存数据表里。

|  | 返回字段名 | 返回字段名说明 | 返回值 | ItemResponse |  |  |  |  | mart | 市场 | WALMART_US |  | sku |  | 30348_KFTest |  | condition | 产品状况：全新/二手 | New |  | availability | 产品的可用值 | 有库存（In_stock）无库存（Out_of_stock）预售（Preorder） |  | wpid | 产品ID | 0RCPILAXM0C1 |  | upc | 条形码（美国广泛使用） |  |  | gtin | 条形码 | 06932096330348 |  | productName | 产品标题 |  |  | shelf | 商品货架名称 |  |  | productType | 产品类型，比如婴儿背带 |  |  | price | 价格 | "currency": "USD", "amount": 9.99 |  | publishedStatus | 发布状态 | 已发布（PUBLISHED）准备发布（READY_TO_PUBLISH）进行中（IN_PROGRESS）未发布（UNPUBLISHED）暂存（STAGE）系统问题（SYSTEM_PROBLEM） |  | additionalAttributes | 附加属性，非销售属性，比如 材质、品牌等。 |  |  | unpublishedReasons | 未发布原因 |  |  | lifecycleStatus | 生命周期状态 | 活跃 ACTIVE已归档 ARCHIVED已下架 RETIRED |  | variantGroupId | 变种组id |  |  | isDuplicate | 产品列表中产品是否重复 |  |  | duplicateItemdetails | 重复详情记录 |  |
返回字段名

返回字段名说明

返回值

ItemResponse

mart

市场

WALMART_US

sku

30348_KFTest

condition

产品状况：全新/二手

New

availability

产品的可用值

1. 有库存（In_stock）
1. 无库存（Out_of_stock）
1. 预售（Preorder）
wpid

产品ID

0RCPILAXM0C1

upc

条形码（美国广泛使用）

gtin

条形码

06932096330348

productName

产品标题

shelf

商品货架名称

productType

产品类型，比如婴儿背带

price

实际调 All items 接口返回信息：

说明：

返回信息 以SKU为维度，不同SKU 名称、描述、属性都可以不同。以SKU（WPID）维度存储

![U9H7dHGFLoGs.png](images/U9H7dHGFLoGs.png)

![PEiBd7y0QoJf.png](images/PEiBd7y0QoJf.png)

### Walmart商家中心（借用店小秘账号，目前账号封禁，仅有在线产品，无发布入口）

#### Walmart在线产品列表页

说明：

- 按单个产品（SKU）创建，列表页展示也是单个产品（SKU）展示。
- 通过various Group Id聚合，isPrimaryVariant = true 表示主产品，意味着用户点击产品链接进入前端页面，默认页面为 isPrimaryVariant = true的产品。
- 成功设置变种组，必须要有5种信息，variant group ID、变种属性名称值、主要变体、色块变种属性、色块变种属性URL，意味着如果有variant group ID，就会有变种属性名和值；若无variant group ID，为单品概念。
- 变种组里面最多有3个变种主题。
![XZn6dWPUzo01.png](images/XZn6dWPUzo01.png)

![GbohdMS2Honc.png](images/GbohdMS2Honc.png)

#### Walmart发品

- 以sku维度发布/批量导入，发布后是按sku维度展示。（暂无图片）
## 竞品调研

### 店小秘对接Walmart在线产品模块（US、CA）

名词解释：

- 产品ID：取接口返回的WPID，WPID是由Walmart返回的。
- SKU：由用户填写的 唯一编码。
- Variant Group Id：变种组ID，由用户填写。
- 已归档：产品停用1年后状态会变为 已归档，启用已归档产品需要联系Walmart平台客服。
设计逻辑：

- 在线列表页 以 SKU 维度展示，当店铺、分类、Variant Group Id一致，产品信息会合并；若分类不一致，产品信息会分开。
- 每个SKU维度的 WPID、产品标题、图片、描述 都可不一致。
图示：

![W7MYdtJEboJV.png](images/W7MYdtJEboJV.png)

![JYHUdZFnioVg.png](images/JYHUdZFnioVg.png)

### 4seller对接Walmart在线产品模块（US）

同店小秘

![YwbqdgriyoYj.png](images/YwbqdgriyoYj.png)

# 二、项目概述

## 名词解释

- 产品ID：取接口返回的WPID，WPID是由Walmart返回的。
- SKU：由用户填写的 唯一编码。
- Variant Group Id：变种组ID，由用户填写。
- 已归档：产品停用1年后状态会变为 已归档。
## 需求范围

[画板/思维导图]

## 功能概述

### Walmart 平台 在线产品列表

### 在线产品 同步，包含单个&&批量

### 编辑价格 ，包含 单个&&批量（接口调不同，暂时不做）

### 编辑库存，包含 单个&&批量

# 三、需求说明

## Walmart 在线产品列表

图示：

![R8Drd58XMoeS.png](images/R8Drd58XMoeS.png)

### 功能入口（排在Temu下面）

![NxnBdbjP7osn.png](images/NxnBdbjP7osn.png)

### 筛选项

#### Sku & ProductName & ItemId & VariantGroupID 筛选

功能说明：

- SKU：初始化页面默认选中SKU，支持 单个&批量搜索，单个搜索：根据用户输入字符数展示匹配方式，包含完全匹配、前缀匹配、包含匹配；批量搜索：完全匹配。（可参考shopee）
- ProductName、Item ID（Walmart后台命名Item ID保持一致 接口对应的字段为WPID）、VariantGroupId 仅支持 单个搜索，右模糊。
图示：

![Teohd7KYboVJ.png](images/Teohd7KYboVJ.png)

![EbDodMkkDoSv.png](images/EbDodMkkDoSv.png)

#### 更新时间 &  创建时间 筛选

功能说明：

- 接口没有返回任何时间信息，创建时间取用户第1次同步的时间；更新时间取用户在upseller平台上进行编辑的时间。以用户站点时间展示
- Updated Time：初始化页面默认选中，点击选择框，展示 时间选择器，选择 1段时间，按开始-结束时间段展示。
- Created Time：点击选择框，展示 时间选择器，选择 1段时间，按开始-结束时间段展示。
图示：

初始状态：

![UgijdZQmVo2X.png](images/UgijdZQmVo2X.png)

选择状态：

![Lu5Pd8BbfoAc.png](images/Lu5Pd8BbfoAc.png)

![N3ZQdeewBo80.png](images/N3ZQdeewBo80.png)

选中状态：

![EcDyd6twsohJ.png](images/EcDyd6twsohJ.png)

#### 店铺筛选

功能说明：

- 默认全部店铺，点击选择，回显表里存储的店铺信息。
图示：

初始状态：

![N1imdpa3RoDR.png](images/N1imdpa3RoDR.png)

选择状态：

![GDKqdh8inoHW.png](images/GDKqdh8inoHW.png)

选中状态:

![OAJFdGSuvoZV.png](images/OAJFdGSuvoZV.png)

#### 更多筛选

功能说明：（可参考AliExpress）

[嵌入表格]

图示：（新增发布状态）

![ZB65dseBNoN9.png](images/ZB65dseBNoN9.png)

### 列表展示

展示说明：

- 以 SKU维度展示，若店铺、Variant Group Id一致，聚合在一起；
- 生命周期为空，默认为 在售状态。
| 列表字段 | 接口取值（获取同步、库存接口） | 样式 | 通用 | - | 所有状态下列表第一列显示复选框，支持勾选产品进行批量操作； | variant（变种总量） |  | 若SKU只有1个，样式：variant（1），默认展开状态。 | variant Group Id | variant Group Id | variant Group Id : variant Group Id值 | 产品图 | 预留位置，图片平台暂不返回 | 展示在 variant（变种总数）字段下。 | 产品标题 | productName | 产品名称列表固定宽度，超过标题内容则...显示。标题下方灰色字体显示店铺名称。 | 变种信息 | variantGroupInfo>groupingAttributes>name&value | Name:value | SKU | SKU | 根据返回的展示正常显示，hover支持复制 | Item ID | Wpid | 根据返回的展示正常显示，蓝色字体展示，hover支持复制。 | Variant Group ID | Variant Group ID | 若返回信息无，显示“-”，
若有正常显示，且ID下展示“查询icon”，鼠标hover展示气泡窗，文案为：Variant Group ID，鼠标点击查询Variant Group ID一致的SKU产品。（可参看ML UP产品里 按产品维度Tab展示的列表） | price | price | 产品价格，支持排序操作，列表需显示币种符合R$。 | inventory | quantity>amount | 产品库存，支持排序操作。 | Published Status | PublishedStatus | 6种状态展示，根据返回的信息展示。已发布（PUBLISHED），使用 绿色标签准备发布（READY_TO_PUBLISH），使用 灰色标签进行中（IN_PROGRESS） 使用 蓝色标签未发布（UNPUBLISHED） 使用 黄色标签暂存（STAGE） 使用 红色标签系统问题（SYSTEM_PROBLEM） 使用红色标签 | Publish | 预留位置，创建时间平台暂不返回 | 若无时间，暂时为“-”，若有时间，时间格式：dd/mm/yy 00:00； | Updated | 预留位置，创建时间平台暂不返回 | 若无时间，暂时为“-”，若有时间，时间格式：dd/mm/yy 00:00； |
列表字段

接口取值（获取同步、库存接口）

样式

通用

-

所有状态下列表第一列显示复选框，支持勾选产品进行批量操作；

variant（变种总量）

若SKU只有1个，样式：variant（1），默认展开状态。

variant Group Id

variant Group Id

variant Group Id : variant Group Id值

产品图

预留位置，图片平台暂不返回

展示在 variant（变种总数）字段下。

产品标题

productName

产品名称列表固定宽度，超过标题内容则...显示。

标题下方灰色字体显示店铺名称。

变种信息

variantGroupInfo>groupingAttributes>name&value

Name:value

SKU

SKU

根据返回的展示正常显示，hover支持复制

Item ID

Wpid

根据返回的展示正常显示，蓝色字体展示，hover支持复制。

Variant Group ID

Variant Group ID

若返回信息无，显示“-”，
若有正常显示，且ID下展示“查询icon”，鼠标hover展示气泡窗，文案为：Variant Group ID，鼠标点击查询Variant Group ID一致的SKU产品。（可参看ML UP产品里 按产品维度Tab展示的列表）

price

price

产品价格，支持排序操作，列表需显示币种符合R$。

inventory

quantity>amount

产品库存，支持排序操作。

Published Status

PublishedStatus

6种状态展示，根据返回的信息展示。

1. 已发布（PUBLISHED），使用 绿色标签
1. 准备发布（READY_TO_PUBLISH），使用 灰色标签
1. 进行中（IN_PROGRESS） 使用 蓝色标签
1. 未发布（UNPUBLISHED） 使用 黄色标签
1. 暂存（STAGE） 使用 红色标签
1. 系统问题（SYSTEM_PROBLEM） 使用红色标签
Publish 

预留位置，创建时间平台暂不返回

若无时间，暂时为“-”，若有时间，时间格式：dd/mm/yy 00:00；

Updated

预留位置，创建时间平台暂不返回

若无时间，暂时为“-”，若有时间，时间格式：dd/mm/yy 00:00；

![Ac5KdfFE5o5W.png](images/Ac5KdfFE5o5W.png)

- 若为多仓 展示如下（样式参考TK 回显数据需要产品确定实际接口同步/编辑信息） 
inputQty：总库存

availToSellQty：可售库存  存放在仓库或货架上，可供客户随时下单的商品数量

reservedQty：预留库存    客户已经下单付款，但订单尚未发货的商品数量

inputQty=availToSellQty+reservedQty;

![KoWqdwXe1o4S.png](images/KoWqdwXe1o4S.png)

![L1wFd4ygfo6p.png](images/L1wFd4ygfo6p.png)

### 状态Tab

[嵌入表格]

![GNJAdVnUCokQ.png](images/GNJAdVnUCokQ.png)

Archived状态后 ？ ， 鼠标hover，文案展示：产品停用1年后状态会变为已归档，启用已归档产品请联系Walmart平台客服。

Walmart Deleted状态后 ？ ，鼠标hover，文案展示：此为Walmart后台删除的产品，若在Upseller同步产品，一段时间后会进入疑似删除状态。

### 排序/分页 

说明：

- 排序&分页：支持按价格、折扣价，分页默认50条/页，下拉支持20/50/100/300条选择；
## 在线产品 同步，包含单个&&批量

功能说明：

- 支持 单个 & 批量 手动同步，是否需要定时同步需讨论决定（接口返回字段 无 更新时间，无法增量，全量考虑性能问题） webhook技术调研  暂未做定时同步
相关接口：

单个同步：an item

整个同步：All Items

图示说明：

- 同步产品：hover显示文案，展示下拉列列表支持勾选和全量同步店铺产品；
![EWJOdf6aooQF.png](images/EWJOdf6aooQF.png)

- 勾选同步：未勾选产品点击同步toast报错提示：Select at least one product，勾选产品后显示执行结果弹层；
![C7n0dFMfBofF.png](images/C7n0dFMfBofF.png)

- 全量同步：弹出同步产品弹层，未选择店铺直接点击同步按键需报错提示，选择店铺后显示执行结果弹层；
![SZ6wdxT7ZoBS.png](images/SZ6wdxT7ZoBS.png)

产品文案展示信息展示文案如下:

 真实店铺：Sync 1 product totally.

![TnK4dWndJoO9.png](images/TnK4dWndJoO9.png)

## 编辑价格 ，包含 单个&&批量

相关接口：

单个&批量 用同个接口：Update pricing for a single item

逻辑：

需要技术沙盒确认，修改价格得到限制条件

图示：

- 单个和批量编辑价格时都需先提示用户进行同步后再进行编辑，先弹出同步提示弹层，点击同步则调用同步产品接口先进行同步再显示编辑弹层，若跳过则直接显示弹层；
![JyyndB5zVoX5.png](images/JyyndB5zVoX5.png)

- 单个编辑价格：价格限制需要技术调沙盒确认，（样式参考TK）
![Isj3df8yvovu.png](images/Isj3df8yvovu.png)

- 批量编辑价格：价格限制需要技术调沙盒确认，
![U1lkdkdCyo1T.png](images/U1lkdkdCyo1T.png)

##  编辑库存，包含 单个&&批量

功能说明：

MX站点有多仓概念，CL站点仅单仓概念，调用接口不同，需要区分站点对接。

相关接口：

MX:https://marketplace.walmartapis.com/v3/mx/inventories

CL: https://marketplace.walmartapis.com/v3/inventory

图示：

- 单个和批量编辑价格时都需先提示用户进行同步后再进行编辑，先弹出同步提示弹层，点击同步则调用同步产品接口先进行同步再显示编辑弹层，若跳过则直接显示弹层；
![WFwvdhAYXocC.png](images/WFwvdhAYXocC.png)

- 单个编辑库存：库存限制需要技术调沙盒确认，
MX多仓样式：

![XjPpd5M3YoNp.png](images/XjPpd5M3YoNp.png)

批量编辑库存：

- 库存限制0-9999，
- 批量编辑
![MQzcd92yoo1U.png](images/MQzcd92yoo1U.png)

## 下架

逻辑：

仅支持 在售状态 SKU维度下架

相关接口：

Retire an item

图示：

点击【下架】，展示弹窗，点击弹窗页面【下架】，调接口。接口调用失败，toast报错。

![XOJjd841ToHa.png](images/XOJjd841ToHa.png)

# 四、系统日志

| 序号 | 一级模块 | 二级模块 | 操作详情 | 数据编码 | 1 | 产品 | Walmart在线产品 | 编辑：[店铺：kkk，Item ID：123，价格: 改前:61,61；改后:1.999,61]编辑：[店铺：kkk，Item ID：123，库存:改前:999；改后:100]编辑：[店铺：kkk，Item ID：123，操作：下架] | Item ID |
序号

一级模块

二级模块

操作详情

数据编码

1

产品

Walmart在线产品

编辑：[店铺：kkk，Item ID：123，价格: 改前:61,61；改后:1.999,61]

编辑：[店铺：kkk，Item ID：123，库存:改前:999；改后:100]

编辑：[店铺：kkk，Item ID：123，操作：下架]

Item ID

# 五、非功能需求

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 是 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

是

统计需求

否

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限变更

否

店铺授权范围变更

否

撰写帮助文档

是

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

