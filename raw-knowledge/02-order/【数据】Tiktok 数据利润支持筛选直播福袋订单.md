## 1、背景

需求链接：https://upseller.feishu.cn/record/PEM6rvMPieG6MXccxMOcM283nmb

开发分支：feature/wip-luckyBagOrderStat-lyh

## 2、技术方案

### 2.1 概要

1. 数据模块-销售统计，高级筛选区分福袋类型订单
1. 订单利润-TK利润，高级筛选区分福袋类型订单
![BmqsdCSIEoB8.png](images/BmqsdCSIEoB8.png)

业务规则：

高级筛选，增加福袋类型，改变下拉选框形式为多选，高级筛选-TikTok-订单类型，选项分别为：全部、常规订单（非样品和非福袋）、样品订单、福袋订单。

产品销量中平均售价、客单价等指标，不用排除福袋订单（结果会比实际的偏低）

涉及页面：

数据-销售报表

![M7l0dRApVoia.png](images/M7l0dRApVoia.png)

财务-订单利润

![AoQHdnBwSofr.png](images/AoQHdnBwSofr.png)

### 2.2 改动分析

定时任务

| 序号 | 定时任务名称 | 代码地址 | 调用场景 | 备注 | 开发负责人 | 进度 | 1 | syncOrderStatCloneJob | com.meiyunji.upseller.service.order.service.OrderStatisticsService#processStatSalesPaid | 统计订单销量数据 | TikTok平台订单支持福袋订单 | 罗义华 | 完成 | 2 | syncProductSaleStatJob | com.meiyunji.upseller.service.order.service.OrderStatisticsService#processOrderProductSalesPaid | 产品维度销量统计 | TikTok平台订单支持福袋订单 | 罗义华 | 完成 | 3 | syncVariationSaleStatJob | com.meiyunji.upseller.service.order.service.OrderStatisticsService#processVariationSalesPaid | 变种维度销量统计 | TikTok平台订单支持福袋订单 | 罗义华 | 完成 | 4 | orderCustomerStatisticsJob | com.meiyunji.upseller.service.order.service.OrderCustomerStatisticsService#statCustomerDistributionByCountryAndState | 客服l分布统计 | TikTok平台订单支持福袋订单 | 罗义华 | 完成 |
序号

定时任务名称

代码地址

调用场景

备注

开发负责人

进度

1

syncOrderStatCloneJob

com.meiyunji.upseller.service.order.service.OrderStatisticsService#processStatSalesPaid

统计订单销量数据

TikTok平台订单支持福袋订单

罗义华

完成

2

syncProductSaleStatJob

com.meiyunji.upseller.service.order.service.OrderStatisticsService#processOrderProductSalesPaid

产品维度销量统计

TikTok平台订单支持福袋订单

罗义华

完成

3

syncVariationSaleStatJob

com.meiyunji.upseller.service.order.service.OrderStatisticsService#processVariationSalesPaid

变种维度销量统计

TikTok平台订单支持福袋订单

罗义华

完成

4

orderCustomerStatisticsJob

com.meiyunji.upseller.service.order.service.OrderCustomerStatisticsService#statCustomerDistributionByCountryAndState

客服l分布统计

TikTok平台订单支持福袋订单

罗义华

完成

API接口添加对福袋订单的过滤支持

高级赛选支持多选，多选时，类别使用英文状态的逗号隔开，如：orderType= 1,2 表示查询样品订单和福袋订单

