# 业务测试模式决策引擎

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
    step_3: "pattern-registry.md → this file (business-test-patterns.md)"
    
  file_type: "DATA_SOURCE (not executable)"
  access_method: "VIA pattern-registry.md ONLY"
```

---

## 概览

本文档定义业务测试的**决策引擎**，从"模式库"升级为"决策系统"。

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

**根据业务特征，自动选择测试模式**：

```yaml
pattern_selector:
  # 规则1: 所有业务对象必须应用的基础模式
  base_patterns:
    condition: "所有业务对象"
    patterns:
      - name: "HappyPath"
        priority: "P0"
        min_cases: 1
        coverage: ["正向流程成功"]
        
      - name: "ExceptionHandling"
        priority: "P1"
        min_cases: 2
        coverage: ["异常流程处理", "错误恢复"]
    
  # 规则2: 有状态流转
  state_patterns:
    condition: "业务对象有状态流转"
    patterns:
      - name: "StateMachine"
        priority: "P0"
        min_cases: 8
        coverage: ["合法状态转换", "非法状态转换", "状态回滚", "并发状态变更"]
        
  # 规则3: 涉及并发操作
  concurrency_patterns:
    condition: "业务涉及多用户同时操作"
    patterns:
      - name: "Concurrency"
        priority: "P0"
        min_cases: 4
        coverage: ["并发创建", "并发修改", "并发扣减", "竞态条件"]
        
  # 规则4: 涉及关联对象或跨系统
  consistency_patterns:
    condition: "业务涉及关联对象或外部系统"
    patterns:
      - name: "DataConsistency"
        priority: "P0"
        min_cases: 4
        coverage: ["跨对象一致性", "跨系统一致性", "同步失败处理"]
        
  # 规则5: 涉及平台同步
  integration_patterns:
    condition: "业务涉及平台同步（CHANNEL_B/CHANNEL_C/CHANNEL_D）"
    patterns:
      - name: "IntegrationSync"
        priority: "P0"
        min_cases: 5
        coverage: ["平台数据同步", "同步冲突处理", "同步失败重试"]
        
  # 规则6: 有数值/金额参数
  boundary_patterns:
    condition: "业务涉及金额、库存、数量等数值"
    patterns:
      - name: "BoundaryValue"
        priority: "P1"
        min_cases: 4
        coverage: ["数值边界", "金额精度", "库存边界"]

  # 规则7: 有UI界面的功能（附加层）
  ui_verification_patterns:
    condition: "PRD/图片描述了页面、列表、表单、弹窗"
    patterns:
      - name: "UIComponentVerification"
        priority: "P2"
        min_cases: 3
        coverage: ["字段展示", "按钮文案", "标签/图标", "空态兜底"]
      - name: "CombinationMatrix"
        priority: "P1"
        min_cases: 3
        coverage: ["所有排列组合", "联动禁用/隐藏", "保存时字段清理"]
      - name: "InteractionFlow"
        priority: "P1"
        min_cases: 3
        coverage: ["展开/收起", "按钮状态变化", "弹窗确认", "表单缓存"]
    note: "附加层，在功能用例之后追加，详见 ui-test-patterns.md"
```

---

### 1.2 决策流程

```yaml
decision_flow:
  step_1_business_analysis:
    description: "分析业务特征"
    action:
      - "识别业务对象类型（Order/Inventory/Refund/Payment）"
      - "识别是否有状态流转"
      - "识别是否涉及并发操作"
      - "识别是否涉及关联对象"
      - "识别是否涉及平台同步"
      
  step_2_pattern_selection:
    description: "选择测试模式"
    action: "根据业务特征匹配 pattern_selector 规则"
    
  step_3_case_generation:
    description: "生成测试用例"
    action: "按 min_cases 要求生成用例"
    
  step_4_combination:
    description: "应用模式组合规则"
    action: "组合多个模式生成复杂场景用例"
```

---

## 二、Pattern 详细规范

### 2.1 HappyPath（正向流程模式）

**触发条件**：所有业务对象

```yaml
pattern_spec:
  name: HappyPath
  priority: P0
  min_cases: 1
  
  # 测试维度映射
  test_dimensions:
    complete_flow:
      condition: "业务有完整流程"
      action: "从起点到终点的完整流程"
      coverage:
        - "每个环节的正常状态转换"
        - "正常的数据流转和存储"
        - "用户期望的正常结果"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须生成1条完整的正向流程用例"
    - "覆盖所有环节的状态转换"
    - "验证所有数据流转"
```

---

### 2.2 ExceptionHandling（异常处理模式）

**触发条件**：所有业务对象

```yaml
pattern_spec:
  name: ExceptionHandling
  priority: P1
  min_cases: 2
  
  # 测试维度映射
  test_dimensions:
    flow_interruption:
      condition: "流程可能中断"
      action: "在关键环节中断流程"
      examples:
        - 支付失败
        - 库存不足
        - 网络超时
      min_cases: 1
      
    error_recovery:
      condition: "异常后需要恢复"
      action: "验证异常后的恢复机制"
      examples:
        - 支付失败后重新支付
        - 同步失败后重试
        - 订单取消后库存恢复
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须生成至少1条流程中断用例"
    - "必须生成至少1条异常恢复用例"
