[嵌入表格]

# 一、背景介绍

![doxcnRJ5bKQO.png](images/doxcnRJ5bKQO.png)

![doxcniDzYGC1.png](images/doxcniDzYGC1.png)

![doxcno1hNtYB.png](images/doxcno1hNtYB.png)

美客多平台强制要求个人，非纳税人法人发布dc-e,从4月6日开始需要此类订单流转至订单模块时

目前有部分用户是不使用CNPJ开票，以及巴西Correios不开票，变成巴西邮政不限制NF-e，但是需要开具DC-e，所以需要提供开具DC-e票据的能力，直接对接税局。

专门用于无需开具 NF‑e 的货物运输场景（如个人寄件、非 ICMS 纳税人、免税 / 小额等），作为运输合规凭证。

# 二、需求说明

详细说明需求的流程和内容

## 1. 识别巴邮（Correios）DC-e发票订单

注意：以下逻辑都只针对站点为BR和US的美客多订单

目前只针对美客多订单，且当订单的卖家在此接口中巴西(MLB): cust type 字段为“CO”，且 “invoice_pending”状态的订单，

- 此类型订单打上一个“DC-E“的灰色标识
- 此类型订单跳过“待开票“状态流转至“待发货—待安排”状示且展示提示文字：“需要在美客多平台发布DC-e后，订单才可以安排发货”
- 未在平台成功发布DC-E时，在UPSELLER点击安排发货时，根据平台返回的错误提示展示
![GJ7tdN9Sbowu.png](images/GJ7tdN9Sbowu.png)

![SqWrdfNtIozw.png](images/SqWrdfNtIozw.png)

### 订单筛选增加“开票类型”字段筛选

![doxcnLZoXVJM.png](images/doxcnLZoXVJM.png)

1）订单列表增加“开票类型”字段筛选，下拉框单选

2）枚举值：全部,NF-e,DC-e

3）枚举值解释：

- 全部：包含所有需要开票的订单（筛选仅US和BR站点添加）；
- NF-e：所有有NF-E标签的订单
- DC-e：所有有DC-E标签的订单
# 三、参考资料

需求调研内容：

## DC-E一期内容：

# 三、非功能需求

请按表格填写

[嵌入表格]

