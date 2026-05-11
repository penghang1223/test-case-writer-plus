| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | xxx |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2025-06-02 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

xxx 

默认版本1.0，评审或开发过程中有修改，增加修改记录

2025-06-02

# 一、项目背景

## 背景介绍

BR、MX、CL、CO、AR、PE

| 用户反馈问题 | 重点字段 | 场景 | 计数 | 图示 | 支持UP批量编辑在线产品 | 尺码表 |  | 1 |  |  | 包裹信息 |  | 1 |  |  | 重量和尺寸 | 平台需要准确，不然会处罚 | 2 |  |  | 物流 | 支持自定义物流 | 1 |  |  | 批发价 |  | 2 |  |  | 标题 | 可以批量实现 删除、替换、新增某个单词标题超长自动截取 | 1 |  |  | 库存 | 服装生意 变种多 但目前的批量只支持产品维度 | 2 |  |  | 价格 |  | 1 |  |  | 属性 |  | 1 |  | 支持UP批量编辑草稿箱产品 | 尺码表 |  | 1 |  |  | 标题、描述 | 描述：可支持一键设置格式，比如可以设置换行，让文本格式更整齐清晰 | 7 |  |  | 官方店铺 |  | 1 |  |  | SKU | 使用搬家功能，需要更改SKU才能发布 | 1 |  |  | 包裹信息 |  | 2 |  |  | 图片 | 图片支持一键设置为多个产品主图网络图片弹窗增加粘贴按钮 | 4 |  |  | 条码（感觉可以做快捷的） | 可以快捷批量删除 | 2 |  |  | 属性 |  | 1 |  |  | 当天送货刊登类型物流类型保修期物流渠道预售天数 |  |  |  |  | 产品状况 |  |  |  |
用户反馈问题

重点字段

场景

计数

图示

支持UP批量编辑在线产品

尺码表

1

包裹信息

1

重量和尺寸

平台需要准确，不然会处罚

2

物流

支持自定义物流

1

![FJH1daj2Eow1.png](images/FJH1daj2Eow1.png)

批发价

2

![UFwJd9hekoyk.png](images/UFwJd9hekoyk.png)

标题

可以批量实现 删除、替换、新增某个单词

标题超长自动截取

1

库存

服装生意 变种多 但目前的批量只支持产品维度

2

价格

1

属性

1

此处简要说明为什么要做这个项目（功能）以及通过这个项目要达到什么样的目的。

例如：解决用户xx问题，提升xx操作效率；平台xx政策变化，需要更新xx功能满足用户正常使用

## 竞品调研/平台调研

此处介绍竞品类似功能或者平台商家中心功能，可以附上截图、视频等辅助说明

例如：竞品xxx已有此功能，支持查看xxx及导出xxx等

ML

ML商家中心批量编辑 URL：https://www.mercadolivre.com.br/anuncios/editor-massivo/2716262292-edition-96b643a7fdf2?activeCellX=38&activeCellY=2&columns=technical_specification&viewId=listings

以item id展示。

![N846dNFD8oa4.png](images/N846dNFD8oa4.png)

![AIn0dOwFvoBD.png](images/AIn0dOwFvoBD.png)

若编辑family name，会出现弹窗提示 您的其他UP的 family name 也会发生变化。

![MoaYd7kFHoby.png](images/MoaYd7kFHoby.png)

Tiny

商品批量编辑页面

![HUKCdDouvomY.png](images/HUKCdDouvomY.png)

Bling

按famliy/item维度 展示

![ShN8d30XioK4.png](images/ShN8d30XioK4.png)

![GLS7d717iomD.png](images/GLS7d717iomD.png)

![GsXsd1UaJo6k.png](images/GsXsd1UaJo6k.png)

批量编辑按Item维度展示，每个item famliy name都可更改，若用户编辑不一致，family维度就会分开。

![Bm3XdXWCsoXJ.png](images/Bm3XdXWCsoXJ.png)

![KYG2dSERqosU.png](images/KYG2dSERqosU.png)

## User Product

### User Product相关接口

