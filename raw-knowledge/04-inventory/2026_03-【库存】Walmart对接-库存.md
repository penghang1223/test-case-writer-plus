| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 袁乐 |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2026-04-1 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

袁乐

默认版本1.0，评审或开发过程中有修改，增加修改记录

2026-04-1

# 一、项目背景

## 背景介绍

UpSeller对接Walmart平台，需要实现库存相关信息的对接，实现库存同步的相关功能。

## 平台调研

### Walmart库存更新相关接口

| 序号 | 接口名称 | 接口说明 | 核心场景 | API方式 | 支持站点 | API | Document url | 1 | Update inventory | 更新单个SKU库存-默认ShipNode | 更新单个商品的总库存，一般针对单仓的情况 | 单次请求 | Global | https://marketplace.walmartapis.com/v3/inventory | https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem | 2 | Update Item Inventory per Ship Node | 更新单个SKU库存-指定ShipNode | 精确管理单个商品在多仓的库存 | 单次请求 | Global（仅墨西哥支持） | https://marketplace.walmartapis.com/v3/inventories/{sku} | https://developer.walmart.com/global-marketplace/reference/updatemultinodeinventory | 3 | Bulk Item Inventory Update | 批量商品库存更新-指定ShipNode | 大批量、高效率地同步所有商品在所有仓库的库存 | 异步Feed提交 | Global（仅墨西哥支持） | https://marketplace.walmartapis.com/v3/feeds | https://developer.walmart.com/global-marketplace/reference/updatebulkinventory |
序号

接口名称

接口说明

核心场景

API方式

支持站点

API

Document url

1

Update inventory

更新单个SKU库存-默认ShipNode

更新单个商品的总库存，一般针对单仓的情况

单次请求

Global

https://marketplace.walmartapis.com/v3/inventory

https://developer.walmart.com/global-marketplace/reference/updateinventoryforanitem

2

Update Item Inventory per Ship Node

更新单个SKU库存-指定ShipNode

精确管理单个商品在多仓的库存

单次请求

Global

（仅墨西哥支持）

https://marketplace.walmartapis.com/v3/inventories/{sku}

https://developer.walmart.com/global-marketplace/reference/updatemultinodeinventory

3

Bulk Item Inventory Update

批量商品库存更新-指定ShipNode

大批量、高效率地同步所有商品在所有仓库的库存

异步Feed提交

Global

（仅墨西哥支持）

https://marketplace.walmartapis.com/v3/feeds

https://developer.walmart.com/global-marketplace/reference/updatebulkinventory

ShipNode说明：

ShipNode 在Walmart上下文中就是代表你的发货/配送节点，通常对应一个实体或虚拟的仓库/配送中心，可以理解为“仓库”在Walmart系统中的唯一代码。

- 核心定义：ShipNode 是Walmart为卖家使用的每个配送中心或发货地点分配的唯一标识符。它告诉Walmart，某个商品的库存存放在哪里，以及当有订单时，应该从哪个地点发货。
- 节点类型：一个ShipNode可以代表不同类型的发货地点，包括卖家自有的仓库、第三方物流（3PL）的仓库，或者是为使用Walmart配送服务（WFS）的卖家设置的虚拟节点。
- 与库存的关系：在Walmart的库存管理体系中，库存数量是与具体的 ShipNode 关联的。这意味着，同一个商品（SKU）可以在多个不同的 ShipNode 中都有库存。
1. 接口示例
Update Item Inventory per Ship Node

request

### 获取Shipnodes list

在库存同步设置时，需要获取店铺的仓库列表（ShipNodes）。

说明：店铺的仓库列表信息产品模块维护，库存模块可进行调用。

| 接口名称 | 接口说明 | 核心场景 | API方式 | 支持站点 | API | Document url | Get all fulfillment centers | 获取履约中心列表（shipnodes） | 获取店铺的所有ShipNode | 单次请求 | US | CA | MX | https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes | https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters |
接口名称

接口说明

核心场景

API方式

支持站点

API

Document url

Get all fulfillment centers

获取履约中心列表（shipnodes）

获取店铺的所有ShipNode

单次请求

 US | CA | MX

https://marketplace.walmartapis.com/v3/settings/shipping/shipnodes

https://developer.walmart.com/global-marketplace/reference/getallfulfillmentcenters

### 商品关联接口 (Get item associations）

获取每个SKU关联的 shipNode；

在库存同步时，通过调用此接口，兜底获取库存同步到的ShipNode。

| 接口名称 | 接口说明 | 核心场景 | API方式 | 支持站点 | API | Document url | Get item associations | 商品关联接口，获取SKU的关联信息 | 可获取SKU关联的ShipNode | 单次请求 | Global | https://marketplace.walmartapis.com/v3/items/associations | https://developer.walmart.com/global-marketplace/reference/getitemassociations |
接口名称

