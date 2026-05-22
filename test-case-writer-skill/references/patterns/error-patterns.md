# 异常测试模式决策引擎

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
    step_3: "pattern-registry.md → this file (error-patterns.md)"
    
  file_type: "DATA_SOURCE (not executable)"
  access_method: "VIA pattern-registry.md ONLY"
```

---

## 概览

本文档定义异常测试的**决策引擎**，从"模式库"升级为"决策系统"。

**⚠️ 核心目标**：
- ❌ 不讲"有什么异常模式"
- ✅ 回答"什么时候用 + 用多少 + 怎么生成"

---

## 🔥 核心转变

**从**：异常测试模式库（知识汇总）
**到**：异常测试模式决策引擎（决策+生成+输出）

---

## 一、异常模式选择决策树（核心）

### 1.1 决策规则

**根据接口特征，自动选择异常测试模式**：

```yaml
exception_selector:
  # 规则1: 所有接口必须应用的基础异常模式
  base_exceptions:
    condition: "所有接口"
    patterns:
      - name: "MissingParameters"
        priority: "P0"
        min_cases: 1
        trigger: "识别所有必填参数"
        
      - name: "InvalidFormat"
        priority: "P0"
        min_cases: 1
        trigger: "识别所有格式约束字段"
        
      - name: "InvalidType"
        priority: "P0"
        min_cases: 1
        trigger: "识别所有类型约束字段"
    
  # 规则2: 有数值范围约束
  boundary_exceptions:
    condition: "接口有数值型参数且定义了范围"
    patterns:
      - name: "BoundaryViolation"
        priority: "P0"
        min_cases: 3
        trigger: "识别所有数值边界"
        
  # 规则3: 有枚举值约束
  enum_exceptions:
    condition: "接口有枚举型参数"
    patterns:
      - name: "InvalidEnum"
        priority: "P0"
        min_cases: 1
        trigger: "识别所有枚举字段"
        
  # 规则4: 需要权限验证（条件触发：仅当PRD明确提及安全/权限/认证相关关键词）
  auth_exceptions:
    condition: "PRD/需求明确提及安全测试关键词（安全、认证、授权、权限控制、越权、登录验证）AND 接口需要登录或权限"
    patterns:
      - name: "AuthenticationFailure"
        priority: "P0"
        min_cases: 2
        trigger: "PRD提及认证相关需求 AND 接口需要登录"

      - name: "AuthorizationFailure"
        priority: "P0"
        min_cases: 2
        trigger: "PRD提及权限控制需求 AND 接口需要特定权限"
    fallback: |
      如PRD未提及安全关键词，但接口有Authorization header:
      - 仅在MissingParameters的missing_header维度中覆盖"不传Authorization"场景（1条）
      - 不生成完整的 AuthenticationFailure/AuthorizationFailure 用例集
        
  # 规则5: 有业务规则约束
  business_exceptions:
    condition: "接口有业务规则"
    patterns:
      - name: "BusinessRuleViolation"
        priority: "P0"
        min_cases: 2
        trigger: "识别业务规则"
        
  # 规则6: 依赖外部系统
  external_exceptions:
    condition: "接口依赖外部系统或服务"
    patterns:
      - name: "ExternalServiceFailure"
        priority: "P1"
        min_cases: 2
        trigger: "识别外部依赖"
        
  # 规则7: 可能超时
  timeout_exceptions:
    condition: "接口可能执行时间较长"
    patterns:
      - name: "TimeoutHandling"
        priority: "P1"
        min_cases: 1
        trigger: "接口有性能要求"
```

---

### 1.2 决策流程

```yaml
decision_flow:
  step_1_interface_analysis:
    description: "分析接口特征"
    action:
      - "识别参数类型和约束"
      - "识别权限需求"
      - "识别业务规则"
      - "识别外部依赖"
      - "识别性能要求"
      
  step_2_pattern_selection:
    description: "选择异常模式"
    action: "根据接口特征匹配 exception_selector 规则"
    
  step_3_case_generation:
    description: "生成异常用例"
    action: "按 min_cases 要求生成用例"
    
  step_4_combination:
    description: "应用异常组合规则"
    action: "组合多个异常条件生成复杂场景"
