# 用例生成引擎（Generation Engine）

---

## 🚨 引擎定位声明

```yaml
ENGINE_STATUS:
  type: "MANDATORY EXECUTION ENGINE"
  
  statement: |
    ⚠️ THIS IS AN EXECUTION ENGINE, NOT A GUIDE
    
    - AI MUST execute all generation rules
    - AI MUST NOT skip any coverage requirement
    - AI MUST validate output against quality gates
    
  execution_authority:
    - "Pattern → Test Case mapping (MANDATORY)"
    - "Coverage strategy enforcement (MANDATORY)"
    - "Quality gate validation (MANDATORY)"
```

---

## 概览

本文档是测试用例生成的**唯一执行引擎**，整合了生成规则和业务用例生成规则。

**⚠️ 核心目标**：
- ❌ 不是"知识文档"
- ✅ 是"生成引擎"（可执行、可验证）

**📄 整合来源**：
- generation-rules.md（用例生成规则）
- test-generators.md（业务测试用例生成规则）

---

## 🔥 核心原则

> ❌ 文档型知识（知道"有哪些类型"）
> ✅ **生成型规则**（知道"怎么生成用例"）

---

## 一、输入协议（Input Schema）

### 1.1 输入类型识别

| 输入类型 | 必需字段 | 可选字段 | 示例 |
|---------|---------|---------|------|
| **业务需求** | 业务对象、功能点、业务规则 | 用户场景、边界条件 | 订单创建功能 |
| **API 文档** | 接口地址、请求参数、响应格式 | 业务逻辑、错误码 | POST /api/orders |
| **状态机** | 状态列表、转换规则、触发条件 | 业务规则、异常处理 | 订单状态机 |
| **业务流程** | 流程步骤、操作对象、前置条件 | 异常分支、回退路径 | 订单全流程 |

### 1.2 输入格式标准

```json
{
  "business_object": "Order",
  "feature": "订单创建",
  "business_rules": [
    "库存预占",
    "订单金额计算",
    "订单超时取消"
  ],
  "states": ["待付款", "待发货", "已发货", "已完成", "已取消"],
  "related_objects": ["Inventory", "Payment", "SKU"],
  "risk_scenarios": ["库存不足", "并发下单", "金额计算错误"]
}
```

---

## 二、用例预算控制（防爆炸机制）

### 2.0 预算控制声明

```yaml
CASE_BUDGET_CONTROL:
  warning: |
    ⚠️ 用例爆炸风险
    
    - Pattern 叠加 + Combination 组合 = 指数爆炸
    - 单接口可能生成 80-200+ 用例（不可接受）
    - 必须控制用例数量在合理范围
    
  principle: |
    ❌ 不是生成越多越好
    ✅ 生成最有价值的集合
```

### 2.1 预算上限定义

```yaml
max_cases_per_interface:
  basic: 20          # 基础接口
  core_business: 40  # 核心业务接口
  high_risk: 60      # 高风险接口（支付/库存）
  security: 30       # 安全测试专用

max_cases_per_feature:
  simple: 15         # 简单功能（查询/展示）
  medium: 25         # 中等复杂度（CRUD）
  complex: 40        # 复杂功能（状态流转/跨系统）
```

### 2.2 预算分配策略

```yaml
budget_allocation:
  priority_order:
    - "P0 用例优先（必须保留）"
    - "组合用例次优（高价值）"
    - "边界用例按需保留"
    - "重复边界用例删除"
    
  retention_rules:
    - rule: "P0 用例 → 100% 保留"
    - rule: "P1 用例 → 优先保留组合场景"
    - rule: "边界 min/max 已覆盖 → 删除重复值"
    - rule: "同一 pattern + 同一错误类型 → 只保留 1 个"
```

### 2.3 预算检查流程

```yaml
budget_check_flow:
  step_1: "生成初始用例集"
  step_2: "统计用例总数"
  step_3: "判断是否超预算"
    if_over_budget:
      - "按优先级排序"
      - "删除低价值重复用例"
      - "合并相似用例"
    if_within_budget:
      - "保留全部用例"
  step_4: "记录最终用例数量"
```

