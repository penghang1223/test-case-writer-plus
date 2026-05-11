### 一、前置准备

环境说明

|  | 测试环境 | 生产环境 | 域名 | https://us-test2.meiyunji.net | https://openapi.upseller.com |
测试环境

生产环境

域名

https://us-test2.meiyunji.net

https://openapi.upseller.com

验签
暂无


公共请求头

| key | value | app_id | 首次对接时由UpSeller提供 | app_token | 首次对接时由UpSeller提供 | account_id | 第三方系统在UP账号里生成 | account_token | 第三方系统在UP账号里生成 |
key

value

app_id

首次对接时由UpSeller提供

app_token

首次对接时由UpSeller提供

account_id

第三方系统在UP账号里生成

account_token

第三方系统在UP账号里生成

获取 account_id、account_token 如下图：

![HLmndz3qXoFZ.png](images/HLmndz3qXoFZ.png)

注意事项

1. 开票接口参数较多，部分字段的说明和资料，提供在文档末尾的 FAQ 中；
限制

1. 查询接口限流：全局 100 QPS，超限返回 【Too Many Requests】；
1. 开票接口不限流；
接口列表

|  | API | Path | 发票账号 | 新建发票账号 | /open-api/v2/invoice/account/create |  | 编辑发票账号 | /open-api/v2/invoice/account/update |  | 查询发票账号列表 | /open-api/v2/invoice/account/list |  | 查询发票账号详情 | /open-api/v2/invoice/account/detail | 税种 | 新建税种 | /open-api/v2/invoice/tax/create |  | 编辑税种 | /open-api/v2/invoice/tax/update |  | 更新税率 | /open-api/v2/invoice/tax/update-tax-rate |  | 删除税种 | /open-api/v2/invoice/tax/delete |  | 查询税种列表 | /open-api/v2/invoice/tax/list |  | 查询税种详情 | /open-api/v2/invoice/tax/detail | 发票 | 开票 | /open-api/v2/invoice/issue |  | 取消发票 | /open-api/v2/invoice/cancel-invoice |  | 开退票 | /open-api/v2/invoice/return-invoice | 查询 | 根据 uuid 查询发票 | /open-api/v2/invoice/get-by-uuid |  | 根据 uuid 批量查询发票 | /open-api/v2/invoice/batch-by-uuid |  | 根据 invoiceKey 查询发票 | /open-api/v2/invoice/get-by-invoice-key |  | 根据 invoiceKey 批量查询发票 | /open-api/v2/invoice/batch-by-invoice-key |  | 根据邮编查询城市信息 | /open-api/v2/invoice/city-info/get-by-cep |
API

Path

发票账号

新建发票账号

/open-api/v2/invoice/account/create

编辑发票账号

/open-api/v2/invoice/account/update

查询发票账号列表

/open-api/v2/invoice/account/list

查询发票账号详情

/open-api/v2/invoice/account/detail

税种

新建税种

/open-api/v2/invoice/tax/create

编辑税种

/open-api/v2/invoice/tax/update

更新税率

/open-api/v2/invoice/tax/update-tax-rate

删除税种

/open-api/v2/invoice/tax/delete

查询税种列表

/open-api/v2/invoice/tax/list

查询税种详情

/open-api/v2/invoice/tax/detail

发票

开票

/open-api/v2/invoice/issue

取消发票

/open-api/v2/invoice/cancel-invoice

开退票

/open-api/v2/invoice/return-invoice

查询

根据 uuid 查询发票

/open-api/v2/invoice/get-by-uuid

根据 uuid 批量查询发票

/open-api/v2/invoice/batch-by-uuid

根据 invoiceKey 查询发票

### 二、接入流程

1由三方系统在UP页面注册，2为UP操作，3-5由三方系统调用API操作

![KLP9dnANVoWn.png](images/KLP9dnANVoWn.png)

### 三、接口详情

#### 新建发票账号

接口地址 /open-api/v2/invoice/account/create

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | InvoiceAccountCreateVO | body | true | InvoiceAccountCreateVO | InvoiceAccountCreateVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

InvoiceAccountCreateVO

body

true

InvoiceAccountCreateVO

InvoiceAccountCreateVO

schema属性说明

InvoiceAccountCreateVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | address | 地址 | body | false | string |  | cep | 邮编 | body | false | string |  | certificateBase64 | 证书base64 | body | false | string |  | certificateFilename | 证书名称 | body | false | string |  | city | 城市 | body | false | string |  | cnpj | 税号 | body | false | string |  | companyName | 公司名称 | body | false | string |  | companyType | 公司类型 | body | false | string |  | email | 邮箱 | body | false | string |  | excludeIcmsPisCofins | 是否勾选扣除icms税额，0-否，1-是 | body | false | integer(int32) |  | invoiceNumber | 发票号 | body | false | integer(int32) |  | neighborhood | 区 | body | false | string |  | number | 电话 | body | false | string |  | password | a1证书密码 | body | false | string |  | paymentDetailFlag | 开票是否包含详细支付信息，0-否，1-是 | body | false | integer(int32) |  | seriesNumber | 序列号 | body | false | string |  | state | 州 | body | false | string |  | stateRegistrationNo | 注册号 | body | false | string |  | taxationType | 税号类型 mei、simples_nacional、simples_nacional_sublimite、lucro_normal | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

address

地址

body

false

string

cep

邮编

body

false

string

certificateBase64

证书base64

body

false

string

certificateFilename

证书名称

body

false

string

city

城市

body

false

string

cnpj

税号

body

false

string

companyName

公司名称

body

false

string

companyType

公司类型

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«ParseCertificateResVO» | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«ParseCertificateResVO»

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | ParseCertificateResVO | ParseCertificateResVO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

ParseCertificateResVO

ParseCertificateResVO

msg

错误信息

string

version

版本号

string

schema属性说明

ParseCertificateResVO

| 参数名称 | 参数说明 | 类型 | schema | cnpj | cnpj | string |  | id | id | integer(int64) |  |
参数名称

参数说明

类型

schema

cnpj

cnpj

string

id

id

integer(int64)

响应示例

#### 编辑发票账号（注意：要提交发票账号全量数据）

接口地址 /open-api/v2/invoice/account/update

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | InvoiceAccountUpdateVO | body | true | InvoiceAccountUpdateVO | InvoiceAccountUpdateVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

