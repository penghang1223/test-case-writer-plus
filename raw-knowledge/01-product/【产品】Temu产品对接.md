# 一、需求背景

## 1.1 竞品调研“temu后台”

#### 1.1.1 填写标题， 分类，分类为层级多， 存在超过5级的情况。

#### 1.1.2 填写商品信息

信息包括：

商标：添加已创建的商标，有助于价格评估，和用户搜索

是否为定制品：如T恤印刷，订制手链等

描述：文本框，字符限制2000

五点描述：最多支持6条五点描述。每条字符限制是700

视频：上传视频大小不得超过 300MB，视频时长不得超过 180 秒，视频比例为 1:1、4:3 或 16:9，分辨率不得低于 720P。

图片：上传图片大小不超过3MB，长宽比≥1:3，宽高≥480px。，后台支持上传后调整顺序

#### 1.1.3 商品详情-属性

1. 组件包括：
1. 单选，多选，自定义和
1. 分类关联，
1. 存在关联的子集属性，
1. 部分分类支持自定义属性inputMaxSpecNum > 0.
#### 1.1.4 变种信息

变体选择： 颜色： 接口返回的销售属性和属性值， 尺码：支持选项美欧码或者亚洲码，详情支持选择通用码或者均码。

必填尺码表： 支持页面创建，和尺码表导入

#### 1.1.5 变种信息

变种信息上传：

- SKU：
- 变种图片：上传图片大小不超过3MB，宽高比为3:4，宽度≥1340px，高度≥1785px。上传1-10张图片
- 库存：
- 供货价：供货价应反映您的成本和预期利润。
- 市场价：市场价是制造商为商品设定的建议零售价。该价格必须是市场上的真实销售价格，且符合适用法律法规。如果您的商品在欧盟上市销售，则该商品必须至少有一家欧盟零售商以市场价或高于市场价的价格进行过广告和销售。
- SKU类型： 

- 重量
- 尺寸
- 条码
#### 1.1.6 商品供应

SKU： 父SKU

商品税码 (ITC): 商品税码（ITC） 将商品与其类别正确对应的增值税率相匹配。如果没有为当前商品设置ITC，我们将取 “店铺默认设置” 中所设置的默认值。

*备货时长：下拉选择时间

选择运费模版：需要用户在后台配置， 基本信息包括： 发货地址，运输区域对应的时间和费用。 

配送方式：根据不同站点，会不同，强关联temu当前业务发展。

#### 1.1.6 安全和合规

说明书：

原产国

#### 1.1.6 发布后进入未完成发布

#### 1.1.7 核价功能： 在该环节，用户需要在核价页面，进行操作。只有同意核价产品才会发布成功，拒绝则产品状态流转为pricing failed

核价状态一共有四种：①核价中（In process）；②待确认（Action required）；③核价通过（Accepted）；④拒绝报价（Rejected）

① 核价中 ：平台正在对商家提交的供货价进行审核。此时商家只需等待即可

提示：平台首次核价将会在48小时内返回核价结果，商家提报合理的价格能提升商品上架速度。

② 待确认 ：平台给出了参考价，此时需要商家操作：接受参考价/重新报价/拒绝

③ 核价通过 ：核价环节结束

④ 拒绝报价 ：核价环节结束，该sku已删除

场景1：平台核价直接通过 

场景2：平台核价后提出参考价，商家接受参考价 

场景3：商家不接受参考价 发起议价 

场景4：商家接受部分sku参考价，拒绝部分sku参考价

发品提交→平台核价后提出参考价→商家接受部分sku参考价，拒绝部分sku参考价→部分sku核价通过，部分sku拒绝报价自动删除，核价环节结束

场景5：平台没有给参考价怎么办？

1、平台会提供一般拒绝会给参考价， 

2、没有给会返回原因，要求卖家提供更详细的产品信息，用于核价

卖家此时可以重新提交价格，活该提供给详细的产品信息

场景6：商品信息填写不完整，导致参考价不合理 

场景7：部分sku平台自动核价通过，部分sku没有参考价

## 1.2 接口调研

#### 1.2.1 刊登对接流程：

（说明文档详情：https://partner.temu.com/documentation?menu_code=38e79b35d2cb463d85619c1c786dd303&sub_menu_code=2bdd2c8933604967a613caa5f87e5963）

1. 
获取店铺分类：Query the available product categories in the store.

1. 
1. 
获取分类下属性和属性模板 [Replicated] Query the attribute templates and qualification attributes corresponding to the category.

1. 
1. 
获取尺码表：Query the size chart templates corresponding to the category.

1. 
1. 
获取可选品牌和运送模版：Query the available brand list and shipping template list in the store.

1. 
1. 
上传媒体文件接口：Upload images, videos, qualification documents, etc., and obtain the corresponding image IDs, video IDs, and file IDs.

1. 
1. 
发布接口：Fill in the above information and submit the product. After the product submission is successful, it will enter the platform's review process.

1. 
#### 1.2.2 接口说明：

| 接口名 |  |  | bg.local.goods.spec.id.get（获取自定义变种值id） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=4417d4e25cfa40679987e07d5e9bc294 | bg.local.goods.size.element.get（获取尺码表信息） | 传分类id，获取尺码表信息 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=d5604b44c1234b509287e48c521cae6f | bg.local.goods.cats.get（获取产品分类） | 传分类id，获得下一级分类， 传空时返回一级类目。 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=966e9ddacb924082a33de7c017c3f248 | bg.local.goods.compliance.extra.template.get（查询说明书类合规信息） | 传分类id等来获取，合规信息 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=b8a6561f13d748e0bb39e18de058a672 | bg.local.goods.compliance.rules.get（查询必填的合规信息，原产地、合规证书、成分照片） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=dc2387913bb5400099a8880607d38a19 | bg.local.goods.template.get（查询分类下的属性） | 传分类id，获得自定义变种数，销售属性， 产品属性 |  | bg.local.goods.brand.trademark.get（查询品牌，trademark） | 获取店铺下的所有trademark | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=3ac4680b277443ebbd22629e719978e3 | bg.local.goods.gallery.signature.get(暂不详，和上传文件相关) |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=7e78d217a6264a9e9609c42181820b9c | bg.local.goods.compliance.property.check（检测属性设置的是否正确， 还需调研） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=cb976a1b35024acc9a0edf0606bcb63e | bg.local.goods.stock.edit(更新库存) |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=8fb9a7179af64071a5a443b805fe3484 | bg.local.goods.list.query（获取产品列表） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=860a51f023a042a2805211f658119536 | bg.local.goods.sku.list.query(获取SKU列表) |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=a11a1d9f306645329365e273c120b5a9 | bg.local.goods.detail.query （获取产品详情信息） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=dc8b742686854658bd6ad5e3281166b5 | bg.local.goods.compliance.edit(编辑认证信息) |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=f1da84d555404c82aec484f63b0fa9fa | bg.local.goods.category.recommend（推荐分类） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=56ca5c0f1bb24f3680584d7025cae309 | bg.local.goods.property.get（获取所有属性id，属性值Id） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=91240c4fd28a46a286b007365f9820d4 | bg.local.goods.add（添加产品） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=b68f47b094e7469eab7cf58c2b7cf0c6 | bg.local.goods.update(全量更新产品信息) |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=7dd781cddbd440c490c0312bc8d5aa0d | bg.local.goods.partial.update（部分更新产品） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=e8ad1b5e9080436d87a667ae8151a0ee | bg.local.goods.image.upload （上传图片，仅图片） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=9d318fd8f5234e20b8888d19e1e80905 | bg.local.goods.videocoverimage.get（获取视频封面图） | 上传视频ID，获取图片 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=c6336b941a224148b93032a769d1def0 | bg.freight.template.list.query（获取运费模版） | 获取刊登时必传的运费模版信息 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=6a04c34008a24444b592c869b37fcd22 | bg.local.goods.sale.status.set（上下架产品） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=51a12ae6a3894c10a82b736ea7ea0f53 | bg.local.goods.publish.status.get（批量查询刊登状态） | 上传 goodsID list | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=b7c3cfdfa04449ca850b3d59460868ad | bg.local.goods.sku.out.sn.check(检测contribution id是否重复) | 不对接 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=3a22fcd9a8e64b1092c92f4d3e92fb3c | bg.local.goods.sku.out.sn.set（设置 contribution id） | 不对接 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=78be61f23a85450897d776d88feada20 | bg.local.goods.tax.code.get（get税码类型） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=78be61f23a85450897d776d88feada20 | bg.local.goods.out.sn.check(检测contribution id是否重复) | 不对接 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=e4005c6b00c842c6ad5ff702e2c36248 | bg.local.goods.out.sn.set（设置 contribution id） | 不对接 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=9adc09b59c734d5f8856ed5b93a41f5f | bg.local.goods.property.relations（获取关联数据，如汽配信息，本期不考虑） | 不对劲 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=e514fe5852cb402682a5596ce451a44f | bg.local.goods.property.relations.level.template | 不对接 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=1d31d700a66446d5a185a44b7484aa47 | bg.local.goods.property.relations.template（获取汽配的层级数据，本期不考虑） | 不对接 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=e3db67e96dac44508d63bf7e567e8a02 | bg.local.goods.category.check（发布前检测分类是否放错） | 不对接 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=29d2feee3f19454f9613e2c0a18f11c4 | bg.local.goods.sku.list.price.query （获取在线产品供货价） |  | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=94c62a5e74ee427cb114609026aad12d | bg.local.goods.priceorder.change.sku.price （修改供货价） | 传参：
skuid
新价格
原因 | https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=dbf95d09e514491f8685013824cecc76 | api/galerie/v1/store_video | 上传视频接口，成功后获取URL | https://partner.temu.com/documentation?menu_code=38e79b35d2cb463d85619c1c786dd303&sub_menu_code=5bb50d82c08740688068d960977f8d52 | /api/galerie/general_file | 文件上传接口，成功后获取URL | https://partner.temu.com/documentation?menu_code=38e79b35d2cb463d85619c1c786dd303&sub_menu_code=5bb50d82c08740688068d960977f8d52#general_file_upload |
接口名

