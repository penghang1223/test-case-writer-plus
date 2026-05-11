# 一、需求背景

进口发票 案例

[附件: 35260160719718000164550050000000261225118012.xml]

XML区别介绍：

## 1、idDEST = 3, 代表收票人， 在海外

![GBhPdCtD2of4.png](images/GBhPdCtD2of4.png)

## 2、开票方， 开票公司， 收票方为海外 主体

![P4yLdetvso8U.png](images/P4yLdetvso8U.png)

收票方字段

| idEstrangeiro | 外国人的身份识别号。 | xNome | 收票方名称， 供应商名称 | enderDest | 地址信息 | cPais | 国家代码 | xPais | 国家名称 | UF | 境外地址 填 EX | cMUN | 9999999, 境外城市通用编码 | xMun | EXTERIOR， 境外城市通用名称 |
idEstrangeiro

外国人的身份识别号。

xNome

收票方名称， 供应商名称

enderDest

地址信息

cPais

国家代码

xPais

国家名称

UF

境外地址 填 EX

cMUN

9999999, 境外城市通用编码

xMun

EXTERIOR， 境外城市通用名称

3、清关信息

![Hn70dHEmPoW4.png](images/Hn70dHEmPoW4.png)

[嵌入表格]

进口关税 II

![CXN1dmAq4o6N.png](images/CXN1dmAq4o6N.png)

# 二、功能概述

1、手动导入， 和自动导入 支持进口发票的导入

2、列表页， 进口发票的展示

![IMqmdMRyJo5l.png](images/IMqmdMRyJo5l.png)

导入判断：判断iddest = 3， 且 开票方和 公司一致。 存储数据

列表：展示一致， 但xml结构不一致

报表计算： 支持纳入报表计算。

注意事项： 导入接口， 解析逻辑。 采购， 

# 三、需求描述

## 3.1 支持导入， 自动导入 进口发票

导入发票的判断条件

1、 能够解析XML

2、inddest = 3

3、<emit> <cnpj> 在该puid下， 有创建成功。（开票方在公司）

## 3.2 列表页

区别点：

|  |  | Invoice Account | 取 <emit>中信息 | Invoice value | 取 vNF | 操作 | 生成采购单导出XML |
Invoice Account

取 <emit>中信息

Invoice value 

取 vNF

操作

生成采购单

导出XML