InvoiceAccountUpdateVO

body

true

InvoiceAccountUpdateVO

InvoiceAccountUpdateVO

schema属性说明

InvoiceAccountUpdateVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | address | 地址 | body | false | string |  | cep | 邮编 | body | false | string |  | certificateBase64 |  | body | false | string |  | certificateFilename |  | body | false | string |  | city | 城市 | body | false | string |  | cnpj | 税号 | body | false | string |  | companyName | 公司名称 | body | false | string |  | companyType | 公司类型 | body | false | string |  | email | 邮箱 | body | false | string |  | excludeIcmsPisCofins | 是否勾选扣除icms税额，0-否，1-是 | body | false | integer(int32) |  | id | id | body | false | integer(int64) |  | invoiceNumber | 发票号 | body | false | integer(int32) |  | neighborhood | 区 | body | false | string |  | number | 电话 | body | false | string |  | password | a1证书密码 | body | false | string |  | paymentDetailFlag | 开票是否包含详细支付信息，0-否，1-是 | body | false | integer(int32) |  | seriesNumber | 序列号 | body | false | string |  | state | 州 | body | false | string |  | stateRegistrationNo | 注册号 | body | false | string |  | taxationType | 税号类型 mei、simples_nacional、simples_nacional_sublimite、lucro_normal | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

address

地址

body

false

string

cep

邮编

body

false

string

certificateBase64

body

false

string

certificateFilename

body

false

string

city

城市

body

false

string

cnpj

税号

body

false

string

companyName

公司名称

body

false

string

companyType

公司类型

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类 | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | object |  | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

object

msg

错误信息

string

version

版本号

string

响应示例

#### 公司列表

接口地址 /open-api/v2/invoice/account/list

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

暂无

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«List«InvoiceAccountListVO»» | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«List«InvoiceAccountListVO»»

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | array | InvoiceAccountListVO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

array

InvoiceAccountListVO

msg

错误信息

string

version

版本号

string

schema属性说明

InvoiceAccountListVO

| 参数名称 | 参数说明 | 类型 | schema | certificate | a1证书 | string |  | cnpj | 税号 | string |  | companyName | 公司名称 | string |  | descricao | descricao | string |  | email | 邮箱 | string |  | errorMsg |  | string |  | id |  | integer(int64) |  | remainDays | a1证书过期时间 | integer(int32) |  | state | 州 | string |  | status | 状态,0：激活 1：未激活 | integer(int32) |  | taxClass | 税种 | string |  | taxationType | 税号类型 | string |  |
参数名称

参数说明

类型

schema

certificate

a1证书

string

cnpj

税号

string

companyName

公司名称

string

descricao

descricao

string

email

邮箱

string

errorMsg

string

id

integer(int64)

remainDays

a1证书过期时间

integer(int32)

state

州

string

status

状态,0：激活 1：未激活

integer(int32)

taxClass

税种

string

taxationType

税号类型

响应示例

#### 公司详情

接口地址 /open-api/v2/invoice/account/detail

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | id | 主键ID | body | true | integer |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

id

主键ID

body

true

integer

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«InvoiceAccountDetailV2VO» | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«InvoiceAccountDetailV2VO»

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | InvoiceAccountDetailV2VO | InvoiceAccountDetailV2VO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

InvoiceAccountDetailV2VO

InvoiceAccountDetailV2VO

msg

错误信息

string

version

版本号

string

schema属性说明

InvoiceAccountDetailV2VO

| 参数名称 | 参数说明 | 类型 | schema | accountId | 账号ID | string |  | address | 地址 | string |  | cep | 邮编 | string |  | certificate | a1证书 | string |  | city | 城市 | string |  | cnpj | 税号 | string |  | companyName | 公司名称 | string |  | companyType | 公司类型 | string |  | cosUrl |  | string |  | email | 邮箱 | string |  | errorMsg |  | string |  | errorType |  | string |  | federalTaxes | 联邦税率 | number(double) |  | hasIbptToken | 是否有IBPT数据0：否 1：是 | integer(int32) |  | ibptToken | ibpt token | string |  | id |  | integer(int64) |  | invoiceNumber |  | integer(int32) |  | latestNsu |  | string |  | neighborhood | 区 | string |  | number | 电话 | string |  | puid | 商户puid | integer(int32) |  | remainDays | a1证书过期时间 | integer(int32) |  | seriesNumber | 编号 | string |  | state | 州 | string |  | stateRegistrationNo | 注册号 | string |  | stateTaxes | 国家税率 | number(double) |  | status |  | integer(int32) |  | taxClass | 税种 | string |  | taxationType | 税号类型 mei、simples_nacional、simples_nacional_sublimite、lucro_normal | string |  |
参数名称

参数说明

类型

schema

accountId

账号ID

string

address

地址

string

cep

邮编

string

certificate

a1证书

string

city

城市

string

cnpj

税号

string

companyName

公司名称

string

companyType

公司类型

string

cosUrl

string

email

邮箱

string

errorMsg

string

errorType

响应示例

#### 新建税种

接口地址 /open-api/v2/invoice/tax/create

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | 创建税种VO | body | true | InvoiceAccountTaxCreateVO | InvoiceAccountTaxCreateVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

创建税种VO

body

true

InvoiceAccountTaxCreateVO

InvoiceAccountTaxCreateVO

schema属性说明

InvoiceAccountTaxCreateVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | cofinsList | cofinsList | body | false | array | Cofins | descricao | 描述 | body | false | string |  | federalTaxes | 联邦税率 | body | false | number(double) |  | icmsList | icmsList | body | false | array | Icms | inboundOperationNature | 入库交易性质 | body | false | string |  | informacoesComplementares | 补充说明 | body | false | string |  | informacoesFisco | 补充信息 | body | false | string |  | invoiceAccountId | 账号ID | body | false | integer(int64) |  | ipiList | ipiList | body | false | array | Ipi | outboundOperationNature | 出库交易性质 | body | false | string |  | pisList | pisList | body | false | array | Pis | stateTaxes | 国家税率 | body | false | number(double) |  | tipoTributacao | 公司类型 | body | false | integer(int32) |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

cofinsList

cofinsList

body

false

array

Cofins

descricao

描述

body

false

string

federalTaxes

