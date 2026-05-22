# API 测试模式决策引擎

---

## ⚠️ Pattern 访问控制声明

```yaml
PATTERN_ACCESS_CONTROL:
  warning: |
    🔥 DO NOT USE THIS FILE DIRECTLY
    
    - This file is a DATA SOURCE only
    - AI MUST NOT read this file directly
    - AI MUST access patterns ONLY through pattern-registry.md
    - Direct access will cause EXECUTION FAILURE
    
  correct_flow:
    step_1: "execution-engine.md → pattern-registry.md"
    step_2: "pattern-registry.md → priority loading"
    step_3: "pattern-registry.md → this file (api-test-patterns.md)"
    
  file_type: "DATA_SOURCE (not executable)"
  access_method: "VIA pattern-registry.md ONLY"
```

---

## 概览

本文档定义 API 测试的**决策引擎**，从"模式库"升级为"决策系统"。

**⚠️ 核心目标**：
- ❌ 不讲"有什么模式"
- ✅ 回答"什么时候用 + 用多少 + 怎么组合"

---

## 🔥 核心转变

**从**：测试模式库（知识汇总）
**到**：测试模式决策引擎（决策+生成+输出）

---

## 一、Pattern 选择决策树（核心）

### 1.1 决策规则

**根据接口特征，自动选择测试模式**：

```yaml
pattern_selector:
  # 规则1: 所有接口必须应用的基础模式
  base_patterns:
    condition: "所有接口"
    patterns:
      - name: "ParameterValidation"
        priority: "P0"
        min_cases: 4
        coverage: ["必填参数缺失", "参数类型错误", "参数格式错误", "参数值非法"]
        
      - name: "HappyPath"
        priority: "P0"
        min_cases: 1
        coverage: ["正常流程成功"]
    
  # 规则2: 有数值/字符串参数
  boundary_patterns:
    condition: "接口有数值型或字符串型参数"
    patterns:
      - name: "BoundaryValue"
        priority: "P0"
        min_cases: 5
        coverage: ["min-1", "min", "min+1", "max-1", "max", "max+1"]
        
  # 规则3: 有业务规则约束
  business_patterns:
    condition: "接口有业务规则（库存、金额、状态等）"
    patterns:
      - name: "BusinessRules"
        priority: "P0"
        min_cases: 4
        coverage: ["前置条件不满足", "业务状态不允许", "业务约束违反", "数据一致性冲突"]
        
  # 规则4: 需要权限控制（条件触发：仅当PRD明确提及安全/权限关键词）
  auth_patterns:
    condition: "PRD明确提及安全、认证、授权、权限控制、越权等关键词 AND 接口需要登录或权限验证"
    conditional: true
    keyword_gate: ["安全", "认证", "授权", "权限控制", "越权", "登录验证"]
    patterns:
      - name: "Authorization"
        priority: "P0"
        min_cases: 4
        coverage: ["未认证访问", "认证失败", "权限不足", "越权访问"]
    fallback: |
      如PRD未提及安全关键词：不激活Authorization Pattern
      基本auth header验证由 error-patterns.md 的 MissingParameters(missing_header) 覆盖
        
  # 规则5: 涉及资源竞争或状态变更
  concurrency_patterns:
    condition: "接口涉及库存扣减、订单创建、支付等"
    patterns:
      - name: "Concurrency"
        priority: "P0"
        min_cases: 3
        coverage: ["并发创建", "并发修改", "并发扣减"]
        
      - name: "Idempotency"
        priority: "P0"
        min_cases: 2
        coverage: ["重复请求幂等性", "重试幂等性"]
        
  # 规则6: 涉及外部系统或数据同步
  integration_patterns:
    condition: "接口涉及平台同步、跨系统调用"
    patterns:
      - name: "DataConsistency"
        priority: "P0"
        min_cases: 3
        coverage: ["跨系统数据一致性", "同步失败重试", "同步超时处理"]
        
  # 规则7: 涉及状态流转
  state_patterns:
    condition: "业务对象有状态流转"
    patterns:
      - name: "StateMachine"
        priority: "P0"
        min_cases: 6
        coverage: ["合法状态转换", "非法状态转换", "状态回滚"]
```

---

### 1.2 决策流程

