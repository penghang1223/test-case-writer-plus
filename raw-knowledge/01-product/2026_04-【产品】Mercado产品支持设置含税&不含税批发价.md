| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 |  |  | 新建需求 | 2026-04-09 |  |  |  |  |  |  |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武 

新建需求

2026-04-09

# 一、项目背景

## 背景介绍

1. 去年3月按平台要求对接了Mercado的 产品批发价功能。但是该功能仅是在 "普通在线产品"支持了。
- User Product产品这边，还不支持设置和查看已设置的产品批发价情况。目前西语地区有用户提出来，期望User Product产品也能支持设置批发价。
1. Mercado平台，现要求要对接最新的"在线产品的净定价 (PxQ) "功能。因为"净定价"也是属于"批发价"功能，所以就将2个功能合并在一个需求中。
用户(店铺)数据：目前有资格设置"批发价"的平台店铺数有"52002"个（其中BR站点有"46033"个）

## 名词解释

- 批发价：含税的批发价，后续文档描述将用 "批发价(含税)" 代替
- 针对B2B的交易。允许卖家可以针对同一个产品设置多个价格层级。例如：买 1-9 件是一个价，买 10 件以上是一个更低的价格。另外该批发价是 "含税价"。
- 净定价：不含税的批发价，后续文档描述将用 "批发价(不含税)" 代替
- Mercado平台为了解决巴西复杂的州际税收（如 ICMS, ST, DIFAL）导致的利润不确定性。允许卖家不再输入“展示给买家的最终含税价”。而是输入"净单价"(Net Price)，即卖家希望在扣除各种州际税收后获得的金额。Mercado Livre 会根据买家的所在地、身份（个人/公司）以及当前的税务法规，自动计算并向买家展示最终售价（买家端）。
## 竞品调研/平台调研

### 平台规则调研

1. 批发价(QPxQ)：[线上已有功能] -- 批发价(含税)
- 同步店铺信息中，"tags"字段中返回包含 "business"，即代表该店铺支持设置 "批发价"；
- "批发价(含税)" 是所有站点 都支持设置；
1. 净定价(PxQ)：[本次新增] -- 批发价(不含税) 
- 同步店铺信息中，"tags"字段中返回包含 "business"，即代表该店铺支持设置 "批发价"；
- "批发价(不含税)" 是仅 "BR"(巴西)站点支持设置；
- 要设置 "批发价(不含税)" 还需要 "店铺"&"产品" 设置税务信息。
### 卖家后台设置批发价调研

1. 以下是平台MVP功能说明文档中，提供的卖家后台设置 "批发价(含税)" 和 "批发价(不含税)" 截图说明：
- 设置 "批发价(含税)"
![PKSQdMPfgoew.png](images/PKSQdMPfgoew.png)

- 设置 "批发价(不含税)"：店铺符合要求，但是"产品"未符合要求(产品未配置税务信息)的交互说明
![SnqwdAgARozW.png](images/SnqwdAgARozW.png)

- 设置 "批发价(不含税)"：店铺&产品 都符合要求
![GbRXdAbbgo7C.png](images/GbRXdAbbgo7C.png)

 "批发价(含税)" 和 "批发价(不含税)" 的设置只能是二选一。不支持同时配置。且仅限于"B2B"的卖家。

### 平台API接口调研说明

1. 针对产品是否支持设置 "批发价(不含税)"，平台有单独接口进行判断。所以在设置 "批发价(不含税)" 时，需要实时调用接口，判断当前产品是否支持设置。
- 判断 Item(产品)  最终是否支持 设置 净定价，调用接口 "https://api.mercadolibre.com/business/v1/sites/MLB/users/2716262292/items/MLB6589289830/options/net-prices/seller/eligibility" 返回的 "is_user_eligible" 和 "is_item_eligible" 都为 "true" 时，才支持设置。
1. 判断 Item(产品) 是否已设置 批发价(含税) 或 批发价(不含税)：
- 是否已设置 "批发价(含税)"：
- 获取Item信息中，"tags" 有 "standard_price_by_quantity"，即代表已设置"批发价(含税)"；
- 是否已设置 "批发价(不含税)"：
- 获取Item信息中，"tags" 有 "net_taxes_amount_prices"，即代表已设置"批发价(不含税)"；
1. 如何设置 "批发价(不含税)" 
- "批发价(不含税)" 最多可以设置 5个 (含默认价格节点，即最小购买量"1")。 通过"POST"请求接口 "https://api.mercadolibre.com/items/MLB5593631496/prices/standard/quantity"，接口的传参说明如下：
# 二、功能概述

