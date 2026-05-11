# 一、需求背景

接口调研：

| 序号 | 接口名称 | 接口说明 | 接口文档地址 | 1 | Search for fulfillment NF-e | 查询magalu fulfillment 发票 | https://developers.magalu.com/docs/apis/orders/ref/seller-v-1-get-invoices-fulfillment |  |  |  |  |
序号

接口名称

接口说明

接口文档地址

1

Search for fulfillment NF-e

查询magalu fulfillment 发票

https://developers.magalu.com/docs/apis/orders/ref/seller-v-1-get-invoices-fulfillment

# 二、 需求内容：

## 发票同步范围：

1）仅支持同步巴西 FBA 发票，暂不支持自配送（MFN）发票Amazon。

2）发票状态：仅保存CANCELED，AUTHORIZED 

3）发票类型为：保存CUSTOMER_SALE，CUSTOMER_RETURN，REMITTANCE ，SYMBOLIC_REMITTANCE，SYMBOLIC_RETURN

4）时间：每天同步导入前一天的发票数据，每天+每个类型+每个状态创建1条子任务，但是自动导入任务记录只有1条（对新开启的店铺首次同步当前自然月的发票）

5）发票类型对照表可参考下方表格

判断发票类型,type对应关系：

| Upseller | Amazon | Outbound Sale 销售发票 | CUSTOMER_SALE 客户销售 | inbound Sale return 销售退票 | CUSTOMER_RETURN 客户退货 | Remessa 暂时性出库发票 | REMITTANCE 调拨 | retorno ：暂时性入库发票 | —— | Symbolic Return（入库） ：在订单购买后的出库流程中开具。没有实际的产品移动。出于税务原因开具，用于表示产品正退回给卖家。 Sale发票 refernce key：会挂该发票 | SYMBOLIC_REMITTANCE（象征性调拨） | Symbolic Remessa(出库) 由卖家将货发往 full仓时开具出库发票 | SYMBOLIC_RETURN（象征性退货） |
Upseller

Amazon

Outbound Sale 销售发票

CUSTOMER_SALE 客户销售

inbound Sale return 销售退票

CUSTOMER_RETURN 客户退货

Remessa 暂时性出库发票

REMITTANCE 调拨

retorno ：暂时性入库发票

——

Symbolic Return（入库） ：在订单购买后的出库流程中开具。没有实际的产品移动。出于税务原因开具，用于表示产品正退回给卖家。 Sale发票 refernce key：会挂该发票

SYMBOLIC_REMITTANCE（象征性调拨）

Symbolic Remessa(出库) 由卖家将货发往 full仓时开具出库发票

SYMBOLIC_RETURN（象征性退货）

## 同步流程以及校验逻辑

[画板/思维导图]

## 获取Amazon平台注册店铺CNPJ

调用 Sellers API 的getAccount接口，使用access_token获取到 companyRegistrationNumber（CNPJ）

getAccount链接

步骤一：

1）在新用户店铺授权时增加此接口的调用，调用成功则存下来获取到 companyRegistrationNumber（CNPJ）（不影响授权）

2）调用失败或者未获取到CNPJ，则在下面打开店铺导入开关的时候，再次调用接口获取

3）历史用户（已经授权亚马逊店铺的用户）需要在上线前调用此接口批量获取对应店铺的CNPJ并保存

![doxcne5dajjD.png](images/doxcne5dajjD.png)

步骤二：

1）在导入设置弹窗中首次点击打开Amazon店铺时，先查询本地数据库中是否有此店铺CNPJ，如果没有，则再次调用getAccount接口，查询此店铺的CNPJ并回显展示在店铺名称下方（并存下来），用于对比注册店铺的CNPJ是否与此用户在UP已有的发票账号中CNPJ一致；
2）如果调用接口失败，还是没有查询到用户的CNPJ，则允许用户打开开关并保存生成导入任务，需要在步骤三的导出发票XML中解析CNPJ然后对比，确定文件下载成功/失败

3）后期如果关闭再次打开时，可以直接查询本地数据库中的此店铺的CNPJ不用再次调接口

![doxcnxBty9U3.png](images/doxcnxBty9U3.png)

