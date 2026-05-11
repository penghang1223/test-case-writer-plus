| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 | 张彬、陈东鹏 | 张超 | 新建需求 | 2025-12-16 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武

张彬、陈东鹏

张超

新建需求

2025-12-16

# 一、项目背景

## 背景介绍

此处简要说明为什么要做这个项目（功能）以及通过这个项目要达到什么样的目的。

例如：解决用户xx问题，提升xx操作效率；平台xx政策变化，需要更新xx功能满足用户正常使用

用户反馈，期望Catalog的产品能够支持编辑SKU、当天送货、保修天数、关闭等等操作。因为目前用户想要修改Catalog的产品信息，只能到"卖家后台"修改，操作不太方便。

## 卖家中心调研

Catalog产品可以修改的字段

- 销售渠道、库存、SKU名称、价格、刊登类型、物流、保修、预购天数；
注：

- 如Catalog产品与"在线产品"（普通或UP产品）关联，修改上述信息后，对应关联的产品，也会同步被修改。
- 如果填写了预购天数，那么对应的Catalog产品就会失去"获得购物车"的机会。
![XLn6dh4Zko6t.png](images/XLn6dh4Zko6t.png)

# 二、项目概述

此处列举具体的功能点、项目价值和注意事项

## 功能概述

1. Catalog产品批量操作新增：编辑刊登类型、编辑SKU、编辑预购天数、编辑条码、编辑当天送货、编辑保修天数、复制为"新产品"、关闭；
1. Catalog产品，批量操作的弹窗，统一添加说明"(如有关联产品，修改后关联的产品也会同步被更新"；
# 三、需求说明

详细说明需求的流程和内容

例如：流程图、原型图截图、字段说明表格、历史数据处理等

## 3.1、新增批量操作

Catalog产品列表页，针对"Active"(在线) 和 "Paused"(已下架) 批量操作新增：编辑SKU、编辑刊登类型、编辑条码、复制为"新产品"、编辑保修天数、编辑预购天数、编辑当天送货、关闭 操作；如下图所示：

![T6BadKfeQoZ2.png](images/T6BadKfeQoZ2.png)

## 3.2、各个批量操作功能优化说明

1. 批量操作-编辑价格 弹窗优化
弹窗的提示文案，修改为：

1. Please sync products before edit to ensure the data is consistent with Seller Central.

2. If there are related products, the related products will also be updated synchronously after the modification.

1. 请在编辑前先同步产品，以确保数据与卖家中心一致。

2. 如有关联产品，修改后关联的产品也会同步被更新。

![VeOvdSYVuoUh.png](images/VeOvdSYVuoUh.png)

1. 批量操作-编辑库存 弹窗优化
弹窗的提示文案，修改为：

1. Please sync products before edit to ensure the data is consistent with Seller Central.

2. If there are related products, the related products will also be updated synchronously after the modification.

1. 请在编辑前先同步产品，以确保数据与卖家中心一致。

2. 如有关联产品，修改后关联的产品也会同步被更新。

![BiiKd8S4porX.png](images/BiiKd8S4porX.png)

1. 批量操作-编辑SKU 弹窗和逻辑说明
弹窗的提示文案，修改为：

1. Please sync products before edit to ensure the data is consistent with Seller Central.

2. If there are related products, the related products will also be updated synchronously after the modification.

1. 请在编辑前先同步产品，以确保数据与卖家中心一致。

2. 如有关联产品，修改后关联的产品也会同步被更新。

![HK8zdUQaPorB.png](images/HK8zdUQaPorB.png)

1. 批量操作-编辑刊登类型 弹窗和逻辑说明
弹窗的提示文案，修改为：

1. Please sync products before edit to ensure the data is consistent with Seller Central.

2. If there are related products, the related products will also be updated synchronously after the modification.

1. 请在编辑前先同步产品，以确保数据与卖家中心一致。

2. 如有关联产品，修改后关联的产品也会同步被更新。

刊登类型，默认回显"经典"，支持选择"经典"、"优质"；【整体逻辑与在线产品保持一致】

![FTIvdo8Unojg.png](images/FTIvdo8Unojg.png)

1. 批量操作-编辑条码 弹窗和逻辑说明
弹窗的提示文案，修改为：

 If there are related products, the related products will also be updated synchronously after the modification.

 如有关联产品，修改后关联的产品也会同步被更新。

