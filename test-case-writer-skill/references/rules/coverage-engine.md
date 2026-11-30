# 覆盖率验证引擎（Coverage Engine）

---

## 🚨 引擎定位声明

```yaml
ENGINE_STATUS:
  type: "MANDATORY VALIDATION ENGINE"
  
  statement: |
    ⚠️ THIS IS A VALIDATION ENGINE, NOT A CHECKLIST
    
    - AI MUST execute all validation rules
    - AI MUST enforce coverage requirements
    - AI MUST NOT skip any validation step
    
  execution_authority:
    - "Coverage validation (MANDATORY)"
    - "Quality gate enforcement (MANDATORY)"
    - "Automatic补充 trigger (MANDATORY)"
```

---

## 概览

本文档是测试用例覆盖率验证的**唯一执行引擎**，整合了覆盖规则和检查清单。

**⚠️ 核心目标**：
- ❌ 不是"检查清单"（建议）
- ✅ 是"验证引擎"（强制执行）

**📄 整合来源**：
- coverage-checklist.md（AI 覆盖规则 Checklist）
- coverage-rules.md（测试覆盖率规则）

---

## 🔥 核心原则

> ❌ 不使用"覆盖率 ≥ X%"（AI 不会算）
> ✅ 使用"必须生成 X 条"（AI 能执行）

> ❌ 检查清单（可跳过）
> ✅ **验证引擎**（强制执行，不达标自动补充）

---

## 一、功能覆盖验证（强制）

### 1.1 每个功能点验证规则

| 验证项 | 要求 | 验证方法 |
|--------|------|---------|
| 正常用例 | ≥ 1 条 | 检查 test_type = "正向测试" |
| 异常用例 | ≥ 1 条 | 检查 test_type = "异常测试" |
| 边界用例 | ≥ 1 条（如适用） | 检查 test_type = "边界测试" |

### 1.2 核心功能（P0）额外验证

| 验证项 | 要求 | 验证方法 |
|--------|------|---------|
| 并发场景 | ≥ 1 条 | 检查 tags 包含 "并发" |
| 重复操作场景 | ≥ 1 条 | 检查 tags 包含 "幂等" 或 "重复" |
| 数据一致性场景 | ≥ 1 条 | 检查 tags 包含 "一致性" |

**验证失败处理**：
```yaml
on_validation_failure:
  action: "自动补充缺失用例"
  trigger: "任一验证项不满足"
  execution: "返回 generation-engine.md 补充用例"
  max_retries: 3
  fallback: "若 3 次补充后仍不达标，记录未覆盖项到输出备注中，由人工评估"
  acceptance_threshold: "P0/P1 功能必须 100% 覆盖，P2 允许 1 项未覆盖（记录备注）"
```

**示例**：
```
功能：创建订单（P0 核心功能）

验证过程：
✓ 正常用例：有（创建订单_正常流程_创建成功）
✓ 异常用例：有（创建订单_库存不足_创建失败）
✓ 边界用例：有（创建订单_数量边界值_创建成功）
✓ 并发场景：有（创建订单_并发创建_无超卖）
✓ 重复操作：有（创建订单_重复提交_幂等性验证）
✓ 数据一致性：有（创建订单_库存扣减一致性_正确扣减）

结果：验证通过
```

---

## 二、参数覆盖验证（强制）

### 2.1 数值类型参数验证

| 验证维度 | 要求 | 验证方法 |
|---------|------|---------|
| 最小值 | 1 条 | 检查 test_data 参数值 = 最小值 |
| 最大值 | 1 条 | 检查 test_data 参数值 = 最大值 |
| 边界-1 | 1 条 | 检查 test_data 参数值 = 最小值-1 |
| 边界+1 | 1 条 | 检查 test_data 参数值 = 最大值+1 |
| 正常值 | 1 条 | 检查 test_data 参数值在合法范围 |
| 负数 | 1 条 | 检查 test_data 参数值 < 0 |

**至少验证 6 条用例**

### 2.2 字符串类型参数验证

