# 通用业务 VIP 套餐测试用例模板

## 概览

本模板提供 通用业务 VIP 套餐管理的标准测试用例格式，包括套餐升级、降级、权限控制等场景。

## 套餐分级

| 套餐 | 订单同步量 | API 并发 | 特色功能 |
|------|-----------|---------|---------|
| Free | 每日 1000 条 | 5 个 | 基础功能 |
| Pro | 每日 10,000 条 | 20 个 | 高级报表 |
| Enterprise | 无限制 | 无限制 | 专属客服、定制报表 |

## 测试用例模板

### 用例 1：套餐升级成功

```markdown
## TC-VIP-001：Free套餐升级为Pro套餐

**优先级**: P0
**测试方法**: 场景法

### 前置条件
- 用户当前套餐为 Free
- 用户已完成 Pro 套餐支付

### 测试步骤
1. 用户发起套餐升级请求（Free → Pro）
2. 系统验证支付状态
3. 系统更新用户套餐为 Pro
4. 系统推送 plan_updated 事件
5. 验证订单同步量限制提升至 10,000 条/日
6. 验证 API 并发限制提升至 20 个

### 测试数据
| 参数 | 值 | 说明 |
|------|-----|------|
| user_id | USER-001 | 测试用户 |
| current_plan | Free | 当前套餐 |
| target_plan | Pro | 目标套餐 |
| payment_status | paid | 支付状态 |

### 预期结果
- HTTP 状态码: 200
- 用户套餐状态: Pro
- 订单同步量限制: 10,000 条/日
- API 并发限制: 20 个
- plan_updated 事件推送: 成功
- 套餐生效时间: 5 分钟内

### 断言详情
| 类型 | 查询 | 期望值 | 说明 |
|-----|-----|-------|------|
| Response | status | 200 | HTTP 状态 |
| Response | data.plan | "Pro" | 套餐类型 |
| DB | vip_subscriptions.plan | "Pro" | 数据库套餐 |
| DB | vip_subscriptions.updated_at | 存在 | 更新时间 |
| Event | plan_updated | true | 事件推送 |
| Functional | 订单同步量限制 | 10000 | 订单同步量 |
| Functional | API 并发限制 | 20 | API 并发 |

### 备注
- 测试套餐升级生效时效性（5 分钟内）
- 测试 plan_updated 事件推送内容
```

### 用例 2：套餐降级成功

```markdown
## TC-VIP-002：Pro套餐降级为Free套餐

**优先级**: P0
**测试方法**: 场景法

### 前置条件
- 用户当前套餐为 Pro

### 测试步骤
1. 用户发起套餐降级请求（Pro → Free）
2. 系统更新用户套餐为 Free
3. 系统推送 plan_updated 事件
4. 验证订单同步量限制降低至 1,000 条/日
5. 验证 API 并发限制降低至 5 个

### 预期结果
- HTTP 状态码: 200
- 用户套餐状态: Free
- 订单同步量限制: 1,000 条/日
- API 并发限制: 5 个
- plan_updated 事件推送: 成功
- 套餐生效时间: 立即

### 断言详情
| 类型 | 查询 | 期望值 | 说明 |
|-----|-----|-------|------|
| Response | status | 200 | HTTP 状态 |
| Response | data.plan | "Free" | 套餐类型 |
| DB | vip_subscriptions.plan | "Free" | 数据库套餐 |
| Event | plan_updated | true | 事件推送 |
| Functional | 订单同步量限制 | 1000 | 订单同步量 |
| Functional | API 并发限制 | 5 | API 并发 |

### 备注
- 测试套餐降级立即生效
- 测试 plan_updated 事件推送内容
```

### 用例 3：Free套餐订单同步量超限拦截

```markdown
## TC-VIP-003：Free套餐订单同步量超限拦截

**优先级**: P0
**测试方法**: 边界值分析

### 前置条件
- 用户当前套餐为 Free
- 今日已同步 1,000 条订单

### 测试步骤
1. 尝试同步第 1,001 条订单
2. 验证系统拦截行为
3. 验证错误提示信息

### 测试数据
| 参数 | 值 | 说明 |
|------|-----|------|
| user_id | USER-001 | 测试用户 |
| current_plan | Free | 当前套餐 |
| today_sync_count | 1000 | 今日同步量 |
| target_sync_count | 1001 | 目标同步量 |

### 预期结果
- HTTP 状态码: 403
- 错误提示: 超出订单同步量限制
- 订单未同步

### 断言详情
| 类型 | 查询 | 期望值 | 说明 |
|-----|-----|-------|------|
| Response | status | 403 | HTTP 状态 |
| Response | error.message | "超出订单同步量限制" | 错误提示 |
| DB | 订单表 | 无新增记录 | 订单未同步 |

### 备注
- 测试边界值（1,000 条）
- 测试错误提示准确性
```

### 用例 4：Free套餐API并发超限拦截

```markdown
## TC-VIP-004：Free套餐API并发超限拦截

**优先级**: P0
**测试方法**: 并发安全测试

### 前置条件
- 用户当前套餐为 Free
- 当前已有 5 个 API 并发请求

### 测试步骤
1. 发起第 6 个 API 并发请求
2. 验证系统拦截行为
3. 验证错误提示信息

### 测试数据
| 参数 | 值 | 说明 |
|------|-----|------|
| user_id | USER-001 | 测试用户 |
| current_plan | Free | 当前套餐 |
| current_concurrent_count | 5 | 当前并发数 |
| target_concurrent_count | 6 | 目标并发数 |

### 预期结果
- HTTP 状态码: 429
- 错误提示: 超出 API 并发限制
- 请求被拦截

### 断言详情
| 类型 | 查询 | 期望值 | 说明 |
|-----|-----|-------|------|
| Response | status | 429 | HTTP 状态 |
| Response | error.message | "超出API并发限制" | 错误提示 |

### 备注
- 测试并发限制（5 个）
- 测试错误提示准确性
```

### 用例 5：套餐升级并发处理

```markdown
## TC-VIP-005：套餐升级并发处理

**优先级**: P0
**测试方法**: 并发安全测试

### 前置条件
- 用户当前套餐为 Free
- 用户已完成 Pro 套餐支付

### 测试步骤
1. 并发发起 5 次套餐升级请求（Free → Pro）
2. 验证最终套餐状态
3. 验证权限生效
4. 验证无重复扣费

### 测试数据
| 参数 | 值 | 说明 |
|------|-----|------|
| user_id | USER-001 | 测试用户 |
| current_plan | Free | 当前套餐 |
| target_plan | Pro | 目标套餐 |
| concurrent_requests | 5 | 并发请求数 |

### 预期结果
- HTTP 状态码: 200
- 用户套餐状态: Pro
- 权限生效
- 无重复扣费
- 仅推送一次 plan_updated 事件

### 断言详情
| 类型 | 查询 | 期望值 | 说明 |
|-----|-----|-------|------|
| Response | status | 200 | HTTP 状态 |
| DB | vip_subscriptions.plan | "Pro" | 数据库套餐 |
| DB | 支付记录 | 1 条 | 支付记录 |
| Event | plan_updated | 1 次 | 事件推送 |
| Functional | 订单同步量限制 | 10000 | 订单同步量 |
| Functional | API 并发限制 | 20 | API 并发 |

### 备注
- 测试并发升级处理
- 测试幂等性
```

## 参考文档

- 项目知识：`knowledge/business-entities/Subscription.md`
- [平台特定测试](../../references/platforms/platform-specific-testing.md)
- [多平台业务场景](multi-platform-scenarios.md)
