# 背景

需求链接：

开发分支-后台：feature/wip-kolCommission-lyh

开发分支-APP：feature/wip-kolCommission-lyh

# 技术方案

### 2.1 概要

1. 新增一份按照KOL名字顺序聚合导出的佣金明细表格tab页
1. “按月佣金汇总”模块展示KOL当月总共有多少vip用户
1. 管理后台显示KOL的合作状态
1. 增加显示KOL的收款账号
### 2.2 变动分析

1、KOL汇总导出添加佣金明细 Sheet

![TAWpdxmpAo6J.png](images/TAWpdxmpAo6J.png)

| 表头字段 | 说明 | Partner | KOL名字，名字为空取KOL邮箱（不脱敏）t_user.nick_name | User Email | 购买套餐的用户的邮箱（脱敏，前6位替换为 ******） | KOL Referral code | KOL的推荐码 t_kol_user.aff_code | User Registration time | 推荐用户注册时间 | User Payment time | 支付套餐时间 | Plan | 用户购买套餐 | Currency | 用户付费币种 | Actual paid amount | 用户的实付金额 |
表头字段

说明

Partner

KOL名字，名字为空取KOL邮箱（不脱敏）t_user.nick_name

User Email

购买套餐的用户的邮箱（脱敏，前6位替换为 ******）

KOL Referral code

KOL的推荐码 t_kol_user.aff_code

User Registration time

推荐用户注册时间

User Payment time

支付套餐时间

Plan

用户购买套餐

Currency

用户付费币种

Actual paid amount 

用户的实付金额

替换表头-KOL佣金汇总：

![K7iTdWMQZocb.png](images/K7iTdWMQZocb.png)

月度KOL佣金汇总：

![Sxw5d6C49oaq.png](images/Sxw5d6C49oaq.png)

月度KOL佣金明细：

![S8gEd1mNBorN.png](images/S8gEd1mNBorN.png)

KOL佣金详情：

![MkogdskITo56.png](images/MkogdskITo56.png)

2、按月佣金汇总添加VIP用户总数

包含V1、V2、V3、V4、V5用户（Puid）去重数量

![CZyudxck6o8w.png](images/CZyudxck6o8w.png)

3、管理KOL账号，添加和编辑KOL信息支持设置KOL账号合作状态和收款账号

只有状态是合作状态，才计算佣金

![KvYzdrbIToiI.png](images/KvYzdrbIToiI.png)

4、管理KOL账号支持单独设置KOL佣金

生效时间必须大于设置当天

生效时间：计算佣金时，取距离当前时间最近生效时间的比例进行计算佣金

页面佣金比例：展示当前生效的佣金比例

![HHk7d9btvoHv.png](images/HHk7d9btvoHv.png)

## 2.3 数据库ER图

#### 2.3.1 表结构修改

# 接口变更

（1）月度佣金汇总查询，返回值添加VIP总数

接口：/api/kol-commission/month-summary-page

![NHd3dtkzIoG0.png](images/NHd3dtkzIoG0.png)

（2）管理KOL账号分页查询，返回值添加合作状态、状态更新时间、收款账号

接口：/api/kol-user/page

![OzWydx98Bop0.png](images/OzWydx98Bop0.png)

（3）添加、编辑KOL账号，支持设置收款账号、合作状态（必填）

接口：/api/kol-user/add、/api/kol-user/update

![OWmvdO0xUoBf.png](images/OWmvdO0xUoBf.png)

（4）KOL佣金比例更新接口

接口（Post）：/api/kol-user/settingCommissionRate

![KO2ndEmk1ovW.png](images/KO2ndEmk1ovW.png)

（5）查询佣金比例更改日志

接口（GET）：/api/kol-user/commissionRateLog?puid=10086

（6）佣金信息统计页面，支持按照KOL邮箱查询

接口：/api/kol-commission/commissionRecord-page

![FUstdsIQ8onh.png](images/FUstdsIQ8onh.png)

# 数据处理

1、月度佣金汇总，给之前的数据生成总VIP用户数

2、每天APP定时任务计算佣金时，将最新的佣金比例设置到KOL用户信息

# 风险评估

# 测试方案

## 6.1 影响点

# 问题沟通&待办

# 8. 开发周期

后端二天

