# 促销活动业务实体 (Promotion)

## 实体定义

促销活动是电商平台的核心营销工具，支持折扣、闪购等多种活动类型，支持自动延续功能。

## 数据库表结构

### 主表: t_tiktok_promotion_activity

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| activity_id | string | Y | 活动ID | TikTok平台返回的活动ID |
| activity_title | string | Y | 活动标题 | 最长20字符 |
| activity_type | enum | Y | 活动类型 | DIRECT_DISCOUNT(折扣)/FLASH_SALE(闪购) |
| activity_status | enum | Y | 活动状态 | 1=生效中, 0=未开启, 2=已结束 |
| begin_time | datetime | Y | 开始时间 | 必须大于当前时间 |
| end_time | datetime | Y | 结束时间 | 必须大于开始时间 |
| product_quantity | integer | Y | 商品数量 | 参与活动的产品数量 |
| enable_auto_renew | integer | Y | 启用自动延续 | 0=否, 1=是 |
| renew_status | integer | Y | 延续状态 | 1=生效中, 0=未开启 |
| renew_task_id | string | N | 延续任务ID | 关联自动延续任务 |
| is_auto_generated | integer | Y | 是否自动生成 | 0=手动创建, 1=自动延续生成 |
| renew_parent_activity_id | string | N | 父活动ID | 自动延续生成的关联父活动 |

### 产品表: t_tiktok_promotion_product

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| item_id | string | Y | 产品ID | TikTok产品ID |
| variation_id | string | Y | 变种ID | TikTok变种ID |
| activity_price_amount | decimal | Y | 活动价格 | 折扣后的价格 |
| discount | integer | Y | 折扣率 | 百分比，如20表示20%折扣 |
| item_quantity_limit | integer | N | 产品限购数量 | 每个产品最多购买数量 |
| variation_quantity_limit | integer | N | 变种限购数量 | 每个变种最多购买数量 |

### 自动延续任务表: t_tiktok_promotion_renew_task

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| source_promotion_id | string | Y | 源活动ID | 原始活动ID |
| current_promotion_id | string | Y | 当前活动ID | 当前延续的活动ID |
| renew_end_time | datetime | Y | 延续截止时间 | 最长3年 |
| renew_num | integer | Y | 已延续次数 | 累计延续次数 |
| next_trigger_time | datetime | Y | 下次触发时间 | 活动结束前1.5h触发 |
| duration_ms | integer | Y | 延续时长(ms) | 每次延续的时长 |
| status | enum | Y | 任务状态 | 1=生效中, 2=手动结束, 3=执行完成 |
| exec_state | enum | Y | 执行状态 | 0=待执行, 1=执行中, 2=执行完成, 3=执行失败 |

### 延续记录表: t_tiktok_promotion_renew_record

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| renew_task_id | string | Y | 任务ID | 关联延续任务 |
| promotion_id | string | Y | 活动ID | 本次延续生成的活动ID |
| parent_promotion_id | string | Y | 父活动ID | 父活动ID |
| success_product_count | integer | Y | 成功产品数 | 发布成功的产品数量 |
| fail_product_count | integer | Y | 失败产品数 | 发布失败的产品数量 |
| has_fail | integer | Y | 是否有失败 | 0=全部成功, 1=有失败 |
| status | enum | Y | 记录状态 | 1=成功, 2=失败, 3=部分成功 |

### 失败产品表: t_tiktok_promotion_fail_product

| 字段名 | 类型 | 必填 | 说明 | 业务规则 |
|--------|------|------|------|----------|
| promotion_id | string | Y | 活动ID | 关联活动 |
| item_id | string | Y | 产品ID | 失败的产品ID |
| variation_id | string | Y | 变种ID | 失败的变种ID |
| err_msg | string | Y | 错误信息 | 平台返回的错误信息 |

## 状态机

### 活动状态流转

```mermaid
stateDiagram-v2
    [*] --> 未开启: 创建活动
    未开启 --> 生效中: 到达开始时间
    生效中 --> 已结束: 到达结束时间
    生效中 --> 生效中: 自动延续
    已结束 --> 生效中: 自动延续生成新活动
    
    未开启 --> [*]: 删除活动
    生效中 --> 已结束: 手动结束
```

### 自动延续任务状态

| 状态 | 说明 | 可执行操作 |
|------|------|------------|
| 生效中 | 任务正常运行 | 关闭、修改时间 |
| 手动结束 | 用户手动关闭 | 无 |
| 执行完成 | 到达截止时间自动结束 | 无 |

### 执行状态

| 状态 | 说明 | 处理建议 |
|------|------|----------|
| 待执行 | 等待触发时间 | 系统等待 |
| 执行中 | 正在创建新活动 | 不可修改 |
| 执行完成 | 新活动创建成功 | 查看结果 |
| 执行失败 | 创建活动失败 | 重试或人工处理 |