步骤三：（兜底逻辑）在获取到发票文档的时候对比文档中的CNPJ是否与此店铺在UP绑定的发票账号的CNPJ一致，如果不一致则此文档下载失败，ps.具体失败的原因可查看第6点的创建导入任务列表的失败原因

## 查询巴西发票枚举值

查询巴西发票详情，获取到发票类型，交易标识，交易类型，发表状态的枚举值并且存下来，用于后续调接口和导出使用

| Amazom接口名称 | 内容说明 | 接口文档地址 | 接口名称：getInvoicesAttributes1.使用请求参数：marketplaceIds（巴西站）=A2Q3Y263D00KWC
2.返回巴西站支持的invoicesAttributes（如invoiceStatusOptions、invoiceTypeOptions）、transactionIdentifierNameOptions，transactionTypeOptions | 预查询巴西站发票枚举有效值作用：获取巴西站专属的发票类型、状态等有效值并存下来，避免因参数错误导致请求失败。 | https://developer-docs.amazon.com/sp-api/reference/getinvoicesattributes |
Amazom接口名称

内容说明

接口文档地址

- 接口名称：getInvoicesAttributes
1.使用请求参数：marketplaceIds（巴西站）=A2Q3Y263D00KWC


2.返回巴西站支持的invoicesAttributes（如invoiceStatusOptions、invoiceTypeOptions）、transactionIdentifierNameOptions，transactionTypeOptions

预查询巴西站发票枚举有效值

作用：获取巴西站专属的发票类型、状态等有效值并存下来，避免因参数错误导致请求失败。

https://developer-docs.amazon.com/sp-api/reference/getinvoicesattributes

相应的发票相关属性字段以及对应值

| 字段名 | 值 | 发票类型 | 客户退货 (CUSTOMER_RETURN)象征性调拨 (SYMBOLIC_REMITTANCE)象征性退货 (SYMBOLIC_RETURN)客户销售 (CUSTOMER_SALES)调拨 (REMITTANCE) | 交易标识符名称选项 | 订单发货ID (ORDERING_SHIPMENT_ID)
业务交易ID (BUSINESS_TRANSACTION_ID) | 交易类型 | 客户退货 (CUSTOMER_RETURN)
移除 (REMOVALS)
客户销售 (CUSTOMER_SALES)
库存损失 (INVENTORY_LOST)
发货部分客户销售 (SHIPMENT_PARTIAL_CUSTOMER_SALES)
入库发货 (INBOUND_SHIPMENT)
入库发货超额 (INBOUND_SHIPMENT_OVERAGE)
象征性退货 (SYMBOLIC_RETURN)
象征性调拨 (SYMBOLIC_REMITTANCE)
库存发现 (INVENTORY_FOUND)
FBA转运 (FBA_TRANSSHIPMENT) | 发票状态 | 已取消 (CANCELED)已批准 (AUTHORIZED)
已拒绝 (REJECTED) |
字段名

值

发票类型

客户退货 (CUSTOMER_RETURN)

象征性调拨 (SYMBOLIC_REMITTANCE)

象征性退货 (SYMBOLIC_RETURN)

客户销售 (CUSTOMER_SALES)

调拨 (REMITTANCE)

交易标识符名称选项

订单发货ID (ORDERING_SHIPMENT_ID)
业务交易ID (BUSINESS_TRANSACTION_ID)

交易类型

客户退货 (CUSTOMER_RETURN)
移除 (REMOVALS)
客户销售 (CUSTOMER_SALES)
库存损失 (INVENTORY_LOST)
发货部分客户销售 (SHIPMENT_PARTIAL_CUSTOMER_SALES)
入库发货 (INBOUND_SHIPMENT)
入库发货超额 (INBOUND_SHIPMENT_OVERAGE)
象征性退货 (SYMBOLIC_RETURN)
象征性调拨 (SYMBOLIC_REMITTANCE)
库存发现 (INVENTORY_FOUND)
FBA转运 (FBA_TRANSSHIPMENT)

发票状态

已取消 (CANCELED)

已批准 (AUTHORIZED)
已拒绝 (REJECTED)

## 自动导入XML设置

自动导入设置增加Amazon店铺配置。 回显Amazon店铺时， 在【店铺名称】下额外回显【CNPJ】（CNPJ来源于getaccount接口获得的注册店铺的发票账号）