---

## 三、覆盖策略引擎（强制执行）

### 3.1 参数覆盖规则

对于每个输入参数，**至少生成**以下用例：

#### 数值类型参数

| 覆盖维度 | 用例数量 | 示例 |
|---------|---------|------|
| 正常值 | 1 条 | quantity = 50 |
| 最小值 | 1 条 | quantity = 1 |
| 最大值 | 1 条 | quantity = 99 |
| 边界-1 | 1 条 | quantity = 0 |
| 边界+1 | 1 条 | quantity = 100 |
| 负数 | 1 条 | quantity = -1 |

**至少 6 条用例**

#### 字符串类型参数

| 覆盖维度 | 用例数量 | 示例 |
|---------|---------|------|
| 正常值 | 1 条 | username = "testuser" |
| 空字符串 | 1 条 | username = "" |
| 最小长度 | 1 条 | username = "abc" |
| 最大长度 | 1 条 | username = "a"×50 |
| 超长字符串 | 1 条 | username = "a"×51 |
| 特殊字符 | 1 条 | username = "test@#" |
| SQL注入 | 1 条 | username = "' OR '1'='1" |

**至少 7 条用例**

#### 枚举类型参数

| 覆盖维度 | 用例数量 |
|---------|---------|
| 每个合法值 | 各 1 条 |
| 1 个非法值 | 1 条 |

**示例**：
```
枚举：status（pending, paid, cancelled）

必须生成：
✓ status = pending（1条）
✓ status = paid（1条）
✓ status = cancelled（1条）
✓ status = "invalid"（1条非法）

总数：至少 4 条
```

### 2.2 业务规则覆盖

每条业务规则**至少生成**：

| 规则类型 | 用例要求 |
|---------|---------|
| 正向规则 | 1 条正向用例（满足规则） |
| 反向规则 | 1 条反向用例（违反规则） |

**示例**：
```
业务规则：订单金额 > 100 元可使用优惠券

必须生成的用例：
1. 正向：订单金额 150 元 → 可使用优惠券 ✓
2. 反向：订单金额 80 元 → 提示"订单金额不足100元，无法使用优惠券" ✗
```

### 2.3 流程覆盖

| 流程类型 | 必须覆盖 |
|---------|---------|
| 主流程 | ✓ 成功路径（Happy Path） |
| 异常流程 | ✓ 失败路径（异常处理） |
| 边界流程 | ✓ 极端情况（数据边界） |

### 2.4 高风险场景覆盖（强制）

| 风险类型 | 必测场景 | 用例数量 |
|---------|---------|---------|
| 并发请求 | 多用户同时操作同一资源 | ≥ 1 条 |
| 重复提交 | 幂等性验证 | ≥ 1 条 |
| 状态不一致 | 状态转换冲突 | ≥ 1 条 |
| 数据不一致 | 跨表/跨服务数据一致性 | ≥ 1 条 |

### 2.5 用例数量要求（根据模式）

| 工作模式 | 最低用例数 | 必须包含 |
|---------|-----------|---------|
| 快速模式（fast） | ≥ 10 条 | 核心功能 + 关键异常 |
| 标准模式（full） | ≥ 20 条 | 全部功能 + 主要异常 + 边界 |
| 深度模式（robust） | ≥ 30 条 | 全覆盖 + 并发 + 性能 + 安全 |

**⚠️ 强制要求**：生成用例后必须检查数量，未达标时自动补充。

---

## 三、核心功能生成引擎（P0 强制）

### 3.1 核心功能用例要求

对于 P0 核心功能，**必须生成**：

| 用例类型 | 数量要求 |
|---------|---------|
| 正常用例 | ≥ 1 条 |
| 异常用例 | ≥ 1 条 |
| 边界用例 | ≥ 1 条（如适用） |
| 并发场景 | ≥ 1 条 |
| 重复操作场景 | ≥ 1 条 |
| 数据一致性场景 | ≥ 1 条 |

