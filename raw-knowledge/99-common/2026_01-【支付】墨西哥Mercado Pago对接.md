# 需求背景

当前 墨西哥有国际信用卡、本土信用卡、spei的支付方式

墨西哥的Mercado Pago 支付方式已申请完成， 可以进行使用，方便用户支付。

# 需求说明

### 一、API文档

1.对接Mercado Pago（墨西哥)文档：https://docs.dlocal.com/docs/mexico#mercado-pago

2.钱包类支付方式：https://docs.dlocal.com/docs/wallet-payments选用的方式：payment_method_flow = REDIRECT的方式（Dlocal提供的所有），checkout方案(即先跳转dlocal页面再跳转pago页面)。

![JDMqd45lBoXO.png](images/JDMqd45lBoXO.png)

![DCSbdHzgSoY3.png](images/DCSbdHzgSoY3.png)

### 二、传参情况

![RslndKBKCoKj.png](images/RslndKBKCoKj.png)

![ZOzTdBhh2oFq.png](images/ZOzTdBhh2oFq.png)

![PG4zdWpmeofF.png](images/PG4zdWpmeofF.png)

amount：当前币种所要支付的金额 

country：国家MX

currency：币种MXN

payment_method_id：用户选择的支付方式简称（按文档pago对应是MP，但实际此处 一次性付款应该传MY，MP调不通）

payment_method_flow：本次用redirect

payer：name(传upseller资料的全名)、email(主账号邮箱)、document(CURP 为 10 至 18 个字符，RFC 为 12 或 13 个字符 本次不传)

order_id：本次购买的交易订单号

notification_url:非必填 dLocal 会向这个 URL 发送通知。允许商家实时接收支付状态的更新

callback_url:非必填 支付后回调，回到upseller跳转“支付成功”“支付失败”

### 三、页面交互

Logo：

![HC60dFsJfo20.png](images/HC60dFsJfo20.png)

设计参考官网：https://www.mercadopago.com.ar/

收银台交互：

对于墨西哥的用户 ，选中支付方式Mercado Pago —— 点支付———二次确认——跳dlocal的checkout页面（回显name=全名  Email=主账号注册邮箱）——跳Mercado Pago的页面

![GEOOdE6QLomB.png](images/GEOOdE6QLomB.png)

![Vl52dYbIuoUl.png](images/Vl52dYbIuoUl.png)

![VQ4zd2b8uoD5.png](images/VQ4zd2b8uoD5.png)

### 四、对接流程

准备（目前已完成）

1. 账号：注册账户（https://dashboard.dlocal.com/signup），获取沙盒（Test 模式）和生产环境（Live 模式）API 密钥
1. 环境搭建：接入 Dlocal 沙盒环境
1. 合规要求：目前无 PCI DSS 资质：使用 REDIRECT模式 进行对接
对接：

1. 地区对应：基于用户所选的地区，及其在收银台选择的币种，展示对应支付方式
1. 确认必填参数：见第二三部分
1. 处理支付状态：解析 Dlocal 返回的状态码 确定支付是否成功
1. 测试：用沙盒 API 密钥测试支付成功、支付拒绝、超时等场景——alpha测正式环境（重点看支付方式的页面）
上线：

1. 权重：Mercado Pago ：dlocal 100%
1. 帮助文档：新增的支付方式 对应写帮助文档
1. 收集失败报错场景和常见报错，可沉淀文档。
注意：

1.对接后，除服务商（支付平台）新增Dlocal，新增的支付方式也要增加Mercado Pago。

   后台的根据交易单号主动查询处理最新交易结果，新增的交易平台及支付方式需要进行查询。

2.对接Dlocal支付后，每笔支付可以在里面付款说明里传PUID，方便异常时定位用户

![QXlOddaL7oLn.png](images/QXlOddaL7oLn.png)

3.Dlocal平台的支付方式，对应主体全为新加坡公司主体。

讨论：

![YuRvdFLZmoaC.png](images/YuRvdFLZmoaC.png)

这是dlocal给出的两者对比的数据：

从电商支付份额看：

钱包整体（以 Mercado Pago 为代表）大概11%

银行转账（SPEI/CoDi）大概 7%

在纯电商 支付 里，钱包类略大于银行转账。 

从全国使用渗透看：

约 60%墨西哥人经常用 SPEI 转账，交易量 3.8B+/年，是基础实时支付轨道。 数字钱包的用户渗透率目前大致在 10%+ 区间。

# 参考

参考历史需求：

参考对接文档：

https://docs.dlocal.com/docs/mexico#mercado-pago

https://docs.dlocal.com/docs/wallet-payments

### 

# 非功能需求

[嵌入表格]

