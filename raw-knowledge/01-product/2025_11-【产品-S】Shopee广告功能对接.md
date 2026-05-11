| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 |  |  |  |  |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武 

# 一、项目背景

## 背景介绍

此处简要说明为什么要做这个项目（功能）以及通过这个项目要达到什么样的目的。

例如：解决用户xx问题，提升xx操作效率；平台xx政策变化，需要更新xx功能满足用户正常使用

- 根据业务规划，2025年Q4计划要对接Shopee的广告功能；
- 且之前也有很多线上用户反馈，期望在UpSeller上，也能创建产品广告，以及管理产品的广告和查看广告的相关数据【主要反馈平台Mercado和Shopee】。
- 另外经过调研发现，拉美本土的ERP（Bling、Tiny(Olist)、TF ERP、马帮ERP）目前都还没有Shopee广告功能。
所以为完善和补充我们系统的功能，提高UpSeller在拉美地区的竞争力，以及满足用户的需求，本次需求对接Shopee的广告功能。

## 竞品调研/平台调研

此处介绍竞品类似功能或者平台商家中心功能，可以附上截图、视频等辅助说明

例如：竞品xxx已有此功能，支持查看xxx及导出xxx等

### Shopee卖家中心

![KbgNdtc0Yo6u.png](images/KbgNdtc0Yo6u.png)

![VbdNdLffGoxw.png](images/VbdNdLffGoxw.png)

详细功能介绍可参考附件：

Shopee新版广告使用帮助说明文档

### BigSeller的 Shopee广告功能

![L5Xudp16noXX.png](images/L5Xudp16noXX.png)

详情功能说明参考说明：https://help.bigseller.pro/zh_CN/detailPage/2/1/7752/content

### 妙手ERP的 Shopee广告功能

![MBrddYSJAokH.png](images/MBrddYSJAokH.png)

详情功能说明参考说明：https://erp.91miaoshou.com/help_center/article_11846.html

BigSeller 和 妙手ERP 对比：

- BS 有 广告分时预算功能。【但是根据BS反馈，该功能启用后，可能会影响到Shopee对 广告的ROAS指标的 AI评估（预测ROAS设定的合理值）】
- 妙手 创建广告时，支持"选择多店铺"，批量创建；
## Shopee平台 Ads 接口

| 序号 | 接口名称 | 请求方式 | 接口功能说明 | 备注 | 1 | v2.ads.get_total_balance | get | 获取卖家的⼴告账户总余额，包括已⽀付和免费的信⽤额度。 |  | 2 | v2.ads.get_shop_toggle_info | get | 查询卖家的⼴告开关状态，包括⾃动充值和促销活动的开关状态。 |  | 3 | v2.ads.get_recommended_keyword_list | get | 根据商品 ID 和卖家输⼊的关键词，获取推荐的关键词列表，包括质量得分、搜索量和建议出价 |  | 4 | v2.ads.get_recommended_item_list | get | 获取推荐的商品列表，⽤于⼴告推⼴，包括商品状态、标签和正在进⾏的⼴告类型。 |  | 5 | v2.ads.get_all_cpc_ads_hourly_performance | get | 获取 "店铺维度" 指定⽇期内每⼩时的 CPC ⼴告性能数据，包括曝光量、点击量、转化率和费⽤等指标 |  | 6 | v2.ads.get_all_cpc_ads_daily_performance | get | 获取 "店铺维度" 指定⽇期范围内每⽇的 CPC ⼴告性能数据，包括曝光量、点击量、转化率和费⽤等指标。 |  | 7 | v2.ads.create_auto_product_ads | post | 创建⾃动商品⼴告，设置预算、起⽌时间和出价策略。 |  | 8 | v2.ads.edit_auto_product_ads | post | 编辑已创建的⾃动商品⼴告，如调整预算、状态、起止时间 |  | 9 | v2.ads.get_product_campaign_daily_performance | get | 获取指定⽇期范围内商品⼴告活动的  每⽇性能数据，包括曝光量、点击量、转化率和费⽤等指标 | 获取 单个或多个 广告的具体数据 | 10 | v2.ads.get_product_campaign_hourly_performance | get | 获取指定⽇期内的商品⼴告活动  每⼩时的性能数据，包括曝光量、点击量、转化率和费⽤等指标 | 获取 单个或多个 广告的具体数据 | 11 | v2.ads.get_product_level_campaign_id_list | get | 获取店铺内商品级别的广告活动 ID 列表，方便进一步查询和管理广告活动。 |  | 12 | v2.ads.get_product_level_campaign_setting_info | get | 获取指定广告活动的详细设置信息，包括广告类型、预算、投放位置等。 |  | 13 | v2.ads.create_manual_product_ads | post | 创建手动商品广告，包括设置预算、出价、商品和关键词、起止时间。 |  | 14 | v2.ads.edit_manual_product_ad_keywords | post | 编辑已创建的手动商品广告的关键词，如添加、删除或修改关键词。 |  | 15 | v2.ads.edit_manual_product_ads | post | 编辑已创建的手动商品广告，如调整预算、出价、关键词和广告位。 |  | 16 | v2.ads.get_create_product_ad_budget_suggestion | get | 根据商品信息和广告设置，获取建议的广告预算范围。 |  | 17 | v2.ads.get_product_recommended_roi_target | get | 获取与商品相关的推荐 ROI 目标，帮助卖家确定合适的投资回报率 |  |  |  |  |  |  | 18 | v2.ads.get_ads_fácil_shop_rate | get | 获取 Ads Facil 计划的店铺费率 | 本期不对接 | 19 | v2.ads.check_create_gms_product_campaign_eligibility | get | 检查卖家是否可以 创建 GMS 广告活动的资格【白名单用户】 | GMV MAX广告功能 | 20 | v2.ads.create_gms_product_campaign | post | 创建 GMS 广告。包括起止日期、每日预算、ROAS值 | GMV MAX广告功能 | 21 | v2.ads.list_gms_user_deleted_item | post | 获取已被卖家从GMS广告中删除的 产品 | GMV MAX广告功能 | 22 | v2.ads.edit_gms_item_product_campaign | post | GMS 广告中添加/删除产品 | GMV MAX广告功能 | 23 | v2.ads.get_gms_campaign_performance | get | 获取 GMS 广告效果（具体指标）。包括总费用、每次点击费用、点击次数、转化率等。 | GMV MAX广告功能 | 24 | v2.ads.get_gms_item_performance | get | 获取GMS广告产品的效果（指标）：1、返回的响应由item_id排序 2、只有 有效果 的产品才会返回 | GMV MAX广告功能 |
序号

