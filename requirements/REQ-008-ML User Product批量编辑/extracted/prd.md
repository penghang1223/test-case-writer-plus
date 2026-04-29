| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | xxx |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2025-06-02 |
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

# 一、项目背景

## 背景介绍

Mercado Libre已于2024年10月正式启用User Product新结构，并计划逐步覆盖全部卖家。当前一旦店铺升级为user_product_seller标识，只允许发布User Product模式的产品，卖家面临巨大的操作负担。为了解决该问题，本功能提供User Product批量编辑的能力。

以下表格为本次功能的用户反馈：

| 用户反馈问题 | 重点字段 | 场景 | 计数 | 图示 | 支持UP批量编辑在线产品 | 尺码表 |  | 1 |  |  | 包裹信息 |  | 1 |  |  | 重量和尺寸 | 平台需要准确，不然会处罚 | 2 |  |  | 物流 | 支持自定义物流 | 1 |  |  | 批发价(暂时不考虑) |  | 2 |  |  | 标题 | 可以批量实现 删除、替换、新增某个单词标题超长自动截取 | 1 |  |  | 库存 | 服装生意 变种多 但目前的批量只支持产品维度 | 2 |  |  | 价格 |  | 1 |  |  | 属性 |  | 1 |  | 支持UP批量编辑草稿箱产品 | 尺码表 |  | 1 |  |  | 标题、描述 | 描述：可支持一键设置格式，比如可以设置换行，让文本格式更整齐清晰 | 7 |  |  | 官方店铺 |  | 1 |  |  | SKU | 使用搬家功能，需要更改SKU才能发布 | 1 |  |  | 包裹信息 |  | 2 |  |  | 图片 | 图片支持一键设置为多个产品主图网络图片弹窗增加粘贴按钮 | 4 |  |  | 条码（感觉可以做快捷的） | 可以快捷批量删除 | 2 |  |  | 属性 |  | 1 |  |
用户反馈问题

重点字段

场景

计数

图示

支持UP批量编辑在线产品

尺码表

1

包裹信息

1

重量和尺寸

平台需要准确，不然会处罚

2

物流

支持自定义物流

1

![feishu_SuXwdRDJooWz.png](images/feishu/feishu_SuXwdRDJooWz.png)

批发价(暂时不考虑)

2

![feishu_IbGRdJWD7oQX.png](images/feishu/feishu_IbGRdJWD7oQX.png)

标题

可以批量实现 删除、替换、新增某个单词

标题超长自动截取

1

库存

服装生意 变种多 但目前的批量只支持产品维度

2

价格

1

属性

1

## 竞品调研

### Mercado 商家中心 - 批量编辑在线产品

1. URL
https://www.mercadolivre.com.br/anuncios/editor-massivo/2716262292-edition-96b643a7fdf2?activeCellX=38&activeCellY=2&columns=technical_specification&viewId=listings

1. 操作流程
- 产品展示维度：以Item（销售条件）维度展示
- 支持批量编辑的维度：按 分类 维度 or 按每个famliy 维度 
- 若 更改 Family or User Product 维度的信息，弹窗提示 会应用 相同 Family or User Product 维度的信息。
1. 图示
![feishu_YBMVdzwiqoWp.png](images/feishu/feishu_YBMVdzwiqoWp.png)

![feishu_CuwRdec8Kodk.png](images/feishu/feishu_CuwRdec8Kodk.png)

![feishu_N9Efd8Ol2ot7.png](images/feishu/feishu_N9Efd8Ol2ot7.png)

### Bling - 批量编辑在线产品

1. URL
https://novo.bling.com.br/ads/stores/206005902/list

1. 操作流程
- 在线产品展示：支持 Family 维度 or Item（销售条件）维度展示
- 支持 批量编辑维度：Item（销售条件）维度
- 若 更改 Family or User Product 维度的信息，支持按Item（销售条件）维度 编辑，成功编辑后 若与Mercado Family聚合规则不同，产品会自动分开。
1. 图示
![feishu_KivddAPwHoZK.png](images/feishu/feishu_KivddAPwHoZK.png)

![feishu_ORtIdrvnGodw.png](images/feishu/feishu_ORtIdrvnGodw.png)

