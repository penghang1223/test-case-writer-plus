---

## 一、整体结构对应关系

---

## 二、字段对照详细表

### 2.1 顶层参数 (Root)

| JSON 字段 | XML 路径 | 必填 | 类型 | 入参条件/约束 | 字段含义 | 数据来源 | 备注 | ID | - | 否 | string | 1-100字符 | 外部控制ID | 用户系统 | 不写入XML，用于回调追踪 | ambiente | /ide/tpAmb | 是 | number | 1=生产, 2=测试 | 环境类型 | 用户请求 | 1=Produção, 2=Homologação | url_notificacao | - | 否 | url | ≤500字符 | Webhook回调URL | 用户系统 | Webmania特有，不写入XML | solicitacao | - | 条件 | json | ≤2000字符 | Fisco应用数据 | 用户系统 | 仅当企业类型为Fisco时必填 |
JSON 字段

XML 路径

必填

类型

入参条件/约束

字段含义

数据来源

备注

ID

-

否

string

1-100字符

外部控制ID

用户系统

不写入XML，用于回调追踪

ambiente

/ide/tpAmb

是

number

1=生产, 2=测试

环境类型

用户请求

1=Produção, 2=Homologação

url_notificacao

-

否

url

≤500字符

Webhook回调URL

用户系统

Webmania特有，不写入XML

solicitacao

-

条件

json

≤2000字符

Fisco应用数据

用户系统

仅当企业类型为Fisco时必填

---

### 2.2 发货方 (emitente) ↔ <emit>

| JSON 字段 | XML 路径 | 必填 | 类型 | 入参条件/约束 | 字段含义 | 数据来源 | 备注 | cnpj | /emit/CNPJ | 条件 | string | 14位数字 | CNPJ(公司) | 用户系统 | 三选一：cnpj/cpf/identificacao_alternativa | cpf | /emit/CPF | 条件 | string | 11位数字 | CPF(个人) | 用户系统 | 三选一，与cnpj互斥 | identificacao_alternativa | /emit/idEstrangeiro | 条件 | string | 2-20字符 | 替代ID(外国人等) | 用户系统 | 三选一，无CPF/CNPJ时使用 | razao_social | /emit/xNome | 条件 | string | 2-60字符 | 公司名称 | 用户系统 | 必填当cnpj存在 | nome_completo | /emit/xNome | 条件 | string | 2-60字符 | 姓名 | 用户系统 | 必填当cpf或identificacao_alternativa存在 | logradouro | /emit/enderEmit/xLgr | 条件 | string | 2-60字符 | 地址街道 | 用户系统 | 可通过CEP自动填充 | numero | /emit/enderEmit/nro | 是 | string | 1-60字符 | 地址号码 | 用户系统 | 无号码时填S/N | complemento | /emit/enderEmit/xCpl | 否 | string | 1-60字符 | 地址补充 | 用户系统 | - | bairro | /emit/enderEmit/xBairro | 条件 | string | 2-60字符 | 社区/街区 | 用户系统 | 可通过CEP自动填充 | codigo_municipio | /emit/enderEmit/cMun | 条件 | string | 7位数字 | IBGE城市代码 | 用户系统 | 可通过CEP自动填充，格式：4106902 | municipio | /emit/enderEmit/xMun | 条件 | string | 2-60字符 | 城市名称 | 用户系统 | 可通过CEP自动填充 | uf | /emit/enderEmit/UF | 条件 | string | 2字符 | 州缩写 | 用户系统 | 可通过CEP自动填充，如：PR, SP | cep | /emit/enderEmit/CEP | 是 | string | 8位数字 | 邮编 | 用户系统 | 无mask格式 | telefone | /emit/enderEmit/fone | 否 | string | 7-12位数字 | 电话(含DDD) | 用户系统 | - |
JSON 字段

XML 路径

必填

类型

入参条件/约束

字段含义

数据来源

备注

cnpj

/emit/CNPJ

条件

string

14位数字

CNPJ(公司)

用户系统

三选一：cnpj/cpf/identificacao_alternativa

