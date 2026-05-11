# 背景

需求链接：

开发分支：feature/wip-dlocal-zjl

# 技术方案

## 2.1 概要

1. 新增dlocal支付平台SDK工程，dlocal-api-sdk
1. 对接dlocal支付平台&支付方式，阿根廷—Bank Transfer，秘鲁—BCP、 Payvalida，智利—Khipu
1. 兼容新支付平台&支付方式的财务推送
1. 管理后台-充值记录，兼容新支付平台&支付方式的回显
1. 管理后台-充值赠送-手工录入退款，兼容新支付平台&支付方式
## 2.2 核心流程

###  2.2.1创建订单时序图

### 2.2.2支付回调时序图

## 2.3 数据库ER图

### 2.3.1 表结构修改

DML语句

# 平台接口

## 3.1 创建支付接口

参数解释：

![BEibdw7u0oNg.png](images/BEibdw7u0oNg.png)

返回值解释：

关键参数：

id：平台订单id

status：订单状态

order_id：UP12345

## 3.2 查询订单接口

payment_id指UP流水号

## 3.3 webhook回调

只需要关注status

## 3.4 平台状态映射

终态：finish，refunded。付款争议确认。

![Rb92dnjy8oWT.png](images/Rb92dnjy8oWT.png)

## 3.5 接口签名

参考：https://docs.dlocal.com/docs/generate-signature

# 接口变更

### 3.1 APP

影响接口：

/api/pay/pay-order

/api/crontab/gift-finance-push

/api/finance-summary-push

/api/crontab/check-trade-pay-status

新增接口：

/api/payment/dlocal/callback

### 3.2 管理后台

影响接口：

/api/user/trade

/api/recharge/gift/index

/api/user/api/user/trade-detail

/api/recharge/gift/save

# 数据处理

无

# 风险评估

1、金额传参是否正常

2、上线后观察支付成功&失败情况

3、支付相关监控

# 测试方案

1. 抽取一个平台回归 geepay
1. 测试新接入的支付平台&支付方式
# 问题沟通&待办

1、接口相关，与平台对。

待办：

1、document传参确认

2、创建订单流程确认

3、支付争议状态确认

# 8. 开发周期

后端12-10~12-12 （sdk1天、app1.5天）

前端12-09~12-10

联调、提测12-12

测试12-15~12-17

上线12-18

