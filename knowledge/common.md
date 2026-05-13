---
module: common
updated_at: 2026-05-11
source_files:
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
  - knowledgebase/02-API模式/upseller-apis.md
  - knowledgebase/05-缺陷根因/defect-root-causes.md
  - raw-knowledge/99-common/StoreAuth.md
  - raw-knowledge/99-common/Task.md
  - raw-knowledge/99-common/User.md
  - raw-knowledge/99-common/Subscription.md
  - raw-knowledge/99-common/发布流程.md
  - raw-knowledge/99-common/antu-apis.md
version: 1.2
tags:
  - knowledge/common
  - module/erp
  - knowledge/api
  - knowledge/defect-root-cause
aliases:
  - 通用知识
  - Common
  - API规范
  - 缺陷根因
---

# Common 通用知识

## 1. API 通用模式

### 通用接口模式
- 列表查询: GET/POST /api/{module}/list, 分页(page/size), 响应{total,pages,records}
- 详情查询: GET /api/{module}/detail, 参数id
- 创建/更新: POST /api/{module}/create|update
- 删除: POST /api/{module}/delete|remove, 参数id或ids[]
- 同步: POST /api/{module}/sync, 参数 platform, storeId

### UpSeller 模块命名对照

| 模块 | 英文名 | 示例路径 |
|------|--------|----------|
| 订单 | order | /api/order/detail |
| 库存 | inventory | /api/inventory/query |
| 商品 | product/sku | /api/sku/list |
| 采购 | procure | /api/procure/create |
| 促销 | promotion | /api/promotion/create |
| 仓库 | warehouse | /api/warehouse/list |

### 面单服务迁移接口

| 接口 | 方法 | 说明 |
|------|------|------|
| /api/print-label | POST | 打印面单 |
| /api/pick/merge-print | POST | 拣货合并打印 |
| /api/print-invoice | POST | 打印发票 |
| /api/print-procure-invoice | POST | 打印采购发票 |
| /api/pack-slip/print | POST | 打印装箱单 |

### 操作命名对照

| 操作 | 英文名 | HTTP方法 | 示例 |
|------|--------|----------|------|
| 查询 | query/detail/list | GET | /api/order/detail |
| 创建 | create | POST | /api/order/create |
| 更新 | update/edit | POST/PUT | /api/order/update |
| 删除 | delete/remove | POST/DELETE | /api/order/delete |
| 保存 | save | POST | /api/sku-order/save |

### 响应状态码
| code | 含义 | 处理建议 |
|------|------|----------|
| 0 | 成功 | 正常处理 |
| 400 | 请求参数错误 | 检查参数合法性 |
| 401 | 未授权 | 检查登录状态 |
| 403 | 无权限 | 检查用户权限 |
| 404 | 资源不存在 | 检查ID是否正确 |
| 500 | 服务器错误 | 重试或联系开发 |
| 503 | 服务暂不可用 | 稍后重试 |

### 分页测试边界
- page=0(边界), page=1(正常), page=最大值
- size=0(边界), size=100(最大), size=101(超限)
- sort=不存在字段, order=非法值(非asc/desc)
- 无筛选条件、单个条件、多个条件组合、条件值为空/null

## 2. 字段命名规范

| 业务含义 | 字段名 | 类型 | 示例 |
|----------|--------|------|------|
| 订单ID | orderId | string | "ORD20241201001" |
| SKU | skuId | string | "SKU-0001-0001" |
| 产品ID | itemId | string | "ITEM123456" |
| 仓库ID | warehouseId | string | "WH001" |
| 数量 | quantity | integer | 10 |
| 价格 | price/amount | decimal | 99.99 |
| 状态 | status/state | integer/enum | 1 |
| 创建时间 | createTime | datetime | "2025-04-10 14:30:00" |
| 更新时间 | updateTime | datetime | "2025-04-10 14:30:00" |
| 开始时间 | beginTime/startTime | datetime | "2025-04-10 14:30:00" |
| 结束时间 | endTime | datetime | "2025-04-10 14:30:00" |

## 3. 缺陷根因模式（RC-001 ~ RC-009）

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
| RC-010 | 批量编辑变种属性错乱 | P0 | 主题和属性拆开遍历与平台规则不一致 |
| RC-011 | 新增变种价格为空 | P1 | price=null导致平台报错 |
| RC-012 | 发票API隔离运费计算事故 | P0 | vFrete参数丢失，影响2809用户/35643订单 |

## 4. 实体关系图谱