cpf

/emit/CPF

条件

string

11位数字

CPF(个人)

用户系统

三选一，与cnpj互斥

identificacao_alternativa

/emit/idEstrangeiro

条件

string

2-20字符

替代ID(外国人等)

用户系统

三选一，无CPF/CNPJ时使用

razao_social

/emit/xNome

条件

string

2-60字符

公司名称

用户系统

必填当cnpj存在

nome_completo

/emit/xNome

条件

string

2-60字符

姓名

用户系统

必填当cpf或identificacao_alternativa存在

logradouro

/emit/enderEmit/xLgr

---

### 2.3 收货方 (cliente) ↔ <dest>

| JSON 字段 | XML 路径 | 必填 | 类型 | 入参条件/约束 | 字段含义 | 数据来源 | 备注 | cnpj | /dest/CNPJ | 条件 | string | 14位数字 | 收货人CNPJ | 用户系统 | 三选一 | cpf | /dest/CPF | 条件 | string | 11位数字 | 收货人CPF | 用户系统 | 三选一 | identificacao_alternativa | /dest/idEstrangeiro | 条件 | string | 2-20字符 | 收货人替代ID | 用户系统 | 三选一 | razao_social | /dest/xNome | 条件 | string | 2-60字符 | 收货人公司名 | 用户系统 | 必填当cnpj存在 | nome_completo | /dest/xNome | 条件 | string | 2-60字符 | 收货人姓名 | 用户系统 | 必填当cpf或ID存在 | email | - | 否 | email | ≤80字符 | 收货人邮箱 | 用户系统 | Webmania特有，不写入XML | logradouro | /dest/enderDest/xLgr | 条件 | string | 2-60字符 | 收货人街道 | 用户系统 | 可通过CEP自动填充 | numero | /dest/enderDest/nro | 是 | string | 1-60字符 | 收货人门牌号 | 用户系统 | 无号码时填S/N | complemento | /dest/enderDest/xCpl | 否 | string | 1-60字符 | 收货人补充地址 | 用户系统 | - | bairro | /dest/enderDest/xBairro | 条件 | string | 2-60字符 | 收货人社区 | 用户系统 | 可通过CEP自动填充 | codigo_municipio | /dest/enderDest/cMun | 条件 | string | 7位数字 | 收货人城市代码 | 用户系统 | 可通过CEP自动填充 | municipio | /dest/enderDest/xMun | 条件 | string | 2-60字符 | 收货人城市 | 用户系统 | 可通过CEP自动填充 | uf | /dest/enderDest/UF | 条件 | string | 2字符 | 收货人州 | 用户系统 | 可通过CEP自动填充；海外=EX | cep | /dest/enderDest/CEP | 是 | string | 8位数字 | 收货人邮编 | 用户系统 | - | telefone | - | 否 | string | 7-12位数字 | 收货人电话 | 用户系统 | 不写入XML | codigo_pais | /dest/enderDest/cPais | 否 | string | 1-4位数字 | 国家代码 | 自动默认 | 默认1058(巴西) | pais | /dest/enderDest/xPais | 否 | string | 2-60字符 | 国家名称 | 自动默认 | 默认Brasil |
JSON 字段

XML 路径

必填

类型

入参条件/约束

字段含义

数据来源

备注

cnpj

/dest/CNPJ

条件

string

14位数字

收货人CNPJ

用户系统

三选一

cpf

/dest/CPF

条件

string

11位数字

收货人CPF

用户系统

三选一

identificacao_alternativa

/dest/idEstrangeiro

条件

string

2-20字符

收货人替代ID

用户系统

三选一

razao_social

/dest/xNome

条件

string

2-60字符

收货人公司名

用户系统

必填当cnpj存在

nome_completo

/dest/xNome

条件

string

2-60字符

收货人姓名

用户系统

必填当cpf或ID存在

email

-

---

### 2.4 运输信息 (transporte) ↔ <transp> + <Transportadora>