联邦税率

body

false

number(double)

icmsList

icmsList

body

false

array

Icms

inboundOperationNature

入库交易性质

body

false

string

informacoesComplementares

补充说明

body

false

string

informacoesFisco

补充信息

body

false

string

invoiceAccountId

账号ID

Cofins

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota | 税率 | body | false | string |  | cenario | 场景（注意场景+客户类型唯一） | body | false | string |  | situacao_tributaria | 纳税类型 | body | false | string |  | tipo_pessoa | 客户类型 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

税率

body

false

string

cenario

场景（注意场景+客户类型唯一）

body

false

string

situacao_tributaria

纳税类型

body

false

string

tipo_pessoa

客户类型

body

false

string

Icms

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota_credito | 退税适用税率 | body | false | string |  | aliquota_diferimento | ICMS 延迟缴纳率 | body | false | string |  | aliquota_diferimento_fcp |  | body | false | string |  | aliquota_importacao |  | body | false | string |  | aliquota_mva | mva列表 | body | false | array | AliquotaMva | aliquota_reducao | ICMS减免率 | body | false | string |  | aliquota_reducao_st | ICMS-ST减免率 | body | false | string |  | beneficio_fiscal | 优惠码列表 | body | false | array | BeneficioFiscal | cenario | 场景（注意场景+客户类型唯一） | body | false | string |  | codigo_cfop | cfop | body | false | string |  | motivo_desoneracao | ICMS减免原因 | body | false | string |  | motivo_desoneracao_st | ICMS-ST减免原因 | body | false | string |  | nao_contribuinte | 无纳税义务（0-未勾选，1-勾选） | body | false | string |  | situacao_tributaria | 纳税类型 | body | false | string |  | tipo_pessoa | 客户类型 | body | false | string |  | tipo_tributacao |  | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota_credito

退税适用税率

body

false

string

aliquota_diferimento

ICMS 延迟缴纳率

body

false

string

aliquota_diferimento_fcp

body

false

string

aliquota_importacao

body

false

string

aliquota_mva

mva列表

body

false

array

AliquotaMva

aliquota_reducao

ICMS减免率

body

false

string

aliquota_reducao_st

ICMS-ST减免率

body

false

string

beneficio_fiscal

优惠码列表

AliquotaMva

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota | 税率 | body | false | string |  | estado | 州 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

税率

body

false

string

estado

州

body

false

string

BeneficioFiscal

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | codigo | 优惠码 | body | false | string |  | estado | 州 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

codigo

优惠码

body

false

string

estado

州

body

false

string

Ipi

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota | 税率 | body | false | string |  | cenario | 场景（注意场景+客户类型唯一） | body | false | string |  | codigo_enquadramento |  | body | false | string |  | situacao_tributaria | 纳税类型 | body | false | string |  | tipo_pessoa | 客户类型 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

税率

body

false

string

cenario

场景（注意场景+客户类型唯一）

body

false

string

codigo_enquadramento

body

false

string

situacao_tributaria

纳税类型

body

false

string

tipo_pessoa

客户类型

body

false

string

Pis

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota | 税率 | body | false | string |  | cenario | 场景（注意场景+客户类型唯一） | body | false | string |  | situacao_tributaria | 纳税类型 | body | false | string |  | tipo_pessoa | 客户类型 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

税率

body

false

string

cenario

场景（注意场景+客户类型唯一）

body

false

string

situacao_tributaria

纳税类型

body

false

string

tipo_pessoa

客户类型

body

false

string

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«CreateInvoiceTaxResVO» | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«CreateInvoiceTaxResVO»

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | CreateInvoiceTaxResVO | CreateInvoiceTaxResVO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

CreateInvoiceTaxResVO

CreateInvoiceTaxResVO

msg

错误信息

string

version

版本号

string

schema属性说明

CreateInvoiceTaxResVO

| 参数名称 | 参数说明 | 类型 | schema | id |  | integer(int64) |  | referencia | referencia | string |  |
参数名称

参数说明

类型

schema

id

integer(int64)

referencia

referencia

string

响应示例

#### 更新税种（注意：要提交税种全量数据）

接口地址 /open-api/v2/invoice/tax/update

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | 更新税种VO | body | true | InvoiceAccountTaxUpdateVO | InvoiceAccountTaxUpdateVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

更新税种VO

body

true

InvoiceAccountTaxUpdateVO

InvoiceAccountTaxUpdateVO

schema属性说明

InvoiceAccountTaxUpdateVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | cofinsList | cofinsList | body | false | array | Cofins | descricao | 描述 | body | false | string |  | federalTaxes | 联邦税率 | body | false | number(double) |  | icmsList | icmsList | body | false | array | Icms | id | id | body | false | integer(int64) |  | inboundOperationNature | 入库交易性质 | body | false | string |  | informacoesComplementares | 补充说明 | body | false | string |  | informacoesFisco | 补充信息 | body | false | string |  | invoiceAccountId | 账号ID | body | false | integer(int64) |  | ipiList | ipiList | body | false | array | Ipi | outboundOperationNature | 出库交易性质 | body | false | string |  | pisList | pisList | body | false | array | Pis | referencia | referencia | body | false | string |  | stateTaxes | 国家税率 | body | false | number(double) |  | tipoTributacao | 公司类型 | body | false | integer(int32) |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

cofinsList

cofinsList

body

false

array

Cofins

descricao

描述

body

false

string

federalTaxes

联邦税率

body

false

number(double)

icmsList

icmsList

body

false

array

Icms

id

id

body

false

integer(int64)

inboundOperationNature

入库交易性质

body

false

string

informacoesComplementares

补充说明

body

false

string

informacoesFisco

补充信息

Cofins

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota | 税率 | body | false | string |  | cenario | 场景（注意场景+客户类型唯一） | body | false | string |  | situacao_tributaria | 纳税类型 | body | false | string |  | tipo_pessoa | 客户类型 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

税率

body

false

string

cenario

场景（注意场景+客户类型唯一）

body

false

string

situacao_tributaria

纳税类型

body

false

string

tipo_pessoa

客户类型

body

false

string

