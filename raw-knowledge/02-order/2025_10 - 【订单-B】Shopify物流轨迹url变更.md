| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | xxx |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2025-06-02 | 1.1 | xxx | 后端：xxx 前端：xxx | xxx | 1. xxxxxxxxx 2. xxxxxxxxx | 2025-06-07 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

xxx 

默认版本1.0，评审或开发过程中有修改，增加修改记录

2025-06-02

1.1

xxx 

后端：xxx 前端：xxx

xxx 

1. xxxxxxxxx 

2. xxxxxxxxx

2025-06-07

# 一、项目背景

## 背景介绍

1、反馈人：蔡海珍

2、用户账号：54710

3、站点：BR

4、平台：Shopify

5、店铺/公司：-

6、订单号/单据号/发票key：UP1MDN048974等

7、问题描述：所有Melhor Envio-Loggi Express Brasil的已发货订单，因运单号多了“LGI-”导致无法在Loggi官网和17Track上查询物流轨迹，收到买家投诉。

![Y0OxdHfs8oIi.png](images/Y0OxdHfs8oIi.png)

*Shopify买家可获取物流链接的渠道有：Shopify、AI自动消息（对接Chatgpt）、邮件

![NtHsdhO9foi7.png](images/NtHsdhO9foi7.png)

## 原因

目前逻辑： Shopify 上传单号必传物流追踪url, 都传得 https://t.17track.net/#nums=运单号

问题：17 track 无法排查到运单号轨迹

![J0foddUrgo13.png](images/J0foddUrgo13.png)

## 二、项目概述

Shopify独立站发货：一般用第三方物流 或 手动上传单号

| 发货方式 | 物流名称 | 物流轨迹拼接 | 第三方物流发货 | Melhorenvio | https://melhorrastreio.com.br/app/loggi/运单号 |  | J&T （MX） | https://www.jtexpress.mx/trajectoryQuery?waybillNo=运单号 |  | J&T （BR） | https://www.jtexpress.com.br/trajectoryQuery?waybillNo=运单号&type=0&cpf=税号 |  | Correios | 无, 按 https://t.17track.net/#nums=运单号 |  | AnJun | https://anjunexpress.com/trackPackage?tracking=运单号#track-result | 手动上传单号 |  | https://t.17track.net/#nums=运单号 |
发货方式

物流名称

物流轨迹拼接

第三方物流发货

Melhorenvio

https://melhorrastreio.com.br/app/loggi/运单号

J&T （MX）

https://www.jtexpress.mx/trajectoryQuery?waybillNo=运单号

J&T （BR）

https://www.jtexpress.com.br/trajectoryQuery?waybillNo=运单号&type=0&cpf=税号

Correios

无, 按 https://t.17track.net/#nums=运单号

AnJun

https://anjunexpress.com/trackPackage?tracking=运单号#track-result

手动上传单号

 https://t.17track.net/#nums=运单号

除以上指定物流轨迹外，若不符合条件，兜底传承为 https://t.17track.net/#nums=运单号

