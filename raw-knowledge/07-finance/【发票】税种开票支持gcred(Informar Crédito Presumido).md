# 一、需求背景

![JY0PduIRto79.png](images/JY0PduIRto79.png)

用户开票场景，存在给发货州传优惠码的场景， 归属于ICMS的 Presumed Credit（推定抵免）， 与之前的cbenef不同。 

Presumed Credit：

推定抵免通常是一种簿记调整（在月度税务评估期间处理），并不会影响 税额的实际计算。

基于发货州，选择Crédito Presumido

本次需求需要 对接cCredPresumido这组节点， 范围覆盖： 税种管理， 订单销售发票

# 二、功能概述

在税种管理增加 cCredPresumido配置， 

开票时， 增加cCredpresumdo节点（订单销售发票， ）

# 三、需求描述

## 3.1 税种列表增加

![HBzpdj2uZo9U.png](images/HBzpdj2uZo9U.png)

字段说明：

| 字段 | Webmainar APIhttps://webmania.com.br/docs/rest-api-nfe/#credito-presumido-classe-imposto | 字段说明 | 交互 | Credito presumido | credito_presumido | 组 |  |  | estado | 州 | 组合下拉框， 支持选择全部州的二字码， |  | credito_presumido | 优惠码 | 限制8-10为数， 字符， 仅支持字母， 数字。 不支持特殊符号 |  | aliquota | 抵扣率 | 3v4 |  |  |  |  |  |  |  |  |
字段

Webmainar API

https://webmania.com.br/docs/rest-api-nfe/#credito-presumido-classe-imposto

字段说明

交互

Credito presumido

credito_presumido

组

estado

州

组合下拉框， 支持选择全部州的二字码， 

credito_presumido

优惠码

限制8-10为数， 字符， 仅支持字母， 数字。 不支持特殊符号

aliquota

抵扣率  

3v4

3.2 开票逻辑

| 税局字段说明 | 对应Webmaniar字段 | 字段说明 | 必传 | gCred | credito_presumido | 以下三个的上级， 该节点位于商品下 | 非必传 |  | estado |  |  | cCredPresumido | credito_presumido | 优惠码  输入限制：8,10来源： 用户税种处填写 | 必传 | pCredPresumido | aliquota | 抵扣率  输入限制：3v2-4来源： 用户税种处填写 | 必传 | vCredPresumido | - | 抵扣额限制：13v2来源： vprod * pCredPresumido | 必传 |
税局字段说明

对应Webmaniar字段

字段说明

必传

gCred

credito_presumido

以下三个的上级， 该节点位于商品下

非必传

estado

cCredPresumido

credito_presumido

优惠码  

输入限制：8,10

来源： 用户税种处填写

必传

pCredPresumido

aliquota

抵扣率  

输入限制：3v2-4

来源： 用户税种处填写

必传

vCredPresumido

-

抵扣额

限制：13v2

来源： vprod * pCredPresumido

必传

![WLBGdMGy4oTD.png](images/WLBGdMGy4oTD.png)

![NvxidZoftoM7.png](images/NvxidZoftoM7.png)

[附件: 42251244475841000201550650000000031135317961.xml]

