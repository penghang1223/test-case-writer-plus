# 业务系统 缺陷驱动测试决策引擎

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
    step_3: "pattern-registry.md → this file (risk-patterns.md)"
    
  file_type: "DATA_SOURCE (not executable)"
  access_method: "VIA pattern-registry.md ONLY"
```

---

## 概览

本文档定义 业务系统 缺陷驱动测试的**决策引擎**，从"缺陷模式库"升级为"测试生成引擎"。

**⚠️ 核心目标**：
- ❌ 不讲"有哪些缺陷"
- ✅ 回答"如何从缺陷模式→生成测试用例"

---

## 🔗 真实缺陷根因库（知识源）

**⚠️ 本文档的缺陷模式均来自真实线上问题**：

```yaml
defect_root_cause_source:
  file: "knowledge/common.md"
  description: "线上缺陷根因分析库，包含9类高频问题"
  
  mapping:
    RC-001: "边界值未覆盖 → BoundaryValue Pattern"
    RC-002: "UP侧异常未覆盖 → NullSafety, ErrorHandling Pattern"
    RC-003: "第三方依赖异常 → ThirdPartyDependency Pattern"
    RC-004: "逆向操作未覆盖 → ReverseOperation Pattern"
    RC-005: "数据多样性未覆盖 → DataDiversity Pattern"
    RC-006: "状态流转未覆盖 → StateTransition Pattern"
    RC-007: "数据兼容未覆盖 → DataCompatibility Pattern"
    RC-008: "并发幂等未覆盖 → ConcurrentOperation Pattern"
    RC-009: "回归资产缺失 → RegressionTesting Pattern"
    
  usage:
    - "AI 在 Step 3 Risk Overlay 时自动参考根因分析"
    - "根据真实问题频率调整 Pattern 优先级"
    - "生成用例时对照根因检查清单"
```

---

## 🔗 版本依赖

本文档依赖以下核心文档，需保持版本一致：

```yaml
dependencies:
  business_models:
    source: "business-models.md"
    version: "当前版本"
    purpose: "业务对象定义、状态机定义"
    sync_rule: "业务模型变更时，必须同步更新 risk-patterns.md 中的触发条件"
    
  pattern_registry:
    source: "pattern-registry.md"
    version: "当前版本"
    purpose: "Pattern 优先级和冲突解决"
    sync_rule: "Pattern 优先级变更时，必须同步更新 risk-patterns.md 的优先级标记"
```

**同步检查清单**：
- [ ] business-models.md 新增业务对象时，risk-patterns.md 是否新增对应缺陷模式？
- [ ] business-models.md 状态机变更时，risk-patterns.md 的触发条件是否同步？
- [ ] pattern-registry.md 优先级变更时，risk-patterns.md 的 severity 是否一致？

---

## 🔥 核心转变

**从**：缺陷模式库（知识汇总）
**到**：缺陷驱动测试生成引擎（决策+生成+输出）

---

## 🔥 核心原则

> ❌ 理想流程驱动
> ✅ **风险驱动**

> ❌ 写"应该发生什么"
> ✅ 写"容易出问题的地方"

---

## 一、缺陷模式→测试用例生成规则

### 1.1 生成规则模板

**每个缺陷模式必须包含以下字段**：

```yaml
defect_pattern:
  # 1. 缺陷识别
  defect_id: "INV-001"
  defect_name: "库存不同步"
  category: "inventory"
  
  # 2. 触发条件（AI自动匹配）
  trigger_conditions:
    - "业务对象: Inventory"
    - "操作: 创建订单、平台同步"
    - "场景: 多渠道销售"
    
  # 3. 缺陷原因（根因分析）
  root_cause:
    - "库存同步接口调用失败"
    - "网络超时未重试"
    - "消息队列丢失"
    
  # 4. 测试生成策略
  test_generation:
    priority: "P0"
    min_cases: 2
    test_types:
      - "一致性验证"
      - "失败重试验证"
      
  # 5. 输入变异规则
  input_mutation:
    - "模拟同步失败"
    - "模拟网络超时"
    - "模拟消息队列丢失"
    
  # 6. 预期结果
  expected_result:
    - "业务系统库存 = 平台库存"
    - "同步失败时有重试机制"
    - "最终数据一致"
    
  # 7. 验证点
  assertions:
    - type: "DB"
      validator: "业务系统.inventory = Platform.inventory"
    - type: "SideEffect"
      validator: "库存同步成功或重试"
