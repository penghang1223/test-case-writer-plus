| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 | 陈育东 | 张超 | 新建需求 | 2026-01-04 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武 

陈育东

张超

新建需求

2026-01-04

# 一、项目背景

## 背景介绍

此处简要说明为什么要做这个项目（功能）以及通过这个项目要达到什么样的目的。

例如：解决用户xx问题，提升xx操作效率；平台xx政策变化，需要更新xx功能满足用户正常使用

线上多名用户反馈，发布和更新产品时，报错"包裹信息缺少必填字段"；

|  |  |  |
![Skqad0jAyosH.png](images/Skqad0jAyosH.png)

![NOzadBnnxobP.png](images/NOzadBnnxobP.png)

![FZypdWJ1IoDz.png](images/FZypdWJ1IoDz.png)

调研分析，发现平台规则发生了变更。

之前平台会返回"包裹类型"字段，且也会跟随包裹重量和尺寸参与必填校验。现在平台不返回"包裹类型"字段和参与必填校验了；

| 现在的API文档说明 | 之前的文档说明【2025年8月份】 | API文档地址：https://developers.mercadolivre.com.br/pt_br/atributos#atributos-de-dimensiones-de-paquete |  |
现在的API文档说明

之前的文档说明【2025年8月份】

![IAYRda6WToVV.png](images/IAYRda6WToVV.png)

![NZPFd6lPvoit.png](images/NZPFd6lPvoit.png)

API文档地址：https://developers.mercadolivre.com.br/pt_br/atributos#atributos-de-dimensiones-de-paquete

![Mf7AdveT1oGy.png](images/Mf7AdveT1oGy.png)

![AfDDdxNh6o2v.png](images/AfDDdxNh6o2v.png)

# 二、项目概述

此处列举具体的功能点、项目价值和注意事项

## 功能概述

1. 优化 "包裹类型"字段的展示和校验规则
# 三、需求说明

详细说明需求的流程和内容

例如：流程图、原型图截图、字段说明表格、历史数据处理等

## 3.1、"包裹类型"字段逻辑说明

1、"包裹类型"（SELLER_PACKAGE_TYPE）字段，如分类属性返回了，且不是隐藏（tag≠ "hidden"）时，才展示出来。

2、当平台未返回"卖家包裹信息"的相关字段，但是产品选择"ME2"物流时，正常展示"包裹重量和尺寸"字段；

但是"包裹类型"字段，不再展示了。

3、"包裹类型"（SELLER_PACKAGE_TYPE）字段，不再参与"关联"包裹重量和尺寸的必填校验；即填写包裹重量和尺寸后，不填写"包裹类型"也可以正常发布和更新；

## 3.2、涉及改动范围

User Product 产品页：创建、编辑

Catalog产品页：创建


普通在线产品页：创建、编辑

# 四、参考资料

提供给开发和测试人员参考的信息

例如：测试店铺账号、API 文档地址、平台政策说明文档等

1、平台API文档地址：https://developers.mercadolivre.com.br/pt_br/atributos#atributos-de-dimensiones-de-paquete

2、历史相关的需求文档：

[附件: 【产品-B】Mercado产品支持添加卖家包裹尺信息-UpSeller 产研-TAPD平台.pdf]

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  | 是否影响移动端， CPA，后台 | 否 |  |
需求项

是/否

具体说明

系统日志

否

统计需求

否

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限变更

否

店铺授权范围变更

否

撰写帮助文档

否

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

是否影响移动端， CPA，后台

否

