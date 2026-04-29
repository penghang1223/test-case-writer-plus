# 库存业务实体 (Inventory)

## 实体定义

库存是跨境ERP的核心实体，管理商品在各仓库的存量、占用、预占等状态，支持多仓库、多平台同步。

## 数据库表结构

### 主表: t_inventory

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| skuId | string | Y | 商品SKU | 系统内部唯一标识 |
| warehouseId | string | Y | 仓库ID | 关联仓库表 |
| availableQty | integer | Y | 可用库存 | 实际可销售数量 |
| occupiedQty | integer | Y | 占用库存 | 已下单未发货数量 |
| preoccupiedQty | integer | Y | 预占库存 | 预留/锁定数量 |
| totalQty | integer | Y | 总库存 | available + occupied + preoccupied |
| safetyStock | integer | N | 安全库存 | 低于此值触发预警 |
| updateTime | datetime | Y | 更新时间 | 库存变动时间 |

### 库存流水表: t_inventory_flow

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| id | string | Y | 流水ID | 主键 |
| skuId | string | Y | 商品SKU | 关联库存表 |
| warehouseId | string | Y | 仓库ID | 关联仓库 |
| flowType | enum | Y | 流水类型 | 占用/释放/扣减/回滚 |
| flowSubType | enum | Y | 子类型 | 销售占用/采购入库/调拨等 |
| quantity | integer | Y | 变动数量 | 正数增加/负数减少 |
| beforeQty | integer | Y | 变动前数量 | 用于审计 |
| afterQty | integer | Y | 变动后数量 | 用于审计 |
| orderId | string | N | 关联订单 | 销售类流水关联 |
| referenceNo | string | N | 参考单号 | 采购单号/调拨单号等 |
| flowReason | string | N | 变动原因 | 业务描述 |
| createTime | datetime | Y | 创建时间 | 流水时间 |

### 三方仓库存表: t_third_party_inventory

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| skuId | string | Y | 商品SKU | 系统SKU |
| thirdSkuId | string | Y | 三方SKU | 三方仓SKU编码 |
| warehouseCode | string | Y | 仓库编码 | 三方仓编码 |
| warehouseType | enum | Y | 仓库类型 | 极风/易仓/谷仓/纬狮等 |
| availableQty | integer | Y | 可用库存 | 三方仓返回的库存 |
| syncTime | datetime | Y | 同步时间 | 上次同步时间 |
| syncStatus | enum | Y | 同步状态 | 成功/失败/同步中 |

## 库存状态计算

```yaml
库存计算公式:
  总库存 = 可用库存 + 占用库存 + 预占库存
  
  可用库存: 实际可以销售的数量
  占用库存: 已下单未发货的锁定数量
  预占库存: 预留/预订的数量（如调拨在途）

库存变动规则:
  创建订单: 可用 - N, 占用 + N
  订单发货: 占用 - N, 总库存 - N
  订单取消: 占用 - N, 可用 + N
  采购入库: 可用 + N, 总库存 + N
```

## 核心业务规则

### 规则 1: 库存扣减约束

```yaml
rule_id: INVENTORY-DEDUCT-001
name: 库存扣减规则
trigger: 创建订单、编辑配对时
constraints:
  - 可用库存必须 >= 扣减数量
  - 扣减后可用库存不能为负数
  - 并发扣减需做幂等处理

error_handling:
  - 库存不足: 返回错误"库存不足，当前可用库存{X}"
  - 并发冲突: 重试或返回"操作冲突，请重试"

atomic_operation:
  - 查询可用库存（加锁）
  - 校验充足性
  - 扣减可用、增加占用
  - 记录库存流水
```

### 规则 2: 库存释放规则

```yaml
rule_id: INVENTORY-RELEASE-001
name: 库存释放场景
scenarios:
  - 订单取消: 释放全部占用库存
  - 编辑配对: 释放旧配对，占用新配对
  - 订单退款: 根据退款类型释放库存
  - 发货失败: 释放占用（可选）

timing:
  - 即时释放: 取消订单时立即释放
  - 定时释放: 超时未支付自动释放
  - 手动释放: 运营人工干预
```

### 规则 3: 三方仓同步规则

