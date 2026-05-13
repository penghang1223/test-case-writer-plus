---
module: promotion
updated_at: 2026-05-11
source_files:
  - raw-knowledge/01-product/Promotion.md
  - raw-knowledge/01-product/Subscription.md
  - raw-knowledge/01-product/tiktok_promotion_activity.md
  - raw-knowledge/01-product/tiktok_promotion_fail_product.md
  - raw-knowledge/01-product/tiktok_promotion_product.md
  - raw-knowledge/01-product/tiktok_promotion_renew_record.md
  - raw-knowledge/01-product/tiktok_promotion_renew_task.md
version: 1.0
tags:
  - knowledge/promotion
  - module/erp
  - knowledge/vip
  - knowledge/subscription
  - knowledge/crm
aliases:
  - 促销模块
  - Promotion
  - VIP套餐
  - 自动延续
---

# Promotion 模块知识

## 1. 实体定义

### 1.1 Promotion（促销活动）

**定义**：促销活动管理，支持 TikTok 等平台的营销活动，支持自动延续机制。

**数据库主表**: `t_promotion_activity`

**核心字段**：

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| id | string | Y | 活动ID | 主键 |
| activity_name | string | Y | 活动名称 | |
| begin_time | datetime | Y | 开始时间 | 必须 > 当前时间 |
| end_time | datetime | Y | 结束时间 | 必须 > 开始时间 |
| renew_end_time | datetime | N | 延续截止时间 | 最长3年 |
| activity_status | enum | Y | 活动状态 | 0=未开启, 1=生效中, 2=已结束 |
| status | enum | Y | 执行状态 | 1=生效中, 2=手动结束, 3=执行完成 |

### 1.2 tiktok_promotion_activity

**定义**：TikTok 促销活动实体，支持折扣/闪购活动的自动延续。

| 字段名 | 说明 |
|--------|------|
| activity_id | 活动ID |
| activity_title | 活动标题 |
| activity_type | 活动类型（折扣/闪购） |
| activity_status | 活动状态 |
| begin_time | 开始时间 |
| end_time | 结束时间 |
| product_quantity | 商品数量 |
| enable_auto_renew | 是否启用自动延续 |
| renew_status | 延续状态 |
| renew_task_id | 关联延续任务ID |
| is_auto_generated | 是否自动生成 |
| renew_parent_activity_id | 延续父活动ID |

### 1.3 tiktok_promotion_product（活动商品）

| 字段名 | 说明 |
|--------|------|
| item_id | 商品ID |
| variation_id | 变种ID |
| activity_price_amount | 活动价格 |
| discount | 折扣比例 |
| item_quantity_limit | 商品限购数量 |
| variation_quantity_limit | 变种限购数量 |

### 1.4 tiktok_promotion_fail_product（延续失败商品）

| 字段名 | 说明 |
|--------|------|
| promotion_id | 促销活动ID |
| item_id | 商品ID |
| variation_id | 变种ID |
| err_msg | 错误信息 |

### 1.5 tiktok_promotion_renew_task（延续任务）

| 字段名 | 说明 |
|--------|------|
| source_promotion_id | 来源活动ID |
| current_promotion_id | 当前活动ID |
| renew_end_time | 延续截止时间 |
| renew_num | 延续次数 |
| next_trigger_time | 下次触发时间 |
| duration_ms | 持续时间（毫秒） |
| status | 任务状态 |
| exec_state | 执行状态 |

### 1.6 tiktok_promotion_renew_record（延续记录）

| 字段名 | 说明 |
|--------|------|
| renew_task_id | 延续任务ID |
| promotion_id | 促销活动ID |
| parent_promotion_id | 父活动ID |
| success_product_count | 成功商品数量 |
| fail_product_count | 失败商品数量 |
| has_fail | 是否有失败 |
| status | 记录状态 |

## 2. 状态机

### 2.1 促销活动状态机

```
[*] --> 未开启: 创建
未开启 --> 生效中: 到达开始时间
生效中 --> 已结束: 到达结束时间
生效中 --> 手动结束: 用户操作
已结束 --> 自动延续: 触发延续(结束前1.5h)
自动延续 --> 生效中: 创建新活动
```

**状态定义**：

| 活动状态 | 执行状态 | 说明 |
|----------|----------|------|
| 0=未开启 | - | 活动已创建但未到开始时间 |
| 1=生效中 | 1=生效中 | 活动正在进行 |
| 2=已结束 | 2=手动结束 | 用户手动结束 |
| - | 3=执行完成 | 活动自然结束 |

### 2.2 TikTok 平台活动时长限制

| 活动类型 | 平台限制 | 自动延续限制 |
|----------|----------|-------------|
| TK折扣活动 | 10min - 365天 | 最长3年 |
| TK闪购活动 | 10min - 3天 | 最长3年 |
| Shopee折扣活动 | 10min - 180天 | 无限制（但平台规则最长180天） |

