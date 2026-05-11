| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 | 张启敏、杨兴兴 |  | 新建需求 | 2025-10-28 |  |  |  |  |  |  |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武

张启敏、杨兴兴

新建需求

2025-10-28

# 一、项目背景

## 背景介绍

此处简要说明为什么要做这个项目（功能）以及通过这个项目要达到什么样的目的。

例如：解决用户xx问题，提升xx操作效率；平台xx政策变化，需要更新xx功能满足用户正常使用

Alibaba期望能够与我们合作，支持让卖家将Alibaba上"代发货"的产品，批量导入或采集到UpSeller，让卖家能够快速的采集产品，并发布到卖家的店铺。

且Alibaba也会将"墨西哥"（MX）站点"代发货"的 一件代发的入口流量，优先给到UpSeller，以实现资源互换。

![VR0id3gQDoH0.png](images/VR0id3gQDoH0.png)

![Wdcmd1ieuoeh.png](images/Wdcmd1ieuoeh.png)

## 竞品调研/平台调研

此处介绍竞品类似功能或者平台商家中心功能，可以附上截图、视频等辅助说明

例如：竞品xxx已有此功能，支持查看xxx及导出xxx等

### 1、Alibaba 平台调研

参考说明文档：https://files.alicdn.com/tpsservice/764a702d41170284832eba956a5d7c61.pdf

如果商品支持 "本地代发货"的话，商品前台页，会展示"一件代发" 模块。点击"开始一件代发"，会弹出选择"铺货平台"的弹窗。（将产品采集到平台/ERP系统）；点击"铺货"就会 跳转到对应平台/ERP系统，并将对应产品采集下来。（调用Alibaba的产品接口）

![Rxg9dXW4Ro1w.png](images/Rxg9dXW4Ro1w.png)

![OKCJdZfbeoPy.png](images/OKCJdZfbeoPy.png)

### 2、店小秘 平台调研

目前店小秘的产品采集支持"阿里巴巴本土货源"（本土产品）进行采集。点击"阿里巴巴本土货源"会打开 "阿里巴巴支持一件代发"产品页面。该页面是由 "阿里巴巴"提供页面链接。店小秘的采集逻辑，还是根据插件采集的原理，对页面的产品进行采集的。

点击"产品"会跳转到对应产品的前台页面。

![Dv33dFXp7ovu.png](images/Dv33dFXp7ovu.png)

![EMyedZgyzonT.png](images/EMyedZgyzonT.png)

注：目前店小秘采集阿里巴巴国际站产品（本土一件代发）时，不需要进行店铺授权。

### 3、马帮ERP 平台调研

马帮ERP Alibaba国际站商品的采集说明：https://help.mabangerp.com/kbzx/nested/details?id=4409&resource_id=1

在马帮ERP的"Alibaba货盘中心" 点击"添加到导入列表" 或者 Alibaba商品前台页 点击"开始一件代发"->"铺货"，跳转到数据采集页，并开始采集商品

![Ue5wdDjMWoLA.png](images/Ue5wdDjMWoLA.png)

![NTU3dh5feoWL.png](images/NTU3dh5feoWL.png)

![FHOcdlHcUoqk.png](images/FHOcdlHcUoqk.png)

### 4、妙手ERP 平台调研

妙手ERP也支持对"阿里巴巴一件代发"产品（货源）进行采集到草稿箱和发布。

妙手ERP采集产品时，需要用户授权一个阿里巴巴的店铺（店铺用户角色是"Buyer"）

店铺授权

![L8gmdv668oll.png](images/L8gmdv668oll.png)

![NhRRdiMyyovd.png](images/NhRRdiMyyovd.png)

授权店铺（买家账号）之后，才能打开"阿里巴巴一件代发"产品(货源)页面，支持采集对应的产品；

![XeZUdCGVTo6r.png](images/XeZUdCGVTo6r.png)

![Hv9ZdpWJ4oZR.png](images/Hv9ZdpWJ4oZR.png)

# 二、项目概述

此处列举具体的功能点、项目价值和注意事项

## 功能概述

1. 从"Alibaba"产品页跳转到UpSeller页面（重定向采集页），调用Alibaba产品接口，采集产品；
1. 用户授权，后端需要 "暂时固定使用UpSeller账号的授权token"；
## 预期收益

1. 具体待定；
# 三、需求说明

详细说明需求的流程和内容

例如：流程图、原型图截图、字段说明表格、历史数据处理等

## 3.1、业务流程图

[画板/思维导图]

## 3.2、用户(UpSeller)授权说明

由于目前我们只是对接 Alibaba产品采集的功能，无需用到用户的"店铺授权"token。

但是调用 "产品描述"和 "库存"、"产品属性"等接口时，又需要到"token"信息。

所以，本次的授权，就先本地写死使用 "UpSeller" 的授权的 "access_token" 和"refresh_token" 等授权信息；【首次授权，需要线下手动授权，再将对应的token信息，保存到数据库里】，后续就正常走刷新token的逻辑；

