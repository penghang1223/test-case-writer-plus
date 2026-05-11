⽂档作者：赵强

评审时间：2024-05-21

参与评审：赵强

---

## 1. 需求概述

1、缓存MLA用户（店铺）支持的分期标签
https://api.mercadolibre.com/special_installments/3x_campaign/sellers/1234
返回：


分期查询标签有：
简单分期，买家支付利息（cuota-simple-paid-by-buyer）
3-12期分期付款（pcj-co-funded）
简单分期-分3期（cuota-simple-3）
简单分期-分6期（cuota-simple-6）
简单分期-分3期（mshops_cuota-simple-3）
简单分期-分6期（mshops_cuota-simple-6）
2、缓存AR分类 是否支持分期标签
https://api.mercadolibre.com/special_installments/3x_campaign/categories/MLA1055/enabled


分期查询标签有：
3-12期分期付款（pcj-co-funded）
分3期付款（3x_campaign）
分9期付款（9x_campaign）
3-12期分期付款（mshops_pcj-co-funded）
分3期付款（mshops_3x_campaign）
3、编辑页
查询店铺分期标签 和 分类分期标签
同步当前店铺和分类的分期标签 并保存到DB，
4、发布产品增加分期标签
5、同步产品保存分期标签,编辑页回显，（AR店铺产品同步一次）
6、在线更新产品增加分期标签
7、编辑页查看销售费用
SITE/listingprices?price=PRICE&listing_type_id=LISTING_TYPE_ID&tags=CAMPAIGN_TAG_ID&domain_id=$DOMAIN_ID" href="https://api.mercadolibre.com/sites/SITE/listingprices?price=PRICE&listing_type_id=LISTING_TYPE_ID&tags=CAMPAIGN_TAG_ID&domain_id=$DOMAIN_ID">https://api.mercadolibre.com/sites/SITE/listingprices?price=PRICE&listing_type_id=LISTING_TYPE_ID&tags=CAMPAIGN_TAG_ID&domain_id=$DOMAIN_ID
获取：
“产品销售价格”对于的字段：sale_fee_amount
“平台销售费用”对应的字段：meli_percentage_fee
“分期利息”对应字段：financing_add_on_fee
“固定成本”对应字段：fixed_fee

#### 1.2 需求⽂档

【【产品】MLA刊登产品支持设置分期付款需求】
https://www.tapd.cn/66310825/prong/stories/view/1166310825001043429

#### 1.4 影响范围

Mercado：保存，发布，更新，同步

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

无

#### 2.3 数据库ER图

无

## 2.4 数据库表设计

产品表

#### 2.5 性能评估

预估对线上负载和性能的影响?

无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1.同步用户分期标签

2.同步分类分期标签

3.编辑页：查询用户 + 分类分期标签

/api/mercado/campaign/by-listing-type

4.编辑页同步用户+分类分期标签

/api/mercado/campaign/sync-one

5.编辑页计算销售费用

/api/mercado/product/campaign-listing-price

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

无

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

同步mercadoAR站点未过期的店铺所有产品。

#### 4.3 定时任务

同步用户分期标签

同步分类分期标签

## 5. 开发周期

#### 5.1 ⼈⼒和排期

[嵌入表格]

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

t_shopee_category_variation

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