| 接口名称 | 接口 | 响应 | 接口地址 | 是否对接 | 同步User Product产品 | curl -X GET https://api.mercadolibre.com/user-products/$USER_PRODUCT_ID -H 'Authorization: Bearer $ACCESS_TOKEN' |  | https://developers.mercadolivre.com.br/pt_br/preco-variacao |  | 同步Item产品 | curl -X GET -H 'Authorization: Bearer $ACCESS_TOKEN' https://api.mercadolibre.com/items/$ITEM_ID |  | https://developers.mercadolivre.com.br/pt_br/publicacao-de-produtos |  | 获取同Family ID下的所有User Product ID | curl -X GET https://api.mercadolibre.com/sites/$SITE_ID/user-products-families/$FAMILY_ID -H 'Authorization: Bearer $ACCESS_TOKEN' |  | https://developers.mercadolivre.com.br/pt_br/preco-variacao |  | 获取同User Product ID下的所有Item ID | curl -X GET https://api.mercadolibre.com/users/$SELLER_ID/items/search?user_product_id=$USER_PRODUCT_ID -H 'Authorization: Bearer $ACCESS_TOKEN' |  | https://developers.mercadolivre.com.br/pt_br/preco-variacao |  | 为User Product产品添加销售条件 | curl -X POST -H 'Authorization: Bearer $ACCESS_TOKEN' https://api.mercadolibre.com/user-products/$USER_PRODUCT_ID/items |  | https://developers.mercadolivre.com.br/pt_br/preco-variacao |  | 通过User Prodcut ID获取库存信息 | curl -X GET https://api.mercadolibre.com/user-products/$USER_PRODUCT_ID/stock -H 'Authorization: Bearer $ACCESS_TOKEN' |  | https://developers.mercadolivre.com.br/pt_br/estoque-distribuido |  | 获取多仓卖家 | curl -X GET https://api.mercadolibre.com/users/$USER_ID -H 'Authorization: Bearer $ACCESS_TOKEN' |  | https://developers.mercadolivre.com.br/pt_br/estoque-multi-origem |  | 通过Site ID获取广告类型 | curl -X GET -H 'Authorization: Bearer $ACCESS_TOKEN' https://api.mercadolibre.com/sites/$SITE_ID/listing_types |  | https://developers.mercadolivre.com.br/pt_br/tutorial-tipos-de-publicacao-y-atualizacao-de-artigos |  | 获取站点广告类型规范 | Family id，会根据用户更改部分信息 而变更，变更Family id根据webhook返回。 |  | https://developers.mercadolivre.com.br/pt_br/tutorial-tipos-de-publicacao-y-atualizacao-de-artigos |  | 通过Site ID和关键词获取对应分类和属性？？不清楚作用 | curl -X GET -H 'Authorization: Bearer $ACCESS_TOKEN' https://api.mercadolibre.com/sites/$SITE_ID/domain_discovery/search?q=$Q |  |  |  | 通过站点获取分类 | curl -X GET -H 'Authorization: Bearer $ACCESS_TOKEN' https://api.mercadolibre.com/sites/$SITE_ID/categories |  |  |  | 通过分类获取属性 | curl -X GET -H 'Authorization: Bearer $ACCESS_TOKEN' https://api.mercadolibre.com/categories/$CATEGORY_ID |  | https://developers.mercadolivre.com.br/pt_br/categorizacao-de-produtos |  |
接口名称

接口

响应

接口地址

是否对接

同步User Product产品

https://developers.mercadolivre.com.br/pt_br/preco-variacao

同步Item产品

https://developers.mercadolivre.com.br/pt_br/publicacao-de-produtos

获取同Family ID下的所有User Product ID

![ZxekdS1VCo1A.png](images/ZxekdS1VCo1A.png)

https://developers.mercadolivre.com.br/pt_br/preco-variacao

获取同User Product ID下的所有Item ID

![KMsEdJRegoEk.png](images/KMsEdJRegoEk.png)

https://developers.mercadolivre.com.br/pt_br/preco-variacao

为User Product产品添加销售条件

https://developers.mercadolivre.com.br/pt_br/preco-variacao

通过User Prodcut ID获取库存信息

![UuREdjc1ioeu.png](images/UuREdjc1ioeu.png)