```

---

## 二、异常模式详细规范

### 2.1 MissingParameters（参数缺失模式）

**触发条件**：所有接口

```yaml
exception_spec:
  name: MissingParameters
  priority: P0
  min_cases: 1
  
  # 触发判定
  trigger_conditions:
    - "接口有必填参数（required: true）"
    - "接口有必填请求头（Authorization, Content-Type）"
    
  # 测试维度映射
  test_dimensions:
    single_missing:
      condition: "有多个必填参数"
      action: "逐个删除必填参数"
      expected: "400 Bad Request"
      min_cases: "必填参数数量"
      
    multiple_missing:
      condition: "有多个必填参数"
      action: "同时删除多个必填参数"
      expected: "400 Bad Request，返回所有缺失参数"
      min_cases: 1
      
    missing_header:
      condition: "接口需要特定请求头"
      action: "不传或传空请求头"
      examples:
        - 不传 Authorization
        - 不传 Content-Type
      expected: "400/401"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "每个必填参数生成1条缺失用例"
    - "必须生成1条多参数缺失用例"
    - "涉及请求头：生成请求头缺失用例"
```

---

### 2.2 InvalidFormat（格式错误模式）

**触发条件**：接口有格式约束字段

```yaml
exception_spec:
  name: InvalidFormat
  priority: P0
  min_cases: 1
  
  # 触发判定
  trigger_conditions:
    - "字段格式: email"
    - "字段格式: phone"
    - "字段格式: url"
    - "字段格式: date"
    - "字段格式: uuid"
    - "字段格式: regex"
    
  # 测试维度映射
  test_dimensions:
    email_format:
      condition: "字段格式: email"
      action: "传入非法邮箱格式"
      invalid_examples:
        - "invalid"
        - "missing@domain"
        - "@nodomain.com"
        - "spaces in@email.com"
        - "中国字符@邮箱.com"
      expected: "400 Bad Request"
      min_cases: 2
      
    phone_format:
      condition: "字段格式: phone"
      action: "传入非法手机号格式"
      invalid_examples:
        - "abc"
        - "123"
        - "12345678901234567890"
        - "+8612345678"
      expected: "400 Bad Request"
      min_cases: 2
      
    url_format:
      condition: "字段格式: url"
      action: "传入非法URL格式"
      invalid_examples:
        - "not a url"
        - "http://"
        - "ftp://invalid"
        - "javascript:alert(1)"
      expected: "400 Bad Request"
      min_cases: 2
      
    date_format:
      condition: "字段格式: date"
      action: "传入非法日期格式"
      invalid_examples:
        - "2024-13-01"
        - "2024-02-30"
        - "invalid-date"
        - "2024/01/01"  # 格式不对
      expected: "400 Bad Request"
      min_cases: 2
      
  # 生成规则
  generation_rules:
    - "每个格式约束字段生成至少2条格式错误用例"
    - "必须覆盖典型格式错误"
    - "必须覆盖边界格式错误"
```

---

### 2.3 InvalidType（类型错误模式）

**触发条件**：接口有类型约束字段

```yaml
exception_spec:
  name: InvalidType
  priority: P0
  min_cases: 1
  
  # 触发判定
  trigger_conditions:
    - "字段类型: string"
    - "字段类型: integer"
    - "字段类型: number"
    - "字段类型: boolean"
    - "字段类型: array"
    - "字段类型: object"
    
  # 测试维度映射
  test_dimensions:
    string_type:
      condition: "字段类型: string"
      action: "传入非字符串类型"
      mutations:
        - int → string
        - array → string
        - object → string
        - null → string
      expected: "400 Bad Request"
      min_cases: 1
      
    integer_type:
      condition: "字段类型: integer"
      action: "传入非整数类型"
      mutations:
        - string → integer
        - float → integer
        - array → integer
        - object → integer
      expected: "400 Bad Request"
      min_cases: 1
      
    array_type:
      condition: "字段类型: array"
      action: "传入非数组类型"
      mutations:
        - string → array
        - int → array
        - object → array
      expected: "400 Bad Request"
      min_cases: 1
      
    object_type:
      condition: "字段类型: object"
      action: "传入非对象类型"
      mutations:
        - string → object
        - int → object
        - array → object
      expected: "400 Bad Request"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "每个类型约束字段生成至少1条类型错误用例"
    - "必须覆盖典型类型错误"
