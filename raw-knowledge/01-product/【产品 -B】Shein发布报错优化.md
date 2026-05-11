| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 宋新月 | 后端：汪颖 |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2026-04-23 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

宋新月

后端：汪颖

默认版本1.0，评审或开发过程中有修改，增加修改记录

2026-04-23

# 一、项目背景

定期优化shein平台高频报错，提供用户发品成功率。

# 二、需求说明

# 必填字段校验

[Comprimento (cm): O atributo de modelo em tipo é obrigatório, Busto (cm): O atributo de modelo em tipo é obrigatório] 

Busto (cm): 0 atributo de modelo em tipoé obrigatório(胸围(cm):类型下模板属性为必填项(葡语))

Atributo do produto lFestivais), pode selecionar no máximo 3 valores de atributo(商品属性【节日】，最多可选3个属性值(葡语)

Tamanho da Cintura (cm): 0 atributo de modelo em tipo é obrigatório(腰围(cm): 类型下模板属性为必填项(葡语))

Comprimento interior da calça: O atributo de modelo em tipo é obrigatório(裤内长:类型下模板属性为必项(葡语))

原因

搬家、采集产品，在Shein草稿箱列表页 直接发布（未编辑产品），后端未校验尺码表信息，导致报错。技术确定下其他属性是否校验

解决方案

搬家、采集产品，在Shein草稿箱列表页 直接发布（未编辑产品）时，需要校验尺码表信息，再调发布接口。

# 店铺发品额度不足

Devido ao limite restante insuficiente na loja, não é possível publicar o produto. Por favor, retire o produto da prateleira, certifique-se de que há limite suficiente restante e, em seguAida, publique o produto 473

原因

自运营、半托管模式商家，如果店铺在架额度商品数量=0时会无法上架商品。导致报错。

解决方案

- 涉及范围：草稿箱产品 单个编辑页 点击发布、草稿箱列表页 直接点击发布、草稿箱产品 批量编辑 点击发布
- 先调用确认店铺是否可发品接口/open-api/goods/product/check-publish-permission，再调用发布接口
- 接口传参：传brandCode参数，
- 接口响应：canPublishProduct是否可发品；reason不可发品的原因
- 取值逻辑：若响应 canPublishProduct=true，调用发布接口发布；若响应canPublishProduct=false，发布报错（具体报错样式 见发布报错展示样式），报错原因取值reason。
- 发布报错展示样式：
- 草稿箱产品 单个编辑页，调用确认店铺是否可发品接口，toast报错。
- 草稿箱列表页 直接点击发布，调用确认店铺是否可发品接口，发布失败列表页展示报错信息。
- 草稿箱产品 批量编辑，调用确认店铺是否可发品接口，进度条展示报错信息。
![ROp3dxgHQoMh.png](images/ROp3dxgHQoMh.png)

API文档URL

https://open.sheincorp.com/documents/apidoc/detail/3001589

# SKU重复

原因

每个商品卖家SKU（supplier_sku）在店内要求唯一，目前有重复，导致报错。

技术先确认目前Upseller逻辑，看是否需要对接该接口。

解决方案

- 涉及范围：草稿箱产品 单个编辑页 点击发布、草稿箱列表页 直接点击发布、草稿箱产品 批量编辑 点击发布
- 先调用查询商家SKU是否已存在接口/open-api/goods/product/check-supplierSku-repeated，再调用发布接口
- 接口传参：传supplierSkuList参数，
- 接口响应：supplierSku查询时入参的商家sku；repeated指SKU是否已存在
- 取值逻辑：若响应 repeated=false，调用发布接口发布；若响应repeated=true，发布报错（具体报错样式 见发布报错展示样式）。
- 发布报错展示样式：
- 草稿箱产品 单个编辑页，调用查询商家SKU是否已存在接口，toast报错,文案：该店铺SKU有重复，请编辑后重新发布。
- 草稿箱列表页 直接点击发布，调用查询商家SKU是否已存在接口，发布失败列表页展示报错信息。
- 草稿箱产品 批量编辑，调用查询商家SKU是否已存在接口，进度条展示报错信息。
API文档URL

https://open.sheincorp.com/documents/apidoc/detail/3001437

[嵌入表格]

[附件: 主流平台发布报错汇总.xlsx]

# [xxxx]不能作为主规格使用

疑似问题：分类属性没有及时刷新，开发须确认，

[嵌入表格]

# [XXXXX]属性，最多可选[XXX]个属性值

疑似问题：是否有做逻辑判断  

/open-api/goods/query-attribute-template 技术需要定位下，是否有 属性值数量判断

![Sj0rdVK5Wol1.png](images/Sj0rdVK5Wol1.png)

参考API文档：https://open.sheincorp.com/documents/apidoc/detail/3001482

[嵌入表格]

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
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