1. 常规订单：orderType=0（非样品订单、非福袋订单的订单)
1. 样品订单：orderType=1（样品订单）
1. 福袋订单：orderType=2（福袋订单）
| 序号 | 接口URL | 代码地址 | 调用场景 | 备注 | 开发负责人 | 进度 | 1 | /api/statistics/product-sale-report-data | com.meiyunji.upseller.service.order.service.OrderStatisticsService#getStatisticDataForDay | 数据->销售报表->业绩概览，页面查询接口 | 支持按照福袋订单筛选 | 徐洋洋 | 完成 | 2 | /api/statistics/shop-sale-all-data | com.meiyunji.upseller.service.order.service.OrderStatisticsService#getShopSaleDataForDay | 数据->销售报表->销售业绩，汇总查询 | 支持按照福袋订单筛选 | 徐洋洋 | 完成 | 3 | /api/statistics/shop-sale-all-list | com.meiyunji.upseller.service.order.service.OrderStatisticsService#findShopSaleAllDataList | 数据->销售报表->销售业绩，分页查询 | 支持按照福袋订单筛选 | 徐洋洋 | 完成 | 4 | /api/statistics/shop-sale-all-list-export | com.meiyunji.upseller.service.order.service.OrderStatisticsService#exportShopSaleAllDataList | 数据->销售报表->销售业绩，数据导出 | 支持按照福袋订单导出 | 徐洋洋 | 完成 | 5 | /api/statistics/product-sale-all-data | com.meiyunji.upseller.service.order.service.OrderStatisticsService#getProductOrderSaleTotal | 数据->销售报表->产品销量，汇总查询 | 支持按照福袋订单筛选 | 陈锌悦 |  | 6 | /api/statistics/product-sale-all-list | com.meiyunji.upseller.service.order.service.OrderStatisticsService#findProductOrderSaleList | 数据->销售报表->产品销量，分页查询 | 支持按照福袋订单筛选 | 陈锌悦 |  | 7 | /api/statistics/product-sale-all-list-export | com.meiyunji.upseller.service.order.service.OrderStatisticsService#getExportProductSaleAllDataList | 数据->销售报表->产品销量，导出数据 | 支持按照福袋订单导出 | 陈锌悦 |  | 8 | /api/customer-statistics/summary | com.meiyunji.upseller.service.order.service.OrderCustomerStatisticsService#summary | 数据->销售报表->客户分布，汇总数据 | 支持按照福袋订单筛选 | 陈锌悦 |  | 9 | /api/customer-statistics/list | com.meiyunji.upseller.service.order.service.OrderCustomerStatisticsService#list | 数据->销售报表->客户分布，列表数据 | 支持按照福袋订单筛选 | 陈锌悦 |  | 10 | /api/customer-statistics/page | com.meiyunji.upseller.service.order.service.OrderCustomerStatisticsService#page | 数据->销售报表->客户分布，分页查询 | 支持按照福袋订单筛选 | 曾嘉良 |  | 11 | /api/customer-statistics/export | com.meiyunji.upseller.service.order.service.OrderCustomerStatisticsService#export | 数据->销售报表->客户分布，导出数据 | 支持按照福袋订单导出 | 曾嘉良 |  | 12 | /api/profit-report/page | com.meiyunji.upseller.service.order.service.OrderProfitReportService#page | 财务->订单利润->TikTok 利润，分页查询 | 支持按照福袋订单筛选 | 曾嘉良 |  | 13 | /api/profit-report/summary | com.meiyunji.upseller.service.order.service.OrderProfitReportService#summary | 财务->订单利润->TikTok 利润，汇总数据 | 支持按照福袋订单筛选 | 曾嘉良 |  | 14 | /api/profit-report/export | com.meiyunji.upseller.service.order.service.OrderProfitReportService#export | 财务->订单利润->TikTok 利润，导出数据 | 支持按照福袋订单导出 | 曾嘉良 |  | 15 | /api/statistics/product-variation-sale-all-data | com.meiyunji.upseller.service.order.service.OrderStatisticsService#getProductVariationSaleTotal | 数据->销售报表->产品变种销量，汇总查询 | 支持按照福袋订单筛选 | 陈锌悦 |  | 16 | /api/statistics/variation-sale-all-list | com.meiyunji.upseller.service.order.service.OrderStatisticsService#variationSaleStatistics | 数据->销售报表->产品变种销量，分页查询 | 支持按照福袋订单筛选 | 陈锌悦 |  | 17 | /api/statistics/variation-sale-all-list-export | com.meiyunji.upseller.service.order.service.OrderStatisticsService#getExportProductVariationSaleAllDataList | 数据->销售报表->产品变种销量，导出数据 | 支持按照福袋订单导出 | 陈锌悦 |  | 18 | /api/mobile/statistics/shop-sale-all-data |  |  |  | 徐洋洋 | 完成 | 19 | /api/sale-data/summary-shop | com.meiyunji.upseller.service.order.service.OrderStatisticsService#summarySaleDataByShop | 数据->销售报表->店铺维度销售业绩，汇总 |  |  |  | 20 | /api/statistics/sale-data/list-shop | com.meiyunji.upseller.service.order.service.OrderStatisticsService#statSaleDataByShop | 数据->销售报表->店铺维度销售业绩，分页查询 |  |  |  |  |  |  |  |  |  |  | 21 | /api/statistics/product-sale-trend-chart |  | 数据->销售报表->产品销量，查看单个产品销量分析 |  |  |  |
序号

接口URL

代码地址

调用场景

备注

开发负责人

进度

1

/api/statistics/product-sale-report-data

com.meiyunji.upseller.service.order.service.OrderStatisticsService#getStatisticDataForDay

数据->销售报表->业绩概览，页面查询接口

支持按照福袋订单筛选

徐洋洋

完成

2

/api/statistics/shop-sale-all-data

com.meiyunji.upseller.service.order.service.OrderStatisticsService#getShopSaleDataForDay

数据->销售报表->销售业绩，汇总查询

支持按照福袋订单筛选

徐洋洋

完成

3

/api/statistics/shop-sale-all-list

com.meiyunji.upseller.service.order.service.OrderStatisticsService#findShopSaleAllDataList

数据->销售报表->销售业绩，分页查询

支持按照福袋订单筛选

徐洋洋

完成

4

/api/statistics/shop-sale-all-list-export

com.meiyunji.upseller.service.order.service.OrderStatisticsService#exportShopSaleAllDataList

数据->销售报表->销售业绩，数据导出

支持按照福袋订单导出

徐洋洋

完成

5

/api/statistics/product-sale-all-data

com.meiyunji.upseller.service.order.service.OrderStatisticsService#getProductOrderSaleTotal

数据->销售报表->产品销量，汇总查询

支持按照福袋订单筛选

陈锌悦

6

/api/statistics/product-sale-all-list

com.meiyunji.upseller.service.order.service.OrderStatisticsService#findProductOrderSaleList

数据->销售报表->产品销量，分页查询

支持按照福袋订单筛选

陈锌悦

7

### 2.3 数据库ER图

无

### 2.4 数据库表设计

更新表字段备注SQL

失败回滚SQL

### 2.5 性能评估

无

### 2.6 灰度方案

无

## 3 接口设计

#### 3.1 主项⽬接⼝

无

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

无

## 4 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

无

#### 4.3 定时任务

无

## 5. 开发周期

#### 5.1 ⼈⼒和排期

[嵌入表格]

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

