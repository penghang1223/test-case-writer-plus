## 一、需求概述

支持将平台可导出发票，下载同步到UpSeller。以支持用户在报税流程中， 在UpSeller即可完成所有导出操作。本次先对接Shopee Full。

### 1.1 需求链接

【发票-A】导入Shopee Full发票XML-UpSeller 产研-TAPD平台

### 1.2 新增功能

- Shopee Full 发票自动导入逻辑
- 自动导入设置页
- 自动导入任务执行页
- 平台发票管理页
- shopee ful 发票支持导出
### 1.3 影响范围

原有所有发票相关SQL

## 二、技术方案

### 2.1 整体架构设计

  核心设计思想：策略模式 + 状态模板模式 + 工厂模式  

![I6xPdUAyVoz1.png](images/I6xPdUAyVoz1.png)

1. 调度层 :
TriggerHandler：负责创建任务，每天凌晨1点执行一次，将需要自动导入的店铺转为任务插入一条新记录，status 设置为 INITIALIZED，next_retry_time 设置为当前时间 。

ProcessorHandler：负责驱动任务，每1分钟执行一次。扫描 到期可执行（next_retry_time <= NOW()） 的任务。

1. ProcessorHandler: 它从数据库捞取任务后，只会做两件事：
- 通过 PlatformProcessorFactory.getProcessor(task.getPlatform()) 获取对应的平台策略（例如 PlatformAProcessor）。
- 调用策略的统一方法 processor.handle(task)。
1. 平台策略 (IPlatformProcessor): 这是平台差异化的入口。
- PlatformAProcessor 内部维护了一个流程，它知道平台A的流程是 INITIALIZED -> TASK_CREATED -> READY_TO_DOWNLOAD。当 handle(task)被调用时，它会根据 task.getStatus() 找到对应的流程处理器（如 A_PollingHandler）来执行具体操作。
- PlatformBProcessor 内部维护自己的流程，流程是 INITIALIZED -> READY_TO_DOWNLOAD。它会调用自己的流程处理器（如 B_DirectFetchHandler）。
4 状态处理器 (State Handlers): 这些是真正处理的类，例如 A_PollingHandler 专门负责调用平台A的查询接口，B_DirectFetchHandler 专门负责调用平台B的直连获取接口。它们负责执行API调用、更新任务的下一个状态等。

![VjI5dZw5Wopa.png](images/VjI5dZw5Wopa.png)

任务状态定义 (Status):

- INITIALIZED: 任务已创建，等待调用平台A的“创建任务”接口。
- TASK_CREATED: 已成功调用平台A接口并获取external_task_id，等待轮询。
- POLLING_STATUS: 正在轮询平台A的任务状态。
- READY_TO_DOWNLOAD: 平台A任务已完成，获取到下载链接。
- DOWNLOADING: 正在下载文件。
- DOWNLOADED: 文件下载完成，等待解析。
- PROCESSING: 正在解析XML文件并入库。
- SUCCESS: 任务成功。
- FAILED: 任务失败（任何步骤失败后的终态）。
任务表核心字段：

- id (PK)
- puid
- shop_id (店铺ID)
- platform (平台标识, e.g., 'PLATFORM_A')
- start_time, end_time (导入数据的时间范围，eg: 20250820)
- status 
- is_deal (是否在执行中)
- external_task_id (平台A返回的任务ID)
- file_download_url (下载链接)
- cos_url
- next_retry_time (DATETIME): 核心字段。用于控制下一次可以尝试处理该任务的时间。  
- error_message (失败原因)
- retry_count  重试次数
同一店铺同一天只能创建一个任务，做幂等避免重复执行

任务超时时间为30分钟

### 2.2 功能点拆分和设计

#### 2.2.1 App

 增加自动导入设置页：shop维度设置自动导入（条件：绑定的发票账号和 注册店铺的发票账号一致）

t_shop ：增加 auto_import字段

 增加自动导入任务执行结果页：可查看自动导入执行结果（分页）

 增加平台发票管理页：近期发票、历史发票、作废页（分页条件搜索查询）

#### 2.2.2 发票

 异步任务、定时任务：第一次开启当月全量，后续定时（每天凌晨1点）每天增量导入前一天发票。导入发票的cnpj需要   和upseller是一致，否则导入失败。

- eg1：1号开启，不执行全量，等定时执行
- eg2：15号开启，全量同步1-14，后续定时增量导入
- eg3：15号开启，全量同步1-14，20号关闭，25号再开启，只增量同步25号以后（还是补全20-25号？）
shopee是异步任务式，下载链接有效期30分钟，可用流式下载，先将xml上传到cos服务器，再解析发票xml文件。

shopee提供的发票类型有6种：需要增加4种发票类型

![image.png](/tfl/pictures/202508/tapd_66310825_1755680310_439.png)

目前不确定shopee取消发票xml是否和普通开票在同一个包里（todo）

发票记录兼容：使用 t_order_issue_invoice、t_order_issue_invoice_history、t_invoice_xml同张表。

根据 create_source 区分创建的来源(0:upseller,1:openApi) （2：shopee、3......)

增加import_task_id: 数据溯源。方便追踪某张发票是哪一次导入任务引入的，便于排错和数据核对。  

~~作废发票兼容（todo待确定）： t_invoice_num_discard

增加 create_source： 区分创建的来源(0:upseller,1:shopee, .....)~~

自动导入任务表：

导出目录结构：结构分级、区分平台，区分出入库，目前没有取消发票层级

![W8NIdsJOjoln.png](images/W8NIdsJOjoln.png)

 打印pdf

#### 2.2.3 原有所有发票相关SQL改造

涉及服务：app、发票、后台、会计师

方案一：通过shardingsphere或者mybatis拦截器对原有sql进行拦截，where条件没有平台来源的默认为upseller

（增加拦截层，发票相关查询影响性能）

方案二：修改全部发票sql带上平台来源条件

（改动范围大）

索引修改：增加平台来源

#### 2.2.4 shopee-sdk

 接口对接：

 /api/v2/order/generate_fbs_invoices、

 /api/v2/order/get_fbs_invoices_result

 /api/v2/order/download_fbs_invoices

