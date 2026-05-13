| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 边缘 |  |  |  | 2026-04-21 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

边缘

2026-04-21

# 一、项目背景

## 背景介绍

目前有用户反馈了发票买家/接受方为CNPJ的时候，因为买家是转售方，这个时候IPI不应该计入ICMS的税基进行计算ICMS的税额，所以需要在系统中增加销售终端的选项，来判断买家是转售方还是最终消费者，以及对应的XML字段的变动相关规则。

如果买家是企业且为了再次销售或生产，为了避免“税上加税（双重征税）”，IPI 不属于 ICMS 的计税范畴。

如果买家是最终消费者（即这笔交易是该商品流通环节的终点），那么 IPI 就被视为商品总成本的一部分，必须计入 ICMS 基数。

![feishu_VxdSdTpzbo1x.png](images/feishu/feishu_VxdSdTpzbo1x.png)

目前48460用户在导入采购发票之后进行采购退票，由于开采购退票的公司使用simple税种退票IPI是纳入ICMS计算并且不能单独列IPI税费，此时采购发票的ICMS是不包含IPI，但是采购退票的退票中ICMS是包含IPI，需要增加一个其他附加费用的编辑展示，并且退票的时候选择销售终端为0，允许用户手动编辑其他附加费（把IPI纳入其他附加费用）用并备注说明

采购发票的key35260305388725000384550110003576561681581304
XML文件：

[附件: 35260305388725000384550110003576561681581304-NFe.xml]

开具的采购退票的key：42260359995566000143550030000057871699073101
XML文件：

[附件: 42260359995566000143550030000057871699073101.xml]

![feishu_A2MXd5lEloKW.png](images/feishu/feishu_A2MXd5lEloKW.png)

正确的退票文件