bg.local.goods.spec.id.get（获取自定义变种值id）

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=4417d4e25cfa40679987e07d5e9bc294

bg.local.goods.size.element.get（获取尺码表信息）

传分类id，获取尺码表信息

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=d5604b44c1234b509287e48c521cae6f

bg.local.goods.cats.get（获取产品分类）

传分类id，获得下一级分类， 传空时返回一级类目。

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=966e9ddacb924082a33de7c017c3f248

bg.local.goods.compliance.extra.template.get（查询说明书类合规信息）

传分类id等来获取，合规信息

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=b8a6561f13d748e0bb39e18de058a672

bg.local.goods.compliance.rules.get（查询必填的合规信息，原产地、合规证书、成分照片）

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=dc2387913bb5400099a8880607d38a19

bg.local.goods.template.get（查询分类下的属性）

传分类id，获得自定义变种数，销售属性， 产品属性

bg.local.goods.brand.trademark.get（查询品牌，trademark）

获取店铺下的所有trademark

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=3ac4680b277443ebbd22629e719978e3

bg.local.goods.gallery.signature.get(暂不详，和上传文件相关)

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=7e78d217a6264a9e9609c42181820b9c

bg.local.goods.compliance.property.check（检测属性设置的是否正确， 还需调研）

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=cb976a1b35024acc9a0edf0606bcb63e

bg.local.goods.stock.edit(更新库存)

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=8fb9a7179af64071a5a443b805fe3484

bg.local.goods.list.query（获取产品列表）

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=860a51f023a042a2805211f658119536

bg.local.goods.sku.list.query(获取SKU列表)

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=a11a1d9f306645329365e273c120b5a9

bg.local.goods.detail.query （获取产品详情信息）

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=dc8b742686854658bd6ad5e3281166b5

bg.local.goods.compliance.edit(编辑认证信息)

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=f1da84d555404c82aec484f63b0fa9fa

bg.local.goods.category.recommend（推荐分类）

https://partner.temu.com/documentation?menu_code=fb16b05f7a904765aac4af3a24b87d4a&sub_menu_code=56ca5c0f1bb24f3680584d7025cae309

bg.local.goods.property.get（获取所有属性id，属性值Id）

二、项目概述

# 三、需求描述

## 3.0 新店铺授权同步

- 同步分类：
- 同步品牌：
- 同步运费模版：
- 同步尺码表信息
## 3.1 在线产品

3.1.1 导航入口

说明：

1. 未授权任何平台：增加Tiktok平台授权入口，位置在tiktok后，falabella前点击跳转可至Tiktok平台授权页面；
1. 若已授权temu：则下拉列表内增加在草稿箱、在线产品、创建产品入口，点击进入草稿箱（刊登）、在线产品、创建产品（刊登）列表；
1. 
1. 若授权其他平台未授权temu，导航下拉列表底部需展示temu平台图标，位置在tk后， 点击跳转可至temu平台授权页面
1. 
### 3.1.2 在线列表

无数据状态：

- 左侧导航：TK Listings仅显示在线产品，状态后显示对应的产品数；
- 查询项：
① 店铺筛选：默认展示全部店铺，下拉显示全部店铺信息，切换不同店铺可进行对应店铺的产品搜索；
② 内容搜索：支持SKU（批量逻辑）、Product Title、Product ID（默认）模糊搜索；
③ 日期类型筛选：默认显示updated更新时间，下拉显示支持更新时间和创建时间进行筛选；
- 高级筛选：时间查询框后增加高级筛选按键，点击按键展示下拉列表，说明如下：
| 筛选字段 | 具体说明 | 报错验证 | Retail Price | 价格输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0，支持输入小数点后两位的数值进行筛选； | 当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min； | Market Price | 价格输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0，支持输入小数点后两位的数值进行筛选； | 当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min； | Supplier Price | 价格输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0，支持输入小数点后两位的数值进行筛选； | 当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min； | Quantity | 总库存输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0进行筛选； | 当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min； | Variants Quantity | 变种库存支持按照最小和最大值进行筛选，限制输入数字，不能为负数，筛选范围0-99999999； | 当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min； | Stock Status | 库存状态下拉筛选，下拉框显示please select，支持筛选【缺货】、【部分缺货】的产品，产品内总库存=0为缺货，多变种产品有一个变种库存=0为部分缺货 |  | SubStatus | 子状态下拉筛选，下拉框显示please select，支持筛选【At risk】、【Blocked】【pricing failed】【Price Approved】【pricing】【Inprocess】【pricing approved】【qualification review】【Price reject deleted 】的产品 |  | Reset | 重置按键，点击按键可清除设置的筛选条件； |  | Confirm | 确定按键点击进行设置的条件筛选，弹层关闭，条件显示在界面搜索框下方，如：最小值≥，最大值≤，范围-，显示的条件内容如超过固定的宽度则...，鼠标移入支持预览，每个条件后有删除图标，点击后条件删除； | 效果同现有平台； |
筛选字段

具体说明

报错验证

Retail Price

价格输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0，支持输入小数点后两位的数值进行筛选；

当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min；

Market Price

价格输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0，支持输入小数点后两位的数值进行筛选；

当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min；

Supplier Price

价格输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0，支持输入小数点后两位的数值进行筛选；

当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min；

Quantity

总库存输入框支持输入最小值和最大值，限制输入数字，不能为负数，最小值为0进行筛选；

当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min；

Variants Quantity

变种库存支持按照最小和最大值进行筛选，限制输入数字，不能为负数，筛选范围0-99999999；

当输入的最大值小于最小值进行筛选时输入框下方标红报错提示：Max cannot be less than min；

Stock Status

库存状态下拉筛选，下拉框显示please select，支持筛选【缺货】、【部分缺货】的产品，产品内总库存=0为缺货，多变种产品有一个变种库存=0为部分缺货

SubStatus

子状态下拉筛选，下拉框显示please select，支持筛选【At risk】、【Blocked】【pricing failed】【Price Approved】【pricing】【Inprocess】【pricing approved】【qualification review】【Price reject deleted 】的产品

Reset

重置按键，点击按键可清除设置的筛选条件；

Confirm

确定按键点击进行设置的条件筛选，弹层关闭，条件显示在界面搜索框下方，如：最小值≥，最大值≤，范围-，显示的条件内容如超过固定的宽度则...，鼠标移入支持预览，每个条件后有删除图标，点击后条件删除；

效果同现有平台；

- 
有数据状态

说明：

同步产品：hover显示文案，展示下拉列列表支持勾选和全量同步店铺产品

① 勾选同步：未勾选产品点击同步toast报错提示：Select at least one product，勾选产品后显示执行结果弹层；

② 全量同步：弹出同步产品弹层，未选择店铺直接点击同步按键需报错提示，选择店铺后显示执行结果弹层

- 排序&分页：支持按销售价格、市场价格价、供货价格、库存、产品名称、变种库存、创建时间、更新时间（默认按照更新时间倒序），分页默认50条/页，下拉支持20/50/100/300条选择；
- 复制字段：hover显示复制icon，点击可复制对应的内容，支持复制字段有产品标题、SKU、产品ID、变种ID;
- 
- 
缺货和部分缺货标识：当总库存=0时需显示对应【缺货】的标识，多变种产品则只有一个变种库存=0则显示【部分缺货】标识，同时对应库存=0的标红显示，标识显示在SKU

- 
列表字段（取详情产品详情接口获取对应的数据）

| 字段 | 接口取值 | 样式 | 通用 | - | 所有状态下列表第一列显示复选框，支持勾选产品进行批量操作； | 产品图 | thumbUrl | 产品图取第一个SKU的第一张图，变种图区变种维度的url图字段，显示第一张图即可鼠标移入可放大查看图片； | Suppliers | - | 若后续有采集认领的产品图片下方显示链接icon，平台同步及手动创建的产品则不显示； 点击按键下拉显示Suppliers来源字段，显示产品来源的平台信息，平台信息显示蓝色，点击跳转至前台的产品详情页产品 | Product Title | goodsName | 产品标题列表固定宽度，超过标题内容则...显示，标题下方灰色字体显示店铺名称 | Variants | skus | 多变种产品显示下拉按键和变种数量，点击可下拉展开查看变种信息，（temu没有单品）
），变种主题和变种值（取 specId），变种SKU ID：（skuId) sku(skuSn)、 | Product ID | goodsId | 列表显示蓝色字体，根据返回的展示，支持调整到前台商品详情页，地址取接口“detailUrl”（待定） | SKU | 商品详情中 | 产品维度，产品维度为父SKU，取（skuSn）单多变种点击展开变种显示每个变种的(skuSn)。接口没返回数据显示- | retailPrice(销售价格) | sku维度retailPrice | 列表需显示币种符合currency，多变种进行汇总展示对应sku最低和最高的价格范围，展开多变种时可查看具体每个变种的价格,不支持修改 | marketprice（市场价、划线价） | sku维度listPrice | 列表需显示币种符合currency，多变种进行汇总展示对应sku最低和最高的价格范围，展开多变种时可查看具体每个变种的价格,支持修改 | Supplier price(供货价) | 取该接口：bg.local.goods.sku.list.price.query | 列表需显示币种符合currency，多变种进行汇总展示对应sku最低和最高的价格范围，展开多变种时可查看具体每个变种的价格,支持修改 | Quantity | quantity | 展开显示具体每个变种的总库存， 点击库存下拉展示，每个变种的库存， hover该产品时，有编辑库存，和价格的标识，点击打开编辑库存弹层 | sub-status | goodsShowSubStatus | 根据在不同主状态下，回显对应的子状态。 不同子状态，hover展示不同文案：active： 无active- at risk:该产品有下架的风险，请要上传更完整的信息如：合规信息等Inactive-blocked：该产品上架 后因为需要添加或修改重要商品内容而被移除Inactive-Price approved:该产品上架后,成功通过价格审核，但因为需要添加或修改重要商品内容而被移除Incomplete-Prince failed: 该产品未通过价格审核Incomplete-Failed: 该产品未通过审核Incomplete-In Process: 平台审核产品信息中Incomplete-Price approved: 该产品上架后,成功通过价格审核，但因为需要添加或修改重要商品内容而被移除Incomplete-Qualification Review: 平台审核合规内容中Deleted-deleted: 产品因为拒绝调价导致删除变种对应子状态2001 - on sales。 不展示2002 - at risk。 同产品维度展示3002 - closed. 不展示3001 - blocked 同产品维度展示3003 - out of stock 不展示3004 - High price ： 平台判断该变种价格过高其他情况未 空。注意一种情况： 审核价格时， 存在部分sku审核通过，部分失败拒绝调价导致，平台删除部分sku的情况。主要 | Created | Create Time | 创建时间取平台返回的时间，时间格式：dd/mm/yy 00:00； | Updated | updateTime | 更新时间取平台返回的时间，后续进行同步和更新产品信息则替换最新的操作时间作为更新时间，默认按更新时间倒序排序，时间格式：dd/mm/yy 00:00； | Actions | - | 操作，根据不同的状态展示对应的操作,查看下拉状态图； |
字段