| 实体 | 风险等级 | 核心场景 | 关联实体 |
|------|----------|----------|----------|
| Order | P0 | 订单生命周期、配对、发货 | OrderItem, Product, Inventory, Warehouse |
| Inventory | P0 | 库存管理、占用释放、同步 | Product, Order, PurchaseOrder, Warehouse |
| Promotion | P1 | 促销活动、自动延续 | Product, VIP |
| PurchaseOrder | P1 | 采购单管理、入库 | Inventory, Warehouse |
| Product | P1 | 商品管理、SKU配对 | Inventory, Order, Promotion |
| Warehouse | P1 | 仓库管理、发货 | Inventory, Order |
| Invoice | P1 | 开票管理 | Order |
| Package | P2 | 包裹物流 | Order |

### 跨实体高风险链路

| 链路 | 风险 | 测试重点 |
|------|------|----------|
| 订单创建 → 库存占用 | 并发超卖 | 并发扣减一致性 |
| 订单编辑配对 → 库存释放/占用 | 中间状态不一致 | 原子性校验 |
| 订单发货 → 库存扣减 | 重复扣减 | 幂等性校验 |
| 促销自动延续 → 产品发布 | 时间边界 | 时间边界测试 |
| 采购入库 → 库存增加 | 入库数量错误 | 入库数量校验 |

## 5. 平台不变性约束

- [订单] 订单编辑权限校验
- [订单] 开票状态校验
- [库存] 库存数量非负约束
- [库存] 并发库存扣减安全
- [促销] 促销活动自动延续
- [库存] 库存不能为负数 (availableQty >= 0, occupiedQty >= 0)
- [库存] totalQty = availableQty + occupiedQty
- [促销] end_time 必须 > start_time
- [促销] 延续截止时间最长3年
- [价格] 批发价含税/不含税互斥（二选一）
- [价格] 自动调价产品禁止手动修改价格
- [产品] 3PF店铺不支持发布产品
- [物流] Flex与ME1/自定义物流互斥
- [导入] 价格导入涨幅>100%/降幅>50%需拦截确认

## 7. StoreAuth 店铺授权

### 7.1 实体定义

UpSeller 用户店铺授权信息。

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 店铺数 | integer | 排除手工店铺，数值范围筛选 |
| 授权平台 | enum | 多选，现有所有平台 |
| 授权情况 | enum | 全部/是/否 |
| 未授权店铺原因 | enum | UP未对接/用户无店铺 |

**未授权原因细分**：
- **UP未对接**: WooCommerce, Tray, Loja Integrada, Netshoes, Yampi
- **用户无店铺**: 计划开店/还没想好/市场调研/买家/其他

### 7.2 支持平台授权列表

| 平台 | 授权状态 |
|------|----------|
| Mercado Libre | 已支持 |
| Shopee | 已支持 |
| Amazon | 已支持 |
| Temu | 已支持 |
| TikTok | 已支持 |
| Walmart | 已支持（2026-03） |
| Shopify | 已支持 |
| Nuvemshop | 已支持 |

### 7.3 平台对接详情

| 平台 | 对接能力 | 特殊规则 |
|------|----------|----------|
| Walmart | 在线产品对接、库存对接 | 新增平台（2026-03） |
| Falabella | 拆包订单、高危操作安全校验 | 拆包需校验订单状态 |
| AliExpress | 3PL/4PL判断 | 区分物流模式 |
| KWAI | 含买家运费开票 | 开票金额含运费 |
| Nuvemshop | 开票取值、货到付款 | 支持COD支付方式 |

## 8. User 用户

### 8.1 实体定义

UpSeller 平台用户/账号信息，CRM 系统核心实体。

| 字段名 | 类型 | 说明 |
|--------|------|------|
| PUID | string | 用户唯一标识 |
| 国家 | string | 多选，所有国家站点 |
| 是否中国用户 | enum | 全部/是/否 |
| 注册时间 | datetime | 时间区间筛选 |
| 账号类型 | enum | 主账号/子账号 |
| 用户状态 | enum | 现有所有用户状态 |
| 最近登录时间 | datetime | 时间区间筛选 |
| 注册阶段 | enum | 已完成注册/停留在第一步/停留在第二步 |

### 8.2 数据脱敏规则

```yaml
rule_id: USER-PRIVACY-001
name: 用户数据脱敏
fields:
  邮箱:
    format: "后缀正常显示，前缀只显示前两位和后两位，小于等于4位全部屏蔽"
    example: "14****95@qq.com"
  手机号:
    format: "区号正常显示，号码展示前3位和后4位，中间打星号"
    example: "+86 123****4567"
```

### 8.3 关联实体

- Task - 用户跟进任务
- Subscription - 用户套餐信息
- StoreAuth - 店铺授权信息

## 9. Task 任务

### 9.1 实体定义