1. 支持为满足条件的 User Product 在线产品和Catalog产品，设置"批发价"；
1. 批发价设置新增 "批发价(不含税)"(净定价)设置；
1. 在线产品编辑页(User Product和普通在线产品)，支持展示和更新"批发价"；
# 三、需求说明

## 3.1、普通在线产品-编辑页

|  | 描述 | 原型 |  | 未设置批发价 | 将现有 "批发" 的 "添加优惠区间" 修改为 "添加批发价"(Add Wholesale Price)点击"添加批发价"，弹出"添加批发价"的弹窗。 |  |  | 添加批发价弹窗 | 弹窗展示产品信息：产品图片、标题、店铺名称、产品ID、SKU、产品价格；应用价格：默认选中"含税价"；单选；支持选择"含税价"、"不含税价"；当产品的店铺所属站点为 "BR"(巴西)时，才展示"Excluding taxes"(不含税价) 。否则不展示；优化区间：与线上现有"添加优惠区间"一致；点击"取消"按钮，关闭弹窗；点击"更新到Mercado"调用 创建批发价的接口，更新到Mercado；【线上已有接口和逻辑】 |  |  |  | 当支持展示"Excluding taxes"(不含税价) ，并选择时：需要调用接口 "https://api.mercadolibre.com/business/v1/sites/MLB/users/2716262292/items/MLB6589289830/options/net-prices/seller/eligibility" 实时判断当前产品，是否有资格设置"不含税的批发价"。【当前页面，仅调用一次】当接口返回的 "is_user_eligible" 和 "is_item_eligible" 都为 "true" 时，才支持设置；当产品不支持设置 "Excluding taxes"(不含税价) 时，设置批发价模块展示的样式右侧 "产品无资格设置批发价含税"示意图；当产品支持设置  "Excluding taxes"(不含税价) 时，设置批发价模块展示的样式右侧 "创建批发价含税"示意图： |  |  |  |  |  |  | 已设置批发价 | 将现有 "批发" 的 "添加优惠区间" 修改为 "编辑批发价"(Edit Wholesale Price)回显当前产品，已设置的批发价信息；点击"编辑批发价"，弹出"编辑批发价"的弹窗，并回显当前产品已设置的批发价信息 |  |  | 更新批发价弹窗 | "编辑批发价"(Edit Wholesale Price) 弹窗展示产品信息与"新增批发价"一样；弹窗默认回显已设置的批发价的信息；操作：点击"取消"按钮，关闭弹窗；点击"更新到Mercado"调用 创建批发价的接口，更新到Mercado；【需要区分 含税 和 不含税 ，传不同的参数】点击"删除批发价"，调用 创建批发价的接口，"价格"参数传空，更新到Mercado；【线上已有的】 |  |  |  |  |  |  |
描述

原型

未设置批发价

将现有 "批发" 的 "添加优惠区间" 修改为 "添加批发价"(Add Wholesale Price)

点击"添加批发价"，弹出"添加批发价"的弹窗。

![JDpgdIrOdoF0.png](images/JDpgdIrOdoF0.png)

添加批发价弹窗

弹窗展示产品信息：产品图片、标题、店铺名称、产品ID、SKU、产品价格；

应用价格：默认选中"含税价"；单选；支持选择"含税价"、"不含税价"；

- 当产品的店铺所属站点为 "BR"(巴西)时，才展示"Excluding taxes"(不含税价) 。否则不展示；
优化区间：与线上现有"添加优惠区间"一致；

点击"取消"按钮，关闭弹窗；

点击"更新到Mercado"调用 创建批发价的接口，更新到Mercado；【线上已有接口和逻辑】

![VU7ddaUYVoTG.png](images/VU7ddaUYVoTG.png)

当支持展示"Excluding taxes"(不含税价) ，并选择时：