Icms

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota_credito |  | body | false | string |  | aliquota_diferimento |  | body | false | string |  | aliquota_diferimento_fcp |  | body | false | string |  | aliquota_importacao |  | body | false | string |  | aliquota_mva |  | body | false | array | AliquotaMva | aliquota_reducao |  | body | false | string |  | aliquota_reducao_st |  | body | false | string |  | beneficio_fiscal |  | body | false | array | BeneficioFiscal | cenario |  | body | false | string |  | codigo_cfop |  | body | false | string |  | motivo_desoneracao |  | body | false | string |  | motivo_desoneracao_st |  | body | false | string |  | nao_contribuinte |  | body | false | string |  | situacao_tributaria |  | body | false | string |  | tipo_pessoa |  | body | false | string |  | tipo_tributacao |  | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota_credito

body

false

string

aliquota_diferimento

body

false

string

aliquota_diferimento_fcp

body

false

string

aliquota_importacao

body

false

string

aliquota_mva

body

false

array

AliquotaMva

aliquota_reducao

body

false

string

aliquota_reducao_st

body

false

string

beneficio_fiscal

AliquotaMva

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota |  | body | false | string |  | estado |  | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

body

false

string

estado

body

false

string

BeneficioFiscal

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | codigo |  | body | false | string |  | estado |  | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

codigo

body

false

string

estado

body

false

string

Ipi

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota |  | body | false | string |  | cenario |  | body | false | string |  | codigo_enquadramento |  | body | false | string |  | situacao_tributaria |  | body | false | string |  | tipo_pessoa |  | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

body

false

string

cenario

body

false

string

codigo_enquadramento

body

false

string

situacao_tributaria

body

false

string

tipo_pessoa

body

false

string

Pis

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | aliquota |  | body | false | string |  | cenario |  | body | false | string |  | situacao_tributaria |  | body | false | string |  | tipo_pessoa |  | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

aliquota

body

false

string

cenario

body

false

string

situacao_tributaria

body

false

string

tipo_pessoa

body

false

string

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类 | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | object |  | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

object

msg

错误信息

string

version

版本号

string

响应示例

#### 更新发票税率

接口地址 /open-api/v2/invoice/tax/update-tax-rate

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | 发票税率更新VO | body | true | InvoiceTaxUpdateVO | InvoiceTaxUpdateVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

发票税率更新VO

body

true

InvoiceTaxUpdateVO

InvoiceTaxUpdateVO

schema属性说明

InvoiceTaxUpdateVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | hasIbptToken | 是否有IBPT数据0：否 1：是 | body | false | integer(int32) |  | ibptToken | ibpt token | body | false | string |  | id | 发票账号id | body | false | integer(int64) |  | invoiceTaxesVo | 税率设置 | body | false | array | InvoiceTaxesUpdateVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

hasIbptToken

是否有IBPT数据0：否 1：是

body

false

integer(int32)

ibptToken

ibpt token

body

false

string

id

发票账号id

body

false

integer(int64)

invoiceTaxesVo

税率设置

body

false

array

InvoiceTaxesUpdateVO

InvoiceTaxesUpdateVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | federalTaxes | 联邦税率 | body | false | number(double) |  | stateTaxes | 国家税率 | body | false | number(double) |  | taxClass | 税种 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

federalTaxes

联邦税率

body

false

number(double)

stateTaxes

国家税率

body

false

number(double)

taxClass

税种

body

false

string

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类 | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | object |  | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

object

msg

错误信息

string

version

版本号

string

响应示例

#### 删除税种

接口地址 /open-api/v2/invoice/tax/delete

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | id | 主键id | query | false | integer |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

id

主键id

query

false

integer

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类 | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | object |  | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

object

msg

错误信息

string

version

版本号

string

响应示例

#### 获取税种列表信息

接口地址 /open-api/v2/invoice/tax/list

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

暂无

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«List«InvoiceTaxListVO»» | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«List«InvoiceTaxListVO»»

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | array | InvoiceTaxListVO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

array

InvoiceTaxListVO

msg

错误信息

string

version

版本号

string

schema属性说明

InvoiceTaxListVO

| 参数名称 | 参数说明 | 类型 | schema | cnpj | CNPJ | string |  | companyName | 公司名称 | string |  | createTime | 创建时间 | string(date-time) |  | defaultFlag | 是否默认 0：否 1：是 | integer(int32) |  | descricao | 描述 | string |  | id | id | integer(int64) |  | invoiceAccountId | 发票账号id | integer(int64) |  | referencia | 税种id | string |  | state | 州 | string |  | taxationType | 税号类型 simples_nacional、simples_nacional_sublimite、lucro_normal | string |  | tipoTributacao | 公司类型 | integer(int32) |  | updateTime | 修改时间 | string(date-time) |  |
参数名称

参数说明

类型

schema

cnpj

CNPJ

string

companyName

公司名称

string

createTime

创建时间

string(date-time)

defaultFlag

是否默认 0：否 1：是

integer(int32)

descricao

描述

string

id

id

integer(int64)

invoiceAccountId

发票账号id

integer(int64)

referencia

税种id

string

state

州

string

taxationType

税号类型 simples_nacional、simples_nacional_sublimite、lucro_normal

string

tipoTributacao

公司类型

integer(int32)

updateTime

修改时间

响应示例

#### 获取税种详情

接口地址 /open-api/v2/invoice/tax/detail

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | id | 主键id | body | true | integer |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

id

主键id

body

true

integer

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«InvoiceTaxV2VO» | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«InvoiceTaxV2VO»

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | InvoiceTaxV2VO | InvoiceTaxV2VO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

InvoiceTaxV2VO

InvoiceTaxV2VO

msg

错误信息

string

version

版本号

string

schema属性说明

InvoiceTaxV2VO

| 参数名称 | 参数说明 | 类型 | schema | cofinsList | cofinsList | array | Cofins | createTime | 创建时间 | string(date-time) |  | defaultFlag | 是否默认税种,0:否;1:是 | integer(int32) |  | descricao | descricao | string |  | federalTaxes | 联邦税率 | number(double) |  | icmsList | icmsList | array | Icms | id | id | integer(int64) |  | inboundOperationNature | 入库操作性质 | string |  | informacoesComplementares | 补充说明 | string |  | informacoesFisco | 补充信息 (Fisco) | string |  | invoiceAccountId | 账号ID | integer(int64) |  | ipiList | ipiList | array | Ipi | outboundOperationNature | 出库操作性质 | string |  | pisList | pisList | array | Pis | referencia | referencia | string |  | stateTaxes | 国家税率 | number(double) |  | tipoTributacao | 公司类型 | integer(int32) |  | updateTime | 修改时间 | string(date-time) |  |
参数名称

