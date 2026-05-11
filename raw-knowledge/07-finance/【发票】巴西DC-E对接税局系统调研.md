[嵌入表格]

# 一、背景介绍

![XozydZaMWoFh.png](images/XozydZaMWoFh.png)

![Bx5HdIi5KohJ.png](images/Bx5HdIi5KohJ.png)

全国范围强制实施：2026年4月6日。 在此日期之后，所有原本需要附带“纸质声明”的包裹，必须改为附带经 SEFAZ（州财政厅）数字授权的 DC-e 电子文档。

目前有部分用户是不使用CNPJ开票，以及巴西Correios不开票，变成巴西邮政不限制NF-E，但是需要开具DC-E，所以需要提供开具DC-E票据的能力，直接对接税局。

专门用于无需开具 NF‑e 的货物运输场景（如个人寄件、非 ICMS 纳税人、免税 / 小额等），作为运输合规凭证。

## 竞品调研/平台调研

Webmania已提供测试版DC-E开具接口

webmania有3个DC-E发票的接口：DC-E的开具，查询和取消3个接口

![GrX3dLbAQoEQ.png](images/GrX3dLbAQoEQ.png)

税局包含6个相关接口

BLING以及TINY 都已经支持DC-E的开具，但是都仅支持CNPJ的开具，不支持CPF

1. BLING：
- 第一步：检查证书环境 进入 Configurações (齿轮图标) > Certificado Digital > Configurações de Certificado Digital。确认 A1 证书状态为 "Válido"。
- 第二步：设置“非纳税人”身份 进入 Configurações > Empresa > Dados da Empresa。在 "Indicador de I.E." 选项中，必须选择 "2 - Contribuinte isento" 或 "9 - Não Contribuinte"。这是触发 DC-e 而非 NF-e 的开关。 Isento（免除）/ Não Contribuinte（非纳税人）
- 第三步：执行签发
1. 前往 Vendas > Pedidos de Venda。
1. 选中一个订单，点击右侧的 "Gerar nota"（虽然它是声明，但在 Bling 逻辑里属于发货凭证生成）。
1. 系统会识别该订单不具备开具 NF-e 的条件，此时会弹出 "Gerar Declaração de Conteúdo Eletrônica" 的选项。
1. 点击后，系统会调用您的 A1 证书进行电子签名并发送至税务局。
1. 成功后，点击 "Imprimir DACE"，您会看到一个带有 二维码 (QR Code) 的正式文档。
1. TINY：
第一步：安装 DC-e 扩展（如果还没看到选项） 进入 Início > Configurações > Extensões。搜索 "Declaração de Conteúdo Eletrônica" 并安装。

第二步：配置 A1 证书 进入 Configurações > Vendas > Certificado Digital。确保 A1 证书已上传。

第三步：物流通道配置 进入 Configurações > Vendas > Logística。点击您使用的物流商（如 Correios）。 在设置页面寻找 "Forma de emissão da declaração de conteúdo"，将其改为 "Eletrônica (DC-e)"。

第四步：路径： Vendas (销售) > Expedição (发货/调度)。

操作： 1. 选中那些没有关联发票（或者你打算以个人/非纳税人身份发货）的订单。 2. 点击 "Imprimir" (打印) 按钮。 3. 在下拉选项中选择 "Declaração de Conteúdo" (内容声明)。

# 二、项目概述

功能概述

1. DC-e 类型发票接口对接（公司CNPJ/自然人cpf/identificacao_alternativ），包括开票、取消发票
1. 检查服务状态
预期收益

1. 符合政府的合规要求
1. 先提供DC-E的开票能力，待后续反馈再决定是否与订单功能耦合
名词解释

DC-E规范手册

[附件: Manual DC-e – Visão Geral.pdf]

1. DCE ：
全称是 Documento Auxiliar da Declaração de Conteúdo Eletrônica（电子货物声明辅助文档）。