1. 需要调用接口 "https://api.mercadolibre.com/business/v1/sites/MLB/users/2716262292/items/MLB6589289830/options/net-prices/seller/eligibility" 实时判断当前产品，是否有资格设置"不含税的批发价"。【当前页面，仅调用一次】
1. 当接口返回的 "is_user_eligible" 和 "is_item_eligible" 都为 "true" 时，才支持设置；
1. 当产品不支持设置 "Excluding taxes"(不含税价) 时，设置批发价模块展示的样式右侧 "产品无资格设置批发价含税"示意图；
1. 点击"更新到Mercado"时，toast提示"当前产品不支持设置不含税批发价"
1. 当产品支持设置  "Excluding taxes"(不含税价) 时，设置批发价模块展示的样式右侧 "创建批发价含税"示意图：
- 默认带出"2个价格范围"，"价格范围 1" 默认回填 "购买数量=1"，"单价=产品价格"，且不可编辑和删除；
- 最多设置"5个价格范围"，当添加到 5个价格范围时，不展示 "Add Wholesale Range"(添加优惠区间)；
- 设置完 "Excluding taxes"(不含税价) 后，点击"更新到Mercado"时，判断信息填写是否完整和正确；
- 是，则调用平台接口设置批发价；"批发价(不含税)" 最多可以设置 5个 (含默认价格节点，即最小购买量"1")。 通过"POST"请求接口 "https://api.mercadolibre.com/items/MLB5593631496/prices/standard/quantity"，进行更新；
- 否，则toast提示报错。
![P0A0dKhmGoF9.png](images/P0A0dKhmGoF9.png)

已设置批发价

将现有 "批发" 的 "添加优惠区间" 修改为 "编辑批发价"(Edit Wholesale Price)

回显当前产品，已设置的批发价信息；

点击"编辑批发价"，弹出"编辑批发价"的弹窗，并回显当前产品已设置的批发价信息

![JdeKdGW5woY5.png](images/JdeKdGW5woY5.png)

更新批发价弹窗

 "编辑批发价"(Edit Wholesale Price) 弹窗

展示产品信息与"新增批发价"一样；

弹窗默认回显已设置的批发价的信息；

操作：

点击"取消"按钮，关闭弹窗；

点击"更新到Mercado"调用 创建批发价的接口，更新到Mercado；【需要区分 含税 和 不含税 ，传不同的参数】

点击"删除批发价"，调用 创建批发价的接口，"价格"参数传空，更新到Mercado；【线上已有的】

![Qag1dKIO7oMZ.png](images/Qag1dKIO7oMZ.png)

## 3.2、User Product 在线产品-编辑页

|  | 描述 | 原型 |  | 未设置批发价 | 在"销售信息"模块下方，新增"批发价"的模块。如产品"店铺"支持设置批发价时，展示批发价模块；Family下的Item 都未设置批发价情况，则展示为"添加批发价"的样式，如右图所示；点击"添加批发价"打开全屏弹窗页面； |  |  | UP产品-批量新增批发价 | UP产品，点击"添加批发价"打开全屏弹窗页面；Family信息展示：产品图片、Family Name、店铺名称、Family_ID；Item：支持用户选择多个产品；点击下拉展示"该family下 的Item"。【需过滤掉 审核中(禁止) & 已关闭 & 疑似 状态的产品】设置批发价模块：展示已选择的产品ID和SKU、价格、应用价格类型(含税价或不含税价)、优惠区间（数量、价格）；应用价格类型：默认选中"含税价"；单选；支持选择"含税价"、"不含税价"；当产品的店铺所属站点为 "BR"(巴西)时，才展示"Excluding taxes"(不含税价) 。否则不展示；当支持展示"Excluding taxes"(不含税价) ，并选择时，需要调用接口，实时判断当前产品，是否有资格设置"不含税的批发价"。【当前页面，仅调用一次】优惠区间：鼠标hover时，展示"添加优惠区间"按钮，支持新增；最多5个优惠区间； |  |  |  |  |  |  | 已设置批发价 | Family下的所有Item 如有一个已设置 "批发价"，则展示对应产品已设置的批发价信息；支持 单个Item进行 更新批发价；点击"编辑"，弹出单个产品 "编辑批发价"的弹窗；也支持批量编辑所有产品的批发价；点击"批量编辑"，打开 "编辑批发价"的全屏弹窗页面； |  |  | UP产品-单个编辑批发价 | 同"普通在线产品"一样。 |  |  | UP产品-批量编辑批发价 | 回显已设置的 批发价的产品，以及对应的批发价信息。支持用户修改编辑；整体交互与批量创建批发价一样；另外也支持用户在这里，取消"勾选"相关产品的"批发价"【即移除】；