参数说明

类型

schema

cofinsList

cofinsList

array

Cofins

createTime

创建时间

string(date-time)

defaultFlag

是否默认税种,0:否;1:是

integer(int32)

descricao

descricao

string

federalTaxes

联邦税率

number(double)

icmsList

icmsList

array

Icms

id

id

integer(int64)

inboundOperationNature

入库操作性质

string

informacoesComplementares

补充说明

string

informacoesFisco

补充信息 (Fisco)

string

invoiceAccountId

账号ID

integer(int64)

ipiList

ipiList

Cofins

| 参数名称 | 参数说明 | 类型 | schema | aliquota |  | string |  | cenario |  | string |  | situacao_tributaria |  | string |  | tipo_pessoa |  | string |  |
参数名称

参数说明

类型

schema

aliquota

string

cenario

string

situacao_tributaria

string

tipo_pessoa

string

Icms

| 参数名称 | 参数说明 | 类型 | schema | aliquota_credito |  | string |  | aliquota_diferimento |  | string |  | aliquota_diferimento_fcp |  | string |  | aliquota_importacao |  | string |  | aliquota_mva |  | array | AliquotaMva | aliquota_reducao |  | string |  | aliquota_reducao_st |  | string |  | beneficio_fiscal |  | array | BeneficioFiscal | cenario |  | string |  | codigo_cfop |  | string |  | motivo_desoneracao |  | string |  | motivo_desoneracao_st |  | string |  | nao_contribuinte |  | string |  | situacao_tributaria |  | string |  | tipo_pessoa |  | string |  | tipo_tributacao |  | string |  |
参数名称

参数说明

类型

schema

aliquota_credito

string

aliquota_diferimento

string

aliquota_diferimento_fcp

string

aliquota_importacao

string

aliquota_mva

array

AliquotaMva

aliquota_reducao

string

aliquota_reducao_st

string

beneficio_fiscal

array

BeneficioFiscal

cenario

string

codigo_cfop

string

motivo_desoneracao

string

motivo_desoneracao_st

AliquotaMva

| 参数名称 | 参数说明 | 类型 | schema | aliquota |  | string |  | estado |  | string |  |
参数名称

参数说明

类型

schema

aliquota

string

estado

string

BeneficioFiscal

| 参数名称 | 参数说明 | 类型 | schema | codigo |  | string |  | estado |  | string |  |
参数名称

参数说明

类型

schema

codigo

string

estado

string

Ipi

| 参数名称 | 参数说明 | 类型 | schema | aliquota |  | string |  | cenario |  | string |  | codigo_enquadramento |  | string |  | situacao_tributaria |  | string |  | tipo_pessoa |  | string |  |
参数名称

参数说明

类型

schema

aliquota

string

cenario

string

codigo_enquadramento

string

situacao_tributaria

string

tipo_pessoa

string

Pis

| 参数名称 | 参数说明 | 类型 | schema | aliquota |  | string |  | cenario |  | string |  | situacao_tributaria |  | string |  | tipo_pessoa |  | string |  |
参数名称

参数说明

类型

schema

aliquota

string

cenario

string

situacao_tributaria

string

tipo_pessoa

string

响应示例

#### 开票

接口地址 /open-api/v2/invoice/issue
请求方式 POST
consumes ["application/json"]
produces ["*/*"]
接口描述 ``
请求参数

[嵌入表格]

schema属性说明
CreateInvoiceReqVO

[嵌入表格]

IssueParamVO

[嵌入表格]

DestInfoParam

[嵌入表格]

InvoiceItemInfo

[嵌入表格]

LogisticsInfo

[嵌入表格]

PaymentInfo

[嵌入表格]

InvoiceOrderPayInfo

[嵌入表格]

请求示例

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
CreateInvoiceIssueDTO

[嵌入表格]

响应示例

#### 取消发票

接口地址 /open-api/v2/invoice/cancel-invoice

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | req | body | true | CancelReqVO | CancelReqVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

req

body

true

CancelReqVO

CancelReqVO

schema属性说明

CancelReqVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | invoiceId | 发票id | body | false | integer(int64) |  | message | 取消原因 | body | false | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

invoiceId

发票id

body

false

integer(int64)

message

取消原因

body

false

string

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类 | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | object |  | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

object

msg

错误信息

string

version

版本号

string

响应示例

#### 开退票

接口地址 /open-api/v2/invoice/return-invoice

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | req | body | true | InvoiceReturnReqVO | InvoiceReturnReqVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

req

body

true

InvoiceReturnReqVO

InvoiceReturnReqVO

schema属性说明

InvoiceReturnReqVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | cfop | cfop | body | false | string |  | invoiceId | 原发票id | body | false | integer(int64) |  | operationNature | 操作性质 | body | false | string |  | uniqueId | 唯一id，仅用于请求幂等校验 | body | true | integer(int64) |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

cfop

cfop

body

false

string

invoiceId

原发票id

body

false

integer(int64)

operationNature

操作性质

body

false

string

uniqueId

唯一id，仅用于请求幂等校验

body

true

integer(int64)

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类 | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | object |  | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

object

msg

错误信息

string

version

版本号

string

响应示例

#### 根据uuid查询发票

接口地址 /open-api/v2/invoice/get-by-uuid

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | uuid | uuid | body | true | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

uuid

uuid

body

true

string

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«QueryInvoiceResDTO» | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«QueryInvoiceResDTO»

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | QueryInvoiceResDTO | QueryInvoiceResDTO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

QueryInvoiceResDTO

QueryInvoiceResDTO

msg

错误信息

string

version

版本号

string

schema属性说明

QueryInvoiceResDTO

| 参数名称 | 参数说明 | 类型 | schema | errorMsg | 错误信息 | string |  | invoice | 发票信息 | QueryInvoiceResVO | QueryInvoiceResVO | invoiceKey | 发票key | string |  | status | 0:开票中 1:开票失败 2:开票成功 | integer(int32) |  | uuid | uuid | string |  |
参数名称

参数说明