```

---

## 二、缺陷驱动测试决策树

### 2.1 决策规则

**根据业务对象和场景，自动选择缺陷模式**：

```yaml
defect_selector:
  # 库存相关缺陷（最高频）
  inventory_defects:
    condition: "业务对象: Inventory"
    patterns:
      - INV-001: 库存不同步
      - INV-002: 库存超卖
      - INV-003: 库存并发冲突
      - INV-004: 库存预占未释放
    min_cases: 8
    
  # 订单相关缺陷
  order_defects:
    condition: "业务对象: Order"
    patterns:
      - ORD-001: 订单重复创建
      - ORD-002: 订单状态不一致
      - ORD-003: 订单金额计算错误
      - ORD-004: 订单并发冲突
    min_cases: 8
    
  # 支付相关缺陷
  payment_defects:
    condition: "业务对象: Payment"
    patterns:
      - PAY-001: 重复支付
      - PAY-002: 支付金额错误
      - PAY-003: 支付状态不一致
      - PAY-004: 退款金额错误
    min_cases: 6
    
  # 平台同步相关缺陷
  sync_defects:
    condition: "操作: 平台同步"
    patterns:
      - SYNC-001: 平台订单未同步
      - SYNC-002: 库存同步失败
      - SYNC-003: 同步数据错误
      - SYNC-004: 同步超时未重试
    min_cases: 6
    
  # 数据一致性相关缺陷
  consistency_defects:
    condition: "操作: 跨系统/跨表"
    patterns:
      - DATA-001: 跨表数据不一致
      - DATA-002: 跨系统数据不一致
      - DATA-003: 缓存数据库不一致
      - DATA-004: 主从数据不一致
    min_cases: 6
```

---

### 2.2 决策流程

```yaml
decision_flow:
  step_1_business_object_identification:
    description: "识别业务对象"
    action:
      - "识别主要业务对象（Order/Inventory/Payment）"
      - "识别关联对象"
      - "识别外部依赖"
      
  step_2_defect_pattern_selection:
    description: "选择缺陷模式"
    action: "根据业务对象匹配 defect_selector 规则"
    
  step_3_test_case_generation:
    description: "生成测试用例"
    action: "按生成规则模板生成用例"
    
  step_4_assertion_generation:
    description: "生成验证点"
    action: "按 assertions 生成验证逻辑"
```

---

## 三、库存相关缺陷模式

### 3.1 INV-001: 库存不同步（CHANNEL_B 售出，业务系统 未更新）

```yaml
defect_pattern:
  defect_id: INV-001
  defect_name: 库存不同步
  category: inventory
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Inventory
    - 操作: 创建订单、平台同步
    - 场景: 多渠道销售
    
  # 缺陷原因
  root_cause:
    - 库存同步接口调用失败
    - 网络超时未重试
    - 消息队列丢失
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 一致性验证
      - 失败重试验证
      
  # 输入变异规则
  input_mutation:
    - scenario: "CHANNEL_B下单"
      mutation: "模拟同步失败"
    - scenario: "网络超时"
      mutation: "模拟超时后重试"
    - scenario: "MQ丢失"
      mutation: "模拟消息队列丢失"
      
  # 预期结果
  expected_result:
    - 业务系统库存 = 平台库存
    - 同步失败时有重试机制
    - 最终数据一致
    
  # 验证点
  assertions:
    - type: DB
      description: "业务系统库存正确扣减"
      validator: "业务系统.sku.stock = initial_stock - quantity"
    - type: DB
      description: "平台库存正确扣减"
      validator: "Platform.sku.stock = initial_stock - quantity"
    - type: SideEffect
      description: "同步成功或有重试"
      validator: "sync_status = 'success' OR retry_count > 0"
      
  # 测试用例示例
  test_cases:
    - case_id: INV-001-TC01
      case_name: 库存同步_平台售出后业务系统库存未更新
      preconditions:
        - SKU A 在 CHANNEL_B 有库存 10
        - SKU A 在 业务系统 有库存 10
      test_steps:
        - step: 1
          action: CHANNEL_B 下单购买 SKU A × 1
        - step: 2
          action: 等待库存同步（5分钟）
        - step: 3
          action: 检查 业务系统 中 SKU A 库存
      expected_result:
        - 业务系统 库存 = 9
        - 平台库存 = 9
      priority: P0
