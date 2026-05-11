| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 边缘 |  |  |  | 2026-04-21 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

边缘

2026-04-21

# 一、项目背景

## 背景介绍

墨西哥发票开票之前需要确认用户有签署宣言（类似免责声明）我们需要内嵌第三方的签署页面，然后查询对应账号是否有签署宣言

# 二、需求说明

## 墨西哥发票账号列表增加“宣言”字段

![Kw5sdv7IqoXT.png](images/Kw5sdv7IqoXT.png)

![BvFady35ooeg.png](images/BvFady35ooeg.png)

| 状态 | 判断 | 修改后判断 | 说明 | pending | CSD = NULL, 或同步到 的CSD = XIA190128J61时， 为pending |  | 在创建公司成功， 但没有上传CSD时的状态， | inactive | CSD有值， 接口 is_production_ready = flase |  | 公司创建成功，但缺少必填信息， 如地址 | active | CSD有值， 接口 is_production_ready = True | CSD有值， 接口 is_production_ready = True，且pending_steps>type的值不包含manifesto | 公司创建成功，可以开票 |
状态

判断

修改后判断

说明

pending

CSD = NULL, 或同步到 的CSD = XIA190128J61时， 为pending

在创建公司成功， 但没有上传CSD时的状态， 

inactive

CSD有值， 接口 is_production_ready = flase

公司创建成功，但缺少必填信息， 如地址

active

CSD有值， 接口 is_production_ready = True

CSD有值， 接口 is_production_ready = True，且pending_steps>type的值不包含manifesto

公司创建成功，可以开票

## 签署宣言对接和查询

1. Crear organización 接口查询https://docs.facturapi.io/api/#tag/organization/operation/createOrganization
1. 创建的账号返回信息中：pending_steps节点中type的字段是否包含manifiesto
- 如果包含，则列表的Manifiesto字段展示“+Sign”，点击后跳转到内嵌的宣言签署页面，https://www.facturapi.io/embedded/manifiesto，点击提交提交成功后，重新查询Crear organización接口Manifiesto字段展示最新结果“Signed”
- 如果不包含，则列表的Manifiesto字段展示“Signed”
![NiwfdRA1xoPv.png](images/NiwfdRA1xoPv.png)

![CsvDdMCfEoWv.png](images/CsvDdMCfEoWv.png)

1. 签署样式如下，
待确认能否保存签署成功的文件

保存格式，PUID+RFE+签署文件

![LfzWdta3Qoa3.png](images/LfzWdta3Qoa3.png)

![EmTYdeItKoll.png](images/EmTYdeItKoll.png)

# 三、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

是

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