```

---

### 2.4 BoundaryViolation（边界违反模式）

**触发条件**：接口有数值型参数且定义了范围

```yaml
exception_spec:
  name: BoundaryViolation
  priority: P0
  min_cases: 3
  
  # 触发判定
  trigger_conditions:
    - "字段有 minimum/maximum 约束"
    - "字段有 minLength/maxLength 约束"
    - "字段有 minItems/maxItems 约束"
    
  # 测试维度映射
  test_dimensions:
    numeric_boundary:
      condition: "字段有 minimum/maximum"
      action: "传入边界外的值"
      values:
        - minimum - 1
        - maximum + 1
        - 负数（如不允许）
        - 0（如不允许）
      expected: "400 Bad Request"
      min_cases: 2
      
    string_boundary:
      condition: "字段有 minLength/maxLength"
      action: "传入超长或过短的字符串"
      values:
        - ""（如 minLength > 0）
        - "a" * (maxLength + 1)
      expected: "400 Bad Request"
      min_cases: 1
      
    array_boundary:
      condition: "字段有 minItems/maxItems"
      action: "传入超限的数组"
      values:
        - []（如 minItems > 0）
        - [items] * (maxItems + 1)
      expected: "400 Bad Request"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "每个边界约束生成至少2条边界违反用例"
    - "必须测试下限违反和上限违反"
```

---

### 2.5 InvalidEnum（枚举错误模式）

**触发条件**：接口有枚举型参数

```yaml
exception_spec:
  name: InvalidEnum
  priority: P0
  min_cases: 1
  
  # 触发判定
  trigger_conditions:
    - "字段有 enum 约束"
    
  # 测试维度映射
  test_dimensions:
    invalid_enum_value:
      condition: "字段有 enum 约束"
      action: "传入非法枚举值"
      invalid_values:
        - "不在enum列表中的值"
        - "null"
        - "空字符串"
        - "大小写错误"
        - "拼写错误"
      expected: "400 Bad Request"
      min_cases: 2
      
  # 生成规则
  generation_rules:
    - "每个枚举字段生成至少2条非法枚举值用例"
    - "必须测试不在列表中的值"
```

---

### 2.6 AuthenticationFailure（认证失败模式）

**触发条件**：接口需要登录

```yaml
exception_spec:
  name: AuthenticationFailure
  priority: P0
  min_cases: 2
  
  # 触发判定
  trigger_conditions:
    - "接口需要认证（Authorization header）"
    
  # 测试维度映射
  test_dimensions:
    missing_token:
      condition: "接口需要 Authorization"
      action: "不传 Authorization header"
      expected: "401 Unauthorized"
      min_cases: 1
      
    invalid_token:
      condition: "接口需要 Authorization"
      action: "传入无效 token"
      examples:
        - "Bearer invalid_token"
        - "Bearer expired_token"
        - "Bearer malformed_token"
      expected: "401 Unauthorized"
      min_cases: 1
      
    expired_token:
      condition: "token 有过期时间"
      action: "传入过期 token"
      expected: "401 Unauthorized"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须生成未认证访问用例"
    - "必须生成无效 token 用例"
    - "token 有过期：生成过期 token 用例"
```

---

### 2.7 AuthorizationFailure（授权失败模式）

**触发条件**：接口需要特定权限

```yaml
exception_spec:
  name: AuthorizationFailure
  priority: P0
  min_cases: 2
  
  # 触发判定
  trigger_conditions:
    - "接口需要特定角色/权限"
    - "资源有用户归属"
    
  # 测试维度映射
  test_dimensions:
    permission_denied:
      condition: "接口需要特定权限"
      action: "使用无权限用户的 token"
      expected: "403 Forbidden"
      min_cases: 1
      
    horizontal_access:
      condition: "资源有用户归属"
      action: "用户A操作用户B的资源"
      expected: "403 Forbidden"
      min_cases: 1
      
    vertical_access:
      condition: "接口有角色区分"
      action: "普通用户访问管理接口"
      expected: "403 Forbidden"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须生成权限不足用例"
    - "资源有归属：生成越权访问用例"
```

---

### 2.8 BusinessRuleViolation（业务规则违反模式）

**触发条件**：接口有业务规则

```yaml
exception_spec:
  name: BusinessRuleViolation
  priority: P0
  min_cases: 2
  
  # 触发判定
  trigger_conditions:
    - "业务规则: 库存检查"
    - "业务规则: 状态检查"
    - "业务规则: 时间检查"
    - "业务规则: 金额检查"
    
  # 测试维度映射
  test_dimensions:
    inventory_insufficient:
      condition: "业务规则: 库存检查"
      action: "库存不足时操作"
      expected: "400 Bad Request"
      min_cases: 1
      
    invalid_state:
      condition: "业务规则: 状态检查"
      action: "在错误状态下操作"
      examples:
        - 已取消订单支付
        - 已发货订单修改
      expected: "400 Bad Request"
      min_cases: 1
      
    time_constraint:
      condition: "业务规则: 时间检查"
      action: "在错误时间操作"
      examples:
        - 订单超时后支付
        - 活动时间外下单
      expected: "400 Bad Request"
      min_cases: 1
      
    amount_limit:
      condition: "业务规则: 金额检查"
      action: "金额超限"
      examples:
        - 单笔金额超限
        - 日累计金额超限
      expected: "400 Bad Request"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "每个业务规则生成至少1条违反用例"
    - "必须覆盖典型业务规则违反场景"