[附件: Leandro发票 Gmail - Chamado nº_ #0326-009764 ref. Customer Success - SAC - Lojista - Clique e Resolve - Buba e Buba Care.pdf]

# 二、需求说明

## 订单增加“销售终端”设置（只有BR,US站点）

1）订单详情中，当收件人地址中“州税号（IE）”字段有值的时候，下方展示消费终端字段，以及编辑按钮

- Consumidor fina字段的值：订单创建默认是Final Consumer，
- 如果创建手工单取消勾选“Consumidor fina”或者订单手动编辑选择了“Resale or Industrial use”的时候；Consumidor fina字段的值展示Resale or Industrial use
![feishu_DFukdE6mooon.png](images/feishu/feishu_DFukdE6mooon.png)

2）创建，编辑手工单页面，当收件人信息中勾选了“需要开票（NF-E）”，且Tax number类型选择CNPJ的时候，下方展示“Consumidor final”选项

- “Consumidor final”选项默认是勾选状态，此时Consumidor fina字段的值为：Final Consumer
- “Consumidor final”选项取消勾选时，此时Consumidor fina字段的值为：Resale or Industrial use
![feishu_FYyvd6ox8oZR.png](images/feishu/feishu_FYyvd6ox8oZR.png)

## 不同的销售终端影响

[嵌入表格]

说明：

1. <ICMSUFDest> 的设立依据是巴西宪法修正案 EC 87/2015。该法律规定，如果货物卖给外州的最终用户，为了平衡各州之间的税收，卖家需要计算并支付出发州和到达州之间的税率差。
- 逻辑： 如果 indFinal = 0，说明买家还会把这件商品再次销售。
- 税务处理： 在这种情况下，买家（转售商）在以后卖出商品时会自行缴纳 ICMS。因此，作为卖家的你，不需要在当前这一步替目的地州预扣这笔税款。
1. 只有满足以下“三合一”条件，才拼装 <ICMSUFDest>：
只有当 XML 同时满足以下三个条件时，该节点才是强制性的：

- 跨州交易： idDest = 2 (Operação interestadual)。
- 终端消费者： indFinal = 1 (Consumidor final)。
- 非 ICMS 纳税人： indIEDest = 9 (Não Contribuinte)。
### 2.1 simple发票的ICMS计算调整：

参考文档：

[嵌入表格]

### 2.2 simple发票的Total计算验证

[嵌入表格]

### 2.3 Normal发票的ICMS计算调整：

[嵌入表格]

### 2.4 Normal发票的Total计算验证

[嵌入表格]

## 

## 在采购发票点击退票的弹窗中增加“其他信息补充”模块

其中包含：销售终端，其他费用金额，发票备注3个字段，具体解释内容如下

![feishu_AF63dfB3Gozn.png](images/feishu/feishu_AF63dfB3Gozn.png)

| 字段 | 说明 | 对应xml字段 | 图片说明 | 销售终端 | 必填，根据采购发票的indFinal的值，默认选择对应的选项，允许用户修改例如采购发票的indFinal=0，则退票的销售终端默认选择“转售或工业化交易”采购发票的indFinal=1，则退票的销售终端默认选择“销售最终消费者” | indFinal |  | 其他费用金额 | 非必填，未填写默认为0，填写最多13位整数，小数位2个填写的值会展示在xml的total节点下vOutro字段中，并更新vNF值的计算结果Danfe中OUTRAS DESPESAS字段 | vOutro |  | 发票备注 | 非必填，未填写默认为空，不展示此字段填写最多5000字，不限制填文字格式填写的值会展示在infAdic节点下infCpl字段中Danfe中Inf. Contribuinte字段备注与现有税种备注，先展示此处填写的内容 | infCpl |  |
字段

说明

对应xml字段

图片说明

销售终端

- 必填，根据采购发票的indFinal的值，默认选择对应的选项，允许用户修改
- 例如采购发票的indFinal=0，则退票的销售终端默认选择“转售或工业化交易”
- 采购发票的indFinal=1，则退票的销售终端默认选择“销售最终消费者”
indFinal

![feishu_TOtddfNAOoht.png](images/feishu/feishu_TOtddfNAOoht.png)

其他费用金额

- 非必填，未填写默认为0，
- 填写最多13位整数，小数位2个
- 填写的值会展示在xml的total节点下vOutro字段中，并更新vNF值的计算结果
- Danfe中OUTRAS DESPESAS字段
vOutro

![feishu_OOSTdvPLco3k.png](images/feishu/feishu_OOSTdvPLco3k.png)

![feishu_DRUqd5PH2ozF.png](images/feishu/feishu_DRUqd5PH2ozF.png)

发票备注

- 非必填，未填写默认为空，不展示此字段
- 填写最多5000字，不限制填文字格式
- 填写的值会展示在infAdic节点下infCpl字段中
- Danfe中Inf. Contribuinte字段
- 备注与现有税种备注，先展示此处填写的内容
infCpl

![feishu_SzGCduvQMoMQ.png](images/feishu/feishu_SzGCduvQMoMQ.png)

![feishu_SHaMdeeLGoK4.png](images/feishu/feishu_SHaMdeeLGoK4.png)

## 历史数据的处理

历史数据的处理：上线后近期订单以及新增/编辑手工单都会展示“销售终端”字段。

历史数据：

功能上线后：当前所有采购发票中—已导入的发票点击“退票”操作后的弹窗均展示新增的“其他信息补充”模块

## 操作日志

| 功能名称 | 一级模块 | 二级/三级模块 | 数据编码 | 操作 | 操作详情 | 操作页面入口 | 创建手工单 | 订单 | 手工订单 | 订单号 | 创建 | 创建 :[店铺:{store name};手工订单:{orderid};销售终端：{最终消费者/转售}；创建成功] | 创建手工单，且修改销售终端的值 | 编辑手工单 | 订单 | 手工订单 | 订单号 | 编辑 | 编辑 :[店铺:{store name};手工订单:{orderid};销售终端：{最终消费者/转售}；编辑成功] | 编辑手工单，且修改销售终端的值 | 订单详情 | 订单 | 订单处理 | 订单号 | 编辑 | 编辑 :[订单:UPH226581;状态:{status};子状态:{status};收件人:CONSUMIDOR NAO IDENTIFICADO;公司名称:;地址1:1111111;地址2:-;州:1;邮编:1]（目前已有，在此基础上增加销售终端：{最终消费者/转售}的记录） | 编辑订单详情的收件人地址，并提交成果 |
功能名称

一级模块

二级/三级模块

数据编码

操作

操作详情

操作页面入口

创建手工单

订单

手工订单

订单号

创建

创建 :[店铺:{store name};手工订单:{orderid};销售终端：{最终消费者/转售}；创建成功]

创建手工单，且修改销售终端的值

编辑手工单

订单

手工订单

订单号

编辑

编辑 :[店铺:{store name};手工订单:{orderid};销售终端：{最终消费者/转售}；编辑成功]

编辑手工单，且修改销售终端的值

订单详情

订单

订单处理

订单号

编辑

编辑 :[订单:UPH226581;状态:{status};子状态:{status};收件人:CONSUMIDOR NAO IDENTIFICADO;公司名称:;地址1:1111111;地址2:-;州:1;邮编:1]（目前已有，在此基础上增加销售终端：{最终消费者/转售}的记录）

编辑订单详情的收件人地址，并提交成果

# 三、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

是

统计需求

否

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

否

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