```yaml
decision_flow:
  step_1_interface_analysis:
    description: "分析接口特征"
    action:
      - "识别参数类型（数值/字符串/枚举/对象）"
      - "识别业务规则（库存/金额/状态）"
      - "识别权限需求（是否需要登录/鉴权）"
      - "识别并发风险（是否涉及资源竞争）"
      - "识别外部依赖（是否涉及外部系统）"
      
  step_2_pattern_selection:
    description: "选择测试模式"
    action: "根据接口特征匹配 pattern_selector 规则"
    
  step_3_case_generation:
    description: "生成测试用例"
    action: "按 min_cases 要求生成用例"
    
  step_4_combination:
    description: "应用模式组合规则"
    action: "组合多个模式生成复杂场景用例"
```

---

## 二、Pattern 详细规范

### 2.1 ParameterValidation（参数校验模式）

**触发条件**：所有接口

```yaml
pattern_spec:
  name: ParameterValidation
  priority: P0
  min_cases: 4
  
  # 测试维度映射
  test_dimensions:
    required_params:
      condition: "识别所有必填参数"
      action: "逐个删除必填参数"
      expected: "400 Bad Request"
      min_cases: 1 per param
      
    type_validation:
      condition: "识别所有参数类型"
      action: "传入错误类型"
      mutations:
        - string → int
        - int → string
        - string → array
        - string → object
        - string → null
      expected: "400 Bad Request"
      min_cases: 1 per param
      
    format_validation:
      condition: "识别格式约束字段（email/phone/url/date）"
      action: "传入非法格式"
      examples:
        email: ["invalid", "missing@domain", "@nodomain.com"]
        phone: ["abc", "123", "12345678901234567890"]
        url: ["not a url", "http://", "ftp://invalid"]
        date: ["2024-13-01", "2024-02-30", "invalid-date"]
      expected: "400 Bad Request"
      min_cases: 1 per format
      
    length_validation:
      condition: "识别长度约束字段"
      action: "传入超长字符串"
      values: ["", "max-1", "max", "max+1", "10*max"]
      expected: "400 Bad Request（超长时）"
      min_cases: 1 per param
      
  # 生成规则
  generation_rules:
    - "每个必填参数至少生成1条缺失用例"
    - "每个类型约束至少生成1条类型错误用例"
    - "每个格式约束至少生成1条格式错误用例"
    - "每个长度约束至少生成1条超长用例"
```

---

### 2.2 BoundaryValue（边界值模式）

**触发条件**：接口有数值型或字符串型参数

```yaml
pattern_spec:
  name: BoundaryValue
  priority: P0
  min_cases: 5
  
  # 测试维度映射
  test_dimensions:
    numeric_boundary:
      condition: "识别数值型参数"
      action: "生成边界值"
      values:
        - min - 1  # 无效边界
        - min      # 有效边界下限
        - min + 1  # 边界附近
        - normal   # 正常值
        - max - 1  # 边界附近
        - max      # 有效边界上限
        - max + 1  # 无效边界
      min_cases: 5 per param
      
    string_boundary:
      condition: "识别字符串型参数"
      action: "生成长度边界"
      values:
        - ""        # 空字符串
        - "a"       # 最小长度
        - "a" * (min_length + 1)
        - "a" * max_length
        - "a" * (max_length + 1)
      min_cases: 3 per param
      
    array_boundary:
      condition: "识别数组型参数"
      action: "生成数组长度边界"
      values:
        - []              # 空数组
        - [item]          # 最小长度
        - [items] * max   # 最大长度
        - [items] * (max + 1)  # 超限
      min_cases: 3 per param
      
  # 生成规则
  generation_rules:
    - "每个数值参数至少生成5条边界用例"
    - "每个字符串参数至少生成3条长度边界用例"
    - "每个数组参数至少生成3条数组边界用例"
```

---

### 2.3 BusinessRules（业务规则模式）

**触发条件**：接口有业务规则（库存、金额、状态等）