点击save时， 对打开开关的Amazon店铺的校验， 不同的情况进行报错，校验内容如下：

| 校验内容 | 报错说明 | 跳转 | 校验此店铺授权是否过期，如果已过期则报错 | 错误: 店铺授权已过期，请重新授权 | —— | 校验此亚马逊绑定店铺的CNPJ是否为空 | 错误：{接口名称}调用失败【erro message】 | —— | 校验此亚马逊店铺是否在Up Seller绑定发票账号，没有绑定则报错 | 错误: 检测该店铺未绑定发票账号，请绑定和注册店铺一致的发票账号  发票账号设置 | 发票账号设置 | 校验此亚马逊店铺已绑定绑定发票账号，但是与注册店铺的CNPJ不一致 | 错误：此店铺绑定的发票账号与卖家中心注册店铺的CNPJ不一致，请调整此店铺绑定发票账号 发票账号设置 |  |
校验内容

报错说明

跳转

校验此店铺授权是否过期，如果已过期则报错

错误: 店铺授权已过期，请重新授权

——

校验此亚马逊绑定店铺的CNPJ是否为空

错误：{接口名称}调用失败【erro message】

——

校验此亚马逊店铺是否在Up Seller绑定发票账号，没有绑定则报错

错误: 检测该店铺未绑定发票账号，请绑定和注册店铺一致的发票账号  发票账号设置

 发票账号设置

校验此亚马逊店铺已绑定绑定发票账号，但是与注册店铺的CNPJ不一致

错误：此店铺绑定的发票账号与卖家中心注册店铺的CNPJ不一致，请调整此店铺绑定发票账号 发票账号设置

![doxcnAgeiafI.png](images/doxcnAgeiafI.png)

## 创建导入任务更新自动导入任务记录

| Amazom接口名称 | 内容说明 | 接口文档地址 | 示例 | 接口名称：createInvoicesExport1.使用请求参数：
marketplaceId：A2Q3Y263D00KWC
dateStar：前一天0:00；dateEnd 前一天23:59:59；
发票状态：（CANCELED，AUTHORIZED）
fileFormat：XML
发票类型：（CUSTOMER_SALE，CUSTOMER_RETURN，REMITTANCE ，SYMBOLIC_REMITTANCE，SYMBOLIC_RETURN）每个发票类型+发票状态创建1个任务，每天每个店铺创建1个导入任务记录2.返回参数：exportId3.任务创建间隔≥6 秒 | 发起发票 XML 导出任务（createInvoicesExport）作用：ERP 平台根据卖家的筛选条件（如日期范围、订单 ID），向亚马逊发起 XML 发票导出任务，获取exportId（任务唯一标识）。 | https://developer-docs.amazon.com/sp-api/reference/createinvoicesexport | {  "statuses": [    "AUTHORIZED"  ],  "dateEnd": "2026-01-05T23:59:59Z",  "dateStart": "2026-01-05T00:00:00Z",  "fileFormat": "XML",  "invoiceType": "CUSTOMER_RETURN",  "marketplaceId": "A2Q3Y263D00KWC"} | 接口名称：getInvoicesExport1.使用请求参数：exportId2.返回参数：invoicesDocumentIds，状态，exportId通过exportid查询对应的invoicesDocumentIds（每个导出ID对应1个文档ID）查询任务状态的时效性3.任务创建间隔每秒2次 | 获取导出的详情以及导出任务状态和发票文档ID作用：获取导入任务的时间，以及导入结果 | https://developer-docs.amazon.com/sp-api/reference/getinvoicesexport |  | 接口名称：getInvoicesDocument1.使用请求参数：invoicesDocumentId（发票文档ID）2.返回参数：发票文档ID和发票文档URL文档url10秒有效期3.任务创建间隔≥60 秒 | 获取发票文档详情作用：根据发票文档详情更新发票状态和获取发票详细信息 | https://developer-docs.amazon.com/sp-api/reference/getinvoicesdocument |  | 接口名称：getInvoice1.使用请求参数：
invoiceId（发票ID）marketplaceId：A2Q3Y263D00KWC2.返回参数：发票详情信息，我们使用
invoiceType，status3.任务创建间隔每秒2次 | 获取发票文档详情作用：获取到发票的相关信息，用于列表展示以及更新发票状态 | https://developer-docs.amazon.com/sp-api/reference/getinvoice |  |
Amazom接口名称