![feishu_STgZdbz6NoQQ.png](images/feishu/feishu_STgZdbz6NoQQ.png)

## 平台调研

| Family维度 | UP维度（产品信息） | Item维度（销售条款） | Family Name | SKU | 价格（Price） | 变种主题（Variants） | 库存(Inventory) | 广告类型（经典、优质）（Listing Type） | 分类（category）❌️暂时不支持修改分类 | 变种属性值（Variantions） | 配送方式（Shipping Methods） | 产品属性（Specification） | 变种图片（Image） | 亲自取货（买家上门取货）根据配送方式字段出现 | 状况（全新/二手）* （Condition） | 条码 EAN、UPC、GTIN（Barcode） | 保修类型（Warranty Type） | 官方店铺 （Official Store） | 尺码表（Size Chart） | 预购期（Pre-Order） |  | 包裹信息 | 描述（Description） |  |  | 分期付款（AR站点）根据店铺+分类 |
Family维度

UP维度（产品信息）

Item维度（销售条款）

Family Name

SKU

价格（Price）

变种主题（Variants）

库存(Inventory)

广告类型（经典、优质）（Listing Type）

分类（category）❌️暂时不支持修改分类

变种属性值（Variantions）

配送方式（Shipping Methods）

产品属性（Specification）

变种图片（Image）

亲自取货（买家上门取货）根据配送方式字段出现

状况（全新/二手）* （Condition）

条码 EAN、UPC、GTIN（Barcode）

保修类型（Warranty Type）

官方店铺 （Official Store）

尺码表（Size Chart）

预购期（Pre-Order）

包裹信息

描述（Description）

分期付款（AR站点）根据店铺+分类

# 二、项目概述

## 功能概述

1. Mercado User Product 草稿箱/发布失败 批量编辑
1. Mercado User Product 在线产品 批量编辑
# 三、需求说明

## Mercado User Product 草稿箱/发布失败 批量编辑

图示：

![feishu_EUR7dgjB2oPJ.png](images/feishu/feishu_EUR7dgjB2oPJ.png)

### 业务流程

[画板/思维导图]

### 批量编辑入口

- 草稿箱 — 按famliy Name展示 / 按产品展示 页面 — 批量编辑
- 发布失败— 按famliy Name展示 / 按产品展示 页面 — 批量编辑
### 批量编辑 — 按钮触发说明

逻辑：

- 支持 按Famliy Name /按产品维度 进行 批量编辑，以Family Name 维度展示。
- 最多可勾选100个产品进行批量编辑。
图示说明：

![feishu_QXeqdjssPoH2.png](images/feishu/feishu_QXeqdjssPoH2.png)

- 未勾选产品，点击【批量编辑】，toast报错：至少选择一个产品。
- 勾选产品，未选择同一站点产品，点击【批量编辑】，toast报错：请选择同一个站点产品进行批量修改。
- 以上情况满足，若产品 未配对，当前页面 出现弹窗提示，是否进行分类配对，如下图：
![feishu_VHPzdd7s6oay.png](images/feishu/feishu_VHPzdd7s6oay.png)

- 已配对分类 定义：认领当 puid / 来源平台 / 来源站点 / 来源分类 / 来源变种主题 / 目标平台 / 目标站点一致时 归为 已配对分类。
- 未配对分类&变种主题 定义：除了已配对分类里的其他情况，归为 未配对分类&变种主题。
- 若 点击【跳过&编辑产品】，新开链接，进入 【批量编辑】 页面。
- 若 点击【分类配对】，新开链接，进入 【批量编辑- 分类匹配】 页面。
### 批量编辑 — 分类匹配页面（可参考Mercado Libre批量编辑页面）

![feishu_LOWNdN4sOoQk.png](images/feishu/feishu_LOWNdN4sOoQk.png)

- 点击 【关闭】，关闭当前页面，原草稿箱产品列表页面 刷新。
- 点击【保存&下一步】，跳转至 【批量编辑】 页面。
- 当前页面 需验证 必填变种 是否选中才能进入下一页面，若未选中，在选择框下展示 报错。
### 批量编辑 — 批量编辑页面操作页

逻辑：

