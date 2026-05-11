# 1.需求概述

1.1 Full仓产品库存同步逻辑变化。改前：按照产品ID维度进行同步。

- 产品和库存ID是一个多对一的关系。
- 第三方接口一个库存ID可能只会返回一个产品ID。会出现其他库存ID对应的产品没法更新库存。
改后：按照库存ID的维度进行同步。

- 当用库存ID查询第三方的时候，只要有库存，则更新当前的库存ID对应的产品库存信息。
1.2 需求文档https://www.tapd.cn/66310825/prong/stories/view/1166310825001049157 

# 2.技术方案

### 2.1 涉及到的接口

影响范围：

### 2.2 库存同步逻辑图

![YRMhdULFOosU.png](images/YRMhdULFOosU.png)

返回参数：

备注：

- 1.返回参数只取inventoryId, availableQuantity, total, notAvailableQuantity参数。 不在关联产品ID，externalReferences.id
- 2.根据当前的参数值更新当前的产品ID的库存值。
### 2.3 历史数据刷新

- 查询Full库存所有用户PUID。
- 根据PUID查询当前PUID查询所有的Full库存数据
- 轮询调用 Mercado 库存同步接口