```

---

### 2.3 StateMachine（状态机模式）

**触发条件**：业务对象有状态流转

```yaml
pattern_spec:
  name: StateMachine
  priority: P0
  min_cases: 8
  
  # 测试维度映射
  test_dimensions:
    legal_transitions:
      condition: "识别所有合法状态转换"
      action: "验证每个合法转换"
      min_cases: "状态数 × 2"
      
    illegal_transitions:
      condition: "识别非法状态转换"
      action: "尝试非法转换"
      examples:
        - 待支付 → 已发货（跳过已支付）
        - 已完成 → 待支付（回退）
      expected: "拒绝转换，返回错误"
      min_cases: 2
      
    rollback_transitions:
      condition: "状态可能回滚"
      action: "验证状态回滚"
      examples:
        - 已支付 → 已取消（退款）
        - 已发货 → 已取消（召回）
      min_cases: 2
      
    concurrent_transitions:
      condition: "状态可能并发变更"
      action: "并发触发不同状态转换"
      expected: "只有一个转换成功，数据一致"
      min_cases: 2
      
  # 生成规则
  generation_rules:
    - "必须覆盖所有合法状态转换"
    - "必须覆盖至少2条非法状态转换"
    - "必须覆盖状态回滚场景"
    - "必须覆盖并发状态变更场景"
```

---

### 2.4 Concurrency（并发模式）

**触发条件**：业务涉及多用户同时操作

```yaml
pattern_spec:
  name: Concurrency
  priority: P0
  min_cases: 4
  
  # 测试维度映射
  test_dimensions:
    concurrent_create:
      condition: "业务支持创建资源"
      action: "并发创建相同资源"
      concurrent_users: 10
      expected: "只有1个成功，其他返回重复错误"
      min_cases: 1
      
    concurrent_modify:
      condition: "业务支持修改资源"
      action: "并发修改同一资源"
      concurrent_users: 10
      expected: "数据无丢失，无覆盖"
      min_cases: 1
      
    concurrent_deduct:
      condition: "业务涉及库存/余额扣减"
      action: "并发扣减（请求数 > 库存数）"
      concurrent_users: 20
      stock: 10
      expected: "只有10个成功，无超卖"
      min_cases: 1
      
    race_condition:
      condition: "业务有竞态条件"
      action: "模拟竞态条件"
      examples:
        - 同时支付和取消
        - 同时发货和退款
      expected: "数据一致，无死锁"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "涉及资源创建：必须生成并发创建用例"
    - "涉及资源修改：必须生成并发修改用例"
    - "涉及库存/余额：必须生成并发扣减用例"
    - "必须生成竞态条件用例"
```

---

### 2.5 DataConsistency（数据一致性模式）

**触发条件**：业务涉及关联对象或外部系统

```yaml
pattern_spec:
  name: DataConsistency
  priority: P0
  min_cases: 4
  
  # 测试维度映射
  test_dimensions:
    cross_object_consistency:
      condition: "业务涉及关联对象"
      action: "验证跨对象数据一致性"
      examples:
        - 订单创建 → 库存扣减
        - 订单取消 → 库存恢复
        - 退款成功 → 订单状态更新
      min_cases: 2
      
    cross_system_consistency:
      condition: "业务涉及外部系统"
      action: "验证跨系统数据一致性"
      examples:
        - 平台订单 → 业务系统订单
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
    - "涉及关联对象：必须验证跨对象一致性"
    - "涉及外部系统：必须验证跨系统一致性"
    - "必须验证同步失败场景"
```

---

### 2.6 IntegrationSync（平台同步模式）

**触发条件**：业务涉及平台同步（CHANNEL_B/CHANNEL_C/CHANNEL_D）

```yaml
pattern_spec:
  name: IntegrationSync
  priority: P0
  min_cases: 5
  
  # 测试维度映射
  test_dimensions:
    platform_sync:
      condition: "业务涉及平台数据同步"
      action: "验证平台同步逻辑"
      examples:
        - CHANNEL_B订单 → 业务系统订单
        - 业务系统库存 → CHANNEL_B库存
      min_cases: 2
      
    sync_conflict:
      condition: "同步可能冲突"
      action: "模拟同步冲突"
      examples:
        - 平台和业务系统同时修改
        - 多平台同时修改
      expected: "冲突检测和处理正确"
      min_cases: 1
      
    sync_failure_retry:
      condition: "同步可能失败"
      action: "模拟同步失败并重试"
      examples:
        - 平台API超时 → 重试
        - 网络错误 → 重试
      expected: "重试成功或告警"
      min_cases: 1
      
    sync_timeout:
      condition: "同步可能超时"
      action: "模拟同步超时"
      expected: "超时处理正确，数据一致"
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须验证平台同步逻辑"
    - "必须验证同步冲突处理"
    - "必须验证同步失败重试"
    - "必须验证同步超时处理"
