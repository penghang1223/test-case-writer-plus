目录

- 一、前置准备
- 二、接入流程
- 三、接口详情
-       授权校验
-       开票
-       取消发票
-       开退票
-       根据uuid查询发票
-       根据uuid列表查询发票
-       根据invoiceKey查询发票
-       根据invoiceKey批量查询发票
-       根据邮编获取城市信息
-       公司列表
-       公司详情
-       获取税种列表信息
-       获取税种详情
- 四、FAQ
### 一、前置准备

环境说明

[嵌入表格]

验签
暂无
公共请求头

[嵌入表格]

注意事项

1. 获取 UpSeller 开票 API Token 的权限需要购买 UpSeller 入门版及更高级别套餐后才会开启；
1. 开票接口参数较多，部分字段的说明和资料，提供在文档末尾的 FAQ 中；
卖家管理 API Token
参考：如何获取 UpSeller 开票 API Token

限制

1. 查询接口限流：全局 100 QPS，超限返回 【Too Many Requests】；
1. 开票接口不限流；
1. UpSeller 免费版用户：接口报错返回【UpSeller 免费版暂无使用“API Token”的权限， 请前往UpSeller升级成付费版】；
接口列表

[嵌入表格]

### 二、接入流程

![B7mpdY85Ho4w.png](images/B7mpdY85Ho4w.png)

### 三、接口详情

#### 授权校验

接口地址 /open-api/v1/invoice/validate-auth
请求方式 GET
consumes ` produces ["/"]`
接口描述 ``
请求参数
暂无
响应状态

[嵌入表格]

响应参数

[嵌入表格]

响应示例

#### 开票

接口地址 /open-api/v1/invoice/issue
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

接口地址 /open-api/v1/invoice/cancel-invoice
请求方式 POST
consumes ["application/json"]
produces ["*/*"]
接口描述 ``
请求参数

[嵌入表格]

schema属性说明
CancelReqVO

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

响应示例

#### 开退票

接口地址 /open-api/v1/invoice/return-invoice
请求方式 POST
consumes ["application/json"]
produces ["*/*"]
接口描述 ``
请求参数

[嵌入表格]

schema属性说明
InvoiceReturnReqVO

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

响应示

#### 根据uuid查询发票

接口地址 /open-api/v1/invoice/get-by-uuid
请求方式 GET
consumes ` produces ["/"]`
接口描述 ``
请求参数

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
QueryInvoiceResDTO

[嵌入表格]

QueryInvoiceResVO

[嵌入表格]

响应示例

#### 根据uuid列表查询发票

接口地址 /open-api/v1/invoice/batch-by-uuid

请求方式 POST

consumes ["application/json"]

produces ["*/*"]

接口描述 ``
请求参数

[嵌入表格]

schema属性说明
BatchUuidQueryVO

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
QueryInvoiceResDTO

[嵌入表格]

QueryInvoiceResVO

[嵌入表格]

响应示例

#### 根据invoiceKey查询发票

接口地址 /open-api/v1/invoice/get-by-invoice-key

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``
请求参数

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
QueryInvoiceResVO

[嵌入表格]

响应示例

#### 根据invoiceKey批量查询发票

接口地址 /open-api/v1/invoice/get-by-invoice-key

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``
请求参数

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
QueryInvoiceResVO

[嵌入表格]

响应示例

#### 根据邮编获取城市信息

接口地址 /open-api/v1/invoice/city-info/get-by-cep

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``
请求参数

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
CountryBaseDataVO

[嵌入表格]

响应示例

#### 公司列表

接口地址 /open-api/v1/invoice/account/list
请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``
请求参数
暂无
响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
InvoiceAccountListVO

[嵌入表格]

响应示例

#### 公司详情

接口地址 /open-api/v1/invoice/account/detail

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``
请求参数

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
InvoiceAccountDetailVO

[嵌入表格]

InvoiceAccountTax

[嵌入表格]

响应示例

#### 获取税种列表信息

接口地址 /open-api/v1/invoice/tax/list

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``
请求参数
暂无
响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
InvoiceTaxListVO

[嵌入表格]

响应示例

#### 获取税种详情

接口地址 /open-api/v1/invoice/tax/detail

请求方式 GET

consumes ``

produces ["*/*"]

接口描述 ``
请求参数

[嵌入表格]

响应状态

[嵌入表格]

响应参数

[嵌入表格]

schema属性说明
InvoiceTaxVO

[嵌入表格]

响应示例

### 四、FAQ

1、CityCode 获取方式如下几种方式：

- 复制 UpSeller 的数据，表结构如下
- 复制数据 t_country_city_code
- 从卖家平台获取；
- 用 API 根据邮编查询（/open-api/v1/invoice/city-info/get-by-cep）；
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

