对接系统：UpSeller ERP-XX三方仓

版本：V1.0

版本：V1.0

三方仓API对接SOP（内部）

# 背景

在三方仓系统对接过程中，频繁出现以下问题：

1. 字段含义与业务口径理解不一致
1. 必填字段与可选字段边界不清晰，导致接口反复报错
1. 异常场景缺乏统一处理方式，需要在沟通群内多轮确认
1. 状态流转、幂等规则等关键逻辑缺少共识，增加对接风险
上述问题容易造成双方在对接阶段投入大量重复沟通成本，延长联调周期，并在上线后带来潜在的履约异常与维护成本。

# 目标

本文档旨在提升对接效率、减少双方协作成本，帮助实现高效协作与稳定交付，确保接口交互的长期稳定性。

- 字段含义一致，避免反复确认
- 异常场景可闭环处理
# 功能清单

| 服务 | 模块 | 功能 | 责任人 | APP | 授权 | 用户授权 | 袁敏 |  | 物流 | 同步物流渠道信息 | 胡雯彬 |  | 订单（出库单） | 创建订单、取消订单、查询订单 | 胡雯彬 |  | 商品 | 创建商品、更新商品 | 袁敏 |  | 仓库 | 同步仓库 | 袁敏 |  | 库存 | 同步商品库存 | 袁敏 |  | 入库单 | 创建入库单、取消入库单、查询入库单 | 袁敏 | 后台管理 | 物流 | 同步物流渠道信息 | 胡雯彬 | webhook | 消息订阅 | 三方仓webhook对接 | 袁敏、胡雯彬 |
服务

模块

功能

责任人

APP

授权

用户授权

袁敏

物流

同步物流渠道信息

胡雯彬

订单（出库单）

创建订单、取消订单、

查询订单

胡雯彬

商品

创建商品、更新商品

袁敏

仓库

同步仓库

袁敏

库存

同步商品库存

袁敏

入库单

创建入库单、取消入库单、查询入库单

袁敏

后台管理

物流

同步物流渠道信息

胡雯彬

webhook

消息订阅

三方仓webhook对接

袁敏、胡雯彬

# 接口清单

| 模块 | 接口名称 | 优先级 | 说明 | 授权 | 获取用户授权Token | P0 | Oauth方式，可调用接口获取也可从三方仓复制Token信息保存到UpSeller ERP | 物流 | 获取物流渠道信息 | P0 | 应用场景：创建订单传参 | 订单（出库单） | 创建订单 | P0 |  |  | 取消订单 | P0 |  |  | 查询订单 | P0 |  | 商品 | 创建商品 | P0 |  |  | 更新商品 | P1 |  | 仓库 | 查询仓库信息 | P0 |  | 库存 | 查询库存信息 | P0 |  | 入库单 | 创建入库单 | P1 |  |  | 取消入库单 | P1 |  |  | 查询入库单 | P1 |  |
模块

接口名称

优先级

说明

授权

获取用户授权Token

P0

Oauth方式，可调用接口获取也可从三方仓复制Token信息保存到UpSeller ERP

物流

获取物流渠道信息

P0

应用场景：创建订单传参

订单（出库单）

创建订单

P0

取消订单

P0

查询订单

P0

商品

创建商品

P0

更新商品

P1

仓库

查询仓库信息

P0

库存

查询库存信息

P0

入库单

创建入库单

P1

取消入库单

P1

查询入库单

# 字段口径说明

## 授权

### 获取用户授权信息

响应

| 字段 | 类型 | 是否必填 | 口径说明 | accessToken | String | 是 | 用户授权token | accessKey | String | 否 | 用户授权key | appId | String | 否 | 开发者账号，三方仓平台唯一 | appSecret | String | 否 | 开发者密钥 | refreshToken | String | 否 | 刷新Token | expireIn | 时间 | 否 | 对接时注意说明字段的格式，若为日期格式，需要确认是否带时区具体的日期格式是什么，若为Long类型，则需要确认是毫秒还是秒。 | refreshExpireIn | 时间 |  | 对接时注意说明字段的格式，若为日期格式，需要确认是否带时区具体的日期格式是什么，若为Long类型，则需要确认是毫秒还是秒。 |
字段