```yaml
pattern_spec:
  name: BusinessRules
  priority: P0
  min_cases: 4
  
  # 测试维度映射
  test_dimensions:
    precondition_violation:
      condition: "识别前置条件"
      action: "违反前置条件"
      examples:
        - 未登录下单
        - 商品未上架下单
        - 用户未实名支付
      expected: "400 Bad Request 或 401 Unauthorized"
      min_cases: 1 per precondition
      
    business_state_violation:
      condition: "识别业务状态约束"
      action: "在不允许的状态下操作"
      examples:
        - 已取消订单支付
        - 已发货订单修改
        - 已退款订单再次退款
      expected: "400 Bad Request"
      min_cases: 1 per state
      
    business_constraint_violation:
      condition: "识别业务约束"
      action: "违反业务约束"
      examples:
        - 库存不足下单
        - 金额超限支付
        - 重复创建订单
      expected: "400 Bad Request"
      min_cases: 1 per constraint
      
  # 生成规则
  generation_rules:
    - "每个前置条件至少生成1条违反用例"
    - "每个业务状态约束至少生成1条违反用例"
    - "每个业务约束至少生成1条违反用例"
```

---

### 2.4 Authorization（权限控制模式）

**触发条件**：接口需要登录或权限验证

```yaml
pattern_spec:
  name: Authorization
  priority: P0
  min_cases: 4
  
  # 测试维度映射
  test_dimensions:
    unauthenticated:
      condition: "接口需要登录"
      action: "不传或传无效 token"
      expected: "401 Unauthorized"
      min_cases: 2
      
    permission_denied:
      condition: "接口需要特定权限"
      action: "使用无权限用户的 token"
      expected: "403 Forbidden"
      min_cases: 1
      
    horizontal_access:
      condition: "资源有用户归属"
      action: "用户A操作用户B的资源"
      examples:
        - 用户A查看用户B的订单
        - 用户A修改用户B的地址
      expected: "403 Forbidden"
      min_cases: 1
      
    vertical_access:
      condition: "接口有角色区分"
      action: "普通用户访问管理接口"
      expected: "403 Forbidden"
      min_cases: 1
      
    resource_not_found:
      condition: "资源不存在"
      action: "访问不存在的资源ID"
      expected: "404 Not Found"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须生成未认证访问用例（≥2条）"
    - "必须生成越权访问用例（≥1条）"
    - "必须生成资源不存在用例（≥1条）"
```

---

### 2.5 Concurrency（并发场景模式）

**触发条件**：接口涉及资源竞争、状态变更

```yaml
pattern_spec:
  name: Concurrency
  priority: P0
  min_cases: 3
  
  # 测试维度映射
  test_dimensions:
    concurrent_create:
      condition: "接口支持创建资源"
      action: "并发创建相同资源"
      concurrent_users: 10
      expected: "只有1个成功，其他返回重复错误"
      min_cases: 1
      
    concurrent_modify:
      condition: "接口支持修改资源"
      action: "并发修改同一资源"
      concurrent_users: 10
      expected: "数据无丢失，无覆盖"
      min_cases: 1
      
    concurrent_deduct:
      condition: "接口涉及库存/余额扣减"
      action: "并发扣减（请求数 > 库存数）"
      concurrent_users: 20
      stock: 10
      expected: "只有10个成功，无超卖"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "涉及资源创建：必须生成并发创建用例"
    - "涉及资源修改：必须生成并发修改用例"
    - "涉及库存/余额：必须生成并发扣减用例"
```

---

### 2.6 Idempotency（幂等性模式）

**触发条件**：需要保证幂等性的接口（支付、扣款等）

```yaml
pattern_spec:
  name: Idempotency
  priority: P0
  min_cases: 2
  
  # 测试维度映射
  test_dimensions:
    duplicate_request:
      condition: "接口需要幂等性"
      action: "使用相同参数重复请求"
      times: 2
      expected: "第一次成功，第二次返回相同结果（不重复执行）"
      min_cases: 1
      
    retry_request:
      condition: "接口可能被重试"
      action: "模拟网络超时后重试"
      expected: "幂等键相同，返回相同结果"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须生成重复请求用例"
    - "必须生成重试场景用例"
```

---

### 2.7 DataConsistency（数据一致性模式）

**触发条件**：接口涉及跨系统/跨表操作

```yaml
pattern_spec:
  name: DataConsistency
  priority: P0
  min_cases: 3
  
  # 测试维度映射
  test_dimensions:
    cross_table_consistency:
      condition: "操作涉及多张表"
      action: "验证跨表数据一致性"
      examples:
        - 订单创建 → 订单表 + 订单明细表
        - 库存扣减 → 库存表 + 库存流水表
      min_cases: 1
      
    cross_system_consistency:
      condition: "操作涉及外部系统"
      action: "验证跨系统数据一致性"
      examples:
        - 平台订单 → ERP订单
        - 支付成功 → 订单状态
      min_cases: 1
      
    sync_failure:
      condition: "同步可能失败"
      action: "模拟同步失败"
      examples:
        - 平台API超时
        - 消息队列丢失
      expected: "数据最终一致或回滚"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "涉及多表操作：必须验证跨表一致性"
    - "涉及外部系统：必须验证跨系统一致性"
    - "必须验证同步失败场景"
```

