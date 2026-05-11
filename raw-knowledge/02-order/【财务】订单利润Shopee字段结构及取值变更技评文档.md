## 一、系统概述

### 1.1 背景介绍

1.shopee新增字段净佣金、净销售额：

![QJhYdxvpmo0C.png](images/QJhYdxvpmo0C.png)

![VbqBdhvnXoZo.png](images/VbqBdhvnXoZo.png)

![HLA5dBDHaotw.png](images/HLA5dBDHaotw.png)

![ELXKdSJHJolG.png](images/ELXKdSJHJolG.png)

![E3Zvdqi7goZG.png](images/E3Zvdqi7goZG.png)

![FtjhdjExpoFB.png](images/FtjhdjExpoFB.png)

当前取值取的是commission_fee 和 service_fee ，无折扣的情况下 金额与卖家中心显示相同。但有折扣的 我们可能和卖家中心显示不一致（shopee12月起 卖家中心显示的是 净佣金、净交易费），这次有了net相关字段，我们可以做到和他们显示一致。

2.卖家中心展示变更  为和平台尽量保持一致，一些字段展示结构、字段取值也需要调整：

卖家中心的收入明细：https://seller.shopee.com.br/edu/article/19426/tudo-sobre-minha-renda

卖家中心与我们订单利润的对比如下，以该订单为例，当前取值情况：

![OZ8tdNV51owt.png](images/OZ8tdNV51owt.png)

![V707dMM3ToxR.png](images/V707dMM3ToxR.png)

- 字段结构：卖家中心是 按照销售、运费、优惠补贴、费用 几个大类进行展示的，upseller当前运费是分开展示的。 可以把运费拆出便于对照
- 字段取值 和shopee展示的取值不一致，需要对齐卖家中心优化：产品销售金额(当前包含了折扣回扣)、折扣优惠补贴(当前包含了运费补贴)  其他平台费用(用户看不懂)
3.调整字段——卖家中心显示，批量账单借口不返回

shopee需要新增调整字段，用以展示订单的调整，与卖家中心一致（puid=139231 订单=UP47YZ135292）

![IVbYdwcU3o5O.png](images/IVbYdwcU3o5O.png)

![UPQ9dvP4SonC.png](images/UPQ9dvP4SonC.png)

4.巴西pix支付的折扣（2月13日 shopee账单接口新增的）——观察卖家中心是否显示

discount_pix 是通过 PIX 支付提供的专属折扣，属于「优惠类」收入项，应归入 收入 - 优惠券和回扣 ，具体计算公式需要看真实订单返回情况确定

![GtEQd7RWuolF.png](images/GtEQd7RWuolF.png)

5.墨西哥 税费——观察卖家中心是否显示

shopee订单可能会有税费的扣除  需要联系用户确认下卖家中心是否有显示，如果有显示 接口也返回 则需要加上（墨西哥shopee退市后 有店铺的用户不到20个 目前联系到的用户反馈暂没显示）

### 1.2 技术调研

https://open.shopee.com/documents/v2/v2.payment.get_escrow_detail?module=97&type=1

![GegLdbDuNotS.png](images/GegLdbDuNotS.png)

shopee账单字段存在频繁更新的情况。

### 1.3 名词解释

## 二、设计目标

采用新取值方案计算利润，后续有新增字段或字段变更可快速对接，无需重跑账单数据。

## 三、总体设计

### 3.1 架构设计

无

### 3.2 服务流程交互

### 3.3 扩展性设计

无

### 3.4 接口设计

无

### 3.5 Kafka设计

无

### 3.6 Mysql设计

### 3.7 数据清洗

替换旧账单表，上线前全量跑近7天账单数据，后面逐渐跑完2026年数据。

### 3.8 Redis设计

无

## 四、预期风险

1、订单模块的 ”运费“ 字段同样来源于账单接口，shopee账单和订单模块运费二者共用同一个代码方法，要注意不影响订单那边的数据获取（需要验证）

2、账单接口返回值字段items长度取决于订单购买的产品数目，冗余预估json长度可达到2w，是否存在性能问题？

- 假设字符为英文（ASCII，每字符1字节）：原始文本约 20 KB，加上二进制 JSON 格式的开销（约 20%～50%），总大小约为 24 KB ～ 30 KB。
- 假设字符为中文字符（UTF-8 下每字符3字节）：原始文本约 60 KB，加上相同比例的开销，总大小约为 72 KB ～ 90 KB。
10000 ：id

for（

select（id）

）

## 五、部署方案

### 5.1 上线方案

提测测试完成，提前一天，在alpha上跑7天新账单表数据，然后进行利润重跑，跑数据时间开发测试期间进行评估。

### 5.2 降级方案

### 5.3 灰度方案

无

开发时间：

前端：2026-03-11 ~ 2026-03-12

后端：2026-03-11 ~ 2026-03-12

联调、提测：2026-03-13

测试：2026-03-16 ~ 2026-03-18