```

---

### 3.2 INV-002: 库存超卖（并发扣减）

```yaml
defect_pattern:
  defect_id: INV-002
  defect_name: 库存超卖
  category: inventory
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Inventory
    - 操作: 并发下单
    - 场景: 多渠道同时销售
    
  # 缺陷原因
  root_cause:
    - 无库存锁
    - 乐观锁版本号未校验
    - 数据库事务隔离级别错误
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 并发测试
      - 一致性验证
      
  # 输入变异规则
  input_mutation:
    - scenario: "并发下单"
      mutation: "15个订单并发购买库存10的SKU"
    - scenario: "多渠道并发"
      mutation: "CHANNEL_B、CHANNEL_D同时下单"
      
  # 预期结果
  expected_result:
    - 只有10个订单成功
    - 库存不为负
    - 数据一致性正确
    
  # 验证点
  assertions:
    - type: DB
      description: "库存不为负"
      validator: "业务系统.sku.stock >= 0"
    - type: DB
      description: "成功订单数 <= 初始库存"
      validator: "successful_orders <= initial_stock"
    - type: SideEffect
      description: "无超卖"
      validator: "final_stock >= 0"
      
  # 测试用例示例
  test_cases:
    - case_id: INV-002-TC01
      case_name: 库存并发扣减_多渠道同时下单导致超卖
      preconditions:
        - SKU A 库存 = 10
      test_steps:
        - step: 1
          action: 并发创建 15 个订单，每个订单购买 SKU A × 1
      expected_result:
        - 只有 10 个订单创建成功
        - 库存 = 0
        - 无负库存
      priority: P0
```

---

### 3.3 INV-003: 库存并发冲突

```yaml
defect_pattern:
  defect_id: INV-003
  defect_name: 库存并发冲突
  category: inventory
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Inventory
    - 操作: 并发修改库存
    - 场景: 库存调整 + 订单扣减
    
  # 缺陷原因
  root_cause:
    - 读写冲突
    - 丢失更新
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 并发测试
      
  # 输入变异规则
  input_mutation:
    - scenario: "库存调整并发下单"
      mutation: "管理员调整库存 + 用户并发下单"
    - scenario: "盘点并发销售"
      mutation: "库存盘点 + 销售扣减"
      
  # 预期结果
  expected_result:
    - 库存最终一致
    - 无数据丢失
    
  # 验证点
  assertions:
    - type: DB
      description: "库存最终一致"
      validator: "final_stock = initial_stock + adjustment - deduction"
```

---

### 3.4 INV-004: 库存预占未释放

```yaml
defect_pattern:
  defect_id: INV-004
  defect_name: 库存预占未释放
  category: inventory
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Inventory
    - 操作: 订单取消、订单超时
    - 场景: 预占库存
    
  # 缺陷原因
  root_cause:
    - 订单取消未释放预占
    - 订单超时未释放预占
    - 异常流程未释放预占
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 异常流程测试
      
  # 输入变异规则
  input_mutation:
    - scenario: "订单取消"
      mutation: "创建订单后取消"
    - scenario: "订单超时"
      mutation: "订单超时未支付"
      
  # 预期结果
  expected_result:
    - 预占库存释放
    - 可售库存恢复
    
  # 验证点
  assertions:
    - type: DB
      description: "可售库存恢复"
      validator: "available_stock = initial_stock"
    - type: DB
      description: "预占库存清零"
      validator: "reserved_stock = 0"
```

---

## 四、订单相关缺陷模式

### 4.1 ORD-001: 订单重复创建

```yaml
defect_pattern:
  defect_id: ORD-001
  defect_name: 订单重复创建
  category: order
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Order
    - 操作: 创建订单
    - 场景: 网络重试、并发请求
    
  # 缺陷原因
  root_cause:
    - 无幂等性保证
    - 无订单去重机制
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 幂等性测试
      - 并发测试
      
  # 输入变异规则
  input_mutation:
    - scenario: "并发创建相同订单"
      mutation: "10个并发请求创建相同订单"
    - scenario: "重试创建订单"
      mutation: "网络超时后重试"
      
  # 预期结果
  expected_result:
    - 只创建1个订单
    - 其他请求返回已存在
    
  # 验证点
  assertions:
    - type: DB
      description: "只有1个订单"
      validator: "order_count = 1"
    - type: API
      description: "返回幂等性结果"
      validator: "response.is_duplicate = true"