接口名称

请求方式

接口功能说明

备注

1

v2.ads.get_total_balance

get

获取卖家的⼴告账户总余额，包括已⽀付和免费的信⽤额度。

2

v2.ads.get_shop_toggle_info

get

查询卖家的⼴告开关状态，包括⾃动充值和促销活动的开关状态。

3

v2.ads.get_recommended_keyword_list

get

根据商品 ID 和卖家输⼊的关键词，获取推荐的关键词列表，包括质量得分、搜索量和建议出价

4

v2.ads.get_recommended_item_list

get

获取推荐的商品列表，⽤于⼴告推⼴，包括商品状态、标签和正在进⾏的⼴告类型。

5

v2.ads.get_all_cpc_ads_hourly_performance

get

获取 "店铺维度" 指定⽇期内每⼩时的 CPC ⼴告性能数据，包括曝光量、点击量、转化率和费⽤等指标

6

v2.ads.get_all_cpc_ads_daily_performance

get

获取 "店铺维度" 指定⽇期范围内每⽇的 CPC ⼴告性能数据，包括曝光量、点击量、转化率和费⽤等指标。

7

v2.ads.create_auto_product_ads

post

创建⾃动商品⼴告，设置预算、起⽌时间和出价策略。

8

v2.ads.edit_auto_product_ads

post

编辑已创建的⾃动商品⼴告，如调整预算、状态、起止时间

9

v2.ads.get_product_campaign_daily_performance

get

获取指定⽇期范围内商品⼴告活动的  每⽇性能数据，包括曝光量、点击量、转化率和费⽤等指标

获取 单个或多个 广告的具体数据

# 二、项目规划

[画板/思维导图]

# 三、项目概述

此处列举具体的功能点、项目价值和注意事项

## 功能概述【一期功能对接】

1. 新增"Shopee广告功能"的API授权；
1. Shopee 营销管理 模块。新增"广告管理"；支持管理Shopee广告；
1. 记录"shopee广告"的操作日志
1. 数据模块，新增 "广告数据分析" 和 "Shopee广告管理"，支持查看"Shopee广告数据"
[画板/思维导图]

## 预期收益

1. 提升"产品模块" 渗透率XXX； 【（shopee平台，使用产品模块的日活）➗（Shopee的总日活）】
1. 提供更完整的运营闭环，增强用户粘性；【UpSeller已覆盖商品/产品、促销、库存、订单、数据等基础模块对接，但尚未对接广告功能】
1. 提升用户满意度，提高 UpSeller ERP 在本土的 竞争力；
1. 覆盖新的卖家群体xx万，增加拉新渠道【Shopee 日活/用户的 10% ？？】
1. 为更多"商业化"能力，提供基础功能支持；
## 注意事项

列出容易遗漏或忽略的问题

例如：上线后需要单独发系统公告通知

1、上线前，需要对运营培训。以及上线后的运营推广；

2、上线一定时间（公测一周后），申请单独的系统公告通知；

3、该功能对接会涉及到 "资损场景"；开发和测试时，要重点关注的对好数据；