1. 先线下获取授权的code。首先打开这个链接 "https://openapi-auth.alibaba.com/oauth/authorize?response_type=code&redirect_uri=https://app.upseller.com/api/shop/auth/alibaba/callback&client_id=501622"，跳转到Alibaba之后，登录UpSeller账号，并授权。确认授权后，会跳转到链接 "https://app.upseller.com/api/shop/auth/alibaba/callback?code={#code_value}"
1. 获取到code之后，调用"获取token"的接口"/auth/token/create"，获取最新的token，如下图所示：
![MyLHdhoalod2.png](images/MyLHdhoalod2.png)

1. 定时的刷新"token"信息。 调用刷新"token"的接口 "/auth/token/refresh"，定时去刷新token信息。
![ASThd3885olt.png](images/ASThd3885olt.png)

注：根据开发者的设置，"token"的有效期为1天（24小时），为保证token的有效性，每隔20小时，就要刷新一次token。

![ByjYdtuc5oGL.png](images/ByjYdtuc5oGL.png)

## 3.3、采集Alibaba国际站产品说明

功能上线后，Alibaba会在国际站相关的产品页，展示"UpSeller" 铺货的入口。用户在Alibaba商品详情页点击"铺货"后，会跳转到我们提供的重定向地址"https://app.upseller.com/products/import-list/new?autoImportId={#ID}&utm_campaign=alibaba"

其中："autoImportId" 为产品ID，"ship_to"为采集来源的站点信息。

当是通过"Alibaba"链接进入产品采集页时，自动弹出"采集Alibaba"产品采集弹出，开始采集；如下图所示：

采集成功，提示成功。

![SqfKdLVBwozV.png](images/SqfKdLVBwozV.png)

采集失败，则提示失败，并展示失败的原因；【即接口返回的错误message信息】。并支持"重新采集"，如下图所示：

![RXMCdMJTzogM.png](images/RXMCdMJTzogM.png)

将链接返回的"产品ID"，调用 Alibaba 获取产品描述和库存、产品属性的接口，获取对应产品的信息。

- 获取产品描述接口：/eco/buyer/product/description  ，接口的传参如下图：
![Gy8ndXYmioMs.png](images/Gy8ndXYmioMs.png)

- 获取产品属性接口：/eco/buyer/product/keyattributes  ，接口的传参如下图：
![UzBpdoB98o2A.png](images/UzBpdoB98o2A.png)

- 获取产品库存接口：/eco/buyer/product/inventory  ，接口的传参如下图：
![WqmNdRhCOo8p.png](images/WqmNdRhCOo8p.png)

## 4.3、主要保存产品信息字段的映射说明

【具体以开发定义的为准】

|  | UpSeller字段 | Alibaba产品详情字段 |  | 产品ID | product_id | product_id | Alibaba | 平台 | platform | - |  | 分类ID | category_id | category_id | 末级分类？ | 分类名称 | category_full_name | category |  | 标题 | name | title |  | 价格 | price | ladder_price 下的 "price" | 如有多个时，取最大值那个价格 | 来源货币 | currency | ladder_price 下的 "currency" |  | 运费 | shipping |  |  | 库存数量 | quantity | 取库存接口中的 "inventory_count" 字段；如一个SKU有多个时，则进行求和处理 |  | 描述 | description | description |  | 商品属性 | product_propertys | 取 属性接口返回的信息；取"attributes" 里的所有属性信息 |  | 变种 | variant | "skus" 里对应的变种信息 |  | 状态 | state | 产品状态：status
SKU状态："skus"下"status" |  | 包装信息 | package_info | package_size |  | 来源网址 | source_url | detail_url | 产品前台页详情地址 | 产品图片 | img_url | images |  | 主图 | preview_img_url | main_image |  | 变种产品的颜色和图片地址 | variant_color_url | "skus"下的 "image" |  |
UpSeller字段

Alibaba产品详情字段

产品ID

product_id

product_id

Alibaba

平台

platform

-

分类ID

category_id

category_id

末级分类？

分类名称

category_full_name

category

标题

name

title

价格

price

ladder_price 下的 "price"

如有多个时，取最大值那个价格

来源货币

currency

ladder_price 下的 "currency"

运费

shipping

库存数量

quantity

取库存接口中的 "inventory_count" 字段；

如一个SKU有多个时，则进行求和处理

描述

description

description

商品属性

product_propertys

取 属性接口返回的信息；取"attributes" 里的所有属性信息

变种

variant

# 四、涉及敏感数据处理

需求如涉及到产品的价格、库存的处理。需要详细说明是否存在特殊逻辑。例如价格需要进行"百分比"的处理，"库存"是可用库存还是全部库存等等。

例如：Magalu产品价格：需要做"百分比"处理。同步回来价格"除以100"，更新价格"乘以100".

暂无

# 五、参考资料

提供给开发和测试人员参考的信息

例如：测试店铺账号、API 文档地址、平台政策说明文档等

# 六、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 是 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 是 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 是 |  | 灰度测试 | 否 |  |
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

权限变更

否

店铺授权范围变更

否

撰写帮助文档

是

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

是

灰度测试

否