接口说明

核心场景

API方式

支持站点

API

Document url

Get item associations

商品关联接口，获取SKU的关联信息

可获取SKU关联的ShipNode

单次请求

Global

https://marketplace.walmartapis.com/v3/items/associations

https://developer.walmart.com/global-marketplace/reference/getitemassociations

![WNw2dS5rboZt.png](images/WNw2dS5rboZt.png)

## 项目目标

本需求主要针对Walmart平台的库存同步对接的相关功能。

# 二、项目概述

## 名词解释

1. XXXX：为了...
## 功能概述

实现Walmart库存的对接，包含商品SKU的生成、配对，库存同步等功能。

## 整体流程

1. 在线产品生成商品流程图
[画板/思维导图]

## 主要功能

1. Walmart店铺产品生成仓库SKU
1.  Walmart订单生成仓库SKU
1. 配对管理-Walmart店铺产品配对仓库SKU
1. 商品认领为Walmart店铺产品——本期暂不支持
1. 商品库存同步到店铺SKU，支持Walmart
## 注意事项

无

# 三、需求说明

## Walmart店铺产品生成仓库SKU

功能说明

基于Walmart的店铺产品，生成仓库SKU。

界面示意

入口：在线产品列表--生成仓库商品，

界面参考如下，具体以产品模块需求为准。

包括按勾选生成、按所有生成两种方式。

![U9ijd3FPOo6U.png](images/U9ijd3FPOo6U.png)

### 按勾选生成

功能说明

勾选在线产品，生成仓库SKU。

界面示意

在线产品生成仓库商品

说明：以下列信息，除了变种值，其他字段均支持修改。hover各字段，显示编辑按钮。

![FHyRdEyJLof5.png](images/FHyRdEyJLof5.png)

流程逻辑

说明：在线产品生成商品的总体流程见【在线产品生成商品流程图】

1. 前置处理：
- 剔除掉已配对的在线产品
如果全部都已配对，则提示“所有产品都已配对仓库商品”

![DLQIdDShJoiG.png](images/DLQIdDShJoiG.png)

- 合并类似产品
【标题+变种信息】，相同的产品则去重，合并为一个。

1. 将处理后的产品信息，作为生成商品的信息
- 商品SKU：取值优先级：产品的变种SKU > 变种ID(WPid) 
- 商品标题：变种SKU标题
- 变种值：
![WI6RdwC38ogd.png](images/WI6RdwC38ogd.png)

1. 修改信息：除了变种值，其他字段均支持修改。
1. 生成商品/建立配对关系
- 如果商品SKU不存在，则自动创建商品并建立配对关系；
- 如果商品SKU已存在，则仅建立配对关系。
1. 特殊场景：生成多变种商品
在线产品默认生成单变种商品，符合以下条件时则生成多变种商品：

- 标题一样，SKU不一样
- 变种组ID一致
- 其他条件：待开发确认后补充
相关影响

1. 触发库存同步
完成配对后，需要触发库存同步。见下方【库存同步】需求说明。

### 按全部生成

功能说明

选择店铺，将店铺的所有产品生成仓库SKU。

界面示意

1. 选择店铺
![U3P3dkpDUo2s.png](images/U3P3dkpDUo2s.png)

1. 合并产品
![Gf8NdpeRFofa.png](images/Gf8NdpeRFofa.png)

1. 生成商品配置
![W1cjdCGbtok3.png](images/W1cjdCGbtok3.png)

1. 二次确认
![PXlKdZyGXoM8.png](images/PXlKdZyGXoM8.png)

1. 生成进度/结果
![C2iGd3thdoj2.png](images/C2iGd3thdoj2.png)

流程逻辑

店铺产品生成商品，按全部生成与按勾选生成的总体逻辑基本一致。

仅在选择产品环节有区别，按全部生成的处理逻辑：

1. 弹窗显示此平台的所有店铺，选择店铺后，
拉取对应店铺的所有未配对的在线产品，进行去重处理，填充生成商品的信息

1. 后续流程与按勾选生成的流程完全一致。
相关影响

1. 暂无
## 订单-生成仓库商品

界面示意

1. 入口：订单处理-待分配-未配对-生成仓库商品（具体以Walmart订单管理页面为准）
![TIVtdSjnIol8.png](images/TIVtdSjnIol8.png)

1. 按订单生成仓库商品--信息编辑
说明：按订单生成商品和按产品生成商品，此页面展示的字段有区别。

按订单生成商品的字段信息更少，没有展示变种值、SKU、条码、重量、尺码等字段。

![YflqdPJ6VopL.png](images/YflqdPJ6VopL.png)