CRM 系统中的用户跟进任务，支持套餐未续费、注册未授权等场景。

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 任务名称 | string | 运营自定义命名 |
| 任务类型 | enum | 套餐未续费跟进/注册未授权跟进 |
| 任务目标 | string | 跟进希望达到的目的 |
| 子任务总数 | integer | 任务内子任务总数 |
| 未开始 | integer | 未完成的子任务数 |
| 跟进中 | integer | 正在跟进中的子任务数 |
| 取消 | integer | 被取消的子任务数 |
| 成功 | integer | 成功完成的子任务数 |
| 失败 | integer | 跟进失败的子任务数 |
| 创建人 | string | 创建任务的人员 |
| 任务创建时间 | datetime | 精确到秒 |

### 9.2 任务状态流转

```
未开始 → 跟进中 → 成功/失败/取消
```

### 9.3 业务规则

```yaml
rule_id: TASK-001
name: 套餐未续费任务成功判定
description: 跟进后的用户在指定天数内完成续费视为成功
duration: 7天

rule_id: TASK-002
name: 触达次数限制
description: 15天内触达次数判断
threshold: "大于等于2次 / 小于2次"
```

## 10. Subscription 套餐

### 10.1 实体定义

| 字段名 | 类型 | 说明 |
|--------|------|------|
| 套餐状态 | enum | 已过期/未过期 |
| 当前套餐等级 | enum | Free/vip1/vip2/vip3/vip4 |
| 套餐到期时间 | datetime | UTC时间 |
| 套餐购买方式 | enum | 赠送/自行购买 |
| 最近一次交易币种 | enum | 现有所有币种 |

### 10.2 业务规则

- [SUB-001] UpSeller 套餐等级分为 Free 和 vip1-vip4 共5个等级
- [SUB-002] 免费版套餐视为赠送
- [SUB-003] 过期套餐购买方式判定：取用户最近一次套餐的购买状态

## 11. 安兔海外仓 API（Antu API）

### 11.1 认证方式

- **域名**: https://antuapi.siyuxq.com
- **认证**: OAuth2.0 + HMAC-SHA256
- **Token接口**: POST /openapi/oauth/token
- **签名算法**: HMAC-SHA256(appSecret, signParams)
- **签名参数**: `appKey={appKey}&nonce={nonce}&timestamp={timestamp}`
- **请求头**: X-App-Key, X-Timestamp, X-Nonce, X-Sign, X-Sign-Type

### 11.2 核心接口

| 接口 | 方法 | 说明 |
|------|------|------|
| POST /openapi/oauth/token | POST | 获取OAuth Token |
| POST /openapi/product/create | POST | 创建产品 |
| GET /openapi/product/list | GET | 查询产品列表 |
| POST /openapi/product/update | POST | 更新产品 |
| POST /openapi/inbound/create | POST | 创建入库单 |
| GET /openapi/inbound/list | GET | 查询入库单列表 |
| GET /openapi/inventory/list | GET | 查询库存列表 |
| POST /openapi/order/create | POST | 创建订单 |
| GET /openapi/warehouse/list | GET | 查询仓库列表 |
| GET /openapi/logistics-product/list | GET | 查询物流产品列表 |

## 12. 发布流程

### 12.1 需求/Bug 发布流程

1. 发布到测试环境（上线清单系统）
2. 同步发布信息到群里
3. 通知测试回归
4. 发布 Alpha 环境
5. Alpha 发布后同步信息
6. 通知测试回归（Alpha）
7. 线上环境发布（多分支：App/定时任务/前端/Kafka/发票服务）
8. 修改需求状态为已上线
9. 通知下一车需求合代码
10. 发布进度监控

### 12.2 管理后台发布流程

管理后台与 App 分开，随时可以发车。
流程：测试环境 → 直接发线上（无 Alpha）

### 12.3 关键系统地址

| 系统 | 地址 | 用途 |
|------|------|------|
| 上线清单 | https://up-pangu.meiyunji.net/#/release/list | 发布管理 |
| 版本触发 | https://oprtools.meiyunji.net/#/api/up | 触发版本分支通知 |
| 发布监控 | https://cd-pipeline.meiyunji.net/job/upseller-micro-new/ | Jenkins 构建监控 |

### 12.4 分支清单

| 服务 | 分支名 |
|------|--------|
| App | upseller-app-k8s-new |
| 定时任务 | upseller-cron-k8s-new |
| 前端 | upseller-micro-new |
| Kafka | upseller-kafka-k8s |
| 发票服务 | upseller-invoice-alpha-new |
| 媒体空间-测试 | upseller-media-space-test |
| 媒体空间-Alpha | upseller-media-space-alpha |

## 13. 通用测试方法论

### TDD 原则
- 先写测试用例，再实现功能
- 覆盖 P0/P1/P2/P3 优先级
- 关注边界值、异常值、并发场景

### 测试数据准备
- 每个模块准备足够的测试数据
- 测试数据应覆盖正常、异常、边界场景
- 测试数据应与生产数据隔离
