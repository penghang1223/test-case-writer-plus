# 背景

需求链接：

开发分支：feature/wip-webTodaySaleData-lyh

# 技术方案

### 2.1 概要

1. 小时维度统计销量区分普通订单、样品订单、福袋订单，排除N天内未登录的用户
1. 移动端APP经营看板看今日的销售数据添加昨日同期
1. Web端，首页添加今日销量图表
1. 【数据】模块销售概览，添加今日销量，支持按照平台、店铺、订单类型筛选数据
### 2.2 核心流程

数据统计变更（syncOrderStatPerHourJob）

1、统计维度变更

旧：用户（PUID） + 日期（yyyy-MM-dd HH） + 店铺（shopId） 

新：用户（PUID） + 日期（yyyy-MM-dd HH） + 店铺（shopId）+ 订单类型（sample_order_flag）

2、统计范围变更：N天（15）内未登录的用户不统计今日销量

关键指标定义：

- 昨日同期订单量：昨日开始时间 ~ 当前时间减去1天，有效订单量（用户时区）
- 昨日同期销售额：昨日开始时间 ~当前时间减去1天，有效订单的销售额累计（用户时区）
- 订单量：时间范围内的有效订单量
- 销售额：时间范围内有效订单量销售额累计
## 2.3 数据库ER图

#### 2.3.1 表结构修改

# 接口变更

（1）手机端APP查询今日销量，添加昨日同期订单量、昨日同期销售额字段

接口：/api/mobile/statistics/sale-data/per-hour

![EATldFEwCoWj.png](images/EATldFEwCoWj.png)

（2）Web端销售概览，产品排行取Top5，返回Top5店铺排行

接口：/api/statistics/product-sale-report-data

![EtwxdY9VjovK.png](images/EtwxdY9VjovK.png)

（3）Web端添加查询今日销量接口（兼容移动端接口，新开一个接口）

接口：http://dapi.meiyunji.net/project/1003/interface/api/784182

![KFnYdCrvSomS.png](images/KFnYdCrvSomS.png)

# 数据处理

跑昨日Tiktok平台的销量数据

# 风险评估

1、Web端每五分钟调一次接口，是否会产生流量压力

# 测试方案

## 6.1 影响点

# 问题沟通&待办

# 8. 开发周期

后端二天