https://developers.mercadolivre.com.br/pt_br/estoque-distribuido

获取多仓卖家

![QJJsdnqzxogj.png](images/QJJsdnqzxogj.png)

https://developers.mercadolivre.com.br/pt_br/estoque-multi-origem

通过Site ID获取广告类型

![PWjtdrOEKozh.png](images/PWjtdrOEKozh.png)

https://developers.mercadolivre.com.br/pt_br/tutorial-tipos-de-publicacao-y-atualizacao-de-artigos

获取站点广告类型规范

Family id，会根据用户更改部分信息 而变更，变更Family id根据webhook返回。

https://developers.mercadolivre.com.br/pt_br/tutorial-tipos-de-publicacao-y-atualizacao-de-artigos

### 同步User Product

MLBU3810325795 MLBU3810326663

1个family下 2个up 每个up各2item

| 返回字段 | 返回字段说明 | 同family 不同UP 是否相同 | id | User product id，同family 不同UP id | 同 | name | User product name，同family 不同UP name不同 | 否 | family_name | family_name和name的区别 | 同 | site_id | MLB | 同 | User id | 用户ID=平台店铺ID | 同 | Domain id | 域名ID，举例：domain_id = "CBT-SNEAKERS"：这是一个“运动鞋”模板。所有被标记为此ID的商品，都必须填写鞋子的品牌、性别、鞋码、材质等属性。 | 同 | attributes | 指产品属性 |  | picture | 产品图片 |  | thumbnail | 列表展示的缩略图 |  | catalog product id | Catalog&&UP产品 |  | bundle | 是否为kit 捆绑产品 |  | Family id | Family id，会根据用户更改部分信息 而变更，变更Family id根据webhook返回。 |  | tags | Primary 是什么意思？ |  | Main features |  |  | commingling |  |  |
返回字段

返回字段说明

同family 不同UP 是否相同

id

User product id，同family 不同UP id

同

name

User product name，同family 不同UP name不同

否

family_name

family_name和name的区别

同

site_id

MLB

同

User id

用户ID=平台店铺ID

同

Domain id

域名ID，

举例：domain_id = "CBT-SNEAKERS"：这是一个“运动鞋”模板。所有被标记为此ID的商品，都必须填写鞋子的品牌、性别、鞋码、材质等属性。

同

attributes

指产品属性 

picture

产品图片

thumbnail

列表展示的缩略图

catalog product id

Catalog&&UP产品

bundle

是否为kit 捆绑产品

Family id

Family id，会根据用户更改部分信息 而变更，变更Family id根据webhook返回。

tags

Primary 是什么意思？

Main features

commingling

### 同步Item

| 返回字段 | 返回字段说明 | 相关字段说明 | id | Item id |  | Site id | 站点id |  | Title | =up title |  | Family name | 同1个family下的 famliy name一致。 |  | Family id | 同1个family下的 famliy id一致。 |  | Seller id | =user id |  | category_id | 分类id，同1个family下的 分类一致。 |  | User Product id | 同1个family下 不同UP ，id 不同 |  | official_store_id | 官方商店ID，类似于淘宝旗下天猫，需要知道修改的接口 |  | price | 实付价格，不同UP下的价格可以不同， |  | base_price | 原价 |  | original_price | 划线价 |  | Inventory id | 是否存在多仓的概念， |  | initial_quantity | 总库存，不同item 各不相同 |  | available_quantity | 可售库存 |  | sold_quantity | 已售库存 |  | sale_terms | 保修类型 |  | buying_modes | 预售、立马销售 |  | listing_type_id | 出版类型，优质、免费，不同UP不同。 |  | condition | 状况，全新、二手 |  | permalink | 用户购买商品 首次出现的固定链接。 |  | thumbnail_id /url | 缩略图id /url |  | picture | UP维度图片 |  | 视频 | 变种视频？无 |  | 描述 | 变种描述？item维度 |  | accepts_mercadopago | 是否支持美客多旗下支付平台 |  | non_mercado_pago_payment_methods | 非美客多支付方式 |  | shipping | 物流配置， 运输方式mode：me2美客多官方物流，提供运费折扣和全程跟踪Free mode：免费配送方式列表 |  | tags | 比如 支持自助服务配送或退货；强制要求包邮 |  | dimensions | 商品尺寸重量信息 |  | local_pick_up | 是否支持买家自提 |  | free_shipping | 是否包邮 |  | logistic_type | 物流履约类型，1）ful仓，官方发货，卖家将库存寄送到美客多官方仓库，平台负责存储、打包、发货和客服。2）cross_docking，中转仓模式，卖家发货到平台中转仓，平台再分拣发往买家。常见于部分跨境业务。3）self_service，卖家自发货，商品在卖家自己仓库，卖家自行打包、联系物流发货。4）drop_shipping，一件代发，卖家接单后由供应商直接发货给买家。 |  | store_pick_up | 是否支持店铺自提 |  | Sell adress | 卖家地址 |  | 属性 | 是否有包含 产品属性 ？up维度 |  | 变体 | 变体id、价格、变体规格（变种主题id/name 、变种名、变种属性）、可用库存、售卖库存、销售条款、图片、catelog产品id |  | 产品状态/子状态 |  |  |  |  |  |
返回字段