- 批量编辑页面以Family维度展示。
- 初始页面 展示必填字段。
- 必填字段 默认勾选，不可取消勾选。
- 特殊情况，某字段部分分类必填 部分分类非必填，用户不勾选，点击发布，前端校验必填字段，若存在给用户提示。 
- 滑动时 图片、Family Name、Official Store部分、Action部分支持悬浮。
- 移除仅支持Famliy维度，User Product维度和Item维度，不支持添加/移除，默认展示产品里已有的Item信息。
图示说明：

产品属性 初始置灰，其他字段 后端通过批量接口获取 必填字段信息，若存在字段必填，该字段置灰

![feishu_F4pDdI3DxoFb.png](images/feishu/feishu_F4pDdI3DxoFb.png)

1. 全选中页面字段展示（字段排序按以下表格为准）
| Family维度（对应Basic Information） | UP维度（对应Product Infotmaition） | Item维度（对应Sales Information） | * Family Name | *变种主题（Variants） | 描述（Description） | * 官方店铺 （Official Store） | *变种属性值（Variantions） | *价格（Price） | *分类（category） | SKU | *刊登类型（经典、优质）（Listing Type） | *产品属性（Specification） | *条码 EAN、UPC、GTIN（Barcode） | *运输方式（Shipping Methods） | *状况（Condition） | *库存(Inventory) | *保修类型（Warranty Type） |  | *尺码表（Size Chart）❌️与变种主题关联，暂不支持编辑 | 预购期（Pre-Order） |  | 包裹重量（Parcel Weight） | 分期付款（AR站点）根据店铺+分类 |  | 包裹尺寸（Package Dimensions） |  |  | *变种图片（Image） |  |
Family维度（对应Basic Information）

UP维度（对应Product Infotmaition）

Item维度（对应Sales Information）

* Family Name 

*变种主题（Variants）

描述（Description）

* 官方店铺 （Official Store）

*变种属性值（Variantions）

*价格（Price）

*分类（category）

SKU

*刊登类型（经典、优质）（Listing Type）

*产品属性（Specification）

*条码 EAN、UPC、GTIN（Barcode）

*运输方式（Shipping Methods）

*状况（Condition）

*库存(Inventory)

*保修类型（Warranty Type）

*尺码表（Size Chart）❌️与变种主题关联，暂不支持编辑 

预购期（Pre-Order）

包裹重量（Parcel Weight）

分期付款（AR站点）根据店铺+分类

包裹尺寸（Package Dimensions）

*变种图片（Image）

1. 初始页面字段展示
展示必填属性，记录用户最新勾选字段，下次进入批量编辑页面 勾选字段为上次勾选记录。

![feishu_MAeSdMIjHoVZ.png](images/feishu/feishu_MAeSdMIjHoVZ.png)

1. 列表字段（参考Mercado Libre的编辑功能）
局部说明

- 初始/删除操作样式展示
![feishu_K5v3dbmWOoB3.png](images/feishu/feishu_K5v3dbmWOoB3.png)

- 操作页面为【添加】按钮 时，编辑样式
点击【添加】按钮，出现编辑框（具体展示根据不同字段在表格中说明）

- 操作页面 已填写文案时，编辑样式
鼠标 hover，在文案后 展示 编辑icon，点击【编辑 icon】，出现编辑框（具体展示根据不同字段在表格中说明）。若有限制，根据具体限制报错。必填字段编辑后不允许为空。

- 编辑完成后的样式
根据填写的文案，正常展示。

![feishu_DExfdqCuioxT.png](images/feishu/feishu_DExfdqCuioxT.png)

基础模块 （Basic Information）

| 字段 | 图示 | 单个操作 | 批量操作 | *图片 |  | - |  | * Family Name |  | 最多展示2行，超出...展示 | 批量编辑撤回、删除 | * 官方店铺 （Official Store） |  | 若无官方店铺，“-”；若有官方店铺，选中后正常展示编辑时的样式 |  | *变种主题（Variants） |  | 不支持编辑 | 不支持编辑 | *分类（category） |  | 不支持编辑 | 不支持编辑 | *产品属性（Specification） |  |  |  | *状况（Condition） |  | 编辑时的样式： | 批量编辑样式 |
字段

图示

单个操作

批量操作

*图片

![feishu_CwhOdK5FAoTg.png](images/feishu/feishu_CwhOdK5FAoTg.png)