| 验证维度 | 要求 | 验证方法 |
|---------|------|---------|
| 空字符串 | 1 条 | 检查 test_data 参数值 = "" |
| 最小长度 | 1 条 | 检查 test_data 参数值长度 = 最小 |
| 最大长度 | 1 条 | 检查 test_data 参数值长度 = 最大 |
| 超长字符串 | 1 条 | 检查 test_data 参数值长度 > 最大 |
| 正常值 | 1 条 | 检查 test_data 参数值在合法范围 |
| 特殊字符 | 1 条 | 检查 test_data 包含特殊字符 |
| SQL注入 | 1 条 | 检查 test_data 包含 SQL 关键词 |

**至少验证 7 条用例**

### 2.3 枚举类型参数验证

| 验证维度 | 要求 | 验证方法 |
|---------|------|---------|
| 每个合法值 | 各 1 条 | 检查 test_data 参数值 = 每个枚举值 |
| 1 个非法值 | 1 条 | 检查 test_data 参数值不在枚举列表 |

**示例**：
```
枚举：status（pending, paid, cancelled）

验证过程：
✓ status = pending：有
✓ status = paid：有
✓ status = cancelled：有
✓ status = "invalid"：有（非法值）

结果：验证通过（至少 4 条）
```

### 2.4 精度/金额类型参数验证

| 验证维度 | 要求 | 验证方法 |
| -------- | ---- | -------- |
| 正精度 | 1 条 | 检查 test_data 参数值 = 0.01（最小精度单位） |
| 最大精度 | 1 条 | 检查 test_data 参数值 = 最大合法值.99 |
| 精度截断 | 1 条 | 检查 test_data 参数值超出精度位（如 3 位小数） |
| 负金额 | 1 条 | 检查 test_data 参数值 < 0 |
| 零值 | 1 条 | 检查 test_data 参数值 = 0 |
| 正常精度 | 1 条 | 检查 test_data 参数值符合精度要求 |

#### 适用范围

至少验证 6 条用例。适用于金额、数量、折扣等小数参数。

---

## 三、覆盖率目标验证（强制）

### 3.1 总体覆盖率目标

| 工作模式 | 功能覆盖率 | 参数覆盖率 | 场景覆盖率 | 用例数量 |
|---------|-----------|-----------|-----------|---------|
| 快速模式 | P0 100% | 核心参数 100% | 正向 100% | ≥ 10 条 |
| 标准模式 | P0-P1 100% | 所有参数 ≥ 90% | 正向 100%，异常 ≥ 80% | ≥ 20 条 |
| 深度模式 | P0-P3 100% | 所有参数 100% | 正向 100%，异常 100%，边界 100% | ≥ 30 条 |

### 3.2 优先级覆盖率要求

| 优先级 | 覆盖率要求 | 验证方法 |
|--------|-----------|---------|
| P0 功能 | 100% | 所有 P0 功能都有用例 |
| P1 功能 | ≥ 90% | 至少 90% 的 P1 功能有用例 |
| P2 功能 | ≥ 80% | 至少 80% 的 P2 功能有用例 |
| P3 功能 | ≥ 60% | 至少 60% 的 P3 功能有用例 |

### 3.3 功能覆盖矩阵

验证时需建立功能覆盖矩阵：

```
| 功能点 | 用例编号 | 测试场景 | 覆盖状态 |
|--------|---------|---------|---------|
| 用户登录 | TC-USER-001 | 正确账号密码登录 | ✓ |
| 用户登录 | TC-USER-002 | 错误密码登录 | ✓ |
| 用户登录 | TC-USER-003 | 账号不存在 | ✓ |
| 用户登录 | TC-USER-004 | 账号锁定状态 | ✓ |
| 用户注册 | TC-USER-005 | 正常注册流程 | ✓ |
| 用户注册 | TC-USER-006 | 用户名已存在 | ✓ |
| ... | ... | ... | ... |
```

### 3.4 功能覆盖检查项

- [ ] 需求文档中的每个功能点都有对应的测试用例
- [ ] 每个功能点的正向场景（正常操作）有覆盖
- [ ] 每个功能点的逆向场景（异常操作）有覆盖
- [ ] 功能之间的关联关系有覆盖（依赖、冲突、顺序等）

---

## 四、路径覆盖验证（可选）

### 4.1 路径覆盖率要求

| 覆盖类型 | 要求 | 说明 |
|---------|------|------|
| 语句覆盖 | 主要业务逻辑每条覆盖 | 核心判断分支至少各 1 条用例 |
| 分支覆盖 | 每个 if/else 分支至少 1 条用例 | 不计算百分比 |
| 条件覆盖 | 关键条件的真假各 1 条用例 | 仅适用于核心判断逻辑 |
| 路径覆盖 | 主要业务路径各 1 条用例 | 不要求所有路径组合 |

