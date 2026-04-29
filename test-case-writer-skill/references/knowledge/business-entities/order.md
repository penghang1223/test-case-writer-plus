# 订单业务实体 (Order)

## 实体定义

订单是 UpSeller 平台的核心业务实体，涉及跨境电商平台的多平台订单管理。

## 数据库表结构

### 主表: t_order

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| idStr | string | Y | 订单ID | 全局唯一标识 |
| orderState | enum | Y | 订单主状态 | pending → invoice_pending → shipped → completed |
| subState | enum | N | 子状态 | 未配对/部分未配对/缺货/未付款/待开票等 |
| invoiceStatus | enum | Y | 开票状态 | issued(已开票) / pending(待开票) / none(未开票) |
| isOurInvoice | integer | Y | 是否我方开票 | 0=否, 1=是 |
| warehouseId | string | N | 仓库ID | 关联仓库表 |
| forbiddenState | integer | Y | 禁用标识 | 0=正常, 1=禁用 |
| forbiddenReason | string | N | 禁用原因 | 禁用时的说明 |
| isEdit | integer | Y | 是否编辑过 | 0=未编辑, 1=已编辑 |
| isGiveaway | integer | Y | 是否含赠品 | 0=否, 1=是 |
| site | string | N | 站点 | BR/US/等，按国家区分 |
| pickupStatus | string | N | 搁置状态 | 订单搁置处理状态 |

### 明细表: t_order_item

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| id | string | Y | 明细ID | 主键 |
| orderId | string | Y | 订单ID | 关联 t_order |
| productName | string | N | 产品名称 | 平台返回的产品名 |
| productSku | string | N | 产品SKU | 平台SKU编码 |
| quantity | integer | N | 产品数量 | 正整数 |
| price | decimal | N | 产品价格 | 精度2位小数 |
| priceUsd | decimal | N | 美元价格 | 统一货币转换 |
| isGiveaway | integer | Y | 是否赠品 | 0=否, 1=是 |
| skuQuantity | integer | N | 商品数量 | = 产品数量 × 配对数量 |

### 配对快照表: t_order_item_relation_snapshot

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| id | string | Y | 快照ID | 主键 |
| orderId | string | Y | 订单ID | 关联订单 |
| orderItemId | string | Y | 订单明细ID | 关联明细 |
| skuId | string | Y | 商品SKU | 系统内部SKU |
| quantity | integer | Y | 配对数量 | 每个产品对应的商品数量 |
| isGiveaway | integer | Y | 是否赠品 | 0=否, 1=是 |

## 状态机

```mermaid
stateDiagram-v2
    [*] --> pending: 创建订单
    pending --> invoice_pending: 确认订单
    invoice_pending --> shipped: 开票完成
    shipped --> completed: 确认收货
    
    pending --> cancelled: 取消订单
    invoice_pending --> cancelled: 取消订单
    
    pending --> 缺货: 库存不足
    pending --> 未配对: 待配对商品
    pending --> 部分未配对: 部分商品待配对
```

### 订单主状态 (orderState)

| 状态值 | 中文名 | 说明 |
|--------|--------|------|
| pending | 待处理 | 订单创建后初始状态 |
| invoice_pending | 待开票 | 等待开票处理 |
| shipped | 已发货 | 已生成物流单号 |
| completed | 已完成 | 订单完成 |
| cancelled | 已取消 | 订单取消 |

### 订单子状态 (subState)

| 子状态 | 说明 | 处理建议 |
|--------|------|----------|
| 未配对 | 订单商品未配对 | 引导用户完成配对 |
| 部分未配对 | 部分商品未配对 | 提示补全配对 |
| 缺货 | 库存不足 | 提示补货 |
| 未付款 | 等待付款 | 催付处理 |
| 待开票 | 等待开票 | 自动/手动开票 |
| 开票失败 | 开票处理失败 | 重试开票 |
| 待安排 | 等待仓库安排 | 仓库处理中 |
| 安排失败 | 仓库安排失败 | 人工介入 |

## 核心业务规则

### 规则 1: 订单编辑限制

```yaml
rule_id: ORDER-EDIT-001
name: 订单编辑权限校验
trigger: 点击编辑按钮时
checks:
  - 订单是否有开票成功的发票记录
  - 订单状态是否允许编辑
  - 是否为禁用状态
error_handling:
  - 有发票记录: 提示"订单已开票，不允许编辑"
  - 状态不允许: 提示"当前状态不允许编辑"
  - 已禁用: 提示"订单已禁用，不允许编辑"
```

