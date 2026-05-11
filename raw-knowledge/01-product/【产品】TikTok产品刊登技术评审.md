## 1. 需求概述

1. 同步产品（全量/勾选/单个）；
1. 高级筛选、排序操作；
1. 列表单个&批量编辑价格（价格监测）、单个&批量编辑库存、单个&批量上下架产品、单个&批量删除产品
1. tiktok采集认领
1. tiktok分类配对
1. tiktok产品发布更新
1. 同步仓库/分类/属性/品牌/尺码表模板
![Te58dOhlGoTH.png](images/Te58dOhlGoTH.png)

#### 1.2 需求⽂档

https://www.tapd.cn/66310825/markdown_wikis/show/?qy_private_corpid=#1166310825001007493https://www.tapd.cn/66310825/markdown_wikis/show/?qy_private_corpid=#1166310825001007519

#### 1.4 影响范围

无

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

刊登流程图

![DRMKdIAG6oxD.png](images/DRMKdIAG6oxD.png)

审核流程图

![Zh05d47B5oTR.png](images/Zh05d47B5oTR.png)

分类配对流程图

![FWISdVF6moTc.png](images/FWISdVF6moTc.png)

#### 2.3 在线产品平台状态、upseller状态对应

| API状态 | 说明 | 卖家中心状态 | Upseller状态 | 支持操作 | pending（审核中） |  | reviewing | reviewing | 同步、复制 | failed(审核失败) |  | Suspended"-failed | reviewing-failed | 同步、复制、批量编辑库存、价格、单个编辑、发布、删除 | activate(在线产品) |  | live | active | 同步、复制、批量单个编辑库存、价格、单个编辑、下架、删除 | seller_deavtivated(卖家下架) | 手动下架 | inactive | inactive(seller_deavtivated | 同步、复制、批量编辑库存、价格、单个编辑、上架、删除 | platform_deactivated(平台下架) | 用户需要编辑产品后重复发布，发布进入审核状态 |  | inactive(platform_deactivated) | 同步、复制、批量编辑库存、价格、单个编辑、上架、删除 | Freeze(冻结) | 触发tk政策后被tk冻结，可以通过联系tk进行申诉，申诉通过后进入 platform_deactivated | suspened-frozen | frozen | 申诉（置灰、hover文字提示，引导用户后台处理）、同步、复制、删除 | Deleted删除) | 删除后，历史销售记录，财务报表都会被删除 | deleted | deleted |  |
API状态

说明

卖家中心状态

Upseller状态

支持操作

pending（审核中）

reviewing

reviewing

同步、复制

failed(审核失败)

Suspended"-failed

reviewing-failed

同步、复制、批量编辑库存、价格、单个编辑、发布、删除

activate(在线产品)

live

active

同步、复制、批量单个编辑库存、价格、单个编辑、下架、删除

seller_deavtivated(卖家下架)

手动下架

inactive

inactive(seller_deavtivated

同步、复制、批量编辑库存、价格、单个编辑、上架、删除

platform_deactivated(平台下架)

用户需要编辑产品后重复发布，发布进入审核状态

inactive(platform_deactivated)

同步、复制、批量编辑库存、价格、单个编辑、上架、删除

Freeze(冻结)

触发tk政策后被tk冻结，可以通过联系tk进行申诉，申诉通过后进入 platform_deactivated

suspened-frozen

frozen

申诉（置灰、hover文字提示，引导用户后台处理）、同步、复制、删除

Deleted删除)

删除后，历史销售记录，财务报表都会被删除

deleted

deleted

平台字段、upseller字段对应

