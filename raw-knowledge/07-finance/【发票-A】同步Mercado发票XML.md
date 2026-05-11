## 一、需求概述

支持将平台可导出发票，下载同步到UpSeller。本次对接Mercado。

### 1.1 需求链接

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001058769

### 1.2 新增功能

导入发票支持退票

导入发票包含CCE、Cancel、作废发票

导入退票支持取消状态

同步Mercado时保存CNPJ信息

导出根据平台发票类型分层

打印PDF

### 1.3 影响范围

近期发票退票

关联发票来源区分

作废发票

店铺授权

## 二、技术方案

### 2.1 整体架构设计

核心设计思想：策略模式 + 状态模板模式 + 工厂模式。

整体架构沿用对接shopee xml的架构。参考：https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001008467

### 2.2 功能点拆分和设计

#### Mercado sdk

新增接口用于批量下载发票

https://api.mercadolibre.com/users/USER_ID/invoices/sites/MLB/batch_request/period/stream?start=AAAAMMDD&end=AAAAMMDD&sale=all&return=all&full=all&others=all&file_types=xml,pdf&simple_folder=false

#### app

1. Mercado发票导入：区别shopee异步导入，是同步接口，限流（十分钟调用一次），需在mercado的策略实现类维护状态方法：
![Vnn8dAuj6oK2.png](images/Vnn8dAuj6oK2.png)

mercado的发票文件目录结构：

![GTuedpYuBorV.png](images/GTuedpYuBorV.png)

![GMP0d28nMoNM.png](images/GMP0d28nMoNM.png)

区别点：

- Mercado销售发票的取消发票是原发票+一个回执xml，回执xml我们这边没有存的地方，考虑下载时将zip一并放到cos，目前取消是修改原发票的如下字段：
![PTmzdjbPho6M.png](images/PTmzdjbPho6M.png)

![HWNrdeXyXoQI.png](images/HWNrdeXyXoQI.png)

- 退票目前不支持取消，是否适配？如果适配需要修改原发票的xml，参考开票的取消发票
- CCE目前没数据，适配需要参考开具cce的数据组装，上传cos后存在 t_order_issue_invoice!!的detail字段
- 作废发票号：回执xml，解析使用 t_invoice_num_discard!!表存储
2、导出

结构分层，原有发票也修改：

![BXFJdRcpvoj6.png](images/BXFJdRcpvoj6.png)

3、打印pdf

方案一：调用Mercado接口获取（待产品调研）

方案二：适配xml格式生成pdf

4、店铺授权

保存cnpj信息， t_shop!!需要新增字段存储，开启自动导入时提前校验cnpj

![W6DJdnuKnoJ8.png](images/W6DJdnuKnoJ8.png)

#### invoice

1. 退票：
参考现有退票，目前退票是按照对象转换，Mercado数据结构可能转换不了，需要适配；

退票需要区分来源；

1. 解析
解析适配Mercado5种发票xml格式，适配cce、退票取消、作废发票的解析流程。