更新时，需要对比更新前 和 更新后的产品ID；如有"产品"被取消选择，则需要将对应产品的批发价，置为空【移除批发价】 |  |  |  |  |  |  |
描述

原型

未设置批发价

在"销售信息"模块下方，新增"批发价"的模块。如产品"店铺"支持设置批发价时，展示批发价模块；

Family下的Item 都未设置批发价情况，则展示为"添加批发价"的样式，如右图所示；点击"添加批发价"打开全屏弹窗页面；

![Uy1YdJFJwoHk.png](images/Uy1YdJFJwoHk.png)

UP产品-批量新增批发价

UP产品，点击"添加批发价"打开全屏弹窗页面；

Family信息展示：产品图片、Family Name、店铺名称、Family_ID；

Item：支持用户选择多个产品；点击下拉展示"该family下 的Item"。【需过滤掉 审核中(禁止) & 已关闭 & 疑似 状态的产品】

设置批发价模块：

展示已选择的产品ID和SKU、价格、应用价格类型(含税价或不含税价)、优惠区间（数量、价格）；

应用价格类型：默认选中"含税价"；单选；支持选择"含税价"、"不含税价"；

- 当产品的店铺所属站点为 "BR"(巴西)时，才展示"Excluding taxes"(不含税价) 。否则不展示；
- 当支持展示"Excluding taxes"(不含税价) ，并选择时，需要调用接口，实时判断当前产品，是否有资格设置"不含税的批发价"。【当前页面，仅调用一次】
- 当接口返回的 "is_user_eligible" 和 "is_item_eligible" 都为 "true" 时，才支持设置；
- 当某个产品不支持设置 "Excluding taxes"(不含税价) 时，点击"更新到Mercado"时，toast提示"产品{item_id}不支持设置不含税批发价"
优惠区间：鼠标hover时，展示"添加优惠区间"按钮，支持新增；最多5个优惠区间；

![YYmIdbcqVoJL.png](images/YYmIdbcqVoJL.png)

![FkdRdewzqoSs.png](images/FkdRdewzqoSs.png)

已设置批发价

Family下的所有Item 如有一个已设置 "批发价"，则展示对应产品已设置的批发价信息；

支持 单个Item进行 更新批发价；点击"编辑"，弹出单个产品 "编辑批发价"的弹窗；

也支持批量编辑所有产品的批发价；点击"批量编辑"，打开 "编辑批发价"的全屏弹窗页面；

![WBwdd83Lqo88.png](images/WBwdd83Lqo88.png)

UP产品-单个编辑批发价

同"普通在线产品"一样。

![APg6dwLcroXU.png](images/APg6dwLcroXU.png)

UP产品-批量编辑批发价

回显已设置的 批发价的产品，以及对应的批发价信息。支持用户修改编辑；

整体交互与批量创建批发价一样；

另外也支持用户在这里，取消"勾选"相关产品的"批发价"【即移除】；

更新时，需要对比更新前 和 更新后的产品ID；如有"产品"被取消选择，则需要将对应产品的批发价，置为空【移除批发价】

![Ri8jdKK0moqs.png](images/Ri8jdKK0moqs.png)

## 3.3、在线产品列表页

含User Product产品(按产品展示)、Catalog、普通在线产品 列表页

1. 当产品已设置批发价后，在线产品价格下方展示 "批发价"  tag；鼠标hover时，浮窗展示对应产品，已设置的批发价信息。
1.  Item(产品) 信息tags返回含有 "standard_price_by_quantity"，即代表已设置"批发价(含税)"，或  "net_taxes_amount_prices"，即代表已设置"批发价(不含税)"
![HGdEd89OloRB.png](images/HGdEd89OloRB.png)

1. 针对支持设置 "批发价"的店铺，在线产品（单个产品） "更多"按钮内，新增一个"设置批发价"按钮。点击"设置批发价"按钮，弹出"设置批发价"弹窗。逻辑同"普通在线产品"一样；
# 临时过审方案-Test/本地环境 [4.20提审]

## 普通在线产品-编辑页

![MWm3dFLGBoEb.png](images/MWm3dFLGBoEb.png)