| 商品详情接口 | 格式 | 说明 | Upseller对应 | id | string | 产品id | item_id | status | string | 产品状态：ALL, DRAFT, PENDING, FAILED, ACTIVATE, SELLER_DEACTIVATED, PLATFORM_DEACTIVATED, FREEZE, DELETED | status | title | string | 产品标题 | product title | category_chain | object | 包括：id：分类ID    stringparent_id 上级分类ID   stringlocal_name: 分类名字   stringis_leaf 是否是叶子分类  bool | category_id(末级分类id) | brand | object | 包括：id: 品牌id   stringname: 品牌名  string | brand_info (json：id,name) | main_images | object | 包括：height  intwidth   intthumb_urls（缩略图URL）stringuri: 主图ID    stringUrls： 原图链接   string | url | video | object | id   stringcover_url   stringformat   stringurl   stringwidth  intheight   intsize   int | url | description | string | HTML formatting    string | 存 | package_dimensions | object | 包裹尺寸length stringwidthheightunit | package_length,width,height,package_unit | package_weight | object | 重量value stringunit | weightweight_unit | sku | object | idseller_sku（内部展示，买家不可见） | item_sku | price | double | tax_exclusive_price(去税价) stringsale_price（含税价，列表回显）currencyunit_price(仅用于欧盟站点，不取) | price sale_price > tax_exclusive_pricecurrency | inventory | object | warehouse_id(多仓情况，有多库存）quantity | stockinventory_item | sale_attributes | oject | 变种主题 | 变种表 | identifier_code | oject | 条码 | barcode_typebarcode | external_urls | String | 商品页链接 | external_urls | size_chart | oject | 尺码表 | size_chart(json) | is_cod_allowed | bool | 条码货到付款 | is_cod_allowed | product_attributes | oject | 产品属性 | attributes | audit_failed_reasons | oject | 审核失败原因 | audit_failed_reasons | delivery_options | oject |  | delivery_options | external_product_id | oject |  | external_product_id | product_types | oject |  | product_types | identifier_code | oject | 条码 | barcode_typebarcode | identifier_code | oject | 条码 | barcode_typebarcode |
商品详情接口

格式

说明

Upseller对应

id

string

产品id

item_id

status

string

产品状态：ALL, DRAFT, PENDING, FAILED, ACTIVATE, SELLER_DEACTIVATED, PLATFORM_DEACTIVATED, FREEZE, DELETED

status

title

string

产品标题

product title

category_chain

object

包括：id：分类ID    stringparent_id 上级分类ID   stringlocal_name: 分类名字   stringis_leaf 是否是叶子分类  bool

category_id(末级分类id)

brand

object

包括：id: 品牌id   stringname: 品牌名  string

brand_info (json：id,name)

main_images

object

包括：height  intwidth   intthumb_urls（缩略图URL）stringuri: 主图ID    stringUrls： 原图链接   string

url

video

object

id   stringcover_url   stringformat   stringurl   stringwidth  intheight   intsize   int

url

description

string

HTML formatting    string

存

package_dimensions

object

包裹尺寸length stringwidthheightunit

package_length,width,height,package_unit

package_weight

object

重量value stringunit

weightweight_unit

sku

object

idseller_sku（内部展示，买家不可见）

item_sku

price

double

#### 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

无

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

| 接口请求 | 说明 | get/logistics/202309/warehouses | 获取仓库列表 | get/product/202309/brands | 获取分类品牌 | get/product/202309/categories | 获取分类 | get/product/202309/categories/{category_id}/rules | 获取分类规则 | get/product/202309/categories/{category_id}/attributes | 获取属性 | post/product/202309/categories/recommend | 推荐分类 | post/product/202309/images/upload | 上传产品图片 | post/product/202309/files/upload | 上传产品文件 | post/product/202309/products | 创建产品 | put/product/202309/products/{product_id} | 编辑商品(全部更新) | post/product/202309/products/{product_id}/inventory/update | 更新库存 | post/product/202309/products/{product_id}/prices/update | 更新库存 |
接口请求

说明

get/logistics/202309/warehouses

获取仓库列表

get/product/202309/brands

获取分类品牌

get/product/202309/categories

获取分类

get/product/202309/categories/{category_id}/rules

获取分类规则

get/product/202309/categories/{category_id}/attributes

获取属性

post/product/202309/categories/recommend

推荐分类

post/product/202309/images/upload

上传产品图片

post/product/202309/files/upload

上传产品文件

post/product/202309/products

创建产品

put/product/202309/products/{product_id}

编辑商品(全部更新)

post/product/202309/products/{product_id}/inventory/update

更新库存

post/product/202309/products/{product_id}/prices/update

更新库存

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

有

#### 6.5 执⾏脚本

无

## 7. 待办清单

无

