## 一、背景

需求链接：

开发分支：feature/wip-mercadoPagoPay-lyh

## 二、技术方案

### 2.1、创建订单流程

![IshldeH76oHv.png](images/IshldeH76oHv.png)

### 2.2、支付成功平台回调

![KE8PdrQZdoPY.png](images/KE8PdrQZdoPY.png)

### 2.3、数据配置

支付方式配置 翻译KEY

支付方式与平台关联配置

支付平台配置表，添加mercadoPago支付方式简称 "mercadoPago":"MY"

### 2.4、代码改动

1、添加支付渠道枚举

com.meiyunji.upseller.common.enums.TradePayTypeEnum

2、新建DLocal支付方法

DLocalMercadoPagoPayMethod extends AbstractDLocalPayMethod

### 2.5、接口传参

![A9e9dsfRkoF6.png](images/A9e9dsfRkoF6.png)

![JDn6difVwoj9.png](images/JDn6difVwoj9.png)

![PHntd7tpJoLg.png](images/PHntd7tpJoLg.png)

amount：当前币种所要支付的金额 

country：国家MX

currency：币种MXN

payment_method_id：用户选择的支付方式简称（按文档pago对应是MP，但实际此处 一次性付款应该传MY，MP调不通）

payment_method_flow：本次用redirect

payer：

name(传upseller资料的全名)

 email(主账号邮箱)

 document(CURP 为 10 至 18 个字符，RFC 为 12 或 13 个字符 本次不传)

order_id：本次购买的交易订单号

notification_url:非必填 dLocal 会向这个 URL 发送通知。允许商家实时接收支付状态的更新

callback_url:非必填 支付后回调，回到upseller跳转“支付成功”“支付失败”

参考：