```

---

### 2.9 ExternalServiceFailure（外部服务失败模式）

**触发条件**：接口依赖外部系统或服务

```yaml
exception_spec:
  name: ExternalServiceFailure
  priority: P1
  min_cases: 2
  
  # 触发判定
  trigger_conditions:
    - "接口调用第三方API"
    - "接口依赖消息队列"
    - "接口依赖缓存服务"
    - "接口依赖文件存储"
    
  # 测试维度映射
  test_dimensions:
    api_failure:
      condition: "接口调用第三方API"
      action: "模拟第三方API失败"
      examples:
        - API返回错误
        - API超时
        - API不可用
      expected: "优雅降级或错误提示"
      min_cases: 1
      
    mq_failure:
      condition: "接口依赖消息队列"
      action: "模拟消息队列失败"
      examples:
        - 消息队列不可用
        - 消息发送失败
      expected: "数据一致性保证"
      min_cases: 1
      
    cache_failure:
      condition: "接口依赖缓存"
      action: "模拟缓存失败"
      expected: "降级到数据库查询"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "每个外部依赖生成至少1条失败用例"
    - "必须验证降级和容错机制"
```

---

### 2.10 TimeoutHandling（超时处理模式）

**触发条件**：接口可能执行时间较长

```yaml
exception_spec:
  name: TimeoutHandling
  priority: P1
  min_cases: 1
  
  # 触发判定
  trigger_conditions:
    - "接口有 timeout 配置"
    - "接口涉及复杂计算"
    - "接口涉及批量操作"
    
  # 测试维度映射
  test_dimensions:
    request_timeout:
      condition: "接口有 timeout 配置"
      action: "模拟请求超时"
      expected: "返回超时错误，数据一致"
      min_cases: 1
      
    long_running:
      condition: "接口涉及复杂计算"
      action: "执行复杂计算"
      expected: "在超时时间内返回或异步处理"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须生成超时处理用例"
    - "必须验证数据一致性"
```

---

## 三、异常组合规则

### 3.1 强制组合（P0）

```yaml
mandatory_combinations:
  # 组合1: 认证 + 授权（条件触发：仅当PRD提及安全/权限关键词）
  auth_combination:
    condition: "PRD明确提及安全、认证、授权、权限控制、越权等关键词"
    patterns:
      - AuthenticationFailure
      - AuthorizationFailure
    min_cases: 4
    
  # 组合2: 参数校验 + 格式校验
  validation_combination:
    patterns:
      - MissingParameters
      - InvalidFormat
      - InvalidType
    min_cases: 6
```

---

### 3.2 高风险组合

```yaml
high_risk_combinations:
  # 组合: 业务规则违反 + 数据一致性
  business_consistency:
    condition: "业务规则违反 + 涉及关联数据"
    example: "库存不足下单 → 库存不应扣减"
    min_cases: 2
```

---

## 四、最小用例数量要求

### 4.1 按接口类型

```yaml
min_cases_by_interface_type:
  # 基础查询接口
  query:
    patterns: [MissingParameters, AuthenticationFailure]
    min_cases: 4
    
  # 创建接口
  create:
    patterns: [MissingParameters, InvalidFormat, InvalidType, BoundaryViolation, BusinessRuleViolation]
    min_cases: 8
    
  # 高风险接口
  high_risk:
    patterns: [MissingParameters, InvalidFormat, InvalidType, BoundaryViolation, AuthenticationFailure, AuthorizationFailure, BusinessRuleViolation, ExternalServiceFailure]
    min_cases: 12
```

---

## 五、执行流程

```yaml
execution_flow:
  step_1: 分析接口特征
  step_2: 匹配异常模式选择规则
  step_3: 计算最小用例数量
  step_4: 应用强制组合规则
  step_5: 生成异常用例
  step_6: 验证覆盖率达标
```

---

## 注意事项

- 本文档是异常模式选择**决策引擎**
- 所有规则都是**可执行、可验证**的
- 必须满足最小用例数量要求
- 必须应用强制组合规则
- 覆盖率不达标则补充用例