内容说明

接口文档地址

示例

- 接口名称：createInvoicesExport
1.使用请求参数：
marketplaceId：A2Q3Y263D00KWC
dateStar：前一天0:00；dateEnd 前一天23:59:59；
发票状态：（CANCELED，AUTHORIZED）
fileFormat：XML
发票类型：（CUSTOMER_SALE，CUSTOMER_RETURN，REMITTANCE ，SYMBOLIC_REMITTANCE，SYMBOLIC_RETURN）

每个发票类型+发票状态创建1个任务，每天每个店铺创建1个导入任务记录

2.返回参数：exportId

3.任务创建间隔≥6 秒

发起发票 XML 导出任务（createInvoicesExport）

作用：ERP 平台根据卖家的筛选条件（如日期范围、订单 ID），向亚马逊发起 XML 发票导出任务，获取exportId（任务唯一标识）。

https://developer-docs.amazon.com/sp-api/reference/createinvoicesexport

{

  "statuses": [

    "AUTHORIZED"

  ],

  "dateEnd": "2026-01-05T23:59:59Z",

  "dateStart": "2026-01-05T00:00:00Z",

  "fileFormat": "XML",

  "invoiceType": "CUSTOMER_RETURN",

  "marketplaceId": "A2Q3Y263D00KWC"

}

- 接口名称：getInvoicesExport
1.使用请求参数：exportId

2.返回参数：invoicesDocumentIds，状态，exportId

通过exportid查询对应的invoicesDocumentIds（每个导出ID对应1个文档ID）查询任务状态的时效性

3.任务创建间隔每秒2次

获取导出的详情以及导出任务状态和发票文档ID

作用：获取导入任务的时间，以及导入结果

https://developer-docs.amazon.com/sp-api/reference/getinvoicesexport

![doxcnqtbVZ52.png](images/doxcnqtbVZ52.png)

- 接口名称：getInvoicesDocument
1.使用请求参数：invoicesDocumentId（发票文档ID）

2.返回参数：发票文档ID和发票文档URL

文档url10秒有效期

3.任务创建间隔≥60 秒

获取发票文档详情

作用：根据发票文档详情更新发票状态和获取发票详细信息

https://developer-docs.amazon.com/sp-api/reference/getinvoicesdocument

- 接口名称：getInvoice
1.使用请求参数：
invoiceId（发票ID）

marketplaceId：A2Q3Y263D00KWC

2.返回参数：发票详情信息，我们使用
invoiceType，status

3.任务创建间隔每秒2次

获取发票文档详情

作用：获取到发票的相关信息，用于列表展示以及更新发票状态

https://developer-docs.amazon.com/sp-api/reference/getinvoice

定时任务创建发票导入，创建导出任务，并且保存发票文档以及获取到发票类型状态后，在自动导入任务记录创建1条记录

| 字段名 | 说明 | 导入时间 | 执行定时任务的时间 | 店铺名/平台 | 亚马逊店铺名/亚马逊 | 导入时间范围 | 导入发票的时间（前一天的时间） | 导入结果 | 成功/失败/部分失败每个店铺每天+每个类型+每个状态创建1条子任务，但是自动导入任务记录只有1条1.成功（发票数）：所有子任务的导入结果为done,并且成功下载此导入任务的发票文件以及获取到所有发票的状态和类型2.失败（发票数）：全部子任务均创建失败1）失败原因为接口错误则展示：{接口名称}调用失败【erro message】2）失败原因为下载发票的卖家cnpj未在UP创建此发票账号，则展示：店铺CNPJ{****,***}未在UpSeller上创建，在UpSeller添加该发票账号后才可以同步成功；注意：连续三天因为无发票账号，导致同步失败将关闭该店铺的自动导入任务3.部分失败：部分失败也当作失败处理无需更新导入的近期发票1）失败原因为下载发票的卖家cnpj未在UP创建此发票账号，则展示：成功导入CNPJ{****,***}的发票（发票数）；店铺CNPJ{****,***}未在UpSeller上创建，在UpSeller添加该发票账号后才可以同步成功；注意：连续三天因为无发票账号，导致同步失败将关闭该店铺的自动导入任务注意：无数据不会报错，导入发票数为0
接口获取到no data的时候创建一个结果为成功，发票数为0的数据 |
字段名