```

---

### 4.2 ORD-002: 订单状态不一致

```yaml
defect_pattern:
  defect_id: ORD-002
  defect_name: 订单状态不一致
  category: order
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Order
    - 操作: 状态变更、平台同步
    - 场景: 跨系统状态同步
    
  # 缺陷原因
  root_cause:
    - 状态同步失败
    - 状态变更顺序错误
    - 并发状态变更
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 一致性验证
      
  # 输入变异规则
  input_mutation:
    - scenario: "平台状态变更"
      mutation: "平台订单状态变更，业务系统未同步"
    - scenario: "并发状态变更"
      mutation: "并发触发不同状态变更"
      
  # 预期结果
  expected_result:
    - 业务系统状态 = 平台状态
    - 状态转换合法
    
  # 验证点
  assertions:
    - type: DB
      description: "状态一致"
      validator: "业务系统.order.status = Platform.order.status"
```

---

### 4.3 ORD-003: 订单金额计算错误

```yaml
defect_pattern:
  defect_id: ORD-003
  defect_name: 订单金额计算错误
  category: order
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Order
    - 操作: 订单创建、金额计算
    - 场景: 折扣、优惠券、汇率
    
  # 缺陷原因
  root_cause:
    - 浮点数精度问题
    - 折扣计算错误
    - 汇率转换错误
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 3
    test_types:
      - 精度测试
      - 计算验证
      
  # 输入变异规则
  input_mutation:
    - scenario: "浮点精度"
      mutation: "0.1 + 0.2, 100.00 - 99.99"
    - scenario: "折扣计算"
      mutation: "多商品折扣叠加"
    - scenario: "汇率转换"
      mutation: "跨币种金额计算"
      
  # 预期结果
  expected_result:
    - 金额计算正确
    - 精度无丢失
    
  # 验证点
  assertions:
    - type: DB
      description: "金额正确"
      validator: "order.total_amount = sum(item_price) - discount + shipping"
```

---

### 4.4 ORD-004: 订单并发冲突

```yaml
defect_pattern:
  defect_id: ORD-004
  defect_name: 订单并发冲突
  category: order
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Order
    - 操作: 并发修改订单
    - 场景: 同时发货和取消
    
  # 缺陷原因
  root_cause:
    - 读写冲突
    - 状态竞态条件
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 并发测试
      
  # 输入变异规则
  input_mutation:
    - scenario: "并发发货和取消"
      mutation: "同时触发发货和取消"
    - scenario: "并发支付和取消"
      mutation: "同时触发支付和取消"
      
  # 预期结果
  expected_result:
    - 只有一个操作成功
    - 数据一致
    
  # 验证点
  assertions:
    - type: DB
      description: "状态一致"
      validator: "final_state is valid"
    - type: SideEffect
      description: "无副作用"
      validator: "no_partial_update"
```

---

## 五、支付相关缺陷模式

### 5.1 PAY-001: 重复支付

```yaml
defect_pattern:
  defect_id: PAY-001
  defect_name: 重复支付
  category: payment
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Payment
    - 操作: 支付请求
    - 场景: 网络重试、并发支付
    
  # 缺陷原因
  root_cause:
    - 无幂等性保证
    - 无支付去重机制
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 幂等性测试
      
  # 输入变异规则
  input_mutation:
    - scenario: "并发支付"
      mutation: "并发触发多次支付"
    - scenario: "支付重试"
      mutation: "网络超时后重试"
      
  # 预期结果
  expected_result:
    - 只扣款1次
    - 返回幂等性结果
    
  # 验证点
  assertions:
    - type: DB
      description: "只扣款1次"
      validator: "payment_count = 1"
    - type: DB
      description: "余额正确扣减"
      validator: "balance = initial_balance - payment_amount"