类型

是否必填

口径说明

accessToken

String

是

用户授权token

accessKey

String

否

用户授权key

appId

String

否

开发者账号，三方仓平台唯一

appSecret

String

否

开发者密钥

refreshToken

String

否

刷新Token

expireIn

时间

否

对接时注意说明字段的格式，若为日期格式，需要确认是否带时区具体的日期格式是什么，若为Long类型，则需要确认是毫秒还是秒。

refreshExpireIn

时间

对接时注意说明字段的格式，若为日期格式，需要确认是否带时区具体的日期格式是什么，若为Long类型，则需要确认是毫秒还是秒。

## 物流

### 获取物流渠道信息

请求

| 字段 | 类型 | 是否必填 | 口径说明 | warehouseCode | String | 否 | 仓库编码 |
字段

类型

是否必填

口径说明

warehouseCode

String

否

仓库编码

响应

| 字段 | 类型 | 是否必填 | 口径说明 | id | 数值/字符串 | 否 | 创建订单物流信息传参时需要提前确认好是传物流ID还是物流CODE | code | 数值/字符串 | 否 | 创建订单物流信息传参时需要提前确认好是传物流ID还是物流CODE | name | String | 否 | 仓库名称 |
字段

类型

是否必填

口径说明

id

数值/字符串

否

创建订单物流信息传参时需要提前确认好是传物流ID还是物流CODE

code

数值/字符串

否

创建订单物流信息传参时需要提前确认好是传物流ID还是物流CODE

name

String

否

仓库名称

## 订单

### 创建订单

请求

| 字段 | 类型 | 是否必填 | 口径说明 | erpNo | Stirng | 否 | UpSeller订单号，UpSeller ERP用户唯一 | warehouseCode | String | 是 | 三方仓仓库编码 | buyerName | String | 否 | 确认字符格式和长度限制 | buyerPhone | String | 否 | 确认手机号格式 | zipCode | String | 否 | 确认邮编格式 | countryCode | String | 否 | 确认国家编码形式，例如是全称还是二字码。 | recipientProvince | String | 否 | 收件省/州,确认内容格式和限制 | recipientCity | String | 否 | 收件城市，确认内容格式和限制 | recipientArea | String | 否 | 收件区/县，确认内容格式和限制 | recipientAddress | String | 是 | 收件地址，确认内容格式和限制 | logisticsName | String | 否 | 物流信息，确认传参内容，传编码还是ID或其他形式 | trackingNo | String | 否 | 运单号，确认传参场景 | expireTime | 日期 | 否 | 确认传参字段类型，日期的格式和是否带时区。 若为Long类型，传秒还是毫秒单位 | 附件信息 | Object | 否 | 面单、发票等文件的传参形式，是请求平台接口还是使用URL作为下载地址等 | skuInfo | Object |  | 商品信息 | skuInfo.price | 数值 |  | 注意价格信息的币种和计算时的精度问题 |
字段

类型

是否必填

口径说明

erpNo

Stirng

否

UpSeller订单号，UpSeller ERP用户唯一

warehouseCode

String

是

三方仓仓库编码

buyerName

String

否

确认字符格式和长度限制

buyerPhone

String

否

确认手机号格式

zipCode

String

否

确认邮编格式

countryCode

String

否

确认国家编码形式，例如是全称还是二字码。

recipientProvince

String

否

收件省/州,确认内容格式和限制

recipientCity

String

否

收件城市，确认内容格式和限制

recipientArea

String

否

收件区/县，确认内容格式和限制

recipientAddress

String

是

收件地址，确认内容格式和限制

logisticsName

String

否

物流信息，确认传参内容，传编码还是ID或其他形式

trackingNo

String

响应

| 字段 | 类型 | 是否必填 | 口径说明 | orderId | 数值/字符串 | 否 | 三方仓订单ID |
字段

类型

是否必填

口径说明

orderId

数值/字符串

否

三方仓订单ID

### 取消订单

请求

| 字段 | 类型 | 是否必填 | 口径说明 | erpNo | 字符串 | 否 | UpSeller ERP单号 | orderId | 字符串/数值 | 否 | 三方仓订单ID |
字段