接口取值

样式

通用

-

所有状态下列表第一列显示复选框，支持勾选产品进行批量操作；

产品图

thumbUrl

产品图取第一个SKU的第一张图，变种图区变种维度的url图字段，显示第一张图即可鼠标移入可放大查看图片；

Suppliers

-

若后续有采集认领的产品图片下方显示链接icon，平台同步及手动创建的产品则不显示； 点击按键下拉显示Suppliers来源字段，显示产品来源的平台信息，平台信息显示蓝色，点击跳转至前台的产品详情页产品

Product Title

goodsName

产品标题列表固定宽度，超过标题内容则...显示，标题下方灰色字体显示店铺名称

Variants

skus

多变种产品显示下拉按键和变种数量，点击可下拉展开查看变种信息，（temu没有单品）
），变种主题和变种值（取 specId），变种SKU ID：（skuId) sku(skuSn)、

Product ID

goodsId

列表显示蓝色字体，根据返回的展示，支持调整到前台商品详情页，地址取接口“detailUrl”（待定）

SKU

商品详情中

产品维度，产品维度为父SKU，取（skuSn）单多变种点击展开变种显示每个变种的(skuSn)。接口没返回数据显示-

retailPrice(销售价格)

sku维度retailPrice

列表需显示币种符合currency，多变种进行汇总展示对应sku最低和最高的价格范围，展开多变种时可查看具体每个变种的价格,不支持修改

marketprice（市场价、划线价）

sku维度listPrice

列表需显示币种符合currency，多变种进行汇总展示对应sku最低和最高的价格范围，展开多变种时可查看具体每个变种的价格,

支持修改

Supplier price(供货价)

取该接口：bg.local.goods.sku.list.price.query 

列表需显示币种符合currency，多变种进行汇总展示对应sku最低和最高的价格范围，展开多变种时可查看具体每个变种的价格,

支持修改

Quantity

quantity

展开显示具体每个变种的总库存， 点击库存下拉展示，每个变种的库存， 

hover该产品时，有编辑库存，和价格的标识，点击打开编辑库存弹层

sub-status

goodsShowSubStatus

根据在不同主状态下，回显对应的子状态。 不同子状态，hover展示不同文案：

active： 无

active- at risk:该产品有下架的风险，请要上传更完整的信息如：合规信息等

Inactive-blocked：该产品上架 后因为需要添加或修改重要商品内容而被移除

Inactive-Price approved:该产品上架后,成功通过价格审核，但因为需要添加或修改重要商品内容而被移除

Incomplete-Prince failed: 该产品未通过价格审核

Incomplete-Failed: 该产品未通过审核

Incomplete-In Process: 平台审核产品信息中

Incomplete-Price approved: 该产品上架后,成功通过价格审核，但因为需要添加或修改重要商品内容而被移除

Incomplete-Qualification Review: 平台审核合规内容中

Deleted-deleted: 产品因为拒绝调价导致删除

变种对应子状态

2001 - on sales。 不展示

2002 - at risk。 同产品维度展示

3002 - closed. 不展示

3001 - blocked 同产品维度展示

3003 - out of stock 不展示

3004 - High price ： 平台判断该变种价格过高

其他情况未 空。注意一种情况： 审核价格时， 存在部分sku审核通过，部分失败拒绝调价导致，平台删除部分sku的情况。主要

Created

Create Time

创建时间取平台返回的时间，时间格式：dd/mm/yy 00:00；

Updated

updateTime

更新时间取平台返回的时间，后续进行同步和更新产品信息则替换最新的操作时间作为更新时间，默认按更新时间倒序排序，时间格式：dd/mm/yy 00:00；

Actions

-

操作，根据不同的状态展示对应的操作,查看下拉状态图；

