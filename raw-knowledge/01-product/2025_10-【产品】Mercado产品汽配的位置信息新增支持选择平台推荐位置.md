| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 | 陆朝基、陈育东 | 张超 | 新建需求 | 2025-09-28 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武 

陆朝基、陈育东

张超

新建需求

2025-09-28

# 一、项目背景

9月底上线的Mercado UP产品支持汽配信息需求。录制功能视频提交给平台审核，有一个地方不符合要求，需要优化一下。即获取汽车位置的接口，平台新增一个数据组，会返回建议选择位置的"组合值"，就不需要用户添加汽配时再单个单独的选择位置了。

![ImZudKPdHoX0.png](images/ImZudKPdHoX0.png)

# 二、项目概述

1、获取汽车位置限制，后端新增"combined_values"(组合值)，保存平台接口返回的对应车辆的"位置组合值"。

2、前端 "添加位置限制" 时，新增"平台推荐组合值"选项模块。支持用户快速选择汽车位置限制。

# 三、需求说明

1、通过"https://api.mercadolibre.com/catalog_compatibilities/restrictions/values?main_domain_id=MLA-CARS_AND_VANS&secondary_domain_id=MLA-VEHICLE_ENGINE_MOUNTS" 接口 GET 获取汽车位置限制信息后，接口返回的"combined_values"(组合值)需要正常保留到数据库中。如下图所示返回的数据：

![KhCcdMeqrogu.png](images/KhCcdMeqrogu.png)

![BYf2dmPlmo6v.png](images/BYf2dmPlmo6v.png)

2、前端针对 "普通产品"或"family产品"，添加/编辑 "位置限制"时，新增支持展示"combined_values"(组合值)，如下图所示：

【PS：汽配模板不新增】

- 当接口返回数据时，"combined_values"(组合值)有返回时，再展示。
![ViYkdNTjDoSF.png](images/ViYkdNTjDoSF.png)

- 当没有返回 "combined_values"(组合值)时，再展示。就不展示"推荐位置"模块。
![UzvndKBnio7R.png](images/UzvndKBnio7R.png)

-  "推荐位置" 是单选项，当选择其中一个"推荐位置的组合"后，对应的值填入到输入中（如输入框原本有值，则直接覆盖）。
- "推荐位置"和"全部位置"，是独立的。即选择的"位置值"，符合对应的"值"时，对应的状态就变成勾选状态；
![I8QXd57x0oSS.png](images/I8QXd57x0oSS.png)

# 四、参考资料

平台API地址：https://developers.mercadolivre.com.br/pt_br/compatibilidades-itens-e-produtos-de-autopecas#Obter-restricoes-de-posicoes

![TxYNdUqdUoUL.png](images/TxYNdUqdUoUL.png)

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 是 | 更新帮助文档 | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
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

是

更新帮助文档

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