类型

是否必填

口径说明

erpNo

字符串

否

UpSeller ERP单号

orderId

字符串/数值

否

三方仓订单ID

### 查询订单

请求

| 字段 | 类型 | 是否必填 | 口径说明 | erpNo | 字符串 | 否 | UpSeller ERP单号 | orderId | 字符串/数值 | 否 | 三方仓订单ID |
字段

类型

是否必填

口径说明

erpNo

字符串

否

UpSeller ERP单号

orderId

字符串/数值

否

三方仓订单ID

响应

| 字段 | 类型 | 是否必填 | 口径说明 | orderStatus | 枚举 | 否 | 3PL订单状态，确认3PL订单状态和UpSeller订单状态映射关系 |
字段

类型

是否必填

口径说明

orderStatus

枚举

否

3PL订单状态，确认3PL订单状态和UpSeller订单状态映射关系

## 商品

### 创建商品

请求

| 字段 | 类型 | 是否必填 | 口径说明 | SKU | String | 是 | 商品SKU，用户维度全局唯一。双方共识SKU的内容和长度限制，比如：特殊字符是否支持，是否支持大小写等 | name | String | 是 | 商品名称，确认Name支持的字符信息、最大长度限制等。 | barcode | String | 否 | 商品条码，确认条码的格式限制，条码的唯一性范围 | length | 数值 | 否 | 长，确认单位和精度 | width | 数值 | 否 | 宽，确认单位和精度 | height | 数值 | 否 | 高，确认单位和精度 | weight | 数值 | 否 | 重量，确认单位和精度 | imageInfo | Object | 否 | 图片信息，确认文件格式，是base64编码还是单独接口或者是图片链接。确认图片支持的格式有哪些 | price | 数值 | 否 | 价格，确认精度和币种 | cost | 数值 | 否 | 成本，确认精度和币种 |
字段

类型

是否必填

口径说明

SKU

String

是

商品SKU，用户维度全局唯一。双方共识SKU的内容和长度限制，比如：特殊字符是否支持，是否支持大小写等

name

String

是

商品名称，确认Name支持的字符信息、最大长度限制等。

barcode

String

否

商品条码，确认条码的格式限制，条码的唯一性范围

length

数值

否

长，确认单位和精度

width

数值

否

宽，确认单位和精度

height

数值

否

高，确认单位和精度

weight

数值

否

重量，确认单位和精度

imageInfo

Object

否

图片信息，确认文件格式，是base64编码还是单独接口或者是图片链接。确认图片支持的格式有哪些

price

数值

否

价格，确认精度和币种

cost

数值

否

成本，确认精度和币种

响应

| 字段 | 类型 | 是否必填 | 口径说明 | skuNo | 字符串 | 否 | 3PL的商品唯一编码。确认返回格式，确认创建时，商品已存在响应中是否需要返回该字段。确认更新商品接口更新成功后是否需要返回此字段 |
字段

类型

是否必填

口径说明

skuNo

字符串

否

3PL的商品唯一编码。确认返回格式，确认创建时，商品已存在响应中是否需要返回该字段。确认更新商品接口更新成功后是否需要返回此字段

注意：

1. 商品必须是由 UpSeller 创建并推送成功的 SKU 所对应的商品；非 UpSeller 推送的三方仓商品，将不在 UpSeller 系统中展示。
1. 为支持用户在 UpSeller 绑定三方仓已存在的商品，双方约定：当创建商品接口返回 XX 错误码 / XXXX 错误信息（表示商品已存在于三方仓）时，UpSeller 执行静默处理，默认当前商品为 UpSeller 已推送成功的商品。
### 更新商品

请求

