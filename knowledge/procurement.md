---
module: procurement
updated_at: 2026-05-09
source_files:
  - knowledgebase/01-业务实体/Procurement.md
version: 1.0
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