4、要加 用户的操作日志；或者是广告的日志记录；

## 名词解释

专有名词或者简称、缩写的解释说明

例如： ASIN：亚马逊产品唯一编码

CPC：单次点击成本（Cost Per Click），指每次点击的成本，是一种常见的广告收费方式。CPC定价模型适用于多种类型的广告，包括在搜索结果中展示的广告、横幅广告和社交媒体广告。

ROAS：广告支出回报率（Return on Advertising Spend）是一个衡量广告活动效果的关键指标，用于显示每花费一元广告费所能带来的营收。它的计算公式是 广告活动收入 ÷ 广告活动成本。

ROI：广告投资回报率（Return on Investment），是衡量广告活动效益的重要指标。它表示广告活动带来的净利润与广告投入成本的比率。【ROI= ((广告总收入-其他成本)-广告投入成功) / 广告投入成本】

# 三、需求说明

详细说明需求的流程和内容

例如：流程图、原型图截图、字段说明表格、历史数据处理等

## 3.1、店铺授权

![ONMVdK99hofo.png](images/ONMVdK99hofo.png)

要先授权 店铺，或者店铺授权是有效的，才能继续授权广告；

如果店铺授权过期了，不允许授权新增授权"广告"；或者"重新授权广告"；

授权广告时，要判断授权回来的店铺，与"发起授权时的店铺（ID）是否一致"；一致成功；不一致授权不成功，报错"授权店铺不一致"；

店铺授权 过期后，是否需要将 广告授权，也给置为过期？？？

Shopee卖家中心结构

![YmgVdXBBLoHl.png](images/YmgVdXBBLoHl.png)

## 3.2、产品管理

![DZPzdYsiwoQL.png](images/DZPzdYsiwoQL.png)

### 3.2.1、Shopee营销管理-广告管理

广告列表

![S1Z1dxg7foVO.png](images/S1Z1dxg7foVO.png)

|  | 广告名称/ID | 广告类型竞价方式位置 | 状态广告时间 | 预算 | 目标ROAS | 广告费用 | 销售额 | 投资产出比 | 浏览量 | 点击次数 | 点击率 | 转化 | 转化率 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
广告名称/ID

广告类型

竞价方式

位置

状态

广告时间

预算

目标ROAS

广告费用

销售额

投资产出比

浏览量

点击次数

点击率

转化

转化率

创建/编辑广告【草稿原型】

## 3.3、数据模块

### 3.3.1、广告数据分析（Shopee广告数据）

架构方案一：

![NrlYdJhkto83.png](images/NrlYdJhkto83.png)

架构方案二：

![GlvBd4L43oFn.png](images/GlvBd4L43oFn.png)

# 四、涉及敏感数据处理

需求如涉及到产品的价格、库存的处理。需要详细说明是否存在特殊逻辑。例如价格需要进行"百分比"的处理，"库存"是可用库存还是全部库存等等。

例如：Magalu产品价格：需要做"百分比"处理。同步回来价格"除以100"，更新价格"乘以100".

广告设置的所有数据

要记录操作日志

# 五、参考资料

提供给开发和测试人员参考的信息

例如：测试店铺账号、API 文档地址、平台政策说明文档等

# 六、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 | 记录用户在UpSeller操作广告的日志 | 统计需求 | 是 | 是否有埋点的需求以及后端的统计标识 | 导入/导出字段变化 | 是 | 支持导出广告数据；（是否在第一期做？） | 重跑数据/追溯数据 | 否 |  | 定时任务 | 是 |  | VIP功能限制 | 否 |  | 权限变更 | 是 | 增加子账号权限 | 店铺授权范围变更 | 是 | 用户要使用功能，需要重新授权 | 撰写帮助文档 | 是 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 是 | 资损场景:1、【产品/库存】涉及更改价格、折扣价、库存2、【订单】涉及订单产品/商品【个数】，导致多发/少发/错发:3、【发票】涉及发票金额计算 | 运营推广 | 是 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

是

记录用户在UpSeller操作广告的日志

统计需求

是

是否有埋点的需求以及后端的统计标识

导入/导出字段变化

是

支持导出广告数据；（是否在第一期做？）

重跑数据/追溯数据

否

定时任务

是

VIP功能限制

否

权限变更

是

增加子账号权限

店铺授权范围变更

是

用户要使用功能，需要重新授权

撰写帮助文档

是

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

是

资损场景:

1、【产品/库存】涉及更改价格、折扣价、库存

- 在线产品更改价格，库存，折扣价
- 营销活动
- 库存同步等
2、【订单】涉及订单产品/商品【个数】，导致多发/少发/错发:

- 订单产品数量取值;
- 订单金额，商品金额，折扣价，运费
- 配对关系
- 全局改动面单:打印数据正确等
3、【发票】涉及发票金额计算

运营推广

是

灰度测试

否

