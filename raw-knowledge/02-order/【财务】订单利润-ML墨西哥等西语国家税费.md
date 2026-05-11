# 背景

需求链接：

开发分支：feature/wip-mercadoTaxAmount-lyh

# 技术方案

### 2.1 概要

1.Mercado账单同步生成一条税费明细

2.Mercado生成订单利润，通过税费明细账单生成税费

3.Mercado店铺利润，根据Mercado订单利润税费生成店铺税费

4.Tiktok税费从交易费字段中迁移到税费字段（订单利润、店铺利润）

### 2.2 核心流程

1、Mercado账单同步单独记录一条税费明细（tax_status = 'applied'）

- transaction_detail = up_tax_amount
- detail_id = payment_info[0].payer_id
- detail_amount = SUM(tax_detail.original_maount - tax_detail.refunded_maount)
- detail_type = tax
- detail_sub_type = tax
![IA8zdvPeHohb.png](images/IA8zdvPeHohb.png)

2、Mercado生成订单利润，通过税费明细账单生成税费

- 税费（tax_amount）= select sum(detail_amount) from t_mercado_order_bill where transaction_detail = up_tax
- 总费用=佣金+交易费+运费+其他平台费用+税费
- 平台回款=订单收入-平台费用-退款   （平台费用算上税费后有变动）
- 利润=回款-成本  
- 利润率=利润/订单金额
3.Mercado店铺利润，根据Mercado订单利润税费生成店铺税费

- 税费（tax_amount）= select sum(tax_amount) from t_order_profit_report
- 总费用=佣金+交易费+运费+其他平台费用+税费
- 平台回款=订单收入-平台费用-退款   （平台费用算上税费后有变动）
- 利润=回款-成本  
- 利润率=利润/订单金额
4.Tiktok税费从交易费字段中迁移到税费字段（订单利润、店铺利润）

- 订单税费（tax_amount）= select sum(tax_amount) from t_tiktok_order_bill_item
- 店铺税费（tax_amount）= select sum(tax_amount) from t_order_profit_report
- 交易费（transaction_fee）= 0
- 总费用=佣金+税费+运费+其他平台费用+税费
- 平台回款=订单收入-平台费用-退款   （平台费用算上税费后有变动）
- 利润=回款-成本  
- 利润率=利润/订单金额
## 2.3 数据库ER图

#### 2.3.1 表结构修改

# 接口变更

（1）订单利润分页查询，返回税费字段

接口：/api/profit-report/page

注意：Tiktok平台的订单利润页面，税费也改为取新字段的值

（2）店铺利润分页查询，返回税费字段

接口：/api/shop-profit-report/page

# 数据处理

1、Tiktok税费从交易费字段中迁移到税费字段（订单利润、店铺利润），交易费设置为0

2、2026年起跑。上线后，下单时间2026年1月及以后的订单

# 风险评估

不涉及

# 测试方案

## 6.1 影响点

# 问题沟通&待办

# 8. 开发周期

后端2.5天