返回字段说明

相关字段说明

id

Item id

Site id

站点id 

Title 

=up title

Family name

同1个family下的 famliy name一致。

Family id

同1个family下的 famliy id一致。

Seller id 

=user id

category_id

分类id，同1个family下的 分类一致。

User Product id 

同1个family下 不同UP ，id 不同

official_store_id

官方商店ID，类似于淘宝旗下天猫，需要知道修改的接口

price

实付价格，不同UP下的价格可以不同，

base_price

原价

original_price

划线价

Inventory id

是否存在多仓的概念，

initial_quantity

总库存，不同item 各不相同

available_quantity

可售库存

sold_quantity

已售库存

### Family

Up归为同一Family维度的要求：

- family_name
- Domain_id
- User_id
- 属性：
1. PARENT_PK（value值必须相同）
1. CHILD_PK（允许value值不同）
1. 自定义属性（允许value值不同）
1. 物品状况
PUT 对 Items功能进行的修改，会同步所有Family维度的产品中，涉及字段

- UP产品标题
- family_name
- 属性
- 图片（图片是UP维度的？）
- domain_id（指的是什么？分类id吗？）
- catalog_product_id（user product 产品也可以是catalog产品）
- 状况（全新/二手？ User Product产品目前只支持 全新的）
- available_quantity（可售数量 需要了解一下 三方仓内容 以及 传参信息 ）
### 为User Product产品添加销售条件

https://developers.mercadolivre.com.br/pt_br/preco-variacao

![WJ7Vd13tQodF.png](images/WJ7Vd13tQodF.png)

(*)如果用户产品带有“翻新”的ITEM_CONDITION属性，你必须在sale_terms中指定WARRANTY_TYPE和WARRANTY_TIME。

(**)只有当catalog_listing属实时才应该发送

## 库存

### 库存相关业务

![GxtMdet9Vo5S.png](images/GxtMdet9Vo5S.png)

meli_facility=full仓

selling_address=单仓？；使适用AR、CL

seller_warehouse=多仓

同一用户仓库类型最多只能有2种类型，

- selling_address和meli_facility = 单仓&full仓
- seller_warehouse和meli_facility =多仓&full仓
PS：巴西 无法在不同州设立仓库，卖家只能在与CNPJ相同的州创建仓库。

当你的CNPJ注册在圣保罗州，你的公司在法律上就属于圣保罗州的纳税人。如果货物存放在另一个州（如米纳斯吉拉斯州）的仓库，就会涉及跨州贸易。

### 多仓卖家识别

## 出版类型

### 出版类型

- 3种出版类型：免费、gold_special、gold_pro ；具体内容可能因站点而异
## 分类