## 核心业务规则

### 规则 1: 自动延续时间约束

```yaml
rule_id: PROMOTION-RENEW-001
name: 自动延续时间校验
trigger: 开启/修改自动延续时
checks:
  - 延续截止时间 >= 当前活动结束时间
  - 延续截止时间 - 当前时间 <= 3年
  - 当前时间 < 活动结束时间 - 1.5小时
  - VIP套餐权益校验（自动延续为付费功能）
error_handling:
  - 时间不足1.5h: 提示"活动即将结束，无法开启自动延续"
  - 超过3年: 提示"自动延续最长支持3年"
  - VIP未开通: 提示"请先开通VIP套餐"
```

### 规则 2: 活动创建约束

```yaml
rule_id: PROMOTION-CREATE-001
name: 活动时间校验
checks:
  - 开始时间 > 当前时间
  - 结束时间 > 开始时间
  - 活动标题长度 <= 20字符
  - 折扣范围: 1-99%
  - 活动价格 < 原价
constraints:
  - 同一时间同一产品只能参加一个活动
  - 自动生成的活动继承父活动配置
```

### 规则 3: 产品发布规则

```yaml
rule_id: PROMOTION-PRODUCT-001
name: 活动产品发布校验
scenarios:
  首次创建:
    - 校验产品是否符合平台规则
    - 校验产品价格是否合法
    - 发布到TikTok平台
  
  自动延续:
    - 复制父活动产品配置
    - 重新发布到平台
    - 记录成功/失败产品清单

fail_handling:
  - 部分失败: 记录失败原因，继续其他产品
  - 全部失败: 标记任务执行失败
  - 支持手动重试失败产品
```

## 关联实体

| 关联实体 | 关联方式 | 关联字段 | 业务场景 |
|----------|----------|----------|----------|
| Product | 活动产品 | item_id | 产品参与活动 |
| VIP Subscription | 套餐权益 | shop_id | VIP功能权限校验 |
| TikTok API | 平台接口 | activity_id | 活动发布/同步 |
| Renew Task | 延续任务 | renew_task_id | 自动延续管理 |

## 常见测试场景

### 高优先级场景 (P0)

1. **时间边界场景**
   - 活动在1.5小时内结束，开启自动延续（应拦截）
   - 延续时间刚好3年（边界值）
   - 延续时间超过3年（应拦截）

2. **自动延续执行场景**
   - 正常触发自动延续
   - 延续执行中关闭任务（应拦截）
   - 部分产品发布失败

3. **VIP权益场景**
   - VIP过期后自动延续任务处理
   - 非VIP用户开启自动延续（应拦截）

### 中优先级场景 (P1)

1. **活动编辑场景**
   - 修改活动时间（任务执行中应拦截）
   - 关闭后重新开启自动延续
   - 修改延续截止时间

2. **数据一致性场景**
   - 父活动删除后子活动状态
   - 自动延续次数统计准确性
   - 失败产品重试机制

## API 接口模式

### 典型接口结构

```yaml
创建活动:
  method: POST
  path: /api/tiktok/promotion/create
  request:
    shop_id: integer
    activity_title: string (max 20)
    activity_type: DIRECT_DISCOUNT | FLASH_SALE
    begin_time: datetime
    end_time: datetime
    enable_auto_renew: 0 | 1
    renew_end_time: datetime (optional)
    products:
      - item_id: string
        variation_id: string
        activity_price: decimal
        discount: integer
  
  response:
    success:
      code: 0
      data:
        activity_id: string
        renew_task_id: string (if auto_renew enabled)
    error:
      code: 400
      message: "活动时间不合法"
```

## 历史缺陷模式

| 根因 | 常见表现 | 测试重点 |
|------|----------|----------|
| RC-001 边界值 | 时间刚好1.5h、标题20字符 | 测试1.5h边界、字符长度边界 |
| RC-006 状态流转 | 执行中编辑、关闭后开启 | 测试状态变更约束 |
| RC-008 并发幂等 | 重复触发延续、重复点击 | 测试防重复提交 |
| RC-002 空指针 | 产品列表为空、任务不存在 | 测试空数据场景 |

## 平台特定规则 (TikTok)

### TikTok Shop 特殊约束

```yaml
activity_type_mapping:
  DIRECT_DISCOUNT: "直接折扣"
  FLASH_SALE: "闪购活动"

platform_constraints:
  - 活动标题长度: 最多20字符
  - 折扣范围: 1%-99%
  - 活动时间: 最短1小时
  - 同一产品同时只能参加一个活动

auto_renew_specific:
  - 触发时机: 活动结束前1.5小时
  - 最大延续: 3年
  - VIP功能: 需要开通VIP套餐
```

---

**提取来源**: REQ-002-TK折扣闪购自动延续  
**提取时间**: 2025-04-14  
**版本**: v1.0