| JSON 字段 | XML 路径 | 必填 | 类型 | 入参条件/约束 | 字段含义 | 数据来源 | 备注 | modalidade | /transp/modTrans | 是 | string | 0/Correios, 1/自营, 2/运输公司 | 运输方式 | 用户系统 | - | cnpj_transportadora | /Transportadora/CNPJ | 否 | string | 14位数字 | 运输公司CNPJ | 用户系统 | 当modalidade=2时使用 |
JSON 字段

XML 路径

必填

类型

入参条件/约束

字段含义

数据来源

备注

modalidade

/transp/modTrans

是

string

0/Correios, 1/自营, 2/运输公司

运输方式

用户系统

-

cnpj_transportadora

/Transportadora/CNPJ

否

string

14位数字

运输公司CNPJ

用户系统

当modalidade=2时使用

---

### 2.5 商品明细 (itens) ↔ <det[]>

| JSON 字段 | XML 路径 | 必填 | 类型 | 入参条件/约束 | 字段含义 | 数据来源 | 备注 | descricao | /det/prod/xProd | 是 | string | 1-120字符 | 商品描述 | 用户系统 | - | ncm | /det/prod/NCM | 是 | string | 2或8位数字 | NCM编码 | 用户系统 | 可用2位章节或8位完整码 | quantidade | /det/prod/qCom | 是 | number | 13v4 | 商品数量 | 用户系统 | 最多4位小数 | valor_unitario | /det/prod/vUnCom | 是 | number | 13v8 | 单价 | 用户系统 | 最多8位小数 | informacoes_adicionais | /det/infAdProd | 否 | string | 1-500字符 | 商品附加信息 | 用户系统 | 如：批次号、有效期等 |
JSON 字段

XML 路径

必填

类型

入参条件/约束

字段含义

数据来源

备注

descricao

/det/prod/xProd

是

string

1-120字符

商品描述

用户系统

-

ncm

/det/prod/NCM

是

string

2或8位数字

NCM编码

用户系统

可用2位章节或8位完整码

quantidade

/det/prod/qCom

是

number

13v4

商品数量

用户系统

最多4位小数

valor_unitario

/det/prod/vUnCom

是

number

13v8

单价

用户系统

最多8位小数

informacoes_adicionais

/det/infAdProd

否

string

1-500字符

商品附加信息

用户系统

如：批次号、有效期等

计算字段（自动生成）:

- vProd (总价) = quantidade × valor_unitario
约束限制:

- 单项商品最大值：R$ 100,000.00
- DC-e 总计最大值：R$ 200,000.00
- 最大商品数量：999项
---

### 2.6 附加信息 (informacoes_adicionais) ↔ <infAdic>

| JSON 字段 | XML 路径 | 必填 | 类型 | 入参条件/约束 | 字段含义 | 数据来源 | 备注 | informacoes_adicionais | /infAdic/infCpl | 否 | string | 1-5000字符 | 通用附加说明 | 用户系统 | 面向收货人和税务局 | observacoes[] | /infAdic/obsEmit/xTexto | 否 | array | 1-10项 | 结构化备注 | 用户系统 | 字段+内容格式 | informacoes_adicionais_emitente | - | 否 | string | 1-5000字符 | 发货人附加说明 | 用户系统 | 存放在不同位置 | observacoes_emitente[] | - | 否 | array | 1-10项 | 发货人结构化备注 | 用户系统 | - |
JSON 字段

XML 路径

必填

类型

入参条件/约束

字段含义

数据来源

备注

informacoes_adicionais

/infAdic/infCpl

否

string

1-5000字符

通用附加说明

用户系统

面向收货人和税务局

observacoes[]

/infAdic/obsEmit/xTexto

否

array

1-10项

结构化备注

用户系统

字段+内容格式

informacoes_adicionais_emitente

-

否

string

1-5000字符

发货人附加说明

用户系统

存放在不同位置

observacoes_emitente[]

-

否

array

1-10项

发货人结构化备注

用户系统

-

---

## 三、访问密钥 (Chave de Acesso) 生成规则

访问密钥(chDCe)是44位数字，组成结构如下：