|  | Status | Sub-status | 平台状态码-goodsShowSubStatus | Description | UpSeller状态 | 操作 | 1 | Active（在线） | -- | 2001 | Currently available and visible on Temu.（在售状态） | active | 同步，编辑价格，库存，编辑页，下架，复制，，批量编辑价格、库存 |  | Active | At Risk（有风险产品） | 2002 | Currently available and visible on Temu. Additional materials are required during the time limit. （用户在一定时间内进行额外信息提供） | active - risk | 同步，编辑价格，库存，编辑页，下架，复制，批量编辑价格、库存 | 2 | Inactive（下架） | Blocked （被封禁） | 3001 | Removed after being listed due to system audit failure or other data processing reasons. （temu检测产品审核有问题， 或其他原因， 将产品从在线状态，流转到该状态） | inactive - blocked | 同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存 |  | Inactive | Closed（手动下架） | 3002 | Removed after being listed, click "Relist" to make available.（点击relist，手动上架） | inactive（手动下架） | 同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存 |  | Inactive | Out of Stock（缺货下架） | 3003 | Removed after being listed due to out of stock, and the displays on Temu as sold out.（缺货导致下架，买家看到的也是缺货状态） | inactive - out of stock | 同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存 |  | Inactive | Price approved(通过核价，其他产品信息未通过审核） | 3004 | The product has been taken offline after being published, even though the price audit has been approved, due to product information or qualifications not meeting platform requirement（） | inactive - To be rectified | 同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存 | 4 | Incomplete （未完成发布） | Failed（审核失败） | 4005 | Incomplete and failure to publish due to system audit failure or other data processing reasons. | incomplete - failed | 同步，复制，(待确认，是否返回完整数据，若返回，则支持编辑) |  | Incomplete | In Process（数据处理中） | 4002 | Incomplete and data processing. | incomplete - In Process | 同步，复制， |  | Incomplete | Pricing failed(核价失败) | 4003 | Incomplete and failure to publish due to them not being properly priced. | incomplete - pricing failed | 同步，复制， |  | Incomplete | Pricing（核价中） | 4001 |  | incomplete - pricing | 同步，复制， |  | Incomplete | Qualification Review |  | Incomplete and the product qualification check is in process. （产品资格审查中） | incomplete - qualification review | 同步，复制， | 6 | deleted | deleted被删除 | 6001 | 被删 | 不对接 | 同步，复制， |  | deleted | deleted(拒绝改价，被删除) | 6002 | 拒绝改价被删除 | 疑似删除-Price rejected） | 同步，复制， |
Status

Sub-status

平台状态码-goodsShowSubStatus

Description

UpSeller状态

操作

1

Active（在线）

--

2001

Currently available and visible on Temu.（在售状态）

active 

同步，编辑价格，库存，编辑页，下架，复制，，批量编辑价格、库存

Active

At Risk（有风险产品）

2002

Currently available and visible on Temu. Additional materials are required during the time limit. （用户在一定时间内进行额外信息提供）

active - risk

同步，编辑价格，库存，编辑页，下架，复制，批量编辑价格、库存

2

Inactive（下架）

Blocked （被封禁）

3001

Removed after being listed due to system audit failure or other data processing reasons. （temu检测产品审核有问题， 或其他原因， 将产品从在线状态，流转到该状态）

inactive - blocked

同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存

Inactive

Closed（手动下架）

3002

Removed after being listed, click "Relist" to make available.（点击relist，手动上架）

inactive（手动下架）

同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存

Inactive

Out of Stock（缺货下架）

3003

Removed after being listed due to out of stock, and the displays on Temu as sold out.（缺货导致下架，买家看到的也是缺货状态）

inactive - out of stock

同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存

Inactive

Price approved(通过核价，其他产品信息未通过审核）

3004

The product has been taken offline after being published, even though the price audit has been approved, due to product information or qualifications not meeting platform requirement（）

inactive - To be rectified

同步，编辑价格，库存，编辑页，上架，复制，批量编辑价格、库存

4

- 状态TAB: active(在售)、Inactive(未上架)、Incomplete(审核中)、Deleted(疑似删除)。Deleted为 Upseller状态+Temu状态。删除后的产品会流转到此状态，历史同步的产品不存在也回移到此状态。Deleted显示问号提示icon，鼠标移入hover显示气泡文案，具体间距按照ui规范，效果同其他平台）每个状态需显示对应的产品数量；Deleted同时包括疑似删除和拒绝改价删除，同步到拒绝改价删除时，对产品的sub-status进行标记， 并不再同步该产品。
在售、未上架， 状态操作

① 单个和批量编辑价格时都需先提示用户进行同步后再进行编辑，先弹出同步提示弹层，点击同步则调用同步产品接口先进行同步再显示编辑弹层，若跳过则直接显示弹层；

② 单个编辑供货价格：价格限制，多变种点击批量现世浮层支持设置成相同的价格；需要传调价原因

③ 修改价格时单个和批量都需进行价格的检测，和现有其他平台一致，低于原价的50%进行拦截；

④ 单个编辑库存，点击库存后的编辑icon弹出弹层，击批量编辑库存展示浮层，输入点击save后。应用在所有库存上。点击update上传到Temu.

⑤ 批量编辑价格：验证价格限制，，也需有价格监测的逻辑，增加涨价理由字段，必传，输入框交互；

⑥ 批量编辑库存：弹层交互逻辑同Shopee，多变种则更新所有sku的库存，sku 库存的范围为 0-99999；

⑦批量下架：在Active状态下，勾选产品后弹出二次确定弹层，按照产品的维度进行下架，在active状态只针对上架的产品进行下架操作，成功下架后将产品状态流转至Inactive;

⑧批量上架：在未上架，审核失败、平台下架 状态下，勾选产品后弹出二次确定弹层，按照产品的维度进行上架，成功上架后产品状态流转至Active;

⑨.上下架产品：在售状态支持单个和批量下架产品，未上架状态则支持单个下架和批量下架产品，点击按键都会弹层二次确认弹层进行确认，确定操作再调用对应的接口；

## 3.2 采集

1. 
采集界面Falabella草稿箱上方，tiktok下方增加temu草稿箱，点击跳转至temu平台的草稿箱界面；

1. 
认领弹层



① 增加Kwai平台，当有授权店铺时显示所授权店铺的昵称，未授权时则隐藏Kwai平台；
② 勾选采集的产品并选择需要认领到Kwai的店铺点击确认按键，弹出进度条弹层，弹层交互样式与现有的保持一致，需增加显示认领到Kwai的产品数量和草稿箱按键，跳转至Kwai平台草稿箱界面；

## 3.3 分类配对（待确认，主题配对）

说明：

| 分类配对逻辑 | 点击编辑时进行处理， 分类配对逻辑按流程图所示 |  | 分类配对弹层 | ①未选择分类时不直接点击保存按键，分类下拉框标红且下方报错提示②点击select category打开分类选择弹层进行选择分类（和编辑页交互一致）③点击下拉框回显最近选择分类(和编辑页交互一致） |  | 新变种主题对应 | 选择分类后，当选中分类有必填 销售属性时， 没有映射关系时，回显主题对应表格。 ①表格左侧为来源 主题， 每个主题为一行， 变种主题下有图片的，展示在第一行。②表格右侧为temu 选中分类返回的主题， 用下拉单选框展示， 选项内为temu返回的销售属性， 必填属性后有红色“*”区别。 （③点击save&Next step，判断待*的主题是否有选择，没有toast拦截，选择至少一个带有 * 标识的变种主题。特殊点： 当来源有一个变种主题，temu有俩个必填主题时，仅选择一个，可以通过必填校验⑤点击save，绑定映射关系。 |  | 点击save&next step | 校验是否有分类，保存配对关系并进入编辑页， |  | 点击skip | 跳过分类配对，进入编辑页，无分类 |  |
分类配对逻辑

点击编辑时进行处理， 分类配对逻辑按流程图所示

分类配对弹层

①未选择分类时不直接点击保存按键，分类下拉框标红且下方报错提示

②点击select category打开分类选择弹层进行选择分类（和编辑页交互一致）

③点击下拉框回显最近选择分类(和编辑页交互一致）

新变种主题对应

选择分类后，当选中分类有必填 销售属性时， 没有映射关系时，回显主题对应表格。 

①表格左侧为来源 主题， 每个主题为一行， 变种主题下有图片的，展示在第一行。

②表格右侧为temu 选中分类返回的主题， 用下拉单选框展示， 选项内为temu返回的销售属性， 必填属性后有红色“*”区别。 （

③点击save&Next step，判断待*的主题是否有选择，没有toast拦截，选择至少一个带有 * 标识的变种主题。特殊点： 当来源有一个变种主题，temu有俩个必填主题时，仅选择一个，可以通过必填校验

⑤点击save，绑定映射关系。

点击save&next step

校验是否有分类，保存配对关系并进入编辑页， 

点击skip

跳过分类配对，进入编辑页，无分类

认领逻辑：

| 来源产品类型 | 变种主题对应 | 变种值对应 | 单品 | 对应到Temu时， 处理为多变种。 | 配对到服装类（color,size必填时），color默认选择：multicolorsize默认选择：one size匹配到color,size非必填时默认选择size为变种主题，自定义变种值 one size。 | 变种（配对到服装类（color,size必填时），） | 配对到服装类（color,size必填时），来源1个主题， 未选color时， 自动选中color，并默认勾选color中的 multicolor或 mixedcolor，都没有则取数据库第一个变种值，默认添加自定义一变种值（default）。 未选择size时，自动选择size，并默认勾选size的one-size。无one-size时， 取第一个输入框中size来源俩个主题， 用户手动选择1:1对应，或映射关系对应。颜色变种值对应：来源和目标有对应上变种值时，对应。 没对应上时，创建自定义变种值size变种值对应：temu的size存在分组的情况，组为二级结构，二者枚举后的最小维度为一组。 不可以跨组勾选变种值，不同组会存在相同变种值。组的选择， 在进行变种值对应时。 第一个配对上的变种值的所在组进行选组。 在从该组中配对其他变种值。 当未配对上值时，按顺序勾选。 超出则丢弃。（未来会做，让用户在编辑页重新勾选变种值的功能）来源>2个变种主题时，用户必须选择俩个变种主题。  size变种值对应和 来源俩个主题处理一致。 选组， 顺位勾选， 超出丢弃color: color支持自定义变种值， 走合并逻辑。 对非size的变种主题的变种值进行合并枚举，red-xxx1-xxx2,创建自定义变种值。 |  | 变种（配对到非服装类（无必填时），） | 配对到非服装类（无必填时），用户手动选择变种主题。 选后存在俩种情况1.所有来源变种主题都有对应上 2.有变种主题未对上：1、都对上后：进行变种值匹配，未配对上时，创建自定义变种值2、有变种主题未对上：在目标最后一个变种主题进行枚举创建。 如： red-xxx1-xxx2。 |  |
来源产品类型

变种主题对应

变种值对应

单品

对应到Temu时， 处理为多变种。

配对到服装类（color,size必填时），

color默认选择：multicolor

size默认选择：one size

匹配到color,size非必填时

默认选择size为变种主题，自定义变种值 one size。

变种（配对到服装类（color,size必填时），）

配对到服装类（color,size必填时），

1. 手动选择变种主题，（认领目标的color,size都为必填）
1. 关系映射
1. 来源1个主题， 未选color时， 自动选中color，并默认勾选color中的 multicolor或 mixedcolor，都没有则取数据库第一个变种值，默认添加自定义一变种值（default）。 未选择size时，自动选择size，并默认勾选size的one-size。无one-size时， 取第一个输入框中size
1. 来源俩个主题， 用户手动选择1:1对应，或映射关系对应。
1. 颜色变种值对应：来源和目标有对应上变种值时，对应。 没对应上时，创建自定义变种值
1. size变种值对应：temu的size存在分组的情况，组为二级结构，二者枚举后的最小维度为一组。 不可以跨组勾选变种值，不同组会存在相同变种值。
- 组的选择， 在进行变种值对应时。 第一个配对上的变种值的所在组进行选组。 在从该组中配对其他变种值。 当未配对上值时，按顺序勾选。 超出则丢弃。（未来会做，让用户在编辑页重新勾选变种值的功能）
1. 来源>2个变种主题时，用户必须选择俩个变种主题。  
1. size变种值对应和 来源俩个主题处理一致。 选组， 顺位勾选， 超出丢弃
1. color: color支持自定义变种值， 走合并逻辑。 对非size的变种主题的变种值进行合并枚举，red-xxx1-xxx2,创建自定义变种值。
变种（配对到非服装类（无必填时），）

配对到非服装类（无必填时），

用户手动选择变种主题。 选后存在俩种情况1.所有来源变种主题都有对应上 2.有变种主题未对上：

1、都对上后：进行变种值匹配，未配对上时，创建自定义变种值

2、有变种主题未对上：在目标最后一个变种主题进行枚举创建。 如： red-xxx1-xxx2。 

## 3.4 草稿箱

### 3.4.1 空状态

说明：

1. 
未授权店铺时进入产品界面列表提示无数据且点击connect stores跳转至Temu店铺授权界面；

1. 
1. 
点击创建产品按键需弹出报错提示弹层，点击connect stores跳转至Temu店铺授权界面；

1. 
说明：

1. 
左侧导航：Temu Listings显示草稿箱/发布中/发布失败/在线产品四个状态，每个状态后显示对应的产品数，发布失败状态产品数量则标红显示，切换不同状态，显示对应状态下的产品信息；

1. 
1. 
查询项：
① 店铺搜索，默认展示全部店铺，下拉显示全部店铺信息，切换不同店铺可进行对应店铺的产品搜索；
② 内容搜索：支持产品标题（默认）、SKU模糊搜索（sku模糊搜索搜索 父sku+sku）；

1. 
1. 
创建产品：右上角显示创建产品按键，点击后新开界面进行产品创建；

1. 
1. 
批量操作
① 草稿箱/发布失败界面列表上方显示批量发布和批量操作按键，批量操作下拉按键鼠标移入hover显示删除按键，发布中不显示批量操作；批量操作包括（供货价，库存，删除）
② 当未勾选产品时，全部按键都置灰显示，直接点击按键界面toast报错提示；Select at least one product，勾选产品后按键都变为蓝色；
③ 列表单个&批量发布逻辑验证：先验证发布产品店铺是否授权过期，再验分类是否为空，成功通过校验后，然后界面展示已提交发布文案提示，状态流转至发布中界面，再进行其余必填项的校验，若其他必填项通过验证则产品成功发布到在线审核中状态，否则发布失败；发布失败重新发布回到发布中状态，进行其他必填项的校验，点击单个或批量发布界面都展示已提交发布的文案提示。

1. 
- 
点击发布按键后弹出对应的执行结果弹层，统计选择产品总数、成功和失败的数量，成功进入发布中的产品成功栏先文案提示；

- 
- 
店铺授权过期报错时，显示店铺名称，且弹层内增加重新授权的按键，点击【Reconnect】跳转至授权界面；

④ 单个&批量删除：需进行二次确认，点击删除按键弹出执行结果弹层，Total显示所选择的产品总数量，在区别成功和失败的店铺，显示操作的店铺的昵称，分别展示不同店铺的操作数量；


5.列表字段

- 
| 字段 | 样式 | 全局 | 除发布中状态的列表第一列不显示复选框，其余三个状态都需显示，第二列则显示图片（产品的第一个产品图），鼠标移入可放大查看图片，采集认领的产品图片下方显示链接icon，手动创建则不显示 | Suppliers | 显示链接icon的产品点击按键下拉显示Suppliers来源字段，显示产品来源的平台信息，平台信息显示蓝色，点击跳转至前台的产品详情页产品 | Product Title | 产品名称，列表固定宽度，超过标题内容则...显示，标题下方灰色字体显示店铺名称 | Variants | 多变种产品显示下拉按键和变种数量，点击可下拉展开查看变种信息，需显示变种的封面图，变种主题灰色字体显示，还需展示变种主题、变种值，sku、价格（需显示币种符号）、每个变种的库存 | SKU | 未填写时显示-，填写后正常显示，在变种维度展示 | Supplier Price | 产品价格，支持排序操作，列表需显示对应站点的币种，多变种展示最低和最高的价格范围，展开多变种时可查看具体每个变种的价格 | Market Price | 产品价格，支持排序操作，列表需显示对应站点的币种，多变种展示最低和最高的价格范围，展开多变种时可查看具体每个变种的价格 | Quantity | 产品库存，支持排序操作，单品则显示库存，多变种时展示汇总的库 | Created/Updated | 列表默认按created创建时间倒序排列，最新的时间排在最上面，时间格式：dd/mm/yy 00:00 | Actions | 操作，支持编辑和更多操作，鼠标移入more时下拉展示单个发布和删除操作，效果查看上方描述的批量操作处 |
字段

样式

全局

除发布中状态的列表第一列不显示复选框，其余三个状态都需显示，第二列则显示图片（产品的第一个产品图），鼠标移入可放大查看图片，采集认领的产品图片下方显示链接icon，手动创建则不显示

Suppliers

显示链接icon的产品点击按键下拉显示Suppliers来源字段，显示产品来源的平台信息，平台信息显示蓝色，点击跳转至前台的产品详情页产品

Product Title

产品名称，列表固定宽度，超过标题内容则...显示，标题下方灰色字体显示店铺名称

Variants

多变种产品显示下拉按键和变种数量，点击可下拉展开查看变种信息，需显示变种的封面图，变种主题灰色字体显示，还需展示变种主题、变种值，sku、价格（需显示币种符号）、每个变种的库存

SKU

未填写时显示-，填写后正常显示，在变种维度展示

Supplier Price

产品价格，支持排序操作，列表需显示对应站点的币种，多变种展示最低和最高的价格范围，展开多变种时可查看具体每个变种的价格

Market Price

产品价格，支持排序操作，列表需显示对应站点的币种，多变种展示最低和最高的价格范围，展开多变种时可查看具体每个变种的价格

Quantity

产品库存，支持排序操作，单品则显示库存，多变种时展示汇总的库

Created/Updated

列表默认按created创建时间倒序排列，最新的时间排在最上面，时间格式：dd/mm/yy 00:00

Actions

操作，支持编辑和更多操作，鼠标移入more时下拉展示单个发布和删除操作，效果查看上方描述的批量操作处

- 
- 
1. 
翻页：产品界面全局统一，Total 汇总列表全部产品数量，支持正常翻页，页数切换默认显示50/page，下拉显示支持（20/50/100/300）；

1. 
1. 
排序：供货价、库存、折扣价、创建时间、更新时间（默认倒序）；

1. 
### 3.5 发布中


说明：

1. 
此状态为发布产品的中间流转过程，若无操作时界面无数据展示，查询项/翻页操作/界面右上角显示创建产品按键都与与草稿箱保持一致，界面列表无复选框勾选和操作栏无动作，若有产品流转到发布中会有相关的产品信息展示；

1. 
### 3.6 发布失败


说明：

1. 
界面整体功能和交互都与草稿箱界面保持一致，产品标题下面展示对应的报错提示，重新编辑发布再走发布流程，平台报错需显示标识[temu]；

1. 
1. 报错文案用
## 3.6 刊登创建页：

### 3.6.1 创建页（空状态）

说明：

| 结构 |  | 基本信息 | 店铺标题分类父SKU商标品牌来源链接 | 描述信息 | 描述五点描述视频描述细节图片 | 物流信息 | 承诺发货时长物流模板发货方式 |
结构

基本信息

店铺

标题

分类

父SKU

商标品牌

来源链接

描述信息

描述

五点描述

视频描述

细节图片

物流信息

承诺发货时长

物流模板

发货方式

### 3.6.2 创建页（全展示）

### 3.6.3.1 基本信息

说明：

| 店铺(必填) | ①下拉框内文案提示（Select a Store），点击下拉列表展示所有授权的店铺昵称，为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；② 未选择店铺无法进行分类选择，点击选择分类和分类下拉框需报错提示：Select a Store；
③ 切换店铺，若同站点店铺不清空信息，不同站点的店铺则直接清空， 更换店铺是，二次确认弹层。 |  | 产品标题|（必填） | ① 必填，显示必填符号，限制1-500个字符，输入框后方提示输入的字符数0/500，限制当手动输入超出字符不可在进行输入，为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；
② 采集搬家的产品标题超出限制，输入框标红下方显示报错提示：The filed must be between 1-500 characters；③不支持中文字符， 不支持的符合包括：~ ! * $ ? _ ~ { } # < > | * ; ^ ¬ ¦
    ASCII不支持type1符号如： ®, ©, ™,④文案回显：为空时，灰色文案回显在输入框中： [Product brand] + [Product details] + [Application range] + [Product type] + [Main features/functions/advantages]
③ AI标题：同shopee |  | 产品分类（必填） | 必填，显示必填符号，从接口分类信息，分类下拉框内显示输入文案提示Select a Category，为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field； |  | select category | ①点击Select Category弹出选择分类弹层，全层搜索和单个层级搜索交互样式同shopee； |  | 下拉选择 | ①点击分类下拉框，下拉列表内展示最近使用分类，取所选店铺下最近使用过的20条分类数据，新增分类数据会覆盖旧分类展示最新的数据，重复使用的分类需排除，效果同shopee；② 分类信息在下拉列表内展示全层级的数据，若层级的字符超长，中间层级超出字符数...展示，末级分类需具体展示，鼠标移入支持预览；③tab支持选择推荐分类, 点击 get category调用接口，传标题。 报错文案回显在按钮上方。 按钮下方回显解释文案：获取推荐分类需要先填写标题、描述、和图片后 |  | SPU（Parent SKU） | 非必填， 不支持中文字符，字符限制≤22。店铺维度唯一性校验。唯一性包括SPU和SKU |  | 商标 （trademark） | ①必填，和店铺强关联，下拉展示该店铺下的商标和品牌，二级结构，商标为一级，品牌为二级。②选择后， 无数据时，展示对应无数据文案③点击右侧同步按钮，调用接口同步选中店铺下的商标④未选择店铺时点击同步按钮，toast提示请先选择店铺 |  | 来源链接 | ① 输入对应的URL ，visit按键变为蓝色，点击支持跳转到对应的界面；
② 需验证地址有效性，当输入无效的地址格式，输入框变红下方报错提示；
③ 认领采集的产品直接回显来源地址 |  |
店铺(必填)

①下拉框内文案提示（Select a Store），点击下拉列表展示所有授权的店铺昵称，为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；

② 未选择店铺无法进行分类选择，点击选择分类和分类下拉框需报错提示：Select a Store；
③ 切换店铺，若同站点店铺不清空信息，不同站点的店铺则直接清空， 更换店铺是，二次确认弹层。

产品标题|（必填）

① 必填，显示必填符号，限制1-500个字符，输入框后方提示输入的字符数0/500，限制当手动输入超出字符不可在进行输入，为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；
② 采集搬家的产品标题超出限制，输入框标红下方显示报错提示：The filed must be between 1-500 characters；

③不支持中文字符， 不支持的符合包括：~ ! * $ ? _ ~ { } # < > | * ; ^ ¬ ¦
    ASCII不支持type1符号如： ®, ©, ™,

④文案回显：为空时，灰色文案回显在输入框中： [Product brand] + [Product details] + [Application range] + [Product type] + [Main features/functions/advantages]
③ AI标题：同shopee

产品分类（必填）

必填，显示必填符号，从接口分类信息，分类下拉框内显示输入文案提示Select a Category，为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；

select category

①点击Select Category弹出选择分类弹层，全层搜索和单个层级搜索交互样式同shopee；

下拉选择

①点击分类下拉框，下拉列表内展示最近使用分类，取所选店铺下最近使用过的20条分类数据，新增分类数据会覆盖旧分类展示最新的数据，重复使用的分类需排除，效果同shopee；

② 分类信息在下拉列表内展示全层级的数据，若层级的字符超长，中间层级超出字符数...展示，末级分类需具体展示，鼠标移入支持预览；

③tab支持选择推荐分类, 点击 get category调用接口，传标题。 报错文案回显在按钮上方。 按钮下方回显解释文案：获取推荐分类需要先填写标题、描述、和图片后

SPU（Parent SKU）

非必填， 不支持中文字符，字符限制≤22。店铺维度唯一性校验。唯一性包括SPU和SKU

商标 （trademark）

①必填，和店铺强关联，下拉展示该店铺下的商标和品牌，二级结构，商标为一级，品牌为二级。

②选择后， 无数据时，展示对应无数据文案

③点击右侧同步按钮，调用接口同步选中店铺下的商标

④未选择店铺时点击同步按钮，toast提示请先选择店铺

来源链接

① 输入对应的URL ，visit按键变为蓝色，点击支持跳转到对应的界面；
② 需验证地址有效性，当输入无效的地址格式，输入框变红下方报错提示；
③ 认领采集的产品直接回显来源地址

### 3.6.3.2 描述信息

| 描述 | ① 非必填，支持文本框输入，输入框限制用户字符1~2000。 输入框后方提示输入的字符数0/2000，限制当手动输入超出字符不可在进行输入；
② 采集搬家的描述超出限制，输入框标红下方显示报错提示：The filed must be between 1-2000 characters。
③ 输入框默认高度300，超长字符时出现滚动条；④ 不支持中文字符
④ AI生存描述：同其他平台 |  | 五点描述 | ① 非必填，支持文本框输入，输入框限制用户字符1~200。 输入框后方提示输入的字符数0/200，限制当手动输入超出字符不可在进行输入；
② 采集搬家的描述超出限制，输入框标红下方显示报错提示：The filed must be between 1-200 characters③默认展示一个输入框， 点击蓝色添加按钮，在输入框下方增加一个空的五点描述输入框，最多支持添加5个，达到5个时， 添加按钮隐藏。 每个输入框后一个删除icon，点击移除。支持全部移除。 新添加的输入框默认在输入框排序的最下方。③ 不支持中文字符
④ AI生存描述：同其他平台 |  | 描述细节视频 | ①非必填，仅支持上传一个视频，视频限制： 大小低于30M， 格式支持：wmv, avi, 3gp, mov, mp4, flv、rmvb, mkv, m4v, x-flv, WMV, AVI, 3GP, MOV, MP4, FLV, RMVB, MKV, M4V, X-FLV②右侧显示视频要求，Duration: ≤180sAspect Ratio: 1:1, 4:3, 16:9Resolution: ≥720Psize ≤ 30MB③添加视频成功后，添加icon转为 有视频状态icon， hover浮现支持的操作，包括播放和删除。 |  | 描述细节图片 | ①. 产品维度上传图片，非必传。最多上传50张图片，上传的图片仅支持JPG\JPEG\PNG，图片上限为3M，像素在≥480。
②. 批量编辑、导出、裁剪与shopee当前功能一致。 |  |
描述

① 非必填，支持文本框输入，输入框限制用户字符1~2000。 输入框后方提示输入的字符数0/2000，限制当手动输入超出字符不可在进行输入；
② 采集搬家的描述超出限制，输入框标红下方显示报错提示：The filed must be between 1-2000 characters。
③ 输入框默认高度300，超长字符时出现滚动条；

④ 不支持中文字符
④ AI生存描述：同其他平台

五点描述

① 非必填，支持文本框输入，输入框限制用户字符1~200。 输入框后方提示输入的字符数0/200，限制当手动输入超出字符不可在进行输入；
② 采集搬家的描述超出限制，输入框标红下方显示报错提示：The filed must be between 1-200 characters

③默认展示一个输入框， 点击蓝色添加按钮，在输入框下方增加一个空的五点描述输入框，最多支持添加5个，达到5个时， 添加按钮隐藏。 每个输入框后一个删除icon，点击移除。支持全部移除。 新添加的输入框默认在输入框排序的最下方。

③ 不支持中文字符
④ AI生存描述：同其他平台

描述细节视频

①非必填，仅支持上传一个视频，视频限制： 大小低于30M， 格式支持：wmv, avi, 3gp, mov, mp4, flv、rmvb, mkv, m4v, x-flv, WMV, AVI, 3GP, MOV, MP4, FLV, RMVB, MKV, M4V, X-FLV

②右侧显示视频要求，

Duration: ≤180s

Aspect Ratio: 1:1, 4:3, 16:9

Resolution: ≥720P

size ≤ 30MB

③添加视频成功后，添加icon转为 有视频状态icon， hover浮现支持的操作，包括播放和删除。 

描述细节图片

①. 产品维度上传图片，非必传。最多上传50张图片，上传的图片仅支持JPG\JPEG\PNG，图片上限为3M，像素在≥480。
②. 批量编辑、导出、裁剪与shopee当前功能一致。

### 3.6.3.3 属性

| 属性 | ① 该板块是与分类关联，若未选择分类时不展示，选择分类后则根据该分类获取到所有的属性信息；② 所有获取到的属性后，排列顺序Brand-其他必填属性，默认展示前5个属性，其余属性则收起显示在More Attributes按键下，点击按键后展开所有属性信息，按键则文案变为Less Attributes收起的效果；③属性数据来源于：bg.local.goods.template.get，接口返回的组件包括
④属性 |  | 重点关注类型 | ①下拉单选，多选②下拉输入框多个，可删除。前端校验百分比之和为100%。否则报错③但单位输入框，单位下拉 |  |
属性

① 该板块是与分类关联，若未选择分类时不展示，选择分类后则根据该分类获取到所有的属性信息；

② 所有获取到的属性后，排列顺序Brand-其他必填属性，默认展示前5个属性，其余属性则收起显示在More Attributes按键下，点击按键后展开所有属性信息，按键则文案变为Less Attributes收起的效果；

③属性数据来源于：bg.local.goods.template.get，接口返回的组件包括
④属性

重点关注类型

①下拉单选，多选

②下拉输入框多个，可删除。前端校验百分比之和为100%。否则报错

③但单位输入框，单位下拉

### 3.6.3.4 销售信息

说明：

| sale information | ①Temu不支持单品， 仅支持多变种。 该卡片默认隐藏，当选择分类后回显。销售属性分为俩种类型，服装类color和size必传， size不支持自定义变种值。 当为其他分类类型时，支持选择temu提供的变种主题，并支持添加自定义变种值。根据分类回显不同类型的变种主题选择模式。 
定义有俩种：1、服装类2、其他类②temu最多支持俩个变种主题 |  | 服装类- 变种主题管理 | ①变种主题含有color和size两种。对于服装类分类，俩个主题都为必填。 
②针对color主题卡片：③按接口返回的值，选择尺码体系（美国尺码，亚洲尺码），号的类型（均码，国际码），根据选择的值，选项展示对应的变种值。④当俩个变种主题都选择了值后，展示变种列表 |  | 其他分类- 变种主题管理 | ①变种主题都为非必填，但必须上传一个变种，可选的变种主题和对应值来源temu后台，接口无法获得（4seller之前调研结果，可能平台规则已经改版）。单独抽出color、size这俩个值进行展示，给出Upseller预设变种值，（发布时，按站点语言传，不支持传中文字符）。主题来源（分类属性接口返回userInputParentSpecList，所有分类返回一致）②点击add temu variant时，支持下拉选择其他平台支持变种主题，这些主题没有推荐的变种值。 ③当俩个任意变种主题选择值有，展示变种列表 |  | 变种列表 | 变种限制：（待验证）- Max SKUs for the US and UK: 100 |  | 变种名 | 回显选中的变种主题和变种值 |  | sku（非必填） | ① 支持批量快速生成SKU,点击显示浮层，按照生成规则父SKU-变种值1-变种值2生成；② 支持批量快速生成SKU,点击显示浮层，按照生成规则父SKU-变种值1-变种值2生成； |  | 条码（看分类必填） | 批量：同shopee交互当分类为book时，必填，自动选中isbn前端校验：UPC: 12 digits, the last digit is a check digit.EAN: 8 or 13 digits, the last digit is a check digit.ISBN (仅对书籍book分类下展示): 10 or 13 digits, for 10-digit ISBNs the last digit may be 0-9 or X（针对10位数的isbn的最后一位数必须为0~9或x）; for 13-digit ISBNs, it begins with '978' or '979'（针对13位数，必须开始为978或979）. |  | 供货价（必填） | ① 价格为必填项，需显示必填符号，限制≤8为数，≤2位小数为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；
② 不同变种支持设置不同的价格，
③ 支持批量修改成相同的价格，点击按键显示浮层：④必须小于市场价⑤hover icon问号文案解释：The Supplier Price should reflect your costs and expected profit. You'll receive sales proceeds based on the Operative Price for each product sold. The final Retail Price is not directly linked to your payment settlement. |  | 市场价 | ① 价格为非必填项，需显示必填符号，限制≤8为数，≤2位小数为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；
② 不同变种支持设置不同的价格，
③ 支持批量修改成相同的价格，点击按键显示浮层：④必须大于供货价⑤hover icon问号解释：The Market Price is the suggested retail price Temu may use as strikethrough price. Temu will validate the Market price to ensure it can reflect the accurate information to customers. Please input the Market price precisely. |  | 库存（必填） | ①输入选择： ≤6位数，正整数② 不同变种支持设置不同的库存，
③ 支持批量修改成相同的库存，点击按键显示浮层： |  | 重量（必填） | ①重量低于10,000,000,单位为g② 不同变种支持设置不同的重量，
③ 支持批量修改成相同的重量，点击按键显示浮层： |  | 尺寸（必填） | ①长宽高低于10,000,单位为cm② 不同变种支持设置不同的尺寸，
③ 支持批量修改成相同的尺寸，点击按键显示浮层： |  | 移除 | 点击移除该条变种 |  | 尺码表添加 | ①同时满足俩个条件才展示：②出现尺码表，尺码表则必填③交互： |  |
sale information

①Temu不支持单品， 仅支持多变种。 该卡片默认隐藏，当选择分类后回显。销售属性分为俩种类型，服装类color和size必传， size不支持自定义变种值。 当为其他分类类型时，支持选择temu提供的变种主题，并支持添加自定义变种值。根据分类回显不同类型的变种主题选择模式。 
定义有俩种：

1、服装类

2、其他类

②temu最多支持俩个变种主题

服装类- 变种主题管理

①变种主题含有color和size两种。对于服装类分类，俩个主题都为必填。 
②针对color主题卡片：

1. 二级卡片：选择平台提供的预设颜色，平台的预设颜色有色系概念，接口会返回所有支持颜色，以及所属色系。 该二级卡片，展示所有色系以及旗下所有颜色。 
1. 二级卡片的左侧为下拉切换按钮，点击切换到对应色系，展示对应色系下的颜色在右侧。 用户勾选颜色后，在切换按钮右侧进行计数。切换选择时，保留之前勾选的选项。 
1. 自定义变种值按钮， 点击展示浮层添加自定义颜色名称，名称不可以和平台提供的卡片一致，进行多语言校验，不符合时toast提示，不可创建平台存在的自定义变种值。创建成功后，在按钮上方回显新建的变种值，并默认勾选
③按接口返回的值，选择尺码体系（美国尺码，亚洲尺码），号的类型（均码，国际码），根据选择的值，选项展示对应的变种值。

④当俩个变种主题都选择了值后，展示变种列表

其他分类- 变种主题管理

①变种主题都为非必填，但必须上传一个变种，可选的变种主题和对应值来源temu后台，接口无法获得（4seller之前调研结果，可能平台规则已经改版）。单独抽出color、size这俩个值进行展示，给出Upseller预设变种值，（发布时，按站点语言传，不支持传中文字符）。主题来源（分类属性接口返回userInputParentSpecList，所有分类返回一致）

②点击add temu variant时，支持下拉选择其他平台支持变种主题，这些主题没有推荐的变种值。 

③当俩个任意变种主题选择值有，展示变种列表

变种列表

变种限制：（待验证）

- Max SKUs for the US and UK: 100

变种名

回显选中的变种主题和变种值

sku（非必填）

① 支持批量快速生成SKU,点击显示浮层，按照生成规则父SKU-变种值1-变种值2生成；

② 支持批量快速生成SKU,点击显示浮层，按照生成规则父SKU-变种值1-变种值2生成；

条码（看分类必填）

批量：同shopee交互

当分类为book时，必填，自动选中isbn

前端校验：

- 
UPC: 12 digits, the last digit is a check digit.

- 
- 
EAN: 8 or 13 digits, the last digit is a check digit.

- 
- 
ISBN (仅对书籍book分类下展示): 10 or 13 digits, for 10-digit ISBNs the last digit may be 0-9 or X（针对10位数的isbn的最后一位数必须为0~9或x）; for 13-digit ISBNs, it begins with '978' or '979'（针对13位数，必须开始为978或979）.

- 
供货价（必填）

① 价格为必填项，需显示必填符号，限制≤8为数，≤2位小数为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；
② 不同变种支持设置不同的价格，
③ 支持批量修改成相同的价格，点击按键显示浮层：

④必须小于市场价

⑤hover icon问号文案解释：The Supplier Price should reflect your costs and expected profit. You'll receive sales proceeds based on the Operative Price for each product sold. The final Retail Price is not directly linked to your payment settlement.

市场价

① 价格为非必填项，需显示必填符号，限制≤8为数，≤2位小数为空时点击保存或发布按键，下拉框标红下方报错提示：Missing required field；
② 不同变种支持设置不同的价格，
③ 支持批量修改成相同的价格，点击按键显示浮层：

④必须大于供货价

⑤hover icon问号解释：The Market Price is the suggested retail price Temu may use as strikethrough price. Temu will validate the Market price to ensure it can reflect the accurate information to customers. Please input the Market price precisely.

库存（必填）

①输入选择： ≤6位数，正整数

② 不同变种支持设置不同的库存，
③ 支持批量修改成相同的库存，点击按键显示浮层：

重量（必填）

①重量低于10,000,000,单位为g

② 不同变种支持设置不同的重量，
③ 支持批量修改成相同的重量，点击按键显示浮层：

尺寸（必填）

①长宽高低于10,000,单位为cm

② 不同变种支持设置不同的尺寸，
③ 支持批量修改成相同的尺寸，点击按键显示浮层：

移除

点击移除该条变种

尺码表添加

①同时满足俩个条件才展示：

1. 判断接口是否返回尺码数据，有尺码数据时。 没有时隐藏不展示。 
1. 尺码表中数据和 变种主题中的size强关联。当选择了color和size值后，出现变种列表，尺码表字段才会展示
②出现尺码表，尺码表则必填

③交互：

- 点击添加尺码表按钮，打开尺码表弹层
- 成功添加后，交互不变
### 3.6.3.4.1 销售信息(尺码表)

| 尺码表添加弹层 |  |  | size classification(尺码分类) | ① 根据接口字段class id和class name，存在返回多个值的情况。 不同的值，对应不同的尺码体系模式， 二者只能选择其一。 ② 该字段仅在出现多个class id, class name时出现。 出现后， 下拉框默认选择第一个class name。③ 切换classification时，下方product measurement和 body measurement重新加载对应数据， 过往填写信息清空。 二次确认，弹层。 选择确认更改后，重新加载数据。 |  | Product Measurements | ①该字段可以分为俩个部分：1、表头复选管理 2、可编辑列表②表头复现管理值来源接口：bg.local.goods.template.get③重点关注字段：elementId：属性idnecessary：是否必填type：为“1”时属于 product measurement，为“2”时属于body measurementvalue：属性名， ④表头复选管理：⑤可编辑列表：用于填写产品各维度的尺寸信息⑥当借口未返回 type = 1的element时，隐藏product measurements相关字段⑦product measurement右侧问号icon，hover回显文案：(The corresponding length of each part of the product) |  | Body Measurements | ①该字段可以分为俩个部分：1、表头复选管理 2、可编辑列表②表头复现管理值来源接口：bg.local.goods.template.get③重点关注字段：elementId：属性idnecessary：是否必填type：为“1”时属于 product measurement，为“2”时属于body measurementvalue：属性名， ④表头复选管理：⑤可编辑列表：用于产品适配用户身体各部位的尺寸区间信息。⑥当借口未返回 type = 1的element时，隐藏product measurements相关字段⑦product measurement右侧问号icon，hover回显文案：Body measurement parameters applicable to the product) |  |
尺码表添加弹层

size classification(尺码分类)

① 根据接口字段class id和class name，存在返回多个值的情况。 不同的值，对应不同的尺码体系模式， 二者只能选择其一。 

② 该字段仅在出现多个class id, class name时出现。 出现后， 下拉框默认选择第一个class name。

③ 切换classification时，下方product measurement和 body measurement重新加载对应数据， 过往填写信息清空。 二次确认，弹层。 选择确认更改后，重新加载数据。 

Product Measurements

①该字段可以分为俩个部分：1、表头复选管理 2、可编辑列表

②表头复现管理值来源接口：bg.local.goods.template.get

③重点关注字段：

elementId：属性id

necessary：是否必填

type：为“1”时属于 product measurement，为“2”时属于body measurement

value：属性名， 

④表头复选管理：

1. 用复选框形式展示所有type= 1的element, 取 value的值回显。 后端测试是否返回多语言， 不返回需要进行翻译。 翻译仅对中文用户进行翻译。为 value (中文翻译)
1. element的necessary返回为true时， 复选框为勾选置灰状态。业务意思是，该element必填，不可以取消勾选
1. 增加或取消勾选时，product mesurement的列表的表头的同时进行增加或减少
⑤可编辑列表：用于填写产品各维度的尺寸信息

1. Size：取在编辑页选中的 size下的变种值
1. MX Size：取bg.local.goods.template.get接口中的localcodeName。该字段名为 localcodeName的值+ size。 如 返回MX，展示MX Size， 返回BR, 展示 BR size。 该字段用于进行当地的size定义。 输入框传字符串， 限制50个字符（需要开发测试验证）
1. element对应的输入框：上方表头复现管理，展示勾选的字段。该字段需要翻译，翻译逻辑和上方一致。输入框单位为cm，仅支持5位数正整数。所有输入框必填，
1. 格式不符合，必填验证，都在输入框下方回显红色报错文案，在点击保存时校验。
⑥当借口未返回 type = 1的element时，隐藏product measurements相关字段

⑦product measurement右侧问号icon，hover回显文案：(The corresponding length of each part of the product)

Body Measurements

①该字段可以分为俩个部分：1、表头复选管理 2、可编辑列表

②表头复现管理值来源接口：bg.local.goods.template.get

③重点关注字段：

elementId：属性id

necessary：是否必填

type：为“1”时属于 product measurement，为“2”时属于body measurement

value：属性名， 

④表头复选管理：

1. 用复选框形式展示所有type= 2的element, 取 value的值回显。 后端测试是否返回多语言， 不返回需要进行翻译。 翻译仅对中文用户进行翻译。为 value (中文翻译)
1. element的necessary返回为true时， 复选框为勾选置灰状态。业务意思是，该element必填，不可以取消勾选
1. 增加或取消勾选时，product mesurement的列表的表头的同时进行增加或减少
⑤可编辑列表：用于产品适配用户身体各部位的尺寸区间信息。

1. Size：取在编辑页选中的 size下的变种值
1. element对应的输入框：上方表头复现管理，展示勾选的字段。该字段需要翻译，翻译逻辑和上方一致。输入框单位为cm，仅支持5位数正整数。所有输入框必填。校验min必须小于max
1. 格式不符合，必填验证，都在输入框下方回显红色报错文案，在点击保存时校验。
⑥当借口未返回 type = 1的element时，隐藏product measurements相关字段

⑦product measurement右侧问号icon，hover回显文案：Body measurement parameters applicable to the product)

### 3.6.3.5 媒体信息

| 媒体管理 | 不展示，仅在选择完变种主题后和变种列表一起展示 |  | 变种图片 | 必传3张， 在勾选变种后展示回显。必填变种主题全部选完后回显， 无必填变种主题时，任选一个变种值后展示。 |  | 视频 | ①非必传，通过分类规则接口判断是否支持填写②下拉单选，true代表允许用户到付， false代表 not allow。 默认选Not Allow. |  |
媒体管理

不展示，仅在选择完变种主题后和变种列表一起展示

变种图片

必传3张， 在勾选变种后展示回显。

必填变种主题全部选完后回显， 

无必填变种主题时，任选一个变种值后展示。 

视频

①非必传，通过分类规则接口判断是否支持填写

②下拉单选，true代表允许用户到付， false代表 not allow。 默认选Not Allow.

### 3.6.3.6 物流信息

| 承诺发货时间 | 必传，单选项，默认勾选2天。 |  | Tax code(商品税码) | 下拉框交互， 选项取接口（分类维度）中的商品税码。 回显格式为 itemTaxCode(itemTaxCodeDesc)的形式展示。 isSuggest字段存下，但是不展示。 点击下拉框右侧同步按钮，进行同步。 |  | shipping template运费模版 | 由用户在平台创建， 通过接口bg.freight.template.list.query获取用户设置的运费模版。 用户点击刷新键进行同步。 下拉展示对应模版名称。 必填， 默认勾选第一个模版。 |  | 物流方式 | 必传，单选项，默认勾选 卖家发货 |  |
承诺发货时间

必传，单选项，默认勾选2天。

Tax code(商品税码)

下拉框交互， 选项取接口（分类维度）中的商品税码。 回显格式为 itemTaxCode(itemTaxCodeDesc)的形式展示。 isSuggest字段存下，但是不展示。 点击下拉框右侧同步按钮，进行同步。

shipping template运费模版

由用户在平台创建， 通过接口bg.freight.template.list.query获取用户设置的运费模版。 用户点击刷新键进行同步。 下拉展示对应模版名称。 必填， 默认勾选第一个模版。

物流方式

必传，单选项，默认勾选 卖家发货

说明：

| 结构 |  | 基本信息 | 店铺标题分类描述来源链接 | 媒体信息 | 图片视频 | 销售信息 | 单品条码SKU价格库存（多仓） | 物流信息 | 包裹重量 |
结构

基本信息

店铺

标题

分类

描述

来源链接

媒体信息

图片

视频

销售信息

单品

条码

SKU

价格

库存（多仓）

物流信息

包裹重量

### 3.6.3.7 产品认证信息（本期做部分）

说明：

| guide File（说明书） | ①字段来源接口：bg.local.goods.compliance.extra.template.get②判断接口是否返回guideFileRequirement，通过isRequired判断是否必填。 ③选择分类后展示该字段。仅支持上次一个PDF文件， 限制：pdf，限制1张，15MB④ |  | country/region of origin（本期不做） |  |  | UL_csa_etl（本期不做） |  |  | Actual Phote（本期不做） |  |  |
guide File（说明书）

①字段来源接口：bg.local.goods.compliance.extra.template.get

②判断接口是否返回guideFileRequirement，通过isRequired判断是否必填。 

③选择分类后展示该字段。

仅支持上次一个PDF文件， 限制：pdf，限制1张，15MB

④

country/region of origin（本期不做）

UL_csa_etl（本期不做）

Actual Phote（本期不做）

全部页

## 3.7 更新

| 字段 |  |  | 店铺 | 不支持 |  | 描述（描述、五点、图片、视频） | 支持 |  | 分类 | 不支持 |  | 属性 | 支持 |  | 销售属性（变种更改，添加，删除） | 不支持 |  | 变种信息（供货价、售价、库存，sku） | 不支持（需要走特殊接口）这四个字段置灰。其他字段支持 |  | 父sku | 不支持 |  | size chart | 支持 |  | 媒体文件（图片、视频支持） | 支持 |  |
字段

店铺

不支持

描述（描述、五点、图片、视频）

支持

分类

不支持

属性

支持

销售属性（变种更改，添加，删除）

不支持

变种信息（供货价、售价、库存，sku）

不支持（需要走特殊接口）这四个字段置灰。其他字段支持

父sku 

不支持

size chart

支持

媒体文件（图片、视频支持）

支持

## 3.8 复制

选择同平台店铺后， 

同站点，跨店铺 对产品id、变种id（skuid）、创建时间、更新时间、商标品牌、运费模版、自定义变种值id、文件id清空（保留URL链接）。 

同店铺 对 产品id、变种id（skuid）、创建时间、更新时间、自定义变种值id 清空

跨站点 产品id、变种id（skuid）、创建时间、更新时间、自定义变种值id、商标品牌、运费模版， 分类 （原分类记录来源）、文件id清空（保留URL链接）清空

刊登字段整理：

| GoodsTrademark | type | 产品品牌，商标 |  | TrademarkId |  | 商标ID | 来源接口：bg.local.goods.brand.trademark.get | BrandId |  | 品牌ID | 来源接口：bg.local.goods.brand.trademark.get | goodsDesc |  | 产品描述 string 限制2000字符 |  | bulletPoints |  | 五点描述， |  | GoodBasic* |  |  |  | catid* |  | 分类ID | 来源接口: bg.local.goods.cats.get | outGoodsSn |  | 父SKU 限制40个字符，同店铺不得重复开头结尾不能有空格 |  | importDesignation（不存） |  |  |  | goodsName* |  | 标题：限制字符1~500 |  | goodsGallery |  | 媒体文件图像 URI 的最大数量为 49 个；视频 URI 的最大数量为 1 个；按照图像在 Temu 上应出现的顺序排列图像 URI。视频将显示在图库的顶部。 |  | detailVideo |  | 详细视频 |  | vid |  | id |  | videoUrl |  | 视频URL链接 |  | carouselVideo |  | 轮播图视频 |  | vid |  | id |  | videoUrl |  | 视频URL链接 |  | detailImage |  | 图片URl |  | goodsVehiclePropertyRelation（list）汽配相关本期不做 |  |  |  | goodsProperty*（属性） |  |  |  | vid |  | 产品属性id |  | valueUnitId |  | 产品属性值I |  | templatePid |  | 父级属性ID |  | numberInputValue |  |  |  | value |  |  |  | refpid |  | 关联的attribute id |  | certificationInfo |  | 存疑，什么时候需要传 |  | certificateInfo |  |  |  | certType* |  | 要求传Integer需要确认，有哪些可传值 |  | certFiles |  |  |  | fileName* |  | 文件名，200字符限制 |  | fileUrl* |  | url链接 |  | authcode |  |  |  | skip |  |  |  | inspectReportFiles |  | 调查报告， 最多上传6个 |  | fileName* |  | 文件名，200字符限制 |  | fileUrl* |  | url链接 |  | extraTemplate |  |  | 来源接口：bg.local.goods.compliance.extra.template.get | goodsOriginInfo |  | 上传原产地的字段 |  | agreeDefaultOriginRegion |  | BOOLEAN 选择true则 根据卖家信息自动认证，取产品制造商地址false则手动上传 |  | originRegion2 |  | originRegion1为中国时，需要传省份 |  | originRegion1 |  | 传国家名 |  | guideFileInfo |  | 上传说明书 |  | lang2GuideFileUrl |  | MAP |  | $key |  | 传语言 |  | $value |  | 传URL |  | goodsServicePromise |  | 物流信息 |  | shipmentLimitDay |  | 承诺发货日期，支持传俩个值1,2。代表1天，2天 |  | costTemplateId |  | 运费模版id | 来源接口：bg.freight.template.list.query | fulfillmentType |  | integer 当前仅支持 1， 自发货 |  | skuList |  |  |  | images* | string[] | Sku图片 |  | quantity* | long | 库存 |  | externalProductType | integer | 条码类型：1=EAN 2=UPC 3=ISBN |  | externalProductId | string | 条码 |  | length* | STRING | 1~10000 |  | width* | string | 1~10000 |  | height* | string | 1~10000 |  | volumeUnit* | STRING | cm |  | weight* | STRING | 1~10000000 |  | weightUnit* | string | g |  | outSKUSn | string | 变种SKU |  | specIdList* | long[] | 规格id |  | price |  |  |  | listPriceType | INTEGER | 传1代表无市场价传0或不传代表必传市场价 |  | listPrice |  | 市场价，市场价必须高于供货价 |  | amount | string | 价格 |  | currency | string | 货币单位 |  | basePrice |  | 供货价 |  | amount | string | 价格 |  | currency | string | 货币单位 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
GoodsTrademark

type

产品品牌，商标

 TrademarkId

商标ID

来源接口：bg.local.goods.brand.trademark.get

BrandId

品牌ID

来源接口：bg.local.goods.brand.trademark.get

goodsDesc

产品描述 string 限制2000字符

bulletPoints

五点描述，

GoodBasic*

catid*

分类ID

来源接口: bg.local.goods.cats.get

outGoodsSn

父SKU 限制40个字符，

同店铺不得重复

开头结尾不能有空格

importDesignation（不存）

goodsName*

标题：限制字符1~500

goodsGallery

媒体文件

图像 URI 的最大数量为 49 个；视频 URI 的最大数量为 1 个；按照图像在 Temu 上应出现的顺序排列图像 URI。视频将显示在图库的顶部。

detailVideo

详细视频

vid