---

### 2.8 StateMachine（状态机模式）

**触发条件**：业务对象有状态流转

```yaml
pattern_spec:
  name: StateMachine
  priority: P0
  min_cases: 6
  
  # 测试维度映射
  test_dimensions:
    legal_transition:
      condition: "识别所有合法状态转换"
      action: "验证每个合法转换"
      min_cases: 1 per transition
      
    illegal_transition:
      condition: "识别非法状态转换"
      action: "尝试非法转换"
      examples:
        - 待支付 → 已发货（跳过已支付）
        - 已完成 → 待支付（回退）
      expected: "400 Bad Request 或 403 Forbidden"
      min_cases: 2
      
    rollback_transition:
      condition: "状态可能回滚"
      action: "验证状态回滚"
      examples:
        - 已支付 → 已取消（退款）
        - 已发货 → 已取消（召回）
      min_cases: 1
      
    concurrent_transition:
      condition: "状态可能并发变更"
      action: "并发触发不同状态转换"
      expected: "只有一个转换成功，数据一致"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须覆盖所有合法状态转换"
    - "必须覆盖至少2条非法状态转换"
    - "必须覆盖状态回滚场景"
    - "必须覆盖并发状态变更场景"
```

---

## 三、Pattern 组合规则

### 3.1 强制组合（P0）

```yaml
mandatory_combinations:
  # 组合1: 订单创建接口
  order_create:
    patterns:
      - ParameterValidation
      - BoundaryValue
      - BusinessRules
      - Concurrency
      - Idempotency
      - DataConsistency
    min_cases: 15
    
  # 组合2: 库存扣减接口
  inventory_deduct:
    patterns:
      - ParameterValidation
      - BoundaryValue
      - BusinessRules
      - Concurrency
      - DataConsistency
    min_cases: 12
    
  # 组合3: 支付接口
  payment:
    patterns:
      - ParameterValidation
      - BoundaryValue
      - BusinessRules
      - Authorization
      - Idempotency
      - DataConsistency
    min_cases: 15
```

---

### 3.2 高风险组合

```yaml
high_risk_combinations:
  # 组合: 并发 + 数据一致性
  concurrency_data_consistency:
    condition: "并发扣减 + 跨系统同步"
    example: "并发下单 → 库存扣减 → 平台同步"
    min_cases: 5
    
  # 组合: 状态机 + 并发
  state_machine_concurrency:
    condition: "状态变更 + 并发操作"
    example: "并发发货和取消"
    min_cases: 3
```

---

## 四、最小用例数量要求

### 4.1 按接口类型

```yaml
min_cases_by_interface_type:
  # 基础查询接口
  query:
    patterns: [ParameterValidation, Authorization]
    min_cases: 6
    
  # 创建接口
  create:
    patterns: [ParameterValidation, BoundaryValue, BusinessRules, Concurrency]
    min_cases: 12
    
  # 更新接口
  update:
    patterns: [ParameterValidation, BusinessRules, Authorization]
    min_cases: 8
    
  # 删除接口
  delete:
    patterns: [Authorization, BusinessRules]
    min_cases: 6
    
  # 高风险接口（支付/库存）
  high_risk:
    patterns: [ParameterValidation, BoundaryValue, BusinessRules, Authorization, Concurrency, Idempotency, DataConsistency]
    min_cases: 20
```

---

## 五、执行流程

```yaml
execution_flow:
  step_1: 分析接口特征
  step_2: 匹配 Pattern 选择规则
  step_3: 计算最小用例数量
  step_4: 应用强制组合规则
  step_5: 生成测试用例
  step_6: 验证覆盖率达标
```

---

## 注意事项

- 本文档是 Pattern 选择**决策引擎**
- 所有规则都是**可执行、可验证**的
- 必须满足最小用例数量要求
- 必须应用强制组合规则
- 覆盖率不达标则补充用例