| 位置 | 字段 | XML路径 | 长度 | 说明 | 1-2 | cUF | /ide/cUF | 2 | 州代码(IBGE) | 3-6 | AAMM | - | 4 | 年月(发射日期) | 7-20 | CNPJ | /emit/CNPJ | 14 | 发货人CNPJ | 21-22 | mod | /ide/mod | 2 | 固定99 | 23-25 | serie | /ide/serie | 3 | 系列号 | 26-34 | nDC | /ide/nDC | 9 | DC-e编号 | 35 | tpEmis | /ide/tpEmis | 1 | 发射类型 | 36 | tpEmit | /ide/tpEmit | 1 | 发货人类型 | 37 | nSiteAutoriz | /ide/nSiteAutoriz | 1 | 站点代码 | 38-43 | cDC | /ide/cDC | 6 | 随机数字 | 44 | cDV | /ide/cDV | 1 | 校验位(模块11) |
位置

字段

XML路径

长度

说明

1-2

cUF

/ide/cUF

2

州代码(IBGE)

3-6

AAMM

-

4

年月(发射日期)

7-20

CNPJ

/emit/CNPJ

14

发货人CNPJ

21-22

mod

/ide/mod

2

固定99

23-25

serie

/ide/serie

3

系列号

26-34

nDC

/ide/nDC

9

DC-e编号

35

tpEmis

/ide/tpEmis

1

发射类型

36

tpEmit

/ide/tpEmit

1

发货人类型

37

nSiteAutoriz

/ide/nSiteAutoriz

1

站点代码

tpEmit (发货人类型) 编码:

| 代码 | 类型 | 签名方 | 0 | Fisco应用 | SEFAZ | 1 | Marketplace | Marketplace | 2 | 自有发射 | 用户 | 3 | 运输公司 | 运输公司 |
代码

类型

签名方

0

Fisco应用

SEFAZ

1

Marketplace

Marketplace

2

自有发射

用户

3

运输公司

运输公司

---

## 四、Webmania API 特有字段

以下字段不写入XML，仅用于Webmania API交互：

| 字段 | 用途 | 说明 | url_notificacao | Webhook回调 | 状态变更时POST回调 | ID | 外部追踪 | 用于关联用户系统订单 | email (cliente) | 邮件通知 | 收货人邮箱(不写入XML) | telefone (cliente) | 电话 | 收货人电话(不写入XML) |
字段

用途

说明

url_notificacao

Webhook回调

状态变更时POST回调

ID

外部追踪

用于关联用户系统订单

email (cliente)

邮件通知

收货人邮箱(不写入XML)

telefone (cliente)

电话

收货人电话(不写入XML)

---

## 五、字段必填性速查

必填

- ambiente
- emitente (对象)
- cliente (对象)
- itens (数组，至少1项)
- transporte (对象)
- numero (发货人/收货人)
- cep (发货人/收货人)
条件必填

- cnpj/cpf/identificacao_alternativa (三选一，发货人)
- cnpj/cpf/identificacao_alternativa (三选一，收货人)
- razao_social (当cnpj存在时)
- nome_completo (当cpf或ID存在时)
- solicitacao (当企业类型为Fisco时)
- cnpj_transportadora (当modalidade=2时)
---

## 六、编码与格式

| 项目 | 标准 | XML编码 | UTF-8 | JSON编码 | UTF-8 | 数字无前导零 | 禁止 | 空字符串 | 禁止(不生成tag) | 特殊字符转义 | < → <, & → & | 数字格式 | 无千位分隔符，小数点 | 日期格式 | ISO 8601: YYYY-MM-DDTHH:MM:SS-03:00 |
项目

标准

XML编码

UTF-8

JSON编码

UTF-8

数字无前导零

禁止

空字符串

禁止(不生成tag)

特殊字符转义

< → <, & → &

数字格式

无千位分隔符，小数点

日期格式

ISO 8601: YYYY-MM-DDTHH:MM:SS-03:00

---

文档生成基于：税局DC-e手册 + Webmania REST API文档 + XML实例

