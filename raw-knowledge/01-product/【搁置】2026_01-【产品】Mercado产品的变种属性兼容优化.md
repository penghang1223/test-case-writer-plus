![Yu72d94Gmoxu.png](images/Yu72d94Gmoxu.png)

该需求，先待定吧。

怀疑是平台数据有问题；

| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 |  |  | 新建需求 | 2026-01-12 |  |  |  |  |  |  |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武 

新建需求

2026-01-12

# 一、项目背景

## 背景介绍

此处简要说明为什么要做这个项目（功能）以及通过这个项目要达到什么样的目的。

例如：解决用户xx问题，提升xx操作效率；平台xx政策变化，需要更新xx功能满足用户正常使用

近期有多名用户反馈，Mercado平台刊登产品时，属性"Color Principal" 在产品和变种维度都传了。导致平台报错"Same attributes are used in more than of item.attributes, variation.attribute_combinations and variation.attributes"

| 用户1反馈 |  |  |  | 分类名称：Hogar, Muebles y Jardín(家居、家具和花园) > Muebles para el Hogar(家居) > Mobiliario para Cocinas(厨房家具) > Amoblamientos de Cocina(厨房家具) > Muebles de Cocina(厨房家具) > Alacena y Gabinetes Inferiores(储藏室和下柜)分类ID：MLM437189 | 分类名称：Electrodomésticos(家用电器) > Pequeños Electrodomésticos(小家电) > Para Hogar(家用) > Aspiradoras(吸尘机)分类ID：MLM31572 |
用户1反馈

![ZzJldzP2JoR9.png](images/ZzJldzP2JoR9.png)

![QsiVdQmatorK.png](images/QsiVdQmatorK.png)

分类名称：

Hogar, Muebles y Jardín(家居、家具和花园) > Muebles para el Hogar(家居) > Mobiliario para Cocinas(厨房家具) > Amoblamientos de Cocina(厨房家具) > Muebles de Cocina(厨房家具) > Alacena y Gabinetes Inferiores(储藏室和下柜)

分类ID：MLM437189

分类名称：Electrodomésticos(家用电器) > Pequeños Electrodomésticos(小家电) > Para Hogar(家用) > Aspiradoras(吸尘机)

分类ID：MLM31572

## 竞品调研/平台调研

此处介绍竞品类似功能或者平台商家中心功能，可以附上截图、视频等辅助说明

例如：竞品xxx已有此功能，支持查看xxx及导出xxx等

查看卖家中心的交互，发现卖家中心，目前并没有展示支持设置"Color Principal"的地方。

另外查看API文档，当分类有返回这个属性时，且tag有 "variation_attribute : true" 时，说明该属性是变种属性，且支持每个变种设置对应的值；

| 卖家后台截图 | 接口返回数据（产品的变种） |  |  |  | 首次发布时，不传该字段。也能发布。且平台好像会默认给其中一个变种一个值 |
卖家后台截图

接口返回数据（产品的变种）

![LamYd976SoNy.png](images/LamYd976SoNy.png)

![XJFZdXO0woIY.png](images/XJFZdXO0woIY.png)

首次发布时，不传该字段。也能发布。且平台好像会默认给其中一个变种一个值

# 二、项目概述

此处列举具体的功能点、项目价值和注意事项

## 功能概述

1. Mercado产品，针对变种属性"Color Principal" （属性ID=MAIN_COLOR），先暂时做 隐藏处理；
# 三、需求说明

详细说明需求的流程和内容

例如：流程图、原型图截图、字段说明表格、历史数据处理等

1. Mercado产品，针对变种属性"Color Principal" （属性ID=MAIN_COLOR），先暂时做 隐藏处理；
1. 涉及到修改到的地方：
- User Product、Catalog、传统普通在线产品
# 四、参考资料

提供给开发和测试人员参考的信息

例如：测试店铺账号、API 文档地址、平台政策说明文档等

暂无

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