-

![feishu_JhtrdV28cobG.png](images/feishu/feishu_JhtrdV28cobG.png)

* Family Name 

![feishu_IJGkdAdaCoCa.png](images/feishu/feishu_IJGkdAdaCoCa.png)

最多展示2行，超出...展示

1. 批量编辑
![feishu_YQH3dwuf0oDr.png](images/feishu/feishu_YQH3dwuf0oDr.png)

1. 撤回、删除
* 官方店铺 （Official Store）

![feishu_AMAHdqLcboSW.png](images/feishu/feishu_AMAHdqLcboSW.png)

1. 
若无官方店铺，“-”；若有官方店铺，选中后正常展示

![feishu_UGFTdHqVyolf.png](images/feishu/feishu_UGFTdHqVyolf.png)

1. 编辑时的样式
![feishu_RbH7dEO78o2N.png](images/feishu/feishu_RbH7dEO78o2N.png)

![feishu_R73ydcSuqo1j.png](images/feishu/feishu_R73ydcSuqo1j.png)

*变种主题（Variants）

![feishu_SWT7duwQfoWU.png](images/feishu/feishu_SWT7duwQfoWU.png)

不支持编辑

不支持编辑

*分类（category）

![feishu_RiScdTGt9oDG.png](images/feishu/feishu_RiScdTGt9oDG.png)

不支持编辑

不支持编辑

*产品属性（Specification）

![feishu_HBlfdGZT3owi.png](images/feishu/feishu_HBlfdGZT3owi.png)

![feishu_KCWCdIMWFoZw.png](images/feishu/feishu_KCWCdIMWFoZw.png)

![feishu_Ib1vdDSoqoEs.png](images/feishu/feishu_Ib1vdDSoqoEs.png)

*状况（Condition）

![feishu_Snqcd4BwBobY.png](images/feishu/feishu_Snqcd4BwBobY.png)

1. 编辑时的样式：
![feishu_XQfod40Sxo9n.png](images/feishu/feishu_XQfod40Sxo9n.png)

1. 批量编辑样式
![feishu_OSP6drllxo9F.png](images/feishu/feishu_OSP6drllxo9F.png)

产品信息 Product Infotmaition

| 字段 | 图示 | 单个操作 | 批量操作 | *变种属性值（Variantions） |  | 不支持编辑 | 不支持编辑 | SKU |  |  | 支持批量编辑支持撤回、删除 | *条码 EAN、UPC、GTIN（Barcode） |  |  | 支持批量编辑（目前批量编辑不支持 没有条码填写原因的选择）支持撤回、删除 | *库存(Inventory) |  |  | 支持批量编辑支持撤回、删除 | 包裹重量（Parcel Weight） |  |  | 支持批量编辑支持撤回、删除 | 包裹尺寸（Package Dimensions） |  | 点击【添加】，输入框展示样式： | 支持批量编辑支持撤回、删除 |
字段

图示

单个操作

批量操作

*变种属性值（Variantions）

![feishu_JKv2d7ZTSoRZ.png](images/feishu/feishu_JKv2d7ZTSoRZ.png)

不支持编辑

不支持编辑

SKU

![feishu_UsNId1Ue1okD.png](images/feishu/feishu_UsNId1Ue1okD.png)

1. 支持批量编辑
![feishu_CTF1dtMwaoxj.png](images/feishu/feishu_CTF1dtMwaoxj.png)

1. 支持撤回、删除
*条码 EAN、UPC、GTIN（Barcode）

![feishu_BTfodX0xSoU2.png](images/feishu/feishu_BTfodX0xSoU2.png)

1. 支持批量编辑（目前批量编辑不支持 没有条码填写原因的选择）
![feishu_RSQOdZdmJoOX.png](images/feishu/feishu_RSQOdZdmJoOX.png)

![feishu_C6VRdPge0o0g.png](images/feishu/feishu_C6VRdPge0o0g.png)

![feishu_RzgXdlKm0oSF.png](images/feishu/feishu_RzgXdlKm0oSF.png)

1. 支持撤回、删除
*库存(Inventory)

![feishu_DXKzd5tirofo.png](images/feishu/feishu_DXKzd5tirofo.png)