1. DACE：
 DC-e 是存储在税局服务器上的 XML 数字文件， DACE 就是将这些数据打印出来的 PDF/纸质单据。

对于卖家和物流环节，DACE 有三个不可替代的作用：

• 随货通行：巴西法律规定，没有 NF-e（发票）或 DACE（声明）的包裹不得在公路上运输。DACE 必须贴在包裹外面。

• 人工校验：它以人类可读的表格形式展示了发件人、收件人和货物清单。

• 数字索引：它印有一个 44 位的接入码 (Chave de Acesso) 和一个 二维码 (QR-Code)。税务稽查员只需扫码，即可秒速调出税局系统里的原始 XML 数据进行比对

1. DC-E的访问密钥
由电子内容申报单（DCe）格式中的各字段拼接而成

[嵌入表格]

1. XML文件格式：
新方法只有参数“dceDadosMsgZip”，其中包含在GZip标准中压缩的消息“DCe”，其中压缩结果转换为Base64。

1. 
# 三、需求说明

详细说明需求的流程和内容

## 1. 创建发票账号

创建发票账号流程与现有流程一致，使用 Webmania API 创建公司信息，并验证 A1 证书有效性。

注意：Upseller 需要存储 A1 证书

## 2. 开票

![K6A0dfhr9o5Z.png](images/K6A0dfhr9o5Z.png)

![CxYwdqqTjoVc.png](images/CxYwdqqTjoVc.png)

### 3.1 接口调用

#### 接口类型

新方法只有参数“dceDadosMsgZip”，其中包含在GZip标准中压缩的消息“DCe”，其中压缩结果转换为Base64。

#### 接口地址

![VHIXd5J0ooFC.png](images/VHIXd5J0ooFC.png)

webmania对接文档：https://webmania.com.br/docs/rest-api-dce/#emitir-dce

生成XML请求头文件http://www.w3.org/TR/xmldsig-core/

Webmania的XML文件的字段

税局对接：

税局XML文件：

[附件: Manual DC-e – Anexo I – Leiaute DC-e e Regras de Validação  (5).pdf]

税局XML的组装对照表：

接口文档地址：（生产环境）

[嵌入表格]

接口文档地址：（测试环境）

[嵌入表格]

#### API文档字段类型说明

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Descrição/Observação | AP01 | DCe | G | - | xml | 1 | - | seguindo definição do documento Manual – Anexo I – Leiaute e Regras de Validação da DCe . Conjunto de DCe transmitidas (máximo de 1 DCe), | 字段编号/序列 | 字段/标签名称 | 元素类型：代表一个“组” | 父级节点 | 数据类型N：数字C：字符D：日期 | 出现频次1: 必须出现且只能出现 1 次。0-1: 可选，最多 1 次。1-N: 必须出现 1 次或多次（循环） | 长度限制 | 描述与备注“按照《手册 - 附件 I - DC-e 布局与校验规则》的定义。”“传输的一组 DC-e（最多 1 个 DC-e）。” |
#

Campo

Ele

Pai

Tipo

Ocor.

Tam.

Descrição/Observação

AP01

DCe

G

-

xml

1

-

seguindo definição do documento Manual – Anexo I – Leiaute e Regras de Validação da DCe . Conjunto de DCe transmitidas (máximo de 1 DCe),

字段编号/序列

字段/标签名称

 元素类型：代表一个“组”

父级节点

数据类型

N：数字

C：字符

D：日期

出现频次

1: 必须出现且只能出现 1 次。

0-1: 可选，最多 1 次。

1-N: 必须出现 1 次或多次（循环）

长度限制

描述与备注

“按照《手册 - 附件 I - DC-e 布局与校验规则》的定义。”

“传输的一组 DC-e（最多 1 个 DC-e）。”

接口对接流程

[画板/思维导图]

## 4.涉及功能

### 4.1 发票设置—新增巴西发票DC-E

