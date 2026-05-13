# UpSeller 知识图谱 — Map of Content

> 本文件为 Obsidian 入口页，打开 `knowledge/` 目录即可看到完整图谱。
> Claude Code 在 Step -1 中通过 `_index.yaml` 关键词匹配加载对应文件，Obsidian 通过本 MOC 做人工导航。

## 业务模块

| 模块 | 文件 | 状态机 | 核心关键词 |
|------|------|--------|-----------|
| [[order|订单 Order]] | [[order]] | [[state-machines/order-states|状态机]] | 订单、配对、发货、开票、波次拣货、赠品 |
| [[inventory|库存 Inventory]] | [[inventory]] | [[state-machines/inventory-states|状态机]] | 库存、占用、释放、扣减、同步、三方仓、组合SKU |
| [[product|产品 Product]] | [[product]] | [[state-machines/product-states|状态机]] | 产品、SKU、美客多、Shopee、Catalog、刊登 |
| [[procurement|采购 Procurement]] | [[procurement]] | [[state-machines/procurement-states|状态机]] | 采购单、供应商、入库、箱唛 |
| [[finance|财务 Finance]] | [[finance]] | [[state-machines/finance-states|状态机]] | 对账、结算、税务、发票、利润、记账 |
| [[promotion|促销 Promotion]] | [[promotion]] | — | 折扣、VIP、自动延续、闪购 |
| [[customer-service|客服 Customer Service]] | [[customer-service]] | — | 工单、消息、CRM、任务跟进 |
| [[data|数据 Data]] | [[data]] | — | 报表、导出、AI诊断、看板 |
| [[common|通用 Common]] | [[common]] | — | API规范、缺陷根因、用户、店铺授权、发布流程 |

## 状态机总览

- [[state-machines/order-states|订单状态机]] — 主状态、子状态、波次拣货、TK退货退款
- [[state-machines/product-states|产品状态机]] — 草稿→发布→在线→下架→删除
- [[state-machines/inventory-states|库存状态机]] — 操作事件驱动变更
- [[state-machines/procurement-states|采购状态机]] — 采购单生命周期
- [[state-machines/finance-states|财务状态机]] — 账单/对账/结算状态

## 跨实体高风险链路

```
[[order|订单]] 创建 → [[inventory|库存]] 占用（并发超卖风险）
[[order|订单]] 编辑配对 → [[inventory|库存]] 释放旧+占用新（原子性风险）
[[order|订单]] 发货 → [[inventory|库存]] 扣减（幂等性风险）
[[order|订单]] 缺货 → [[procurement|采购]] 生成（重复采购风险）
[[product|产品]] 配对变更 → [[inventory|库存]] 同步（状态流转风险）
[[inventory|库存]] 同步 → 平台 API（延迟/死锁风险）
[[order|订单]] 完成 → [[finance|财务]] 结算（分摊准确性风险）
```

## 实体关系

```
[[order|Order]] ──N:1──> [[order-item|OrderItem]]
[[order|Order]] ──1:1──> [[inventory|Inventory]] (占用/释放/扣减)
[[order|Order]] ──N:1──> [[product|Product]] (配对)
[[order|Order]] ──N:1──> [[procurement|Procurement]] (缺货触发)
[[product|Product]] ──1:N──> [[inventory|Inventory]] (SKU维度)
[[inventory|Inventory]] ──N:1──> [[inventory|Warehouse]] (仓库维度)
[[order|Order]] ──1:1──> [[finance|Invoice]] (开票)
[[promotion|Promotion]] ──N:1──> [[product|Product]] (活动绑定)
[[customer-service|Task]] ──N:1──> [[common|User]] (CRM跟进)
```

## 平台矩阵

| 平台 | 产品 | 订单 | 库存同步 | 物流 | 开票 |
|------|------|------|----------|------|------|
| Mercado Libre | Family/UP/Item | Webhook+定时 | ✅ | ME1/ME2/Flex/Full | 巴西必开 |
| Shopee | Product/SKU | Webhook+定时 | ✅ | SLS | 不支持 |
| Amazon | ASIN/SKU | SP-API | ✅ | FBA/FBM | 不支持 |
| Temu | Product | API | ✅ | 平台物流 | 金额0特殊处理 |
| TikTok | Product | API | ✅ | 平台物流 | 样品订单 |
| Walmart | Item/Product | API | ✅ | WFS/Seller | 不支持 |
| Shein | Product | API | ✅ | 自发货 | 部分退款不占库存 |
| AliExpress | Product | API | ✅ | 3PL/4PL | 不支持 |
| Falabella | Product | API | ❌ | ChileExpress | 高危操作需校验 |
| Nuvemshop | Product | API | ✅ | 自发货 | 支持COD |

## 缺陷根因索引

详见 [[common#缺陷根因模式|缺陷根因模式]]：

| 编号 | 类别 | 风险等级 |
|------|------|----------|
| RC-001 | 边界值未覆盖 | P0 |
| RC-002 | UP侧异常未覆盖 | P0 |
| RC-003 | 第三方依赖异常 | P1 |
| RC-004 | 逆向操作未覆盖 | P1 |
| RC-005 | 数据多样性未覆盖 | P1 |
| RC-006 | 状态流转未覆盖 | P1 |
| RC-007 | 数据兼容未覆盖 | P1 |
| RC-008 | 并发幂等未覆盖 | P0 |
| RC-009 | 回归资产缺失 | P2 |
| RC-010 | 批量编辑变种属性错乱 | P0 |
| RC-011 | 新增变种价格为空 | P1 |
| RC-012 | 发票API隔离运费计算事故 | P0 |

## 维护说明

- **写入者**: Claude Code（自动维护）
- **更新方式**: 用户将原始资料放入 `raw-knowledge/` → Claude 蒸馏更新 `knowledge/`
- **观测者**: Obsidian（只读查看 + 图谱可视化）
- **索引**: `_index.yaml` 用于 Claude 关键词匹配，`MOC.md` 用于 Obsidian 人工导航