![feishu_LjgkdY3xSofi.png](images/feishu/feishu_LjgkdY3xSofi.png)

1. 支持批量编辑
![feishu_VmjcdaqR3odj.png](images/feishu/feishu_VmjcdaqR3odj.png)

1. 支持撤回、删除
包裹重量（Parcel Weight）

![feishu_Px7JdOyD0oQu.png](images/feishu/feishu_Px7JdOyD0oQu.png)

1. 支持批量编辑
![feishu_OEE6dMUBloWh.png](images/feishu/feishu_OEE6dMUBloWh.png)

1. 支持撤回、删除
包裹尺寸（Package Dimensions）

![feishu_RPbJdNYXToG1.png](images/feishu/feishu_RPbJdNYXToG1.png)

1. 点击【添加】，输入框展示样式：
![feishu_DG5bdXRg8otc.png](images/feishu/feishu_DG5bdXRg8otc.png)

1. 支持批量编辑
![feishu_WC2SdwVHlo7U.png](images/feishu/feishu_WC2SdwVHlo7U.png)

1. 支持撤回、删除
销售信息 Sales Infotmaition

| 字段 | 图示 | 单个操作 | 批量操作 | *价格（Price） |  |  | 支持批量编辑支持撤回、删除 | *刊登类型（Listing Type） |  |  | 支持批量编辑 | *运输方式（Shipping Methods） |  |  |  | *保修类型（Warranty Type） |  |  | 支持批量编辑 | 预购期（Pre-Order） |  |  | 支持批量编辑 | 描述（Description） |  |  | 支持批量编辑支持撤回、删除 | 分期付款 |  |  |  |
字段

图示

单个操作

批量操作

*价格（Price）

![feishu_Iae3du5jZosh.png](images/feishu/feishu_Iae3du5jZosh.png)

1. 支持批量编辑
![feishu_Tgp6da9fYojT.png](images/feishu/feishu_Tgp6da9fYojT.png)

1. 支持撤回、删除
*刊登类型（Listing Type）

![feishu_Fgjjd5eCloZ3.png](images/feishu/feishu_Fgjjd5eCloZ3.png)

![feishu_DqkCdttpjof3.png](images/feishu/feishu_DqkCdttpjof3.png)

1. 支持批量编辑
![feishu_A30QdKflMoad.png](images/feishu/feishu_A30QdKflMoad.png)

*运输方式（Shipping Methods）

![feishu_NHH3d6YshoVY.png](images/feishu/feishu_NHH3d6YshoVY.png)

![feishu_QxUvdcStnoI4.png](images/feishu/feishu_QxUvdcStnoI4.png)

![feishu_PlJHdT6s5oev.png](images/feishu/feishu_PlJHdT6s5oev.png)

*保修类型（Warranty Type）

![feishu_D8vddiVRzo3L.png](images/feishu/feishu_D8vddiVRzo3L.png)

![feishu_ALFAdZbw7oKd.png](images/feishu/feishu_ALFAdZbw7oKd.png)

1. 支持批量编辑
![feishu_Lmtgdj8CpoZf.png](images/feishu/feishu_Lmtgdj8CpoZf.png)

预购期（Pre-Order）

![feishu_Kq7JdvrqqoSw.png](images/feishu/feishu_Kq7JdvrqqoSw.png)

![feishu_Mv12dZEnEo3E.png](images/feishu/feishu_Mv12dZEnEo3E.png)

1. 支持批量编辑
![feishu_URDMdZEKHok4.png](images/feishu/feishu_URDMdZEKHok4.png)

描述（Description）

![feishu_EPJhdfWl1owI.png](images/feishu/feishu_EPJhdfWl1owI.png)

![feishu_Y3yidRge9ocC.png](images/feishu/feishu_Y3yidRge9ocC.png)

1. 支持批量编辑
![feishu_Jd0ddbYyjoIp.png](images/feishu/feishu_Jd0ddbYyjoIp.png)

1. 支持撤回、删除
分期付款

## Mercado User Product 在线产品 批量编辑

### 业务流程

[画板/思维导图]

### 批量编辑入口

- 在线产品 — 支持在线/已下架状态下 — 按famliy Name展示 / 按产品展示 页面 — 批量编辑
### 批量编辑 — 按钮触发说明

