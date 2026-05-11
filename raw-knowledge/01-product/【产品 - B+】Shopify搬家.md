[嵌入表格]

# 一、项目背景

产品规划需求，shopify平台对接后，需要支持用户通过跨平台的店铺搬家，将其他平台店铺产品复制到shopify店铺，将shopify店铺的产品快捷复制到其他平台，从而提示发布产品的效率

# 二、项目概述

功能概述

1. 增加shopify产品搬家入口，搬家列表页，
1. 支持单个和批量搬家
1. 支持整店搬家
1. 搬家记录
注意事项

1. 处理平台之间的互相搬家；
1. 在线产品中包含子状态：未上架、疑似删除也支持正常搬家；
# 三、需求说明

搬家流程

![A41rd2oqYoKF.png](images/A41rd2oqYoKF.png)

### 未授权列表页

![PBtcdz624osj.png](images/PBtcdz624osj.png)

说明：

1. 搬家界面搬家平台增加shopify，放在tk和nuvemshop之间，
1. 未授权店铺时shopify草稿箱入口需隐藏，同时shopify平台界面显示无数据文案和Connect Stores按键，点击同步和整店搬家按键弹出报错提示弹层，点击Connect Stores按键跳转至店铺授权界面；
![PG3idL84nohY.png](images/PG3idL84nohY.png)

### 已授权店铺

![VY44dfx2VocU.png](images/VY44dfx2VocU.png)

说明：

1. 左侧导航显示shopify草稿箱入口，点击可正常跳转至shopify草稿箱界面；
1. 界面顶部显示搬家提示;
1. 筛选项
①店铺：默认All stores, 支持下拉单选筛选对应店铺的数据；
② 产品状态：默认All product status,下拉选项分别为：All product status、active、inactive、Deleted
③内容搜索：模糊搜索，下拉选择Product Name、SKU（单品能搜索父sku，变种搜变种sku)、Product ID
1. TAB切换
1. ① 显示All（全部）、New（未认领）、Used（已认领）；
1. ② 默认显示在All的TAB下，每个tab后显示对应产品数量，进行认领操作后，显示的数量需更新；
1. 排序：默认按更新时间倒序排序，还需按价格、库存、更新时间排序；
1. 同步产品
① 同步按键：下拉支持同步全部产品和同步勾选产品，处理逻辑与现有的一致；
② 列表单个产品同步也是与现有保持一致；
1. 整店搬家
![Qioodd47tosB.png](images/Qioodd47tosB.png)

1. Copy to Stores（认领产品到店铺）
![BbzqdHK7soQ1.png](images/BbzqdHK7soQ1.png)

1. ①  列表表头显示批量认领产品的操作，每个产品操作栏内支持单个认领产品；
②  单个和批量的交互弹层和现有一致，批量认领需先选择产品，未选择产品时按键置灰且点击报错提示：Select at least one product，勾选产品后按键变蓝且点击按键弹出弹层；
③  执行结果弹层：需汇总成功和失败的数量，汇总成功数量，成功的需显示搬家平台、店铺名称和店铺搬家成功数量，点击Draft按键可跳转至对应平台的草稿箱界面；
④  单个和批量认领时也需对草稿箱的容量进行验证：
1. 草稿箱容量不足或者认领的产品＞草稿箱剩余容量，超出的产品数则统计到失败内，失败栏报错提示：{Platform} drafts capacity has reached the limit, please edit the product information and publish them to the store first.
1. Record（搬家记录）
![RozidRKiMoKG.png](images/RozidRKiMoKG.png)

① 每次成功认领后的产品会生成搬家记录，列表操作栏内仅对于已认领的产品会显示认领记录按键，点击按键弹出弹层；

② 弹层内字段：Platform(搬家平台）、Store(搬家店铺）、Copy Time（搬家时间）

1. shopify搬家列表字段
[嵌入表格]

1. 分类变种主题对应
Shopee/Mercado/Amazon/Shein/TikTok Shop/Nuvemshop/Falabella/Kwai/Magalu/B2W 搬家到 shopify

[嵌入表格]

shopify搬家到Shopee/Mercado/Amazon/Shein/TikTok Shop/Nuvemshop/Falabella/Kwai/Magalu/B2W

[嵌入表格]

1. 字段过滤（√不过滤，×表示过滤）
[嵌入表格]

1. shopee特殊字段取值
[嵌入表格]

1. Mercado特殊字段取值
[嵌入表格]

1. Shein 特殊字段取值
[嵌入表格]

1. Amazon特殊字段取值
[嵌入表格]

1. TK特殊字段取值
[嵌入表格]

1. shopify特殊字符取值
[嵌入表格]

1. Nuvemshop特殊字段取值
[嵌入表格]

1. KWAI特殊字段取值
[嵌入表格]

### 

# 四、参考资料

xxxxxxxx

xxxxxxxx

# 五、非功能需求

请按表格填写

[嵌入表格]

