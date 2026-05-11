# 后端改动点

## 套餐列表接口

返回值新增月均价

url

/api/chargeGoods/package/list

返回值

[嵌入表格]

对应页面

![OfSMdGIOZokN.png](images/OfSMdGIOZokN.png)

## 加油包价格接口

返回值增加优惠节省金额

/api/chargeGoods/refuelbag/chargeList

返回值

[嵌入表格]

对应页面

![XOD0dBKvgoEL.png](images/XOD0dBKvgoEL.png)

## 支付方式的获取接口

增加currency币种字段，取币种支持的字段，去除根据语言额外添加支付宝的逻辑

url ：/api/chargeGoods/package/detail

入参:

[嵌入表格]

对应页面

![Q1GJdBgLuoN9.png](images/Q1GJdBgLuoN9.png)

## 收银页获取套餐周期接口

返回值新增月均价

url: /api/chargeGoods/package/getPeriodList

入参增加

[嵌入表格]

返回值

[嵌入表格]

对应页面

![YfbPdoyDDoqE.png](images/YfbPdoyDDoqE.png)

## 加油包收银页计算价格接口

/api/chargeGoods/refuelbag/chargeDetail

入参增加

[嵌入表格]

返回值增加字段

[嵌入表格]

只是在下单接口会校验最低购买数

/api/payment/stripe/stripe

/api/payment/pix/pix

/api/payment/airWallex/create

以上接口增加currency字段

对应页面

![POhsdHzOroIG.png](images/POhsdHzOroIG.png)

## 套餐购买续费类型去除最低购买数限制

/api/chargeGoods/package/packageCalcPendingPay

在下单接口会校验(购买类型、续费类型的)最低购买数

下单接口算出一个最低购买数与用户实际的购买数做判断

/api/payment/stripe/stripe

/api/payment/pix/pix

/api/payment/airWallex/create

入参增加

[嵌入表格]

## 套餐价格计算接口

返回值新增截止时间

url

/api/chargeGoods/package/packageCalcPendingPay

返回值

[嵌入表格]

对应页面

![O8Czdil1Sosw.png](images/O8Czdil1Sosw.png)

## PIX支付增加CPF、CNPJ合法性校验接口

接口ur

POST /api/payment/pix/validate-parameter

入参

[嵌入表格]

返回

[嵌入表格]