类型

schema

errorMsg

错误信息

string

invoice

发票信息

QueryInvoiceResVO

QueryInvoiceResVO

invoiceKey

发票key

string

status

0:开票中 1:开票失败 2:开票成功

integer(int32)

uuid

uuid

string

QueryInvoiceResVO

| 参数名称 | 参数说明 | 类型 | schema | authTime | 授权时间 | string |  | authTimeTimestamp | 授权时间戳 | integer(int64) |  | autoInvoiceType | 开票类型 0-手动开票 1-自动开票 | integer(int32) |  | buyerCountry | 买家所在国家 | string |  | buyerDetail | 收件人城市,省份 | string |  | buyerName | 联系人 | string |  | cancelInvoiceMsg | 取消发票原因 | string |  | canceledTime | 取消时间 | string |  | canceledTimeTimestamp | 取消时间戳 | integer(int64) |  | cnpj | 税号 | string |  | cosDanfe | cos DANFE | string |  | cosDanfeEtiqueta | cos Simplified DANFE - Label | string |  | cosDanfeSimples | cos Simplified DANFE | string |  | cosXml | cos xml | string |  | danfe | DANFE | string |  | danfeEtiqueta | Simplified DANFE - Label | string |  | danfeSimples | Simplified DANFE | string |  | detail | 详情 | string |  | errorMsg | 错误信息 | string |  | hasIbptToken | 是否有IBPT数据0：否 1：是 | integer(int32) |  | id | 主键ID | integer(int64) |  | ie | ie | string |  | invoiceAccountId | 发票账号id | integer(int64) |  | invoiceKey | 发票密钥key | string |  | invoiceNumber | 平台发票号 | string |  | invoicePendingTime | 进入退票中时间 | string(date-time) |  | invoiceState | 状态,pending:退票中,issued:已退票,error:退票错误,disapproved:拒绝退票 | string |  | invoiceTaxes | 发票税额总计 | number(double) |  | invoiceValue | 发票金额 | number(double) |  | isReissuedInvoice | 是否是重开发票 0：否 1：是 | integer(int32) |  | issuedTime | 开票时间 | string |  | issuedTimeTimestamp | 开票时间戳 | integer(int64) |  | motive | 状态原因 | string |  | nprot | 巴西税务局结果的发票号 | string |  | parentId | 父id | integer(int64) |  | productTotal | 产品总金额 | number(double) |  | returnedTime | 退票时间 | string |  | returnedTimeTimestamp | 退票时间戳 | integer(int64) |  | seriesNumber | 序列号 | string |  | state | 状态,issued:开票,returned:退票,canceled:取消 | string |  | taxCode | 税号 | string |  | taxes | 税率 | string |  | xml | xml地址 | string |  | xmlContent | xml内容 | string |  |
参数名称

参数说明

类型

schema

authTime

授权时间

string

authTimeTimestamp

授权时间戳

integer(int64)

autoInvoiceType

开票类型 0-手动开票 1-自动开票

integer(int32)

buyerCountry

买家所在国家

string

buyerDetail

收件人城市,省份

string

buyerName

联系人

string

cancelInvoiceMsg

取消发票原因

string

canceledTime

取消时间

string

canceledTimeTimestamp

取消时间戳

integer(int64)

cnpj

税号

string

cosDanfe

cos DANFE

string

cosDanfeEtiqueta

cos Simplified DANFE - Label

响应示例

#### 根据uuid列表查询发票

接口地址 /open-api/v2/invoice/batch-by-uuid

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | req | body | true | BatchUuidQueryVO | BatchUuidQueryVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

req

body

true

BatchUuidQueryVO

BatchUuidQueryVO

schema属性说明

BatchUuidQueryVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | uuidList | 发票uuid列表，最多300个 | body | true | array |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

uuidList

发票uuid列表，最多300个

body

true

array

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«List«QueryInvoiceResDTO»» | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«List«QueryInvoiceResDTO»»

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | array | QueryInvoiceResDTO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

array

QueryInvoiceResDTO

msg

错误信息

string

version

版本号

string

schema属性说明

QueryInvoiceResDTO

| 参数名称 | 参数说明 | 类型 | schema | errorMsg | 错误信息 | string |  | invoice | 发票信息 | QueryInvoiceResVO | QueryInvoiceResVO | invoiceKey | 发票key | string |  | status | 0:开票中 1:开票失败 2:开票成功 | integer(int32) |  | uuid | uuid | string |  |
参数名称

参数说明

类型

schema

errorMsg

错误信息

string

invoice

发票信息

QueryInvoiceResVO

QueryInvoiceResVO

invoiceKey

发票key

string

status

0:开票中 1:开票失败 2:开票成功

integer(int32)

uuid

uuid

string

QueryInvoiceResVO

| 参数名称 | 参数说明 | 类型 | schema | authTime | 授权时间 | string |  | authTimeTimestamp | 授权时间戳 | integer(int64) |  | autoInvoiceType | 开票类型 0-手动开票 1-自动开票 | integer(int32) |  | buyerCountry | 买家所在国家 | string |  | buyerDetail | 收件人城市,省份 | string |  | buyerName | 联系人 | string |  | cancelInvoiceMsg | 取消发票原因 | string |  | canceledTime | 取消时间 | string |  | canceledTimeTimestamp | 取消时间戳 | integer(int64) |  | cnpj | 税号 | string |  | cosDanfe | cos DANFE | string |  | cosDanfeEtiqueta | cos Simplified DANFE - Label | string |  | cosDanfeSimples | cos Simplified DANFE | string |  | cosXml | cos xml | string |  | danfe | DANFE | string |  | danfeEtiqueta | Simplified DANFE - Label | string |  | danfeSimples | Simplified DANFE | string |  | detail | 详情 | string |  | errorMsg | 错误信息 | string |  | hasIbptToken | 是否有IBPT数据0：否 1：是 | integer(int32) |  | id | 主键ID | integer(int64) |  | ie | ie | string |  | invoiceAccountId | 发票账号id | integer(int64) |  | invoiceKey | 发票密钥key | string |  | invoiceNumber | 平台发票号 | string |  | invoicePendingTime | 进入退票中时间 | string(date-time) |  | invoiceState | 状态,pending:退票中,issued:已退票,error:退票错误,disapproved:拒绝退票 | string |  | invoiceTaxes | 发票税额总计 | number(double) |  | invoiceValue | 发票金额 | number(double) |  | isReissuedInvoice | 是否是重开发票 0：否 1：是 | integer(int32) |  | issuedTime | 开票时间 | string |  | issuedTimeTimestamp | 开票时间戳 | integer(int64) |  | motive | 状态原因 | string |  | nprot | 巴西税务局结果的发票号 | string |  | parentId | 父id | integer(int64) |  | productTotal | 产品总金额 | number(double) |  | returnedTime | 退票时间 | string |  | returnedTimeTimestamp | 退票时间戳 | integer(int64) |  | seriesNumber | 序列号 | string |  | state | 状态,issued:开票,returned:退票,canceled:取消 | string |  | taxCode | 税号 | string |  | taxes | 税率 | string |  | xml | xml地址 | string |  | xmlContent | xml内容 | string |  |
参数名称

