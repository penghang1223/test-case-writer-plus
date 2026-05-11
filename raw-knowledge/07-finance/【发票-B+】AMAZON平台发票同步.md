## 一、系统概述

### 1.1 背景介绍

### 1.2 技术调研

区别点：

1、开启amazon发票导入，从当前月往前追7天（根据任务情况）

2、每天创建6个任务，5个指定发票类型和AUTHORIZED状态的任务，1个不指定类型的CANCEL状态的任务

CUSTOMER_SALE，CUSTOMER_RETURN，REMITTANCE ，SYMBOLIC_REMITTANCE，SYMBOLIC_RETURN。

任务请求示例：

3、任务流程适配

t_invoice_import_task：

platform：新增amazon平台

externalTaskId：记录任务ID，先记录导出任务ID、生成文档ID后替换为文档ID

cosUrl、fileDownloadUrl：需要记录下载的发票类型（amazon不能通过url区分发票类型）

4、发票xml适配

5、amazon-sdk新增4个接口

6、查询、导出适配

### 1.3 名词解释

- amazon平台发票：巴西FBA发票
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

## 二、设计目标

目标：用户可以按店铺维度开启开关，导入amazon平台仓发票，并支持自动导入。

## 三、总体设计

### 3.1 架构设计

无

### 3.2 服务流程交互

![OQlmdcSGDoMo.png](images/OQlmdcSGDoMo.png)

![EwZmdfaCTos0.png](images/EwZmdfaCTos0.png)

amazon限流是按店铺维度，目前自动导入任务是以店铺维度并发处理，任务是串行执行的，针对接口可以先做睡眠等待：

|  | sleep | createInvoicesExport | 60s | getInvoicesExport | 0.5s | getInvoicesDocument | 60s |
sleep

createInvoicesExport

60s

getInvoicesExport

0.5s

getInvoicesDocument

60s

### 3.3 扩展性设计

无

### 3.4 接口设计

无

### 3.5 Kafka设计

无

### 3.6 Mysql设计

无

### 3.7 数据清洗

需跑历史数据、调用amazon接口保存amazon店铺绑定的cnpj。

### 3.8 Redis设计

amazon接口存在限流，需使用redis做限流令牌桶：

|  | 容量 | 速率 | createInvoicesExport | 1 | 60s/个 | getInvoicesExport | 15 | 1s/2个 | getInvoicesDocument | 1 | 60s/1个 |
容量

速率

createInvoicesExport

1

60s/个

getInvoicesExport

15

1s/2个

getInvoicesDocument

1

60s/1个

## 四、预期风险

1、测试与官方文档回复的限流不一致，可能存在限流问题。

![KIf3dQjFioWH.png](images/KIf3dQjFioWH.png)

![HZhEdeLaRoe4.png](images/HZhEdeLaRoe4.png)

2、取消发票不存在回执，无取消时间。

## 五、部署方案

### 5.1 上线方案

<补充上线方案链接，>

### 5.2 降级方案

回滚代码

### 5.3 灰度方案

无