| 返回字段 | 返回字段说明 | 相关字段说明 | id | Category id |  | name | Category Name |  | Picture | 分类的图标图片地址 |  | total_items_in_this_category | 这个分类下当前有多少个在售商品（约18万个） | domain_name：目标域名的名称。 | permalink | 这个分类在美客多网站的固定链接 |  | path_from_root | 这个分类在分类树中的完整路径 |  | Children categories | 末级分类 |  | Attribute type | 属性类型 |  | Settings | Adult content 成人内容buying_allowed 允许购买buying_modes ：支持的购买模式：一口价、拍卖 |  | Catalog domain | 分类场域 |  | Coverage areas | 覆盖区域 |  | Currenies | 货币符号 |  | Fragile | 易碎品 |  | Immediate payment | 立即付款 |  | Item conditions | Item 状况：全新 二手 |  | Items reviews allowed | 允许item 被评论 |  | listing_allowed | 允许卖家在这个分类发布商品 |  | max_description_length | 描述长度 |  | max_pictures_per_item | 每个item图片最大限制 |  | Max pictures per item var | 每个item变种图片最大限制 |  | Max sub title length | 副标题长度 |  | Max title length | 标题长度 |  | Max variations allowed | 该分类下 允许变体做大限度 |  | Max/Mix price | 最高价/最低价限制 |  | Max/Mix price currency | 最高价/最低价货币符号 |  | Mirror category | 虚拟分类 |  | reservation_allowed | 预售 |  | seller_contact | 卖家联系方式 |  | shipping_modes | 运输方式 |  | shipping_options | 运输选择，自定义、运营商 |  | shipping_profile | 配送模板可选 |  | show_contact_information | 显示联系方式 |  | simple_shipping | 简单运输可选 |  | buyer_protection_programs | 买家保护计划 |  | channels_settings | 同一个商品在不同销售渠道下，可以有不同的发布规则。 |  |
返回字段

返回字段说明

相关字段说明

id

Category id

name

Category Name

Picture 

分类的图标图片地址

total_items_in_this_category

这个分类下当前有多少个在售商品（约18万个）

domain_name：目标域名的名称。

permalink 

这个分类在美客多网站的固定链接

path_from_root

这个分类在分类树中的完整路径

Children categories 

末级分类

Attribute type

属性类型

Settings 

Adult content 成人内容

buying_allowed 允许购买

buying_modes ：支持的购买模式：一口价、拍卖

Catalog domain 

分类场域

Coverage areas

覆盖区域

Currenies 

货币符号

Fragile 

易碎品

Immediate payment

立即付款

Item conditions 

Item 状况：全新 二手

Items reviews allowed

允许item 被评论

## 发布

是不是单品由分类决定？  需要调接口确认 单品和多变种的区别

最多3个变种？

| 发布字段 | 说明 | 地址 | family标题 | 由卖家必填，UP标题由平台拼接，family name+ 变种名？  如果有多个变种主题，红色 s  short ，怎么拼接在一起 | https://developers.mercadolivre.com.br/pt_br/preco-variacao#:~:text=Publicar%20um%20item-,Importante%3A,-Recomendamos%20come%C3%A7ar%20a | 描述 | 必须纯文字，你不能更改字体、大小，也不能标记粗体。你只能按以下方式进行换行：\n 。可上传10张产品图片 / youtube 视频链接item维度 | https://developers.mercadolivre.com.br/pt_br/descricao-de-produtos | 状况 condition | 必填，枚举：全新、二手、未指定从6月28日起，时尚/体育类别中使用的商品只能创建价值数量=1的商品，成交后商品将变为状态：已关闭。 此功能仅适用于阿根廷、巴西、墨西哥和哥伦比亚。 | https://developers.mercadolivre.com.br/pt_br/publicacao-de-produtos | 出版物 | 3种出版类型：免费、gold_special、gold_pro ；出版物可选项与以下信息有关：1）site id2）site id 和 出版物 决定了 广告类型规范，比如库存最大值、图片上传要求等。3）user id4）user id 和 category id 决定了 是否能够使用该出版物5）已经存在的商品，是否可以升、降出版物 | https://developers.mercadolivre.com.br/pt_br/tutorial-tipos-de-publicacao-y-atualizacao-de-artigos | 可用库存 | 指的是UPsellr 库存？ |  | 图片 | JPG、JPEG和PNG，上传最多10MB，上传标题1200*1200图片数量 取决于不同分类 | https://developers.mercadolivre.com.br/pt_br/trabalhar-com-imagens#Considera%C3%A7%C3%B5es-e-pr%C3%A1ticas-recomendadas | 类别 |  |  | 购买模式 | 立即购买、预售 |  | 价格 | 折扣只回显，只有参加 活动才有折扣价嘛？编辑里 只有价格 ，售价？ |  | 货币 |  |  | 支付方式 |  |  | 运输方式 | 与 站点 用户 分类都有关，需要弄清楚 | https://developers.mercadolivre.com.br/pt_br/mercado-envios | 产品标识符 | GTIN、 | https://developers.mercadolivre.com.br/pt_br/identificadores-de-produtos?nocache=true | SKU |  |  | 变体 |  | https://developers.mercadolivre.com.br/pt_br/variacoes#Consideracoes | 状态 |  |  | 产品保修 |  |  |
发布字段

