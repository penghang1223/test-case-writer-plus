# 需求背景

1.选择用Geewallet的信用卡支付的方式，之前不返回分期相关信息，现在会返回，可对接，便于支付失败时排查问题

![XrrrdSABmoOF.png](images/XrrrdSABmoOF.png)

![XTfIdv8eOoVi.png](images/XTfIdv8eOoVi.png)

2.后台交易记录：原来记在一起的 支付平台，需要分开展示为支付平台  支付方式：

![CuC6dbKYuoIQ.png](images/CuC6dbKYuoIQ.png)

# 需求概述

1.存Geewallet信用卡支付方式返回的分期信息

2.后台的支付相关记录，需要新增展示字段[支付平台]，用于展示服务商

3.后台支付类的hover展示(退款 分期)统一交互

# 需求说明

# 一、存值

服务商：Geewallet      支付方式：信用卡支付（当前只有本土信用卡 BR和MX）

![R9NtdqfU8orj.png](images/R9NtdqfU8orj.png)

支付成功后返回的异步通知，数据库存字段分期描述installmentsDes:

![QqYUdz4utowd.png](images/QqYUdz4utowd.png)

接口：

https://geepayer.com/docs/#section/PayIn/%E5%BC%82%E6%AD%A5%E9%80%9A%E7%9F%A5

历史支付记录不用重新查询，仅记录新的支付即可

# 二、新增展示支付服务商

后台充值记录、用户查询 处，当前只展示支付方式(如支付宝 pix)，需要新增展示服务商

支付平台：支付服务商

支付方式：用户所看到的具体的支付方式

- 【查询 - 充值记录】 处：
![DkYLdFOWuobx.png](images/DkYLdFOWuobx.png)

- 【查询 - User Details - 交易记录】 处：
![TSkCdJRvaox6.png](images/TSkCdJRvaox6.png)

# 三、分期展示、交互统一

## 1.分期展示

支付平台为GeeWallet，支付方式为 本土信用卡 的情况下，如果分期详情字段 installmentsDes返回值不为空，则本土信用卡后展示分期的icon[分]蓝色  hover后展示具体分期情况，展示原文即可。

| 返回信息格式及含义 | SUBS：信用卡订阅 | PI3/41.67：信用卡分期 3期/每期41.67 | SUBS|PI3/41.67：信用卡订阅分期 3期/每期41.67 |
返回信息格式及含义

SUBS：信用卡订阅

PI3/41.67：信用卡分期 3期/每期41.67

SUBS|PI3/41.67：信用卡订阅分期 3期/每期41.67

- 展示交互：
![STG4dtvFCoBy.png](images/STG4dtvFCoBy.png)

支付平台名与支付方式名和录入退款查询订单处的展示一致。

## 2.退款交互调整

退款展示交互，支付状态后与分期统一做一样的icon 灰色，hover后展示信息

![CHurdiEjIoiu.png](images/CHurdiEjIoiu.png)

- 多处包含 分期、退款，注意测试交互是否覆盖：
![IlHedtqQzoiu.png](images/IlHedtqQzoiu.png)

![NcWbd385BovE.png](images/NcWbd385BovE.png)

![Of1DdQrM3oBI.png](images/Of1DdQrM3oBI.png)

# 参考

# 非功能需求

# 非功能需求

[嵌入表格]