## 3. 核心业务规则

### 3.1 自动延续规则

```yaml
rule_id: PRM-RENEW-001
name: 促销活动自动延续
trigger: 活动结束前1.5小时
process:
  1. 复制父活动配置
  2. 创建新活动记录
  3. 发布产品到平台
  4. 记录延续结果
constraints:
  - 延续截止时间最长3年
  - 执行中不可修改
  - 延续失败需告警
  - 失败商品需记录到 tiktok_promotion_fail_product
```

```yaml
rule_id: PRM-RENEW-002
name: 自动延续使用量计数
description: VIP 用户的自动延续使用量，按同时生效的活动数量计数
count_scope: "包括【即将开始】和【进行中】状态的活动"
vip_limit: "不同VIP等级限制不同累计数量"
free_user: "免费用户初始可用数量为0"
```

```yaml
rule_id: PRM-RENEW-003
name: 活动结束释放占用
description: 自动延续活动结束会释放占用数量
note: "如果即将开始/进行中状态开启了自动延续占用数量，活动结束会释放"
```

### 3.2 活动时间规则

- [PRM-TIME-001] `begin_time` 必须 > 当前时间
- [PRM-TIME-002] `end_time` 必须 > `begin_time`
- [PRM-TIME-003] 用户变更的结束时间不可晚于延续截止时间
- [PRM-TIME-004] 同SKU不可参加时间重叠的同类型活动

### 3.3 同类型活动定义

若2个活动时间段重叠，2个活动状态为【未开始】【进行中】任一状态，同一SKU已参加其中1个活动，该SKU不可再参加另1个活动。

### 3.4 VIP 等级与自动延续

```yaml
rule_id: PRM-VIP-001
name: VIP等级与自动延续数量限制
description: "不同VIP等级限制不同累计数量，不同等级VIP用户使用量请前往【套餐权益-产品模块】查看"
free_tier: "免费用户初始不可使用自动延续"
professional_tier: "专业版已使用: 0/30，按同时生效的活动数量计数"
```

### 3.5 可编辑字段

**TK折扣/闪购 和 Shopee折扣 可编辑字段区别**：
- TK折扣/闪购支持更多字段编辑
- Shopee折扣自动延续参考实现

### 3.6 VIP 套餐（Subscription）

**套餐等级**：Free / vip1 / vip2 / vip3 / vip4 共5个等级

**套餐字段**：
| 字段名 | 类型 | 说明 |
|--------|------|------|
| 套餐状态 | enum | 已过期/未过期 |
| 当前套餐等级 | enum | Free/vip1/vip2/vip3/vip4 |
| 套餐到期时间 | datetime | UTC时间 |
| 套餐购买方式 | enum | 赠送/自行购买 |
| 最近一次交易币种 | enum | 现有所有币种 |

**业务规则**：
- [SUB-001] 免费版套餐视为赠送
- [SUB-002] 过期套餐购买方式判定：取用户最近一次套餐的购买状态

## 4. API 列表

### 4.1 TikTok 促销 API

| 接口 | 方法 | 路径 | 说明 | 关键参数 |
|------|------|------|------|----------|
| 创建活动 | POST | /api/tiktok/promotion/create | 创建TK折扣/闪购活动 | shop_id, activity_title, products[] |
| 编辑活动 | POST | /api/tiktok/promotion/update | 编辑自动延续配置 | activity_id, update_fields |
| 结束活动 | POST | /api/tiktok/promotion/stop | 停用活动延续 | activity_id |
| 查询延续记录 | GET | /api/tiktok/promotion/renew/list | 查询延续记录列表 | activity_id, page, size |
| 查询失败商品 | GET | /api/tiktok/promotion/renew/fail-products | 查询延续失败产品 | promotion_id, page, size |
| 查询延续使用情况 | GET | /api/tiktok/promotion/renew/quota | 查询自动延续使用情况 | user_id |

### 4.2 通用促销 API

| 接口 | 方法 | 说明 |
|------|------|------|
| POST /api/promotion/create | POST | 创建促销活动 |
| POST /api/promotion/update | POST | 更新促销活动 |
| POST /api/promotion/stop | POST | 手动结束活动 |
| GET /api/promotion/list | GET | 查询活动列表 |
| GET /api/promotion/detail | GET | 查询活动详情 |

## 5. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| **Product** | 活动绑定产品 → 产品价格/库存受活动约束；延续时重新发布产品到平台 |
| **Subscription** | VIP等级决定自动延续可用数量；套餐过期影响VIP权益 |
| **User** | 活动所属用户权限校验 |
| **Task** | 套餐未续费跟进任务关联 |
| **Platform Sync** | 活动创建/延续时同步产品到 TikTok 平台；延续失败告警 |

## 6. 不变性约束