```

---

### 5.2 PAY-002: 支付金额错误

```yaml
defect_pattern:
  defect_id: PAY-002
  defect_name: 支付金额错误
  category: payment
  severity: P0
  
  # 触发条件
  trigger_conditions:
    - 业务对象: Payment
    - 操作: 支付、退款
    - 场景: 金额计算
    
  # 缺陷原因
  root_cause:
    - 浮点数精度
    - 汇率转换错误
    - 退款金额错误
    
  # 测试生成策略
  test_generation:
    priority: P0
    min_cases: 2
    test_types:
      - 精度测试
      
  # 输入变异规则
  input_mutation:
    - scenario: "浮点精度"
      mutation: "0.1 + 0.2, 100.00 - 99.99"
    - scenario: "汇率转换"
      mutation: "跨币种支付"
      
  # 预期结果
  expected_result:
    - 金额计算正确
    
  # 验证点
  assertions:
    - type: DB
      description: "支付金额正确"
      validator: "payment.amount = order.total_amount"
```

### 6. 采购单相关缺陷

#### 6.1 PO-001: 采购单重复创建

```yaml
defect_pattern:
  defect_id: PO-001
  defect_name: 采购单重复创建
  trigger_condition: "业务对象 = PurchaseOrder AND 操作 = 创建采购单"
  severity: P0
  
  # 缺陷描述
  description: |
    同一批缺货SKU在短时间内被多次生成采购单，导致重复采购。
    常见场景：用户多次点击生成按钮，或系统回调重试。
  
  # 测试用例生成规则
  test_case_generation:
    - scenario: "快速连续点击生成采购单"
      expected: "仅创建一张采购单，后续请求幂等处理"
    - scenario: "同一SKU在不同仓库同时生成"
      expected: "各仓库独立创建，数据不冲突"
    - scenario: "网络超时后重试"
      expected: "重试不产生重复采购单"
  
  # 验证点
  assertions:
    - type: DB
      description: "采购单不重复"
      validator: "COUNT(purchase_order) for same batch = 1"
```

#### 6.2 PO-002: 采购单金额计算错误

```yaml
defect_pattern:
  defect_id: PO-002
  defect_name: 采购单金额计算错误
  trigger_condition: "业务对象 = PurchaseOrder AND 操作 = 金额计算"
  severity: P0
  
  description: |
    采购单的单价、小计、汇总金额计算不正确。
    常见场景：数量×单价精度问题、汇总求和错误。
  
  test_case_generation:
    - scenario: "自动生成采购单回填数量和单价"
      expected: "小计 = 数量 × 单价，汇总 = 所有小计之和"
    - scenario: "修改数量后小计自动更新"
      expected: "小计实时更新为新数量 × 单价"
    - scenario: "多SKU汇总金额"
      expected: "汇总金额 = Σ(各SKU小计)"
  
  assertions:
    - type: DB
      description: "金额计算正确"
      validator: "subtotal = quantity × unit_price; total = Σ(subtotal)"
```

#### 6.3 PO-003: 采购单数据不一致

```yaml
defect_pattern:
  defect_id: PO-003
  defect_name: 采购单数据不一致
  trigger_condition: "业务对象 = PurchaseOrder AND 操作 = 跨仓/回填"
  severity: P0
  
  description: |
    采购单的仓库、SKU、数量等回填数据与缺货统计页不一致。
    常见场景：跨仓提示弹窗选择了不同仓库，回填数据错误。
  
  test_case_generation:
    - scenario: "单仓勾选生成采购单"
      expected: "采购单仓库 = 勾选SKU所属仓库，SKU和数量一致"
    - scenario: "跨仓弹窗选择仓库"
      expected: "采购单仓库 = 弹窗选择的仓库，SKU列表包含所有勾选SKU"
    - scenario: "生成后缺货状态同步"
      expected: "已生成采购单的SKU缺货状态更新"
  
  assertions:
    - type: State
      description: "回填数据与源数据一致"
      validator: "purchase_order.warehouse = source.warehouse"