参数说明

类型

schema

authTime

授权时间

string

authTimeTimestamp

授权时间戳

integer(int64)

autoInvoiceType

开票类型 0-手动开票 1-自动开票

integer(int32)

buyerCountry

买家所在国家

string

buyerDetail

收件人城市,省份

string

buyerName

联系人

string

cancelInvoiceMsg

取消发票原因

string

canceledTime

取消时间

string

canceledTimeTimestamp

取消时间戳

integer(int64)

cnpj

税号

string

cosDanfe

cos DANFE

string

cosDanfeEtiqueta

cos Simplified DANFE - Label

响应示例

#### 根据invoiceKey查询发票

接口地址 /open-api/v2/invoice/get-by-invoice-key

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | invoiceKey | invoiceKey | body | true | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

invoiceKey

invoiceKey

body

true

string

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«QueryInvoiceResVO» | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«QueryInvoiceResVO»

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | QueryInvoiceResVO | QueryInvoiceResVO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

QueryInvoiceResVO

QueryInvoiceResVO

msg

错误信息

string

version

版本号

string

schema属性说明

QueryInvoiceResVO

| 参数名称 | 参数说明 | 类型 | schema | authTime | 授权时间 | string |  | authTimeTimestamp | 授权时间戳 | integer(int64) |  | autoInvoiceType | 开票类型 0-手动开票 1-自动开票 | integer(int32) |  | buyerCountry | 买家所在国家 | string |  | buyerDetail | 收件人城市,省份 | string |  | buyerName | 联系人 | string |  | cancelInvoiceMsg | 取消发票原因 | string |  | canceledTime | 取消时间 | string |  | canceledTimeTimestamp | 取消时间戳 | integer(int64) |  | cnpj | 税号 | string |  | cosDanfe | cos DANFE | string |  | cosDanfeEtiqueta | cos Simplified DANFE - Label | string |  | cosDanfeSimples | cos Simplified DANFE | string |  | cosXml | cos xml | string |  | danfe | DANFE | string |  | danfeEtiqueta | Simplified DANFE - Label | string |  | danfeSimples | Simplified DANFE | string |  | detail | 详情 | string |  | errorMsg | 错误信息 | string |  | hasIbptToken | 是否有IBPT数据0：否 1：是 | integer(int32) |  | id | 主键ID | integer(int64) |  | ie | ie | string |  | invoiceAccountId | 发票账号id | integer(int64) |  | invoiceKey | 发票密钥key | string |  | invoiceNumber | 平台发票号 | string |  | invoicePendingTime | 进入退票中时间 | string(date-time) |  | invoiceState | 状态,pending:退票中,issued:已退票,error:退票错误,disapproved:拒绝退票 | string |  | invoiceTaxes | 发票税额总计 | number(double) |  | invoiceValue | 发票金额 | number(double) |  | isReissuedInvoice | 是否是重开发票 0：否 1：是 | integer(int32) |  | issuedTime | 开票时间 | string |  | issuedTimeTimestamp | 开票时间戳 | integer(int64) |  | motive | 状态原因 | string |  | nprot | 巴西税务局结果的发票号 | string |  | parentId | 父id | integer(int64) |  | productTotal | 产品总金额 | number(double) |  | returnedTime | 退票时间 | string |  | returnedTimeTimestamp | 退票时间戳 | integer(int64) |  | seriesNumber | 序列号 | string |  | state | 状态,issued:开票,returned:退票,canceled:取消 | string |  | taxCode | 税号 | string |  | taxes | 税率 | string |  | xml | xml地址 | string |  | xmlContent | xml内容 | string |  |
参数名称

参数说明

类型

schema

authTime

授权时间

string

authTimeTimestamp

授权时间戳

integer(int64)

autoInvoiceType

开票类型 0-手动开票 1-自动开票

integer(int32)

buyerCountry

买家所在国家

string

buyerDetail

收件人城市,省份

string

buyerName

联系人

string

cancelInvoiceMsg

取消发票原因

string

canceledTime

取消时间

string

canceledTimeTimestamp

取消时间戳

integer(int64)

cnpj

税号

string

cosDanfe

cos DANFE

string

cosDanfeEtiqueta

cos Simplified DANFE - Label

响应示例

#### 根据invoiceKey列表查询发票

接口地址 /open-api/v2/invoice/batch-by-invoice-key

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | req | req | body | true | BatchInvoiceKeyQueryVO | BatchInvoiceKeyQueryVO |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

req

req

body

true

BatchInvoiceKeyQueryVO

BatchInvoiceKeyQueryVO

schema属性说明

BatchInvoiceKeyQueryVO

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | invoiceKeyList | 发票key列表，最多300个 | body | true | array |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

invoiceKeyList

发票key列表，最多300个

body

true

array

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«List«QueryInvoiceResVO»» | 201 | Created |  | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«List«QueryInvoiceResVO»»

201

Created

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | array | QueryInvoiceResVO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

array

QueryInvoiceResVO

msg

错误信息

string

version

版本号

string

schema属性说明

QueryInvoiceResVO