1. 进度/结果
![SdfNdLiGfoBX.png](images/SdfNdLiGfoBX.png)

功能说明

基于订单的产品，生成商品。

流程逻辑

1. 订单生成仓库商品，包括两个按钮选项：
- 按勾选生成：处理勾选订单的相关产品
- 按所有生成：处理所有【未配对】的产品
1. 基于订单的产品，拉取信息填充生成商品信息
1. 生成商品，并自动创建配对关系（处理逻辑与产品生成商品的逻辑一致）
1. 刷新配对
- 在进度结果弹窗，支持选择【关闭并刷新配对】，触发重新对订单产品进行商品配对。
触发配对的订单范围：本次新建的配对关系对应未配对订单

- 完成后返回订单列表页并刷新页面。
相关影响

1. 暂无
## 商品-配对管理增加Walmart产品

### 配对管理中，tab栏增加Walmart

界面示意

入口：商品-配对管理-店铺SKU配对

![GbK1dqsyUoLH.png](images/GbK1dqsyUoLH.png)

功能说明

配对管理页面，增加Walmart产品。

流程逻辑

1. 配对管理-店铺SKU配对页面，平台Tab栏增加Walmart（TikTok Shop后面）
列表显示Walmart产品明细，区分配对状态：全部、未配对、已配对。

1. 字段取值
产品id：先判断是否有变种组ID，若无则取WPid

——如果存变种组ID，有可能产品对应的变种组ID做修改，此处还需要更新，处理麻烦。

变种值：变种值、WPID

需要和产品、订单模块保持统一。

待确认：修改变种值，WPid会变化吗？

1. 配对
所有产品均提供此按钮，进行配对/重新配对。

弹窗选择商品SKU，完成配对。

1. 解绑
已配对商品提供此按钮，点击后弹窗二次确认。

![HFOGdoOSAoct.png](images/HFOGdoOSAoct.png)

相关影响

1. 暂无
### 新增/编辑商品，选择配对店铺SKU支持Walmart产品

界面示意

入口：商品-配对管理-店铺SKU配对商品编辑配对产品

![Yi7ZdQSH5ogc.png](images/Yi7ZdQSH5ogc.png)

功能说明

新增/编辑商品页面，选择配对店铺SKU，弹窗增加Walmart产品

### 商品列表，已配对支持展示Walmart产品

界面示意

入口：商品-配对管理-店铺SKU配对

![Cnlxd4NKNoOd.png](images/Cnlxd4NKNoOd.png)

## 库存同步

库存同步设置及处理逻辑。

### 库存同步设置-增加Walmart仓库

功能说明

库存设置-库存同步基础设置中，针对支持多仓的平台店铺，支持选择具体的库存同步到的平台仓库。

Walmart支持多仓（ShipNode），需要支持仓库的选择。——需要根据店铺站点区分是否支持多仓？

界面示意

![Xg86d4RzBoBa.png](images/Xg86d4RzBoBa.png)

说明：目前【库存同步-高级规则】需求处于开发中阶段，库存同步设置需要基于此需求进行处理。

流程逻辑

1. 库存同步设置-仓库映射区域，增加Walmart平台店铺。
1. 针对Walmart店铺，支持选择仓库（ShipNode）
说明：产品模块提供店铺的ShipNode list相关数据。

相关影响

1. 暂无
### 库存同步-高级规则，支持选择Walmart店铺

功能说明

实现将仓库商品的库存同步到平台产品

界面示意

![PTx4dgV1JoUE.png](images/PTx4dgV1JoUE.png)

流程逻辑

1. 库存同步-高级规则，选择店铺，支持选择已授权的Walmart店铺
相关影响

1. 暂无
### 库存同步到Walmart

功能说明

将仓库商品的库存同步到Walmart店铺产品。

流程逻辑

1. 库存同步触发节点：
1. 库存同步设置完成后，用户选择立即同步库存触发
1. 商品管理--配对管理，在线产品配对商品触发
1. 在线产品生成商品，完成配对后触发
1. 库存同步逻辑
获取对应Up仓库的库存同步到对应的店铺产品。

总体库存计算的处理逻辑见：

1. 报错信息
（1）未获取到SKU的shipNode
1. 如果采用库存同步接口2未同步成功，是否兜底用接口1
1. Walmart接口说明
| Walmart字段 | 对应UpSeller字段 | 备注 | SKU | 在线产品的SKU |  | unit | — | 默认传值：EACH | amount | 库存数量 |  |
Walmart字段

对应UpSeller字段

备注

SKU

在线产品的SKU

unit

—

默认传值：EACH

amount

库存数量

相关影响

1. 暂无
# 四、参考资料

1. 【Walmart API】https://developer.walmart.com/global-marketplace/reference/getanitem
# 五、非功能需求

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

否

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