说明

地址

family标题

由卖家必填，

UP标题由平台拼接，family name+ 变种名？  如果有多个变种主题，红色 s  short ，怎么拼接在一起

https://developers.mercadolivre.com.br/pt_br/preco-variacao#:~:text=Publicar%20um%20item-,Importante%3A,-Recomendamos%20come%C3%A7ar%20a

描述

必须纯文字，你不能更改字体、大小，也不能标记粗体。你只能按以下方式进行换行：\n 。

可上传10张产品图片 / youtube 视频链接

item维度

https://developers.mercadolivre.com.br/pt_br/descricao-de-produtos

状况 condition

必填，枚举：全新、二手、未指定

从6月28日起，时尚/体育类别中使用的商品只能创建价值数量=1的商品，成交后商品将变为状态：已关闭。 此功能仅适用于阿根廷、巴西、墨西哥和哥伦比亚。

https://developers.mercadolivre.com.br/pt_br/publicacao-de-produtos

出版物 

3种出版类型：免费、gold_special、gold_pro ；

出版物可选项与以下信息有关：

1）site id

2）site id 和 出版物 决定了 广告类型规范，比如库存最大值、图片上传要求等。

3）user id

4）user id 和 category id 决定了 是否能够使用该出版物

5）已经存在的商品，是否可以升、降出版物

https://developers.mercadolivre.com.br/pt_br/tutorial-tipos-de-publicacao-y-atualizacao-de-artigos

可用库存

指的是UPsellr 库存？

图片

JPG、JPEG和PNG，上传最多10MB，上传标题1200*1200

图片数量 取决于不同分类

![I8RBd6cMhoxL.png](images/I8RBd6cMhoxL.png)

https://developers.mercadolivre.com.br/pt_br/trabalhar-com-imagens#Considera%C3%A7%C3%B5es-e-pr%C3%A1ticas-recomendadas

类别

购买模式

立即购买、预售

价格

折扣只回显，只有参加 活动才有折扣价嘛？

编辑里 只有价格 ，售价？

货币

支付方式

运输方式

与 站点 用户 分类都有关，需要弄清楚

https://developers.mercadolivre.com.br/pt_br/mercado-envios

产品标识符

GTIN、

https://developers.mercadolivre.com.br/pt_br/identificadores-de-produtos?nocache=true

SKU

变体

https://developers.mercadolivre.com.br/pt_br/variacoes#Consideracoes

状态

## 运输方式

### Mercado Envios美客多官方物流系统支持的运输方式