**示例**：
```
功能：创建订单（P0 核心功能）

必须生成：
✓ 创建订单_正常流程_创建成功（1条正常）
✓ 创建订单_库存不足_创建失败（1条异常）
✓ 创建订单_数量边界值_创建成功（1条边界）
✓ 创建订单_并发创建_无超卖（1条并发）
✓ 创建订单_重复提交_幂等性验证（1条重复）
✓ 创建订单_库存扣减一致性_正确扣减（1条一致性）

总数：至少 6 条
```

---

## 四、输出协议（Output Schema）

### 4.1 用例结构标准

```json
{
  "case_id": "ORD-001",
  "case_name": "订单创建_正常流程_订单创建成功",
  "priority": "P0",
  "test_type": "正向测试",
  "business_object": "Order",
  "test_scenario": "正常下单支付",
  "preconditions": [
    "SKU A 库存 = 10",
    "用户已登录"
  ],
  "test_steps": [
    {
      "step": 1,
      "action": "选择商品 SKU A，数量 1",
      "expected_result": "加入购物车成功"
    },
    {
      "step": 2,
      "action": "提交订单",
      "expected_result": "订单创建成功，订单号生成"
    },
    {
      "step": 3,
      "action": "支付订单",
      "expected_result": "支付成功，订单状态变更为'待发货'"
    }
  ],
  "expected_result": [
    "订单状态 = 待发货",
    "SKU A 库存 = 9（锁定）",
    "订单金额正确"
  ],
  "test_data": {
    "sku_id": "SKU-A",
    "quantity": 1,
    "payment_method": "alipay"
  },
  "defect_pattern": null,
  "tags": ["订单", "正向", "库存扣减"]
}
```

### 4.2 字段说明

| 字段 | 类型 | 必需 | 说明 |
|------|------|------|------|
| case_id | string | ✓ | 用例唯一标识 |
| case_name | string | ✓ | 用例名称（功能_条件_预期结果） |
| priority | enum | ✓ | P0/P1/P2/P3 |
| test_type | enum | ✓ | 正向测试/异常测试/边界测试 |
| business_object | string | ✓ | 业务对象名称 |
| test_scenario | string | ✓ | 测试场景描述 |
| preconditions | array | ✓ | 前置条件列表 |
| test_steps | array | ✓ | 测试步骤列表 |
| expected_result | array | ✓ | 预期结果列表 |
| test_data | object | ○ | 测试数据 |
| defect_pattern | string | ○ | 缺陷模式（如有） |
| tags | array | ○ | 标签列表 |

---

## 五、质量门槛（Quality Gate）

### 5.1 生成后强制检查

生成用例后，**必须执行**以下检查：

| 检查项 | 验证规则 | 失败处理 |
|--------|---------|---------|
| 数量达标 | 用例数量 ≥ 模式要求 | 自动补充 |
| 功能覆盖 | 每个功能点都有用例 | 自动补充 |
| 参数覆盖 | 每个参数都有覆盖 | 自动补充 |
| P0 覆盖 | P0 功能包含并发+一致性 | 自动补充 |
| 格式规范 | 符合输出协议 | 自动修正 |

### 5.2 强制执行流程

```yaml
quality_gate_flow:
  step_1: "生成初始用例集"
  step_2: "检查数量要求"
  step_3: "检查功能覆盖"
  step_4: "检查参数覆盖"
  step_5: "检查 P0 特殊要求"
  step_6: "检查格式规范"
  step_7: "不达标 → 自动补充/修正"
  step_8: "达标 → 进入下一步"
```

---

## 六、执行指令（给 AI）

```yaml
execution_instruction:
  step_1: "识别输入类型（业务需求/API文档/状态机/业务流程）"
  step_2: "提取业务对象、功能点、业务规则"
  step_3: "根据参数覆盖规则生成基础用例"
  step_4: "根据业务规则覆盖生成规则用例"
  step_5: "识别 P0 核心功能，补充并发/一致性用例"
  step_6: "识别高风险场景，生成风险用例"
  step_7: "检查用例数量，未达标自动补充"
  step_8: "输出符合输出协议的用例集"
```
