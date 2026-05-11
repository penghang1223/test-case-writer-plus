---
module: procurement
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Procurement.md
  - raw-knowledge/03-procurement/Procurement.md
version: 1.1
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

**数据库表结构**（参考来源：Procurement.md）：
- erpNo: ERP编号
- skuList: SKU列表
- boxList: 箱唛列表
- procureId: 采购单ID
- warehouseCode: 仓库编码

## 2. 状态机

详见 [state-machines/procurement-states.md](state-machines/procurement-states.md)

## 3. 历史业务规则

- [PO-CREATE-001] 采购单创建时校验供应商有效性
- [PO-RECEIVE-001] 入库数量不能超过采购数量
- [PO-QC-001] 入库质检不合格的处理流程
- [PO-TRIGGER-001] 订单缺货 → 触发采购单创建
- [PO-CONFIRM-001] 确认采购流程
- [PO-PUSH-001] 推送三方仓流程

## 4. 历史缺陷与坑

- 入库数量超过采购数量导致库存异常（见 RC-001 边界值未覆盖）
- 质检不合格未正确处理（见 RC-004 逆向操作未覆盖）
- 同一 SKU 多个采购单入库顺序错误
- 采购单部分发货、在途支持修改

## 5. 采购建议规则（来自 REQ-005）

### 5.1 补货模型

**计算公式**：建议采购量 = 日均销量 × 覆盖天数 - (当前库存 + 在途库存)

**关键概念**：
- **补货点**：触发补货的库存阈值，库存低于此值系统建议补货
- **目标库存（水位线）**：决定最多补到多少
- **在途库存**：状态为"在途中"的采购单/调拨单中尚未入库的商品数量，**不含**待采购（草稿）状态的采购单
- **异常销量剔除**：如忽略断货日的零销量

**库存水位线**：本系统包括2条水位线
1. 补货点（低库存）：决定什么时候触发补货
2. 目标库存：决定最多补到多少

### 5.2 采购建议业务规则

- [PROCURE-SUGGEST-001] 支持用户自主设置补货策略，系统每天定时自动生成补货建议
- [PROCURE-SUGGEST-002] 支持按供应商、仓库等维度筛选，编辑建议数量，并一键生成采购单（草稿状态，标记来源）
- [PROCURE-SUGGEST-003] 如果存在待采购（草稿）状态的采购单，需要提醒用户，避免触发生成多余的采购单
- [PROCURE-SUGGEST-004] 已支持创建采购单、编辑、删除、导入导出、状态流转（待采购→在途中→部分收货→已完成/已取消）
- [PROCURE-SUGGEST-005] 供应商绑定、MOQ处理、在途库存扣除
- [PROCURE-SUGGEST-006] 已有功能：库存清单页面支持按"仓库+SKU"维度设置低库存规则（固定值、按备货天数、不设置），触发后仅提醒，不联动采购单
- [PROCURE-SUGGEST-007] 对于三方仓，目前暂未直接对接在途库存数据

### 5.3 采购单状态流转

```
待采购（草稿） → 待采购 → 在途中 → 部分收货 → 已完成/已取消
```

### 5.4 采购建议测试场景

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

## 5. API 列表

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/procure/list | GET | 采购单列表 | page, size, status |
| POST /api/procure/create | POST | 创建采购单 | erpNo, skuList[], boxList[] |
| POST /api/procure/confirm | POST | 确认采购 | procureId |
| POST /api/procure/push | POST | 推送三方仓 | procureId, warehouseCode |
| GET /api/procure/detail | GET | 采购单详情 | procureId |
| POST /api/procure/audit | POST | 审核 | procureId, result |
| POST /api/procure/receive | POST | 入库 | procureId, receivedQty |

## 6. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Inventory | 采购入库 → 库存增加（flowType=采购入库） |
| Order | 订单缺货 → 触发采购单创建 |
| Warehouse | 入库到指定仓库 |
| Finance | 采购结算、巴西采购发票同步 |