### 4.2 路径覆盖分析

对于复杂业务逻辑，需进行路径分析：

```
function createOrder(userId, items, paymentMethod):
  if not validateUser(userId):
    return Error("用户未登录")
  
  if not checkInventory(items):
    return Error("库存不足")
  
  order = createOrderRecord(userId, items)
  
  if paymentMethod == "alipay":
    result = processAlipay(order)
  elif paymentMethod == "wechat":
    result = processWechatPay(order)
  else:
    return Error("不支持的支付方式")
  
  if result.success:
    updateInventory(items)
    return Success(order)
  else:
    cancelOrder(order)
    return Error("支付失败")
```

**需要覆盖的路径**：
1. 用户未登录 → 返回错误
2. 库存不足 → 返回错误
3. 支付宝支付成功 → 更新库存 → 返回成功
4. 微信支付成功 → 更新库存 → 返回成功
5. 支付失败 → 取消订单 → 返回错误
6. 不支持的支付方式 → 返回错误

**至少 6 条用例覆盖主要路径**

---

## 五、质量门槛（Quality Gate）

### 5.1 验证流程

```yaml
validation_flow:
  step_1: "提取所有功能点列表"
  step_2: "提取所有参数列表"
  step_3: "验证功能覆盖（每个功能点有用例）"
  step_4: "验证参数覆盖（每个参数有覆盖）"
  step_5: "验证 P0 特殊要求（并发+一致性）"
  step_6: "验证用例数量（≥ 模式要求）"
  step_7: "不达标 → 触发自动补充"
```

### 5.2 自动补充触发条件

| 触发条件 | 补充动作 |
|---------|---------|
| 功能覆盖 < 100% | 补充缺失功能的用例 |
| 参数覆盖不足 | 补充缺失参数维度的用例 |
| P0 并发场景缺失 | 补充并发用例 |
| P0 一致性场景缺失 | 补充一致性用例 |
| 用例数量 < 模式要求 | 补充用例至达标 |

### 5.3 验证报告格式

```yaml
validation_report:
  timestamp: "2024-01-01 12:00:00"
  mode: "full"  # fast/full/robust
  
  summary:
    total_functions: 10
    covered_functions: 10
    coverage_rate: "100%"
    
    total_parameters: 15
    covered_parameters: 15
    parameter_coverage: "100%"
    
    total_cases: 25
    required_cases: 20
    status: "PASS"
    
  details:
    - function: "用户登录"
      priority: "P0"
      normal_case: "TC-USER-001"
      exception_case: "TC-USER-002"
      boundary_case: "TC-USER-003"
      concurrent_case: "TC-USER-004"
      consistency_case: "N/A"
      status: "PASS"
      
    - function: "创建订单"
      priority: "P0"
      normal_case: "TC-ORD-001"
      exception_case: "TC-ORD-002"
      boundary_case: "TC-ORD-003"
      concurrent_case: "TC-ORD-004"
      consistency_case: "TC-ORD-005"
      status: "PASS"
      
  missing_items: []
  
  action_required: "None"
```

---

## 六、执行指令（给 AI）

```yaml
execution_instruction:
  step_1: "提取所有功能点和参数列表"
  step_2: "建立功能覆盖矩阵"
  step_3: "验证功能覆盖（每个功能点）"
  step_4: "验证参数覆盖（每个参数）"
  step_5: "验证 P0 特殊要求"
  step_6: "验证用例数量"
  step_7: "生成验证报告"
  step_8: "如有缺失 → 触发补充 → 返回 generation-engine.md"
  step_9: "验证通过 → 进入下一步（优先级判定）"
```

---

## 七、强制执行声明

```yaml
MANDATORY_VALIDATION:
  statement: |
    🔥 Coverage validation is MANDATORY
    
    - AI MUST execute all validation steps
    - AI MUST generate validation report
    - AI MUST trigger automatic补充 if validation fails
    
  violation_consequence: |
    Skipping validation = EXECUTION FAILURE
    
  quality_gate:
    - "功能覆盖 100%（P0）"
    - "参数覆盖 100%（核心参数）"
    - "用例数量达标"
    - "不达标 → 自动补充"
```
