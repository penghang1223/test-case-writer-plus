## 1.需求文档

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001055823

## 2.技术方案

## 接口设计-数据展示

### 1.判断店铺是否有UP产品

![Cscwd98qPoFu.png](images/Cscwd98qPoFu.png)

### 2.在线产品的family产品查询接口

- 按照FamilyID FamilyNAME排序
- t_mercado_family_product 增加字段 move_state 搬家状态 和 move_time 搬家时间，提供筛选
### 3.搬家状态的数量

根据搬家状态查询Family产品搬家和未认领的数量。

整店搬家-从店铺搬家到另外平台的店铺- 原来的接口入参不变

### 4.整店搬家弹窗

一、核心业务流程梳理
1.店铺筛选与校验
仅处理UP 类型店铺（通过user_product_seller字段判断）。
优先校验目标店铺是否存在，确保数据操作基础有效性。

2产品状态与维度筛选
基于t_mercado_family_product表，按用户勾选的product_status筛选符合条件的产品 ID。
仅处理family 维度产品（UP 店铺仅支持 family 维度搬家，其他维度忽略）。

3.草稿箱数量限制校验
统计product_status=draft的 family 维度产品数量，判断是否超出平台草稿箱容量限制（与 item 维度独立校验）。

4.产品搬家类型与数据处理
- UP 店铺内部搬家（family 维度）：

- 通过user_product_seller筛选 family 产品，关联查询family product、up product、item product数据。
- 跨平台搬家场景：
新开发场景（需重点关注）：
family 产品→其他平台产品（需将 family 数据转换为标准产品结构）。
family 产品→family 产品（数据转换逻辑待完善）。
- 已有功能扩展：
up 产品→up 产品（新增 family 维度数据维护）；
非 up 产品→up 产品（新增 family 维度数据维护）；
up 产品→非 up 产品（新增 family 维度数据维护）；
非 up 产品→非 up 产品（新增 family 维度数据维护）。
5.数据转换与目标店铺校验
将family product、up product、item product数据转换为中间对象ProductInfoMove。
校验目标店铺类型（UP 类型），并判断是否存在重复搬家、草稿箱超限等问题（UP 产品与在线产品独立校验，草稿箱数量为平台级限制，与店铺无关）。

6.搬家流程图

![HJi4dNM7PoP9.png](images/HJi4dNM7PoP9.png)

move_time 搬家时间

move_state 搬家状态 New（0:未认领）、Used（1:已认领）

涉及到的表结构

t_mercado_family_product

![SGAwdpcBvoBE.png](images/SGAwdpcBvoBE.png)

t_mercado_user_product

![QGMwdGFJwoRq.png](images/QGMwdGFJwoRq.png)

t_mercado_product