| 字段 | 类型 | 是否必填 | 口径说明 | SKU | String | 是 | 商品SKU，用户维度全局唯一。双方共识SKU的内容和长度限制，比如：特殊字符是否支持，是否支持大小写等 | name | String | 是 | 商品名称，确认Name支持的字符信息、最大长度限制等。 | barcode | String | 否 | 商品条码，确认条码的格式限制，条码的唯一性范围 | length | 数值 | 否 | 长，确认单位和精度 | width | 数值 | 否 | 宽，确认单位和精度 | height | 数值 | 否 | 高，确认单位和精度 | weight | 数值 | 否 | 重量，确认单位和精度 | imageInfo | Object | 否 | 图片信息，确认文件格式，是base64编码还是单独接口或者是图片链接。确认图片支持的格式有哪些 | price | 数值 | 否 | 价格，确认精度和币种 | cost | 数值 | 否 | 成本，确认精度和币种 |
字段

类型

是否必填

口径说明

SKU

String

是

商品SKU，用户维度全局唯一。双方共识SKU的内容和长度限制，比如：特殊字符是否支持，是否支持大小写等

name

String

是

商品名称，确认Name支持的字符信息、最大长度限制等。

barcode

String

否

商品条码，确认条码的格式限制，条码的唯一性范围

length

数值

否

长，确认单位和精度

width

数值

否

宽，确认单位和精度

height

数值

否

高，确认单位和精度

weight

数值

否

重量，确认单位和精度

imageInfo

Object

否

图片信息，确认文件格式，是base64编码还是单独接口或者是图片链接。确认图片支持的格式有哪些

price

数值

否

价格，确认精度和币种

cost

数值

否

成本，确认精度和币种

响应

| 字段 | 类型 | 是否必填 | 口径说明 | skuNo | 字符串 | 否 | 3PL的商品唯一编码。确认返回格式，确认创建时，商品已存在响应中是否需要返回该字段。确认更新商品接口更新成功后是否需要返回此字段 |
字段

类型

是否必填

口径说明

skuNo

字符串

否

3PL的商品唯一编码。确认返回格式，确认创建时，商品已存在响应中是否需要返回该字段。确认更新商品接口更新成功后是否需要返回此字段

## 仓库

### 查询仓库

响应

| 字段 | 类型 | 是否必填 | 口径说明 | warehouseID | 数值/字符串 | 否 | 仓库ID,三方仓用户级别唯一 | warehouseCode | 数值/字符串 | 否 | 仓库编码，三方仓用户级别唯一 | name | String | 否 | 仓库名称 | country | String | 否 | 国家，确认字段格式 | province | String | 否 | 州/省，确认字段格式 | city | String | 否 | 城市，确认字段格式 | area | String | 否 | 区/县，确认字段格式 | address | String | 否 | 地址，确认内容模板，长度边界 | zipCode | String | 否 | 邮编，确认字段格式 | status | 枚举 | 否 | 状态码，确认获取什么状态的仓库信息进行保存 |
字段

类型

是否必填

口径说明

warehouseID

数值/字符串

否

仓库ID,三方仓用户级别唯一

warehouseCode

数值/字符串

否

仓库编码，三方仓用户级别唯一

name

String

否

仓库名称

country

String

否

国家，确认字段格式

province

String

否

州/省，确认字段格式

city

String

否

城市，确认字段格式

area

String

否

区/县，确认字段格式

address

String

否

地址，确认内容模板，长度边界

zipCode

String

否

邮编，确认字段格式

status

枚举

否

状态码，确认获取什么状态的仓库信息进行保存

## 库存

### 查询库存

请求

| 字段 | 类型 | 是否必填 | 口径说明 | warehouse | 数值/字符串 | 是 | 仓库ID/编码 | skuList | 集合 | 否 | 商品集合，确认集合边界 | pageNo | 数值 | 否 | 页数，确认默认值为0还是1 | pageSize | 数值 | 否 | 每页数量，确认边界 |
字段

类型

是否必填

口径说明

warehouse

数值/字符串

是

仓库ID/编码

skuList

集合

否

商品集合，确认集合边界

pageNo

数值

否

页数，确认默认值为0还是1

pageSize

数值

否

每页数量，确认边界

响应

| 字段 | 类型 | 是否必填 | 口径说明 | sku | String | 是 | 商品SKU | totalNum | 数值 | 是 | 总库存，确认边界值 | availableNum | 数值 | 是 | 可用库存，确认边界值 | lockedNum | 数值 | 否 | 占用库存，确认边界值 | nonGoodNum | 数值 | 否 | 不良品库存，确认边界值 |
字段

