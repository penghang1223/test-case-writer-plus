---
module: procurement
updated_at: 2026-05-11
source_files:
  - knowledgebase/01-业务实体/Procurement.md
  - raw-knowledge/03-procurement/Procurement.md
  - raw-knowledge/03-procurement/*.md
version: 1.2
tags:
  - knowledge/procurement
  - module/erp
  - knowledge/purchase-order
aliases:
  - 采购模块
  - Procurement
  - 采购单
  - 入库管理
---

# Procurement 模块知识

## 1. 实体定义

### Procurement / PurchaseOrder（采购单）

**定义**：供应商采购产生的采购单，包含采购明细、入库、质检等信息。

**关键字段**：
- id: 采购单ID
- supplierId: 供应商ID
- status: 采购单状态
- items: 采购明细（SKU、数量、单价）
- warehouseId: 入库仓库
- totalAmount: 采购总金额
- createTime: 创建时间
- receiveAmount: 已收货数量
- changeLogList: 变更记录列表
- noteList: 收货备注列表

**数据库表结构**（参考来源：Procurement.md）：
- erpNo: ERP编号
- skuList: SKU列表
- boxList: 箱唛列表
- procureId: 采购单ID
- warehouseCode: 仓库编码

### ProcurementSuggest（采购建议）

**定义**：系统根据补货策略自动生成的补货建议，用户可采纳生成采购单。

**关键字段**：
- skuId: 商品SKU
- warehouseId: 仓库ID
- suggestQty: 建议采购量
- supplierId: 建议供应商
- purchasePrice: 采购价
- calculatedAt: 计算时间

### SupplierRelation（供货关系）

**定义**：SKU与供应商的绑定关系，包含采购价和起订量约束。

**关键字段**：
- skuId: 商品SKU
- supplierId: 供应商ID
- purchasePrice: 采购价
- moq: 最小起订量（Minimum Order Quantity）
- orderMultiple: 起订倍数
- isDefault: 是否默认供应商

## 2. 供货关系管理

- SKU可绑定多个供应商，每个绑定关系设置采购价、MOQ、起订倍数
- 首次绑定的供应商自动设为默认供应商
- 用户可手动变更默认供应商
- 删除默认供应商后，系统自动取最新绑定的供应商为默认
- 供应商/采购价获取优先级：
  1. 供货关系中的默认供应商
  2. 最新采购单的供应商及价格
  3. 商品管理中维护的供应商/价格
  4. 可为空（未绑定供应商）

## 3. 补货策略三层维度

补货策略支持三个维度的配置，优先级从高到低：

| 维度 | 配置粒度 | 优先级 |
|------|----------|--------|
| SKU维度 | 按【仓库+SKU】 | 最高 |
| 仓库维度 | 按仓库 | 中等 |
| 全局默认 | 全系统 | 最低 |

**优先级规则**：SKU维度 > 仓库维度 > 全局默认

**可配置参数**：
- 采购间隔天数
- 采购提前期（备货天数）
- 安全库存天数
- 预测日销量
- 是否扣除预留库存
- 在途库存状态可选

## 4. 详细计算公式

### 4.1 低库存（补货点）

```
低库存(补货点) = (备货天数 + 安全天数) × 预测日销量
```

库存低于此值时触发补货建议。

### 4.2 库存上限（目标库存）

```
库存上限 = (采购间隔天数 + 备货天数 + 安全天数) × 预测日销量
```

### 4.3 建议补货数量

```
建议补货数量 = MAX(0, 目标库存 + 缺货数量 - (当前可用库存 + 在途库存))
```

### 4.4 MOQ处理

```
IF Q < MOQ:
    采购量 = MOQ
ELSE:
    采购量 = CEIL(Q / M) × M    # M为起订倍数
```

### 4.5 未设目标库存

目标库存视为0，系统仅生成建议但标注"未设置目标值"。

### 4.6 简化公式（历史版本）

```
建议采购量 = 日均销量 × 覆盖天数 - (当前库存 + 在途库存)
```

**关键概念**：
- **补货点**：触发补货的库存阈值，库存低于此值系统建议补货
- **目标库存（水位线）**：决定最多补到多少
- **在途库存**：状态为"在途中"的采购单/调拨单中尚未入库的商品数量，**不含**待采购（草稿）状态的采购单
- **异常销量剔除**：如忽略断货日的零销量

**库存水位线**：本系统包括2条水位线
1. 补货点（低库存）：决定什么时候触发补货
2. 目标库存：决定最多补到多少

## 5. VIP限制

- 采购建议功能仅限**进阶版以上会员**可用
- VIP到期后：
  - 用户无法进入采购建议页面
  - 系统不再自动生成采购建议
  - 已有采购单不受影响

## 6. 定时任务

- 系统每日凌晨2点（用户时区）自动触发采购建议计算
- 前置条件：
  - 用户具备VIP权限（进阶版以上）
  - 商品状态为"在售"
  - 商品至少维护了一条供货关系

## 7. 采购建议覆盖规则

- 已有建议 + 新计算量 > 0 → 覆盖原建议
- 新计算量 = 0 → 删除原有建议
- 商品停售 → 清除该商品的所有建议

## 8. 生成采购单校验

生成采购单时需校验：
- 供应商不为空且状态正常
- 采购价不为空
- 建议采购量 > 0

**未绑定供应商处理**：弹窗让用户临时选择供应商，不保存绑定关系。

## 9. 状态机

详见 [state-machines/procurement-states.md](state-machines/procurement-states.md)

### 9.1 采购单状态流转

```
待采购（草稿） → 待采购 → 在途中 → 部分收货 → 已完成/已取消
```

### 9.2 采购退票状态流转

```
待提交 → 已提交税局 → 已开票/已取消
```

## 10. 历史业务规则

- [PO-CREATE-001] 采购单创建时校验供应商有效性
- [PO-RECEIVE-001] 入库数量不能超过采购数量
- [PO-QC-001] 入库质检不合格的处理流程
- [PO-TRIGGER-001] 订单缺货 → 触发采购单创建
- [PO-CONFIRM-001] 确认采购流程
- [PO-PUSH-001] 推送三方仓流程

### 10.1 采购建议业务规则

- [PROCURE-SUGGEST-001] 支持用户自主设置补货策略，系统每天定时自动生成补货建议
- [PROCURE-SUGGEST-002] 支持按供应商、仓库等维度筛选，编辑建议数量，并一键生成采购单（草稿状态，标记来源）
- [PROCURE-SUGGEST-003] 如果存在待采购（草稿）状态的采购单，需要提醒用户，避免触发生成多余的采购单
- [PROCURE-SUGGEST-004] 已支持创建采购单、编辑、删除、导入导出、状态流转（待采购→在途中→部分收货→已完成/已取消）
- [PROCURE-SUGGEST-005] 供应商绑定、MOQ处理、在途库存扣除
- [PROCURE-SUGGEST-006] 已有功能：库存清单页面支持按"仓库+SKU"维度设置低库存规则（固定值、按备货天数、不设置），触发后仅提醒，不联动采购单
- [PROCURE-SUGGEST-007] 对于三方仓，目前暂未直接对接在途库存数据

### 10.2 供货关系业务规则

- [PROCURE-SUPPLIER-001] SKU可绑定多个供应商，首次绑定自动设为默认
- [PROCURE-SUPPLIER-002] 删除默认供应商后自动取最新绑定为默认
- [PROCURE-SUPPLIER-003] 供应商/采购价按优先级链获取：供货关系→最新采购单→商品管理→空

### 10.3 在途中变更业务规则

- [PROCURE-TRANSIT-001] 自有仓在途采购单可修改运单号、备注、预计到达日期
- [PROCURE-TRANSIT-002] 三方仓在途采购单变更内容受限
- [PROCURE-TRANSIT-003] 变更后记录changeLogList

### 10.4 收货备注业务规则

- [PROCURE-NOTE-001] 支持多条备注管理（新增/编辑/删除）
- [PROCURE-NOTE-002] 收货列表/详情/打印/导出均需展示noteList

## 11. 进口发票

### 11.1 判断条件

进口发票的判定条件：`idDEST=3` 且 `emit` 的 `cnpj` 在系统中存在。

### 11.2 字段映射差异

进口发票与普通发票的字段映射不同：

| 字段 | 普通发票 | 进口发票 |
|------|----------|----------|
| Supplier | `<emit>` | `<dest>` |
| Invoice Account | — | `<emit>` |
| Invoice Value | — | `vNF` |

**注意**：进口发票Supplier取`<dest>`而非`<emit>`，这是常见的错误点。

## 12. 采购退票

### 12.1 qcom/qtrib 退票规则

- 全额退票 → 全额退（qcom/qtrib全额退回）
- 部分退票 → 按比例退（保留2位小数）

### 12.2 CSOSN=900 退票规则

CSOSN=900退票时，需判断原发票是否含ICMSST：
- 原发票含ICMSST → 退票需传ICMSST值
- 原发票不含ICMSST → 退票不传ICMSST值

### 12.3 退票上线顺序

退票功能上线顺序：发票服务 → app → cpa（跑历史数据约2小时）

## 13. 在途中采购单变更

### 13.1 自有仓

在途采购单可修改：
- 运单号
- 备注
- 预计到达日期

### 13.2 三方仓

在途采购单变更内容受限（具体限制待确认）。

### 13.3 变更记录

所有变更操作记录到 `changeLogList`，采购单列表和详情可查看。

## 14. 收货备注管理

- 支持对采购收货添加多条备注
- 备注操作：新增、编辑、删除
- 展示范围：收货列表、收货详情、打印收货清单、导出Excel均需展示 `noteList`

## 15. 历史缺陷与坑

### 15.1 已知缺陷

- 入库数量超过采购数量导致库存异常（见 RC-001 边界值未覆盖）
- 质检不合格未正确处理（见 RC-004 逆向操作未覆盖）
- 同一 SKU 多个采购单入库顺序错误
- 采购单部分发货、在途支持修改

### 15.2 新增缺陷根因

- **qcom≠qtrib退票比例问题**：部分退票时qcom/qtrib按比例计算精度不足（需保留2位小数）
- **进口发票Supplier取值错误**：误用`<emit>`代替`<dest>`
- **CSOSN=900退票ST税不一致**：未判断原发票ICMSST导致退票传值错误
- **在途库存定义歧义**：三方仓在途库存数据未直接对接，导致计算偏差

## 16. API 列表

### 16.1 采购单管理

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| POST /api/procure/list | POST | 采购单列表（含receiveAmount/changeLogList） | page, size, status |
| POST /api/procure/create | POST | 创建采购单 | erpNo, skuList[], boxList[] |
| POST /api/procure/confirm | POST | 确认采购 | procureId |
| POST /api/procure/push | POST | 推送三方仓 | procureId, warehouseCode |
| GET /api/procure/detail | GET | 采购单详情 | procureId |
| POST /api/procure/audit | POST | 审核 | procureId, result |
| POST /api/procure/receive | POST | 入库（含noteList） | procureId, receivedQty, noteList |
| POST /api/procure/intransit-save-procure | POST | 在途中保存 | procureId |
| POST /api/procure/excel | POST | 导出Excel（含新增字段） | filters |

### 16.2 收货管理

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| POST /api/procure-recevice/update-note | POST | 收货备注编辑 | noteId, content |
| POST /api/procure-recevice/recevice | POST | 采购收货（含noteList） | procureId, items, noteList |
| POST /api/procure-recevice/list | POST | 收货列表 | page, size |
| POST /api/procure-recevice/detail | POST | 收货详情 | receviceId |
| GET /api/procure-recevice/print-procure-recevice | GET | 打印收货清单 | receviceId |
| POST /api/procure-recevice/excel | POST | 收货导出Excel | filters |

## 17. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Inventory | 采购入库 → 库存增加（flowType=采购入库）；在途库存参与补货计算 |
| Order | 订单缺货 → 触发采购单创建 |
| Warehouse | 入库到指定仓库；自有仓/三方仓变更规则不同 |
| Finance | 采购结算、巴西采购发票同步、进口发票映射、采购退票 |
| Product | 供货关系绑定、商品在售状态影响采购建议生成 |
| VIP/Subscription | 进阶版以上会员才可用采购建议功能 |

## 18. 测试场景

### 18.1 采购建议测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 补货建议生成 | P0 | 公式计算准确性、日均销量计算 |
| 在途库存扣除 | P0 | 在途库存正确扣除、草稿采购单不扣除 |
| 异常销量剔除 | P0 | 断货日零销量被忽略 |
| 存在草稿采购单提醒 | P1 | 避免生成多余采购单 |
| 多仓库/多供应商筛选 | P0 | 维度筛选准确性 |
| 一键生成采购单 | P0 | 草稿状态、标记来源、MOQ处理 |
| 低库存规则设置 | P1 | 固定值/备货天数/不设置 |
| 建议数量编辑 | P1 | 手动调整建议数量 |
| MOQ向上取整（边界） | P0 | Q < MOQ取MOQ，Q > MOQ按倍数取整边界值 |
| MOQ向上取整（常规） | P1 | 常规数量按起订倍数取整 |
| 季节性系数日期区间交集 | P2 | 日期区间交叉时季节性系数应用 |
| VIP到期后功能不可用 | P1 | 到期后无法进入采购建议页面，系统不再生成 |
| 按供应商分组生成采购单 | P0 | 不同供应商商品分组生成独立采购单 |
| 未绑定供应商弹窗临时选择 | P1 | 弹窗选择供应商，不保存绑定关系 |
| 采购建议采纳率统计 | P2 | 建议被采纳的比例统计 |
| 全部重新计算性能 | P1 | 10W+商品的全量计算性能 |

### 18.2 补货策略测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 三层维度优先级 | P0 | SKU维度 > 仓库维度 > 全局默认 |
| 全局默认策略生效 | P1 | 未配置仓库/SKU维度时使用全局 |
| 仓库维度覆盖全局 | P1 | 配置仓库维度后不使用全局 |
| SKU维度覆盖仓库和全局 | P0 | 最高优先级正确生效 |

### 18.3 供货关系测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 多供应商绑定 | P0 | 一个SKU绑定多个供应商 |
| 默认供应商自动设置 | P1 | 首次绑定自动为默认 |
| 删除默认供应商后自动切换 | P1 | 取最新绑定为默认 |
| 供应商优先级链 | P0 | 供货关系→最新采购单→商品管理→空 |

### 18.4 进口发票测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 进口发票判断条件 | P0 | idDEST=3且emit.cnpj存在 |
| Supplier字段映射 | P0 | 进口发票Supplier取dest非emit |
| Invoice Account映射 | P1 | 取emit |
| Invoice Value映射 | P1 | 取vNF |

### 18.5 采购退票测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 全额退票qcom/qtrib | P0 | 全额退回 |
| 部分退票qcom/qtrib比例 | P0 | 按比例退，保留2位小数 |
| CSOSN=900退票含ICMSST | P0 | 原发票含ST则退票传ST值 |
| CSOSN=900退票不含ICMSST | P0 | 原发票不含ST则不传 |
| 退票状态流转 | P1 | 待提交→已提交税局→已开票/已取消 |

### 18.6 在途中变更测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 自有仓修改运单号 | P1 | 可修改 |
| 自有仓修改备注 | P2 | 可修改 |
| 自有仓修改预计到达日期 | P1 | 可修改 |
| 三方仓变更限制 | P1 | 变更内容受限 |
| 变更记录changeLogList | P0 | 所有变更操作可追溯 |

### 18.7 收货备注测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 新增收货备注 | P1 | 备注成功保存 |
| 编辑收货备注 | P2 | 备注内容更新 |
| 删除收货备注 | P2 | 备注成功删除 |
| 备注在列表/详情/打印/导出展示 | P1 | noteList全链路展示 |