逻辑：

- 支持 按Famliy Name /按产品维度 进行 批量编辑，以Family Name 维度展示。
- 若在线产品状态为 审核中、已关闭、疑似删除状态时，需要过滤掉，不可将数据带入到批量编辑页面。
- 最多可勾选300个产品进行批量编辑操作。
图示说明：

![feishu_VdPjdxhKmoM0.png](images/feishu/feishu_VdPjdxhKmoM0.png)

- 未勾选产品，点击【批量编辑】，toast报错：至少选择一个产品。
- 勾选产品，未选择同一站点产品，点击【批量编辑】，toast报错：请选择同一个站点产品进行批量修改。
- 以上情况满足，出现同步弹窗
![feishu_PrNndkNZFoPE.png](images/feishu/feishu_PrNndkNZFoPE.png)

- 点击【同步&编辑】，出现进度条，再点击【编辑产品】，看勾选产品是否全部配对，若全部配对，新开链接，跳转至【批量编辑页面】；若未完全配对，当前页面 出现弹窗提示，是否进行分类配对。
- 点击【跳过&编辑】，看勾选产品是否全部配对，若全部配对，新开链接，跳转至【批量编辑页面】；若未完全配对，当前页面 出现弹窗提示，是否进行分类配对。（同草稿箱 分类匹配逻辑）
### 批量编辑 — 批量编辑页面操作页

图示说明

- 后端需要将用户未修改的内容作为编辑接口的入参传入。
- 其他内容同草稿箱 批量操作页面，不同点：某些字段不可编辑，具体如下：
- 当商品无销量时，不可编辑字段，如下表格：
| Family维度（对应Basic Information） | *分类（category） |
Family维度（对应Basic Information）

*分类（category）

- 当商品有销量时，不可更改如下表格：
| Family维度（对应Basic Information） | * Family Name | *分类（category） |
Family维度（对应Basic Information）

* Family Name 

*分类（category）

- 进度条以item维度展示，失败具体信息按Family维度聚合，用户点击【Family id】，新开链接，进入产品维度单个编辑页面，展示失败报错的原因。
![feishu_BkZSd7SaEop3.png](images/feishu/feishu_BkZSd7SaEop3.png)

![feishu_L7zjd2fO8opv.png](images/feishu/feishu_L7zjd2fO8opv.png)

# 五、非功能需求

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 |  | 统计需求 | 是 | 埋点：未发布之前的批量编辑（包含草稿箱/发布失败 不区分），埋点1：点击批量编辑，key1：Bulk_Edit_Click_Unpublished埋点2：点击批量编辑，新开链接，进入到 分类匹配 /批量编辑页面key2：Bulk_Edit_Valid_Unpublished在线产品批量编辑埋点3：点击批量编辑key3：Bulk_Edit_Click_Active埋点4：点击批量编辑，新开链接，进入到 分类匹配 /批量编辑页面key4：Bulk_Edit_Valid_Active | 导入/导出字段变化 |  |  | 重跑数据/追溯数据 |  |  | 定时任务 |  |  | VIP功能限制 |  |  | 权限变更 |  |  | 店铺授权范围变更 |  |  | 撰写帮助文档 | 是 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 是 | 资损场景：
1、【产品/库存】涉及更改价格、折扣价、库存； | 运营推广 | 是 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

是

统计需求

是

埋点：

未发布之前的批量编辑（包含草稿箱/发布失败 不区分），

埋点1：点击批量编辑，

key1：Bulk_Edit_Click_Unpublished

埋点2：点击批量编辑，新开链接，进入到 分类匹配 /批量编辑页面

key2：Bulk_Edit_Valid_Unpublished

在线产品批量编辑

埋点3：点击批量编辑

key3：Bulk_Edit_Click_Active

埋点4：点击批量编辑，新开链接，进入到 分类匹配 /批量编辑页面

key4：Bulk_Edit_Valid_Active

导入/导出字段变化

重跑数据/追溯数据

定时任务

VIP功能限制

权限变更

店铺授权范围变更

撰写帮助文档

是

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

是

资损场景：
1、【产品/库存】涉及更改价格、折扣价、库存；

- 草稿箱/在线产品更改价格，库存，折扣价
运营推广

是

灰度测试

否