```

---

### 2.7 BoundaryValue（边界测试模式）

**触发条件**：业务涉及金额、库存、数量等数值

```yaml
pattern_spec:
  name: BoundaryValue
  priority: P1
  min_cases: 4
  
  # 测试维度映射
  test_dimensions:
    numeric_boundary:
      condition: "业务有数值边界"
      action: "测试数值边界"
      values:
        - min - 1
        - min
        - max
        - max + 1
      min_cases: 2
      
    amount_precision:
      condition: "业务涉及金额计算"
      action: "测试金额精度"
      examples:
        - 0.1 + 0.2
        - 100.00 - 99.99
        - 汇率转换精度
      min_cases: 1
      
    inventory_boundary:
      condition: "业务涉及库存"
      action: "测试库存边界"
      examples:
        - 库存 = 0
        - 库存 = 1
        - 库存不足
      min_cases: 1
      
  # 生成规则
  generation_rules:
    - "必须测试数值边界"
    - "涉及金额：必须测试精度"
    - "涉及库存：必须测试库存边界"
```

---

## 三、Pattern 组合规则

### 3.1 强制组合（P0）

```yaml
mandatory_combinations:
  # 组合1: 订单业务
  order:
    patterns:
      - HappyPath
      - ExceptionHandling
      - StateMachine
      - Concurrency
      - DataConsistency
    min_cases: 20
    
  # 组合2: 库存业务
  inventory:
    patterns:
      - HappyPath
      - ExceptionHandling
      - Concurrency
      - DataConsistency
      - BoundaryValue
    min_cases: 15
    
  # 组合3: 退款业务
  refund:
    patterns:
      - HappyPath
      - ExceptionHandling
      - StateMachine
      - DataConsistency
    min_cases: 12
    
  # 组合4: 平台同步业务
  platform_sync:
    patterns:
      - HappyPath
      - ExceptionHandling
      - IntegrationSync
      - DataConsistency
    min_cases: 15
```

---

### 3.2 高风险组合

```yaml
high_risk_combinations:
  # 组合: 状态机 + 并发
  state_machine_concurrency:
    condition: "状态变更 + 并发操作"
    example: "并发发货和取消"
    min_cases: 3
    
  # 组合: 数据一致性 + 并发
  data_consistency_concurrency:
    condition: "并发操作 + 跨系统同步"
    example: "并发下单 → 库存扣减 → 平台同步"
    min_cases: 5
    
  # 组合: 状态机 + 数据一致性
  state_machine_data_consistency:
    condition: "状态变更 + 关联数据更新"
    example: "订单状态变更 → 库存状态同步"
    min_cases: 3
```

---

## 四、业务对象 Pattern 映射表

```yaml
business_object_mapping:
  # 订单对象
  Order:
    must_patterns:
      - HappyPath
      - ExceptionHandling
      - StateMachine
      - Concurrency
      - DataConsistency
    min_cases: 20
    
  # 库存对象
  Inventory:
    must_patterns:
      - HappyPath
      - ExceptionHandling
      - Concurrency
      - DataConsistency
      - BoundaryValue
    min_cases: 15
    
  # 退款对象
  Refund:
    must_patterns:
      - HappyPath
      - ExceptionHandling
      - StateMachine
      - DataConsistency
    min_cases: 12
    
  # 支付对象
  Payment:
    must_patterns:
      - HappyPath
      - ExceptionHandling
      - Concurrency
      - DataConsistency
      - BoundaryValue
    min_cases: 15
    
  # 平台店铺对象
  Shop:
    must_patterns:
      - HappyPath
      - ExceptionHandling
      - IntegrationSync
    min_cases: 10
```

---

## 五、最小用例数量要求

### 5.1 按业务复杂度

```yaml
min_cases_by_complexity:
  # 简单业务（单表CRUD）
  simple:
    patterns: [HappyPath, ExceptionHandling]
    min_cases: 6
    
  # 中等业务（关联对象）
  medium:
    patterns: [HappyPath, ExceptionHandling, DataConsistency]
    min_cases: 12
    
  # 复杂业务（状态机+并发）
  complex:
    patterns: [HappyPath, ExceptionHandling, StateMachine, Concurrency, DataConsistency]
    min_cases: 20
    
  # 高风险业务（支付/库存）
  high_risk:
    patterns: [HappyPath, ExceptionHandling, StateMachine, Concurrency, DataConsistency, BoundaryValue]
    min_cases: 25
```

---

## 六、执行流程

```yaml
execution_flow:
  step_1: 识别业务对象类型
  step_2: 匹配业务对象 Pattern 映射表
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