- ME1:允许卖家通过Mercado Libre销售，使用自有物流或第三方服务
- ME2：这是Mercado Libre的运输模式，所有物流均通过邮局、代理机构等多种方式管理。
- 卖家送货模式
- Drop_off：邮政直送，卖家自行将包裹送到邮局或指定的官方物流点，包裹随后进入常规邮政或快递网络进行派送。可以理解这是指定的物流。
- Cross Docking：Coleta (上门取件)，卖家预约后，快递员上门取件，包裹先被送至平台的中转仓（HUB），再分配合适的物流商进行“最后一公里”派送。 可以理解这是聚合物流，至于哪个物流由聚合商决定。
- XD_drop_off：Places (合作点交付)，卖家将包裹送至遍布城市的合作代理点（如便利店、Pickit点等），再由物流商统一取走，送往中转仓（HUB）进行后续派送。和上门取件的区别在于 交付地点不同，但还是聚合物流。
- 极速配送模式
- self_service：Flex，当日达或次日达服务，卖家自主管理发货，但必须遵守平台的严格时效要求。仅限特定大都市区。
- Turbo：下单后3小时内送达。必须先激活Flex才能开通；配送半径通常不超过8公里；对商品尺寸重量有严格限制（如不超过30kg），Flex的升级版，超高速配送。
- 平台仓模式
- Full：平台仓储代发。卖家提前将商品库存送至美客多仓库，由平台全权负责后续的仓储、拣货、打包和配送。物流完全托管，商品可获得更高搜索权重和“官方配送”标签。
- 定制：卖家上传每个地区的运费表，并负责物流。
- 未指定：卖家不指定任何运费，必须联系买家协调发货。
免费送货 上门自取 

![JUgbddgKyoae.png](images/JUgbddgKyoae.png)

## 编辑

当商品有销售时，你不能更改：

- 标题
- 购买模式（目前只有一个选项在运行）
- Mercado Pago 支付方式
当商品没有销售（“sold_quantity” = 0）时，你可以修改：

- 标题
帖子类型只能更改一次。

考虑出版物是否存在变体。
检查该商品是否有活跃优惠。

### 产品状态如何时才可以编辑

已下架、删除

# 二、项目概述

此处列举具体的功能点、项目价值和注意事项

## 功能概述

1. 实现功能a
1. 对接平台xx模块
1. 功能c下线
## 预期收益

1. 提升数据模块渗透率x%
1. 降低用户操作成本xx%，提升用户满意度
1. 覆盖新的卖家群体xx万，增加拉新渠道
## 注意事项

列出容易遗漏或忽略的问题

例如：上线后需要单独发系统公告通知

## 名词解释

专有名词或者简称、缩写的解释说明

例如： ASIN：亚马逊产品唯一编码

# 三、需求说明

详细说明需求的流程和内容

例如：流程图、原型图截图、字段说明表格、历史数据处理等

# 四、参考资料

提供给开发和测试人员参考的信息

例如：测试店铺账号、API 文档地址、平台政策说明文档等

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 | 记录用户xx操作 | 统计需求 | 是 | 是否有埋点的需求以及后端的统计标识 | 导入/导出字段变化 | 是 | 增加xxx字段，减少xxx字段 | 重跑数据/追溯数据 | 是 |  | 定时任务 | 是 | 每天定时同步一次 | VIP功能限制 | 是 | VIP2及以上用户可用 | 权限变更 | 是 | 增加xx权限设置 | 店铺授权范围变更 | 是 | 需要xxx权限，用户需要重新授权 | 撰写帮助文档 | 是 | 若是，备注是新增/更新，并@【赵朴】 | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 是 | 资损场景：
1、【产品/库存】涉及更改价格、折扣价、库存；2、【订单】涉及订单产品/商品【个数】，导致多发/少发/错发：3、【发票】涉及发票金额计算 | 运营推广 | 是 |  | 灰度测试 | 是 | 随机抽取10%用户 |
需求项

是/否

具体说明

系统日志

是

记录用户xx操作

统计需求

是

是否有埋点的需求以及后端的统计标识

导入/导出字段变化

是

增加xxx字段，减少xxx字段

重跑数据/追溯数据

是

定时任务

是

每天定时同步一次

VIP功能限制

是

VIP2及以上用户可用

权限变更

是

增加xx权限设置

店铺授权范围变更

是

需要xxx权限，用户需要重新授权

撰写帮助文档

是

若是，备注是新增/更新，并@【赵朴】

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

是

资损场景：
1、【产品/库存】涉及更改价格、折扣价、库存；

- 在线产品更改价格，库存，折扣价
- 营销活动
- 库存同步等
2、【订单】涉及订单产品/商品【个数】，导致多发/少发/错发：

- 订单产品数量取值；
- 订单金额，商品金额，折扣价，运费
- 配对关系
- 全局改动面单：打印数据正确等
3、【发票】涉及发票金额计算

运营推广

是

灰度测试

是

随机抽取10%用户