类型

是否必填

口径说明

sku

String

是

商品SKU

totalNum

数值

是

总库存，确认边界值

availableNum

数值

是

可用库存，确认边界值

lockedNum

数值

否

占用库存，确认边界值

nonGoodNum

数值

否

不良品库存，确认边界值

## 入库单

### 创建入库单

请求

| 字段 | 类型 | 是否必填 | 口径说明 | erpNo | Stirng | 否 | UpSeller订单号，UpSeller ERP用户唯一 | trackingNo | String | 否 | 运单号，确认支持多个时的传参形式 | expectedTime | 时间 | 否 | 预计到货时间，确认日期格式和时区 | warehouse | Object | 是 | 仓库信息，实际值为3PL仓库编码或仓库ID | remark | String |  | 备注，确认内容编码限制和长度限制 | skuList | Object | 是 | 商品信息 | boxList.length | 箱子的长 | 否 | 箱的长，确认单位和边界 | boxList.width | 箱子的宽 | 否 | 箱的宽，确认单位和边界 | boxList.height | 箱子的高 | 否 | 箱的高，确认单位和边界 | boxList.weight | 箱子的重量 | 否 | 箱的重量，确认单位和边界 |
字段

类型

是否必填

口径说明

erpNo

Stirng

否

UpSeller订单号，UpSeller ERP用户唯一

trackingNo

String

否

运单号，确认支持多个时的传参形式

expectedTime

时间

否

预计到货时间，确认日期格式和时区

warehouse

Object

是

仓库信息，实际值为3PL仓库编码或仓库ID

remark

String

备注，确认内容编码限制和长度限制

skuList

Object

是

商品信息

boxList.length

箱子的长

否

箱的长，确认单位和边界

boxList.width

箱子的宽

否

箱的宽，确认单位和边界

boxList.height

箱子的高

否

箱的高，确认单位和边界

boxList.weight

箱子的重量

否

箱的重量，确认单位和边界

响应

| 字段 | 类型 | 是否必填 | 口径说明 | inboundNo | 数值/字符串 | 否 | 三方仓入库单号 |
字段

类型

是否必填

口径说明

inboundNo

数值/字符串

否

三方仓入库单号

### 取消入库单

请求

| 字段 | 类型 | 是否必填 | 口径说明 | erpNo | 字符串 | 否 | UpSeller ERP单号 | inboundNo | 数值/字符串 | 否 | 三方仓入库单号 |
字段

类型

是否必填

口径说明

erpNo

字符串

否

UpSeller ERP单号

inboundNo

数值/字符串

否

三方仓入库单号

### 查询入库单

请求

| 字段 | 类型 | 是否必填 | 口径说明 | erpNo | 字符串 | 否 | UpSeller ERP单号 | inboundNo | 数值/字符串 | 否 | 三方仓入库单号 |
字段

类型

是否必填

口径说明

erpNo

字符串

否

UpSeller ERP单号

inboundNo

数值/字符串

否

三方仓入库单号

响应

| 字段 | 类型 | 是否必填 | 口径说明 | receiveStatus | 枚举 | 是 | 3PL收货状态，确认3PL收货状态和UpSeller的状态映射关系 | receiveTime | 时间 | 否 | 确认时间格式，是否带时区，返回Long类型时，确认是秒级还是毫秒级 | skuList.count | 数值 | 是 | 采购数量，确认对齐双方字段口径 | skuList.receiveCount | 数值 | 是 | 收货数量，确认对齐双方字段口径 | skuList.putawayCount | 数值 | 否 | 上架数量，确认对齐双方字段口径 |
字段

类型

是否必填

口径说明

receiveStatus

枚举

是

3PL收货状态，确认3PL收货状态和UpSeller的状态映射关系

receiveTime

时间

否

确认时间格式，是否带时区，返回Long类型时，确认是秒级还是毫秒级

skuList.count

数值

是

采购数量，确认对齐双方字段口径

skuList.receiveCount

数值

是

收货数量，确认对齐双方字段口径

skuList.putawayCount

数值

否

上架数量，确认对齐双方字段口径

# 异常场景

待补充