```

### 7. 仓库相关缺陷

#### 7.1 WH-001: 仓库切换导致数据丢失

```yaml
defect_pattern:
  defect_id: WH-001
  defect_name: 仓库切换导致数据丢失
  trigger_condition: "业务对象 = Warehouse AND 操作 = 切换tab/仓库"
  severity: P1
  
  description: |
    在缺货统计页切换仓库tab时，已勾选的SKU被清除或数据混乱。
  
  test_case_generation:
    - scenario: "仓库A勾选SKU后切换到仓库B"
      expected: "仓库A的勾选状态被清除"
    - scenario: "跨tab勾选SKU"
      expected: "不允许同时勾选多个tab的SKU"
  
  assertions:
    - type: State
      description: "切换tab后勾选状态正确"
      validator: "selected_skus only contain current tab items"
```

#### 7.2 WH-002: 三方仓处理异常

```yaml
defect_pattern:
  defect_id: WH-002
  defect_name: 三方仓处理异常
  trigger_condition: "业务对象 = Warehouse AND 仓库类型 = 三方仓"
  severity: P1
  
  description: |
    跨仓提示弹窗的采购仓库下拉框中，三方仓未正确展示或选择后行为异常。
  
  test_case_generation:
    - scenario: "弹窗下拉框包含三方仓"
      expected: "三方仓在列表中正常展示"
    - scenario: "选择三方仓作为采购仓库"
      expected: "采购单页面仓库字段回填为三方仓"
  
  assertions:
    - type: State
      description: "三方仓在下拉框中可见"
      validator: "warehouse_list contains all 3PL warehouses"
```

### 8. 供应商相关缺陷

#### 8.1 SUP-001: 供应商关联缺失

```yaml
defect_pattern:
  defect_id: SUP-001
  defect_name: 供应商关联缺失
  trigger_condition: "业务对象 = Supplier AND 操作 = 生成采购单"
  severity: P1
  
  description: |
    生成采购单时未正确关联供应商，或供应商信息回填错误。
  
  test_case_generation:
    - scenario: "自动生成采购单"
      expected: "供应商字段根据SKU默认供应商自动回填"
    - scenario: "SKU无默认供应商"
      expected: "提示用户选择供应商或允许留空"
  
  assertions:
    - type: State
      description: "供应商关联正确"
      validator: "purchase_order.supplier = sku.default_supplier"
```

#### 8.2 SUP-002: 供应商信息变更

```yaml
defect_pattern:
  defect_id: SUP-002
  defect_name: 供应商信息变更
  trigger_condition: "业务对象 = Supplier AND 操作 = 供应商停用/变更"
  severity: P2
  
  description: |
    采购单生成后供应商被停用，已有采购单不受影响但新采购单处理异常。
  
  test_case_generation:
    - scenario: "供应商已停用，生成采购单"
      expected: "提示供应商已停用或阻止生成"
    - scenario: "已有采购单关联的供应商被停用"
      expected: "已有采购单不受影响"
  
  assertions:
    - type: State
      description: "停用供应商处理正确"
      validator: "disabled supplier blocked or warned"
```

---

## 六、最小用例数量要求

### 6.1 按业务对象

```yaml
min_cases_by_business_object:
  # 库存对象
  Inventory:
    defect_patterns: [INV-001, INV-002, INV-003, INV-004]
    min_cases: 8
    
  # 订单对象
  Order:
    defect_patterns: [ORD-001, ORD-002, ORD-003, ORD-004]
    min_cases: 8
    
  # 支付对象
  Payment:
    defect_patterns: [PAY-001, PAY-002, PAY-003, PAY-004]
    min_cases: 6
    
  # 采购单对象
  PurchaseOrder:
    defect_patterns: [PO-001, PO-002, PO-003]
    min_cases: 6
    
  # 仓库对象
  Warehouse:
    defect_patterns: [WH-001, WH-002]
    min_cases: 4
    
  # 供应商对象
  Supplier:
    defect_patterns: [SUP-001, SUP-002]
    min_cases: 4
```

---

## 七、执行流程

```yaml
execution_flow:
  step_1: 识别业务对象
  step_2: 匹配缺陷模式选择规则
  step_3: 应用缺陷生成规则模板
  step_4: 生成测试用例
  step_5: 生成验证点
  step_6: 验证覆盖率达标
```

---

## 注意事项

- 本文档是缺陷驱动测试**生成引擎**
- 所有规则都是**可执行、可验证**的
- 必须满足最小用例数量要求
- 每个缺陷模式都有明确的触发条件和生成规则
- 缺陷驱动测试是**必须覆盖**，而非可选