```yaml
rule_id: INVENTORY-SYNC-001
name: 三方仓库存同步
supported_warehouses:
  - 极风 (Jifeng)
  - 易仓 (Yicang)
  - 谷仓 (Gucang)
  - 纬狮 (Weishi)
  - 橙运 (Chengyun)
  - 易境通 (Yijingtong)
  - Borurio
  - 福仓
  - 安骏
  - 斗仓
  - 雅仓

sync_modes:
  - 定时同步: 每X分钟全量同步
  - 实时同步: 出入库触发增量同步
  - 手动同步: 用户触发同步

conflict_resolution:
  - UP为主: UP系统库存优先
  - 三方为主: 三方仓返回为准
  - 最小值: 取两者最小值（保守策略）
```

## 状态机

### 库存流水类型

| 流水类型 | 子类型 | 说明 | 影响 |
|----------|--------|------|------|
| 占用 | 销售占用 | 创建订单占用 | 可用↓ 占用↑ |
| 释放 | 销售释放 | 取消订单释放 | 可用↑ 占用↓ |
| 扣减 | 发货扣减 | 订单发货确认 | 占用↓ 总库存↓ |
| 回滚 | 发货回滚 | 发货撤销 | 占用↑ 总库存↑ |
| 入库 | 采购入库 | 采购单入库 | 可用↑ 总库存↑ |
| 出库 | 调拨出库 | 仓库间调拨 | 可用↓ 总库存↓ |

## 关联实体

| 关联实体 | 关联方式 | 关联字段 | 业务场景 |
|----------|----------|----------|----------|
| Order | 库存流水 | orderId | 订单库存占用/释放 |
| Product | 商品SKU | skuId | 商品库存管理 |
| Warehouse | 仓库信息 | warehouseId | 多仓库存 |
| PurchaseOrder | 采购入库 | referenceNo | 采购入库 |
| TransferOrder | 调拨单 | referenceNo | 库存调拨 |

## 常见测试场景

### 高优先级场景 (P0)

1. **库存不足场景**
   - 可用库存为0时创建订单
   - 可用库存刚好等于购买数量
   - 并发扣减导致超卖

2. **库存边界场景**
   - 库存数量为负数（数据异常）
   - 库存数量达到最大值（整数溢出）
   - 库存流水数量为0

3. **并发安全场景**
   - 多个订单同时扣减同一SKU
   - 编辑配对时的并发处理
   - 同步和扣减同时进行

### 中优先级场景 (P1)

1. **三方仓同步场景**
   - 三方仓返回库存为null
   - 三方仓接口超时
   - UP和三方仓库存差异

2. **库存流水场景**
   - 流水记录完整性
   - 流水数量计算准确性
   - 历史流水查询性能

### 规则 4: 取消订单触发库存同步 (REQ-006)

```yaml
rule_id: INVENTORY-CANCEL-001
name: 取消订单触发库存同步
trigger: 接收到平台取消订单
checks:
  - 订单状态为待揽收之后（待打单、待揽收、已发货）
  - 开启了库存扣减（以订单快照为准）
  - 推送范围：此笔订单的 SKU 对应的店铺
behavior:
  - 创建专门的库存推送触发任务
  - 计入库存同步次数，同步原因记录为"取消订单"
  - 不记录库存流水（库存变更数为0）
note: 待揽收前的订单取消会回滚库存产生流水，无需额外触发
```

### 规则 5: 售罄自动上下架 (REQ-006)

```yaml
rule_id: INVENTORY-AUTO-SHELF-001
name: 售罄自动上下架
trigger: 库存同步时检查
auto_off_shelf:
  conditions:
    - 产品状态为上架 或 平台触发的【缺货自动下架】
    - 产品库存 <= 安全库存
  special_cases:
    - 多变种产品: 所有变种都符合条件时才触发下架
    - 组合商品: 按组合商品的原有低于安全库存逻辑判断
  result: 触发产品下架，记录下架原因"售罄自动下架"
auto_on_shelf:
  conditions:
    - 商品库存 > 安全库存
    - 在线产品的下架原因为【售罄自动下架】
  result: 更新在线产品状态为"上架"
```

## 历史缺陷模式

| 根因 | 常见表现 | 测试重点 |
|------|----------|----------|
| RC-001 边界值 | 库存为0、负数库存 | 测试0库存、负库存处理 |
| RC-008 并发幂等 | 超卖、重复扣减 | 测试并发扣减、幂等性 |
| RC-003 第三方依赖 | 三方仓同步失败 | 测试同步异常、降级策略 |
| RC-007 数据兼容 | 历史数据不一致 | 测试数据迁移、兼容性 |

---

**提取来源**: REQ-001, REQ-005, REQ-006  
**提取时间**: 2025-04-14, 2026-04-29  
**版本**: v1.1