- 将线上"Add Wholesale Range"（添加优惠区间），修改为 "Enable"(启用)；
- 当产品的店铺信息"tag"中含有 "business" 时，展示"Wholesale"（批发）字段信息；【线上已有逻辑】
- 勾选  "Enable"(启用)，则展示 "Price including tax"(含税价) 和 "Price excluding tax"(不含税价) 选项；默认选择"含税价"；仅支持单选；
- 当产品的店铺所属站点为 "BR"(巴西)时，才展示"Price excluding tax"(不含税价) 。否则不展示；
- 当展示并选择 "Price excluding tax"(不含税价) 时，需要调用接口 "https://api.mercadolibre.com/business/v1/sites/MLB/users/2716262292/items/MLB6589289830/options/net-prices/seller/eligibility" 实时判断当前产品，是否有资格设置"不含税的批发价"。【当前页面，仅调用一次】
- 接口返回的 "is_user_eligible" 和 "is_item_eligible" 都为 "true" 时，才支持设置。
- 当产品不支持设置 "Price excluding tax"(不含税价) 时，设置批发价模块展示的样式如下：
![QyEYdJDsFoI6.png](images/QyEYdJDsFoI6.png)

- 展示提示文案"The product is not eligible for a tax-excluded wholesale price.If you need to add a tax-excluded wholesale price, please first go to the Mercado Seller Center to fill in the product's tax information. Then reset the wholesale price."(产品没有添加不含税批发价的资格。如需添加不含税批发价，请先前往Mercado卖家中心填写产品的税务信息后。然后再重新设置批发价。)
- 点击 "go to the MELI Seller Center"(前往MELI卖家中心)，跳转到Mercado平台。
- 点击"更新"产品时，toast提示"当前产品不支持设置不含税批发价，请取消设置后再更新产品"
- 当产品支持设置 "Price excluding tax"(不含税价) 时，设置批发价模块展示的样式如下：
![AgwIdFSCFoXB.png](images/AgwIdFSCFoXB.png)

- 默认带出"2个价格范围"，"价格范围 1" 默认回填 "购买数量=1"，"单价=产品价格"，且不可编辑和删除；
- 最多设置"5个价格范围"，当添加到 5个价格范围时，不展示 "Add Wholesale Range"(添加优惠区间)；
- 设置完 "Price excluding tax"(不含税价) 后，点击"更新"产品时，判断信息填写是否完整和正确；
- 是，则调用平台接口设置批发价；"批发价(不含税)" 最多可以设置 5个 (含默认价格节点，即最小购买量"1")。 通过"POST"请求接口 "https://api.mercadolibre.com/items/MLB5593631496/prices/standard/quantity"，接口的传参说明如下：
## 普通在线产品-列表页

- 如产品已设置"批发价"，则在产品的价格下方展示 "Wholesale"(批发) 的icon。鼠标Hover时，展示对应产品设置的批发价信息以及是否含税类型；如下图所示：
![FLQ2dOF1QoMQ.png](images/FLQ2dOF1QoMQ.png)

- 判断 Item(产品) 是否已设置 批发价(含税) 或 批发价(不含税)：
- 是否已设置 "批发价(含税)"：
- 获取Item信息中，"tags" 有 "standard_price_by_quantity"，即代表已设置"批发价(含税)"；当产品设置的是 "批发价(含税)"时，"Apply Price"(应用价格)列展示为 "Including taxes"(含税价)
- 是否已设置 "批发价(不含税)"：
- 获取Item信息中，"tags" 有 "net_taxes_amount_prices"，即代表已设置"批发价(不含税)"；当产品设置的是 "批发价(不含税)"时，"Apply Price"(应用价格)列展示为 "Excluding taxes"(不含税价)
# 四、操作日志

需要记录用户在UpSeller 设置/更新 产品批发价 的记录；按 Item 维度记录

# 五、涉及敏感数据处理

暂无

# 六、参考资料

支持设置"批发价"的API文档地址：https://developers.mercadolivre.com.br/pt_br/precos-por-quantidade

支持设置"净定价"的API文档地址：https://developers.mercadolivre.com.br/pt_br/precos-liquidos

历史实现"批发价"功能需求文档

[附件: 【产品】Mercado 设置产品批发价-UpSeller 产研-TAPD平台-260402下载.pdf]

平台要求对接的"净定价"MVP功能对接说明：

# 七、非功能需求

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 是 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限限制 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 是 | 更新帮忙文档 | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  | 是否影响移动端， CPA，后台 | 否 |  |
需求项

是/否

具体说明

系统日志

否

统计需求

是

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限限制

否

店铺授权范围变更

否

撰写帮助文档

是

更新帮忙文档

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

是否影响移动端， CPA，后台

否

