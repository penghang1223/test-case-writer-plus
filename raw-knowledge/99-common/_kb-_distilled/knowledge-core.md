# 知识库精华版（测试用例生成专用）

> 自动提取自 knowledgebase 核心文件
> 生成时间: 2026-04-29T16:09:51.807402
> 更新方式: 运行 `python scripts/knowledge/core.py`

---

## 1. 业务实体

### 1.1 订单 (Order)
**状态流转**: [*] --> pending: 创建订单, pending --> invoice_pending: 确认订单, invoice_pending --> shipped: 开票完成, shipped --> completed: 确认收货, pending --> cancelled: 取消订单
**状态定义**: idStr: string, orderState: enum, subState: enum, invoiceStatus: enum, isOurInvoice: integer, warehouseId: string, forbiddenState: integer, forbiddenReason: string
**核心规则**:
- [ORDER-EDIT-001] 订单编辑权限校验
- [ORDER-INVENTORY-001] 订单库存管理 (编辑时校验新配对库存充足)
- [ORDER-INVOICE-001] 开票状态校验 (invoiceStatus == "issued" && isOurInvoice == 1: 禁止编辑; 编辑配对后: 重新触发开票校验)
**关键字段**:
  - idStr: 订单ID
  - orderState: 订单主状态
  - subState: 子状态
  - invoiceStatus: 开票状态
  - isOurInvoice: 是否我方开票
  - warehouseId: 仓库ID
  - forbiddenState: 禁用标识
  - forbiddenReason: 禁用原因
  - isEdit: 是否编辑过
**P0测试场景**:
  - 库存不足场景: 
  - 创建订单时库存刚好为0
  - 编辑配对时新配对商品库存不足
  - 并发扣减库存导致超卖
  - 状态流转场景: 

### 1.2 库存 (Inventory)
**核心规则**:
- [INV-QTY-001] 库存数量非负约束 (availableQty >= 0; occupiedQty >= 0)
- [INV-CONCURRENT-001] 并发库存扣减安全
**关键字段**:
  - id: 库存ID
  - skuId: SKU ID
  - warehouseId: 仓库ID
  - availableQty: 可用库存
  - occupiedQty: 占用库存
  - totalQty: 总库存
  - inTransitQty: 在途库存
  - 字段名: 说明
  - id: 流水ID
**P0测试场景**:
  - 并发超卖: 两个订单同时扣减最后1个库存
  - 库存释放: 取消订单后可用库存恢复
  - 编辑配对: 释放旧库存 + 占用新库存的原子性
  - 负库存拦截: 库存为0时创建订单
  - 三方仓同步: 第三方仓库库存变更同步

### 1.3 促销 (Promotion)
**状态流转**: [*] --> 未开启: 创建, 未开启 --> 生效中: 到达开始时间, 生效中 --> 已结束: 到达结束时间, 生效中 --> 手动结束: 用户操作, 已结束 --> 自动延续: 触发延续(结束前1.5h)
**核心规则**:
- [PRM-RENEW-001] 促销活动自动延续
**关键字段**:
  - id: 活动ID
  - activity_name: 活动名称
  - begin_time: 开始时间
  - end_time: 结束时间
  - renew_end_time: 延续截止
  - activity_status: 活动状态
  - status: 执行状态
**P0测试场景**:
  - 时间边界: 活动刚好在边界时间点开始/结束
  - 自动延续: 结束前1.5h触发，延续失败告警
  - 手动结束: 执行中手动结束，状态正确变更
  - VIP权益: VIP用户促销权益校验
  - 

## 2. 缺陷根因模式

| ID | 根因类别 | 风险 | 写用例时必须覆盖 |
|----|---------|------|----------------|
| RC-001 | 边界值未覆盖 | P0 | 库存流水导出上限、字段超长 |
| RC-002 | UP侧异常未覆盖 | P0 | 空指针、undefined |
| RC-003 | 第三方依赖异常 | P1 | 同步失败、API错误 |
| RC-004 | 逆向操作未覆盖 | P1 | 重复点击、顺序反转 |
| RC-005 | 数据多样性未覆盖 | P1 | 多变种重复、跨平台 |
| RC-006 | 状态流转未覆盖 | P1 | 二次编辑、配对变更 |
| RC-007 | 数据兼容未覆盖 | P1 | 历史数据+新逻辑 |
| RC-008 | 并发幂等未覆盖 | P0 | 重复提交、线程池 |
| RC-009 | 回归资产缺失 | P2 | 同类问题反复出现 |


## 3. API 规范

### 通用模式
- 列表查询: GET/POST /api/{module}/list, 分页(page/size), 响应{total,pages,records}
- 详情查询: GET /api/{module}/detail, 参数id
- 创建/更新: POST /api/{module}/create|update
- 删除: POST /api/{module}/delete|remove, 参数id或ids[]

### 响应状态码
| code | 含义 |
|------|------|
| 0 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 无权限 |
| 404 | 资源不存在 |
| 500 | 服务器错误 |
| 503 | 服务暂不可用 |

### 字段命名规范
| 业务含义 | 字段名 | 类型 |
|----------|--------|------|
| 订单ID | orderId | string |
| SKU | skuId | string |
| 产品ID | itemId | string |
| 仓库ID | warehouseId | string |
| 数量 | quantity | integer |
| 价格 | price/amount | decimal |
| 状态 | status/state | integer/enum |
| 创建时间 | createTime | datetime |
| 更新时间 | updateTime | datetime |

### 分页测试边界
- page=0(边界), page=1(正常), page=最大值
- size=0(边界), size=100(最大), size=101(超限)
- sort=不存在字段, order=非法值(非asc/desc)

## 4. 平台不变性约束

- [订单] 订单编辑权限校验
- [订单] 开票状态校验
- [库存] 库存数量非负约束
- [库存] 并发库存扣减安全
- [促销] 促销活动自动延续
- [库存] 库存不能为负数 (availableQty >= 0, occupiedQty >= 0)
- [库存] totalQty = availableQty + occupiedQty
- [促销] end_time 必须 > start_time
- [促销] 延续截止时间最长3年