批量操作鼠标hover到“编辑条码”时，展示“条码填充”、“手动输入”、“随机生成”、“编辑无条码原因”；点击弹出对应修改条码的弹窗；支持修改产品的条码【与当前线上Mercado在线列表保持一致】

“条码填充”、“手动输入”支持覆盖原有条码。“随机生成”不支持覆盖已有条码的产品

![OnuydU3f3oEi.png](images/OnuydU3f3oEi.png)

1. 批量操作-复制为"新产品" 弹窗和逻辑说明
- 点击 "复制为新产品"，弹出弹窗，并展示可复制的店铺。选择店铺之后，将产品复制到对应店铺的草稿箱；
"复制为新产品"的逻辑，与普通在线产品一样的。如店铺为"UP"店铺，则复制认领到"UP"的草稿箱；为"普通"店铺则是"普通产品草稿箱"；

![AeVjdQRkLooO.png](images/AeVjdQRkLooO.png)

- 针对"复制为新产品"，需要在 所有子状态列表，都加操作入口。"在线"和"已下架"功能入口位置，如3.1所示；"审核中"、"已关闭"、"疑似删除"，添加的位置，如下图所示：
![ON28dZEHpopS.png](images/ON28dZEHpopS.png)

- 针对所有子状态列表，单个产品"更多"操作，也新增"复制为新产品"按钮，位置就排在第一位
![X9O8dfjiuoEO.png](images/X9O8dfjiuoEO.png)

1. 批量操作-编辑保修信息 弹窗和逻辑说明
弹窗的提示文案，修改为：

1. Please sync products before edit to ensure the data is consistent with Seller Central.

2. If there are related products, the related products will also be updated synchronously after the modification.

1. 请在编辑前先同步产品，以确保数据与卖家中心一致。

2. 如有关联产品，修改后关联的产品也会同步被更新。

![OPMpdfBL0on3.png](images/OPMpdfBL0on3.png)

1. 批量操作-编辑预购天数 弹窗和逻辑说明
弹窗的提示文案，修改为：

1. Please sync products before edit to ensure the data is consistent with Seller Central.

2. If there are related products, the related products will also be updated synchronously after the modification.

1. 请在编辑前先同步产品，以确保数据与卖家中心一致。

2. 如有关联产品，修改后关联的产品也会同步被更新。

![LiKDdYnrTo26.png](images/LiKDdYnrTo26.png)

1. 批量操作-编辑当天送货 弹窗和逻辑说明
弹窗的提示文案，修改为：

1. Please sync products before edit to ensure the data is consistent with Seller Central.

2. If there are related products, the related products will also be updated synchronously after the modification.

1. 请在编辑前先同步产品，以确保数据与卖家中心一致。

2. 如有关联产品，修改后关联的产品也会同步被更新。

![R4UQd869Vo3L.png](images/R4UQd869Vo3L.png)

1. 批量操作-关闭 弹窗和逻辑说明
- 点击“关闭”按钮，弹出二次确认弹窗；
- 点击“取消”，关闭弹窗；
- 点击“确认” 按钮，判断“店铺授权”是否过期，是则提示“店铺授权已过期的报错”，否则调用平台关闭产品的接口，更新产品的状态；
![NUukdxY7Oo4H.png](images/NUukdxY7Oo4H.png)

- 针对"Active"和"Paused"列表页，单个产品"更多"操作，在"下架"的下方，新增 "关闭" (Close) 操作
![NIwOdK7jGo1K.png](images/NIwOdK7jGo1K.png)

![G3QIddskdoXb.png](images/G3QIddskdoXb.png)

注：所有 新增的 "批量操作" 功能逻辑，都与"在线产品"保持一致；除弹出的交互样式外；

# 四、涉及敏感数据处理

需求如涉及到产品的价格、库存的处理。需要详细说明是否存在特殊逻辑。例如价格需要进行"百分比"的处理，"库存"是可用库存还是全部库存等等。

例如：Magalu产品价格：需要做"百分比"处理。同步回来价格"除以100"，更新价格"乘以100".

无

# 五、参考资料

提供给开发和测试人员参考的信息

例如：测试店铺账号、API 文档地址、平台政策说明文档等

无

# 六、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 | 记录用户xx操作 | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

否

记录用户xx操作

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