| 约束 | 规则 | 违规后果 |
|------|------|----------|
| 时间合法性 | begin_time > now, end_time > begin_time | 活动无法启动 |
| 延续截止时间 | renew_end_time 最长3年 | 平台API拒绝 |
| 活动互斥 | 同SKU不可参加时间重叠的同类型活动 | 平台报错 |
| 延续中不可修改 | 执行中的延续不可修改 | 数据不一致 |
| 延续失败告警 | 延续失败必须记录并告警 | 活动中断 |
| VIP数量限制 | 自动延续活动数量受VIP等级限制 | 超出限制拦截 |

## 7. 历史缺陷与坑

- [PRM-RENEW-DEF-001] 延续失败商品未及时告警，导致SKU丢失
- [PRM-TIME-DEF-001] 活动时间边界：活动刚好在边界时间点开始/结束导致状态异常
- [PRM-CONFLICT-001] 同SKU参加重叠活动导致平台同步失败
- [PRM-VIP-DEF-001] VIP升级后历史延续活动未正确计数

## 8. Shopee 折扣自动延续

### 8.1 功能规则

| 规则 | 说明 |
|------|------|
| 创建活动时开启 | 创建活动时可勾选自动延续 |
| 延续截止最长3年 | renew_end_time 最长不超过创建时间起3年 |
| 结束前1.5h内不可操作 | 活动结束前1.5h内不可开启/关闭自动延续 |
| 延续失败通知 | 延续失败邮件通知（巴西时间每晚12点发送） |
| 延续失败需记录 | 失败商品记录到 fail_product 表 |

### 8.2 VIP 使用量梯度（Shopee 自动延续）

| VIP 等级 | 自动延续可用数量 |
|----------|-----------------|
| 免费用户 | 0 |
| VIP1 | 3 |
| VIP2 | 10 |
| VIP3 | 30 |
| VIP4 | 100 |
| VIP5 | 200 |

**计数规则**：按同时生效（即将开始 + 进行中）的自动延续活动数量计数。

### 8.3 删除/结束原活动对延续活动的影响

- 删除原活动：已创建的延续活动不受影响，继续生效
- 手动结束原活动：已创建的延续活动不受影响，但不再触发新的延续
- 原活动被平台下架：延续活动按正常逻辑处理，失败则记录并告警

## 9. Mercado Libre 促销规则

### 9.1 店铺声誉与促销权限

Mercado Libre 店铺有5级声誉：

| 声誉等级 | 标识 | 促销权限 |
|----------|------|----------|
| 1级 | 1_red | 不可创建促销 |
| 2级 | 2_orange | 可创建产品折扣和卖家活动 |
| 3级 | 3_yellow | 可创建产品折扣和卖家活动 |
| 4级 | 4_light_green | 可创建所有促销 |
| 5级 | 5_green | 可创建所有促销 |

**关键规则**：
- 橙色(2_orange)和黄色(3_yellow)声誉店铺也可创建产品折扣和卖家活动
- 声誉等级影响促销活动的可用类型

### 9.2 批发价规则

| 规则 | 说明 |
|------|------|
| 含税/不含税二选一 | 批发价模式只能选择含税或不含税其中一种 |
| 不含税仅BR站点 | 不含税模式仅巴西(BR)站点可用 |
| 最多5个价格区间 | 批发价最多设置5个价格阶梯 |

**测试场景**：
- 含税模式创建批发价（所有站点）
- 不含税模式创建批发价（仅BR站点）
- 非BR站点选择不含税模式（应拦截）
- 超过5个价格区间（应拦截）
- 含税与不含税同时设置（应拦截互斥）

## 10. 测试场景矩阵

### 10.1 自动延续场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 正常自动延续触发 | P0 | 结束前1.5h触发，新活动创建成功 |
| 延续失败告警 | P0 | 失败商品记录、告警发送 |
| 延续已达截止时间 | P0 | 不再触发延续 |
| 执行中手动结束 | P0 | 状态正确变更，不再触发延续 |
| 延续使用量计数 | P0 | VIP使用量按同时生效活动数计数 |

### 8.2 时间边界场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 活动开始时间边界 | P0 | 活动刚好在开始时间点触发 |
| 活动结束时间边界 | P0 | 活动刚好在结束时间点结束 |
| 修改结束时间晚于延续截止时间 | P0 | 输入框底部报错 |
| TK闪购3天上限 | P0 | 活动时长不超过3天 |
| TK折扣365天上限 | P0 | 活动时长不超过365天 |

### 10.3 VIP权益场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 免费用户创建自动延续 | P0 | 拦截或提示升级 |
| VIP用户创建自动延续 | P0 | 使用量计数正确 |
| VIP等级升降后影响 | P1 | 已创建活动不受影响 |
| 套餐过期后VIP权益 | P0 | 权益失效处理 |

### 10.4 活动互斥场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 同SKU参加重叠活动 | P0 | 拦截并提示 |
| 不同SKU同时参加 | P1 | 允许 |
| 不同用户同一SKU | P1 | 允许 |