包含CPF列表管理（CPF绑定店铺）1个店铺可以关联1个CNPJ+1个CPF；CPF的证明需要Gov.br 账号认证/A1证书

CNPJ+A1证书/CPF+A1证书开具发票

税局XML文件：

[附件: Manual DC-e – Anexo I – Leiaute DC-e e Regras de Validação  (5).pdf]

税局XML的组装对照表：

税局XML示例：

[附件: dce.xml]

![KhwjdUvxYonc.png](images/KhwjdUvxYonc.png)

![MypBdhBfqoUT.png](images/MypBdhBfqoUT.png)

![Jxvtd7Eacohb.png](images/Jxvtd7Eacohb.png)


4.2.4. 数字签名标准 发送至州税局（SEFAZ）门户网站的信息均为按 XML 标准制作的电子文档，且必须使用包含以下主体 CNPJ（企业税号） 的数字证书进行数字签名：州税局（SEFAZ）、电商平台（Marketplace） 或 DC-e 的开具用户（即发送方）。

### 4.2 DC-E开票

1）输入：税局XML的组装对照表：

税局XML示例：

[附件: dce.xml]

税局会先压缩，然后再生成访问密钥返回

2）返回：接口是同步处理

税局回传信息包含protDCE则代表授权成功

<chDCe>访问密钥（查询状态使用）

<nProt>授权协议号（取消发票使用）

![XKdtdXGNXo0L.png](images/XKdtdXGNXo0L.png)

![E5Oydsc0losv.png](images/E5Oydsc0losv.png)

### 4.3 DC-E取消

![RvsydSQWnotF.png](images/RvsydSQWnotF.png)

1）输入：

<nProt>授权协议号与取消事件“11011”，取消原因

2）返回：

取消结果说明(xEvento）

### 4.4 DC-E状态查询

![O072dhS8monA.png](images/O072dhS8monA.png)

1）输入：访问密钥

使用授权返回的访问密钥去查询<chDCe>

![InpAdt9NfoF5.png](images/InpAdt9NfoF5.png)

2）返回：同步

包含查询结果的xml文件，解析xml

cStat100为授权状态；cStat101代表取消状态

### 4.5 DC-E服务状态查询

![TSTGd9ezvoP0.png](images/TSTGd9ezvoP0.png)

1）输入：

环境，州代码

2）返回：

情况代码“107-服务在运行”、

“108-服务暂时停止”

“109-服务意外停止”

开DC-E是否分州请求

### 4.6 生成DACE

DACE和二维码生成：

[附件: Manual DCe – Anexo II –  Especificações Técnicas da DACE e QR-Code (1).pdf]

生成二维码

![MA6ndgWkNoS8.png](images/MA6ndgWkNoS8.png)

生成条形码

![R7JqdKohFovI.png](images/R7JqdKohFovI.png)

DACE示范

![AvNKd8WSxoC6.png](images/AvNKd8WSxoC6.png)

# 四、参考资料

DC-E税局链接：https://dfe-portal.svrs.rs.gov.br/Dce/Documentos#

DC-E规范文档：

[附件: Manual DC-e – Visão Geral.pdf]

税局XML文件：

[附件: Manual DC-e – Anexo I – Leiaute DC-e e Regras de Validação  (5).pdf]

税局XML的组装对照表：

税局XML示例：

[附件: dce.xml]

DACE和二维码生成：

[附件: Manual DCe – Anexo II –  Especificações Técnicas da DACE e QR-Code (1).pdf]

税局DCE状态查询页面：https://sped.fazenda.pr.gov.br/webservices/sped/dce/completa

税局xml字段说明：https://dfe-portal.svrs.rs.gov.br/DCE/ConsultaSchema

Webmania接口:https://webmania.com.br/docs/rest-api-dce/#download-xml-pdf

# 五、非功能需求

请按表格填写

[嵌入表格]