| 参数名称 | 参数说明 | 类型 | schema | authTime | 授权时间 | string |  | authTimeTimestamp | 授权时间戳 | integer(int64) |  | autoInvoiceType | 开票类型 0-手动开票 1-自动开票 | integer(int32) |  | buyerCountry | 买家所在国家 | string |  | buyerDetail | 收件人城市,省份 | string |  | buyerName | 联系人 | string |  | cancelInvoiceMsg | 取消发票原因 | string |  | canceledTime | 取消时间 | string |  | canceledTimeTimestamp | 取消时间戳 | integer(int64) |  | cnpj | 税号 | string |  | cosDanfe | cos DANFE | string |  | cosDanfeEtiqueta | cos Simplified DANFE - Label | string |  | cosDanfeSimples | cos Simplified DANFE | string |  | cosXml | cos xml | string |  | danfe | DANFE | string |  | danfeEtiqueta | Simplified DANFE - Label | string |  | danfeSimples | Simplified DANFE | string |  | detail | 详情 | string |  | errorMsg | 错误信息 | string |  | hasIbptToken | 是否有IBPT数据0：否 1：是 | integer(int32) |  | id | 主键ID | integer(int64) |  | ie | ie | string |  | invoiceAccountId | 发票账号id | integer(int64) |  | invoiceKey | 发票密钥key | string |  | invoiceNumber | 平台发票号 | string |  | invoicePendingTime | 进入退票中时间 | string(date-time) |  | invoiceState | 状态,pending:退票中,issued:已退票,error:退票错误,disapproved:拒绝退票 | string |  | invoiceTaxes | 发票税额总计 | number(double) |  | invoiceValue | 发票金额 | number(double) |  | isReissuedInvoice | 是否是重开发票 0：否 1：是 | integer(int32) |  | issuedTime | 开票时间 | string |  | issuedTimeTimestamp | 开票时间戳 | integer(int64) |  | motive | 状态原因 | string |  | nprot | 巴西税务局结果的发票号 | string |  | parentId | 父id | integer(int64) |  | productTotal | 产品总金额 | number(double) |  | returnedTime | 退票时间 | string |  | returnedTimeTimestamp | 退票时间戳 | integer(int64) |  | seriesNumber | 序列号 | string |  | state | 状态,issued:开票,returned:退票,canceled:取消 | string |  | taxCode | 税号 | string |  | taxes | 税率 | string |  | xml | xml地址 | string |  | xmlContent | xml内容 | string |  |
参数名称

参数说明

类型

schema

authTime

授权时间

string

authTimeTimestamp

授权时间戳

integer(int64)

autoInvoiceType

开票类型 0-手动开票 1-自动开票

integer(int32)

buyerCountry

买家所在国家

string

buyerDetail

收件人城市,省份

string

buyerName

联系人

string

cancelInvoiceMsg

取消发票原因

string

canceledTime

取消时间

string

canceledTimeTimestamp

取消时间戳

integer(int64)

cnpj

税号

string

cosDanfe

cos DANFE

string

cosDanfeEtiqueta

cos Simplified DANFE - Label

响应示例

#### 根据邮编获取城市信息

接口地址 /open-api/v2/invoice/city-info/get-by-cep

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``

请求参数

| 参数名称 | 参数说明 | 请求类型 | 是否必须 | 数据类型 | schema | cep | 邮编 | body | true | string |  |
参数名称

参数说明

请求类型

是否必须

数据类型

schema

cep

邮编

body

true

string

响应状态

| 状态码 | 说明 | schema | 200 | OK | 返回类«CountryBaseDataVO» | 401 | Unauthorized |  | 403 | Forbidden |  | 404 | Not Found |  |
状态码

说明

schema

200

OK

返回类«CountryBaseDataVO»

401

Unauthorized

403

Forbidden

404

Not Found

响应参数

| 参数名称 | 参数说明 | 类型 | schema | code | 默认0代表成功 | integer(int32) | integer(int32) | data | data数据 | CountryBaseDataVO | CountryBaseDataVO | msg | 错误信息 | string |  | version | 版本号 | string |  |
参数名称

参数说明

类型

schema

code

默认0代表成功

integer(int32)

integer(int32)

data

data数据

CountryBaseDataVO

CountryBaseDataVO

msg

错误信息

string

version

版本号

string

schema属性说明

CountryBaseDataVO

| 参数名称 | 参数说明 | 类型 | schema | bairro | 区名 | string |  | cep | 邮编 | string |  | complemento |  | string |  | ddd | 电话区号 | string |  | gia |  | string |  | ibge | 城市代码 | string |  | id | id | integer(int32) |  | localidade | 城市名称 | string |  | logradouro |  | string |  | siafi |  | string |  | simpleCep | 不含特殊符号的邮编 | string |  | uf | 州 | string |  |
参数名称

参数说明

类型

schema

bairro

区名

string

cep

邮编

string

complemento

string

ddd

电话区号

string

gia

string

ibge

城市代码

string

id

id

integer(int32)

localidade

城市名称

string

logradouro

string

siafi

string

simpleCep

不含特殊符号的邮编

string

uf

州

响应示例

### 四、FAQ

1、CityCode 获取方式如下几种方式：

- 复制 UpSeller 的数据，表结构如下
- 复制数据 t_country_city_code
- 从卖家平台获取；
- 用 API 根据邮编查询（/open-api/v2/invoice/city-info/get-by-cep）；
- 从外部接口查询
2、origin，固定值如下：

3、unit：产品单位，固定值"UN", "KG", "PAR", "KIT"，加上从Mercado之类平台同步的，"UN","KG","PAR","KIT","AMPOLA","BALDE","BANDEJ","BARRA","BISNAG","BLOCO","BOBINA","CAPS","CART","CENTO","CJ","CM","CM2","CX","CX10","CX100","CX15","CX2","CX20","CX25","CX3","CX5","CX50","DISP","TUBO","UNID"

4、ncm：编码，可以导出一份 t_ibpt 表数据；

5、税局不接受特殊字符，过滤方法如下

6、taxationType，公司税务类型映射

7、请求开票接口后，需要调用接口触发UP的定时任务，开票才会及时，http://xxxxxx:10028/api/crontab/check-invoice-receipt?invoiceAccountId=输入发票账号id&sec=30&puidStr=输入puid；

8、xml 校验地址：https://www.sefaz.rs.gov.br/nfe/nfe-val.aspx

9、查询 ibge code 地址：https://www.ibge.gov.br/explica/codigos-dos-municipios.php

10、查询城市和区地址：https://buscacepinter.correios.com.br/app/cep/index.php