### 规则 2: 库存扣减机制

```yaml
rule_id: ORDER-INVENTORY-001
name: 订单库存管理
description: 订单创建和编辑时的库存处理
flows:
  - 创建订单: 占用库存 → 生成库存流水
  - 编辑配对: 释放旧库存 → 占用新库存
  - 取消订单: 释放全部库存
  - 发货完成: 确认扣减库存

inventory_flow_types:
  - 销售占用: 创建/编辑时占用
  - 销售释放: 取消/编辑释放

constraints:
  - 库存不能为负数
  - 编辑时校验新配对库存充足
  - 并发编辑需做幂等处理
```

### 规则 3: 开票校验规则

```yaml
rule_id: ORDER-INVOICE-001
name: 开票状态校验
checks:
  - invoiceStatus == "issued" && isOurInvoice == 1: 禁止编辑
  - 编辑配对后: 重新触发开票校验
  - 赠品不计入开票金额
```

## 关联实体

| 关联实体 | 关联方式 | 关联字段 | 业务场景 |
|----------|----------|----------|----------|
| Inventory | 库存流水 | skuId | 库存扣减/释放 |
| Product | 配对快照 | skuId | 商品配对管理 |
| Warehouse | 仓库信息 | warehouseId | 仓库发货 |
| Invoice | 发票记录 | orderId | 开票处理 |
| Package | 包裹信息 | orderId | 物流发货 |

## 常见测试场景

### 高优先级场景 (P0)

1. **库存不足场景**
   - 创建订单时库存刚好为0
   - 编辑配对时新配对商品库存不足
   - 并发扣减库存导致超卖

2. **状态流转场景**
   - 正常流程: pending → shipped → completed
   - 异常状态: 编辑已发货订单（应拦截）
   - 取消订单后重新编辑

3. **开票约束场景**
   - 已开票订单编辑（应拦截）
   - 编辑后触发重新开票
   - 赠品不计入开票金额

### 中优先级场景 (P1)

1. **配对变更场景**
   - 单品变更单品（1变1）
   - 单品变更单品+赠品（少变多）
   - 组合商品数量变更（多变少）

2. **数据一致性场景**
   - 订单金额 = 明细金额之和
   - 三方仓推送数据一致性
   - 平台同步数据一致性

## 取消订单状态处理逻辑 (REQ-006)

```yaml
rule_id: ORDER-CANCEL-001
name: 取消订单状态处理逻辑
description: 不同订单状态下取消后的平台和UpSeller处理逻辑
states:
  待分配:
    platform: 自动释放库存
    upseller: 自动释放库存
  待开票:
    platform: 自动释放库存
    upseller: 自动释放库存
  待发货:
    platform: 自动释放库存
    upseller: 自动释放库存
  待打单:
    platform: 自动释放库存（部分平台支持取消订单）
    upseller: 不自动释放库存；人工搁置订单后释放库存
  待揽收:
    platform: 自动释放库存（部分平台可取消订单）
    upseller: 不释放库存；订单进入揽收异常
  已发货:
    platform: 不可直接取消订单
    upseller: ——
```

## API 接口清单

| 接口 | 方法 | 路径 | 主要用途 |
|------|------|------|----------|
| 订单详情 | GET | /api/order/detail | 查询订单完整信息 |
| 编辑配对 | POST | /api/sku-order/edit-relation | 修改商品配对 |
| 追加赠品 | POST | /api/order/add-giveaway | 订单维度添加赠品 |
| 删除赠品 | POST | /api/order/remove-giveaway | 删除已添加赠品 |

## 历史缺陷模式

基于 defect-root-causes.md 的关联：

| 根因 | 常见表现 | 测试重点 |
|------|----------|----------|
| RC-001 边界值 | 库存数量为0、价格边界 | 测试0库存、最大库存、小数价格 |
| RC-002 空指针 | 订单明细为空、SKU不存在 | 测试空明细、缺失SKU |
| RC-006 状态流转 | 二次编辑失败、状态回退 | 测试二次编辑、状态变更 |
| RC-008 并发幂等 | 重复扣减库存、重复提交 | 测试并发编辑、重复点击 |

---

**提取来源**: REQ-001-订单支持更改商品配对信息  
**提取时间**: 2025-04-14  
**版本**: v1.0