说明

导入时间

执行定时任务的时间

店铺名/平台

亚马逊店铺名/亚马逊

导入时间范围

导入发票的时间（前一天的时间）

导入结果

成功/失败/部分失败

每个店铺每天+每个类型+每个状态创建1条子任务，但是自动导入任务记录只有1条

1.成功（发票数）：所有子任务的导入结果为done,并且成功下载此导入任务的发票文件以及获取到所有发票的状态和类型

2.失败（发票数）：全部子任务均创建失败

1）失败原因为接口错误则展示：{接口名称}调用失败【erro message】

2）失败原因为下载发票的卖家cnpj未在UP创建此发票账号，则展示：店铺CNPJ{****,***}未在UpSeller上创建，在UpSeller添加该发票账号后才可以同步成功；注意：连续三天因为无发票账号，导致同步失败将关闭该店铺的自动导入任务

3.部分失败：部分失败也当作失败处理无需更新导入的近期发票

1）失败原因为下载发票的卖家cnpj未在UP创建此发票账号，则展示：成功导入CNPJ{****,***}的发票（发票数）；店铺CNPJ{****,***}未在UpSeller上创建，在UpSeller添加该发票账号后才可以同步成功；注意：连续三天因为无发票账号，导致同步失败将关闭该店铺的自动导入任务

注意：无数据不会报错，导入发票数为0
接口获取到no data的时候创建一个结果为成功，发票数为0的数据

![doxcnK2Y0Byu.png](images/doxcnK2Y0Byu.png)

## 更新平台仓发票列表

![doxcnm0T4Jec.png](images/doxcnm0T4Jec.png)

| 字段名 | 说明 | table | All 
Outbound 
Inbound 
CC-EXML中的“tpNF”判断 | series No./ invoice | XML文件解析 | Key | XML中的“ID”判断 | Type | 根据查询的类型展示 | Destination info | 收件人信息
XML中购买方地址中：
姓名/公司——xNome
买家税号（个人/公司）——cpf/CNPJ | Invoice Value | TotalAfterTax应纳税销售额总计——XML中的“vNF”判断 | Import Source/ Store Order | Amazon/ordernumber（有则展示，无则为空） | Time | 开具发票的日期（如果是取消发票则是更新为取消发票的开票时间） | Status | 发票状态（授权/取消） | Actions | 退货和其他发票：  export XML销售发票： export XML，开退票 开退票，退票在近期发票展示，不在导入这边展示。 |
字段名

说明

table

All 
Outbound 
Inbound 
CC-E

XML中的“tpNF”判断

![doxcnTDfludL.png](images/doxcnTDfludL.png)

series No./ invoice

XML文件解析

Key

XML中的“ID”判断

Type

根据查询的类型展示

Destination info

收件人信息
XML中购买方地址中：
姓名/公司——xNome
买家税号（个人/公司）——cpf/CNPJ

Invoice Value

TotalAfterTax

应纳税销售额总计——XML中的“vNF”判断

![doxcnK9WTwv3.png](images/doxcnK9WTwv3.png)

Import Source/ Store Order

Amazon/ordernumber（有则展示，无则为空）

![doxcn0P45BMf.png](images/doxcn0P45BMf.png)

Time

开具发票的日期（如果是取消发票则是更新为取消发票的开票时间）

Status

发票状态（授权/取消）

Actions

退货和其他发票：  export XML

销售发票： export XML，开退票

 开退票，退票在近期发票展示，不在导入这边展示。 

## 开退票

现有的系统退票逻辑，支持单个和批量退票

## 取消发票

CANCELED状态的发票，查询此发票key在平台仓发票列表中的数据（已导入的FBA发票数据），并覆盖原数据。

查询下载到的取消发票，我们先判断取消发票的原发票是否存在：

- 如果存在，则修改原发票状态未为取消状态；然后新的取消发票我们不保存。
- 如果不存在，则直接保存取消发票。
## 导出发票格式

导出文件：
CNPJ（公司账号）—  Amazon Issue — tpNF—发票类型 —发票状态— 发票文件

[画板/思维导图]

## 三、历史需求文档链接：

