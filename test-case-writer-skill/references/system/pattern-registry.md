# Pattern 注册中心（Pattern Registry）

## 概览

本文档是测试用例生成引擎的**统一 Pattern 注册中心**，解决 Pattern 分散、重叠、冲突问题。

**核心定位**：
- ❌ 不是"Pattern 定义"
- ✅ 是"Pattern 注册表 + 冲突解决器"

**核心职责**：
- 统一管理所有 Pattern
- 防止 Pattern 冲突
- 定义 Pattern 优先级
- 定义 Pattern 组合规则

---

## Pattern 优先级规则

### 优先级层级（从高到低）

```yaml
pattern_priority:
  # Level 1: 最高优先级（强制执行）
  level_1:
    source: "risk-patterns.md"
    priority: "P0 OVERRIDE"
    rule: "ALWAYS APPLY"
    override: "可覆盖所有其他 Pattern"
    
  # Level 2: 高优先级
  level_2:
    sources:
      - "api-test-patterns.md"
      - "business-test-patterns.md"
    priority: "P0"
    rule: "APPLY when classification matches"
    
  # Level 3: 中优先级
  level_3:
    source: "error-patterns.md"
    priority: "P1"
    rule: "ALWAYS APPLY"
    
  # Level 2.5: UI验证模式（高优先级，附加层）
  level_2_5:
    source: "ui-test-patterns.md"
    priority: "P1/P2"
    rule: "APPLY when PRD has UI components (pages/lists/forms/settings)"
    note: "附加层，不替代功能Pattern；在功能用例之后追加"

  # Level 4: 低优先级
  level_4:
    source: "test-methods.md"
    priority: "P2"
    rule: "APPLY when needed"
```

---

## Pattern 注册表

### 1. Risk Patterns（最高优先级）

```yaml
risk_patterns:
  source: "references/patterns/risk-patterns.md"
  priority: "LEVEL_1"
  apply_rule: "ALWAYS"
  
  patterns:
    # 库存相关缺陷
    INV-001:
      name: "库存不同步"
      trigger: "业务对象 = Inventory"
      priority: "P0"
      min_cases: 2
      
    INV-002:
      name: "库存超卖"
      trigger: "业务对象 = Inventory AND 操作 = 并发扣减"
      priority: "P0"
      min_cases: 2
      
    INV-003:
      name: "库存并发冲突"
      trigger: "业务对象 = Inventory AND 操作 = 并发修改"
      priority: "P0"
      min_cases: 2
      
    INV-004:
      name: "库存预占未释放"
      trigger: "业务对象 = Inventory AND 操作 = 订单取消/超时"
      priority: "P0"
      min_cases: 2
      
    # 订单相关缺陷
    ORD-001:
      name: "订单重复创建"
      trigger: "业务对象 = Order AND 操作 = 创建订单"
      priority: "P0"
      min_cases: 2
      
    ORD-002:
      name: "订单状态不一致"
      trigger: "业务对象 = Order AND 操作 = 状态变更"
      priority: "P0"
      min_cases: 2
      
    ORD-003:
      name: "订单金额计算错误"
      trigger: "业务对象 = Order AND 操作 = 金额计算"
      priority: "P0"
      min_cases: 3
      
    ORD-004:
      name: "订单并发冲突"
      trigger: "业务对象 = Order AND 操作 = 并发修改"
      priority: "P0"
      min_cases: 2
      
    # 支付相关缺陷
    PAY-001:
      name: "重复支付"
      trigger: "业务对象 = Payment AND 操作 = 支付"
      priority: "P0"
      min_cases: 2
      
    PAY-002:
      name: "支付金额错误"
      trigger: "业务对象 = Payment AND 操作 = 支付/退款"
      priority: "P0"
      min_cases: 2
      
    PAY-003:
      name: "支付状态不一致"
      trigger: "业务对象 = Payment AND 操作 = 支付回调/状态同步"
      priority: "P0"
      min_cases: 2
      
    # 平台同步相关缺陷
    SYNC-001:
      name: "平台订单未同步"
      trigger: "业务对象 = Platform AND 操作 = 订单同步"
      priority: "P0"
      min_cases: 2
      
    SYNC-002:
      name: "库存同步失败"
      trigger: "业务对象 = Platform AND 操作 = 库存同步"
      priority: "P0"
      min_cases: 2
      
    SYNC-003:
      name: "同步数据错误"
      trigger: "业务对象 = Platform AND 操作 = 数据同步"
      priority: "P0"
      min_cases: 2
      
    # 数据一致性缺陷
    DATA-001:
      name: "跨表数据不一致"
      trigger: "业务对象 = Database AND 操作 = 跨表写入"
      priority: "P0"
      min_cases: 2
      
    DATA-002:
      name: "跨系统数据不一致"
      trigger: "业务对象 = System AND 操作 = 跨系统同步"
      priority: "P0"
      min_cases: 2
      
    # 采购单相关缺陷
    PO-001:
      name: "采购单重复创建"
      trigger: "业务对象 = PurchaseOrder AND 操作 = 创建采购单"
      priority: "P0"
      min_cases: 2
      
    PO-002:
      name: "采购单金额计算错误"
      trigger: "业务对象 = PurchaseOrder AND 操作 = 金额计算"
      priority: "P0"
      min_cases: 3
      
    PO-003:
      name: "采购单数据不一致"
      trigger: "业务对象 = PurchaseOrder AND 操作 = 跨仓/回填"
      priority: "P0"
      min_cases: 2
      
    # 仓库相关缺陷
    WH-001:
      name: "仓库切换导致数据丢失"
      trigger: "业务对象 = Warehouse AND 操作 = 切换tab/仓库"
      priority: "P1"
      min_cases: 2
      
    WH-002:
      name: "三方仓处理异常"
      trigger: "业务对象 = Warehouse AND 仓库类型 = 三方仓"
      priority: "P1"
      min_cases: 2
```

---

### 2. API Patterns（高优先级）

```yaml
api_patterns:
  source: "references/patterns/api-test-patterns.md"
  priority: "LEVEL_2"
  apply_rule: "APPLY when classification = API"
  
  patterns:
    ParameterValidation:
      name: "参数校验"
      trigger: "所有接口"
      priority: "P0"
      min_cases: 4
      
    BoundaryValue:
      name: "边界值"
      trigger: "接口有数值型/字符串型参数"
      priority: "P0"
      min_cases: 5
      
    BusinessRules:
      name: "业务规则"
      trigger: "接口有业务规则"
      priority: "P0"
      min_cases: 4
      
    Authorization:
      name: "权限控制"
      trigger: "接口需要登录/鉴权"
      priority: "P0"
      min_cases: 4
      
    Concurrency:
      name: "并发场景"
      trigger: "接口涉及资源竞争/状态变更"
      priority: "P0"
      min_cases: 3
      
    Idempotency:
      name: "幂等性"
      trigger: "接口需要幂等性（支付/扣款）"
      priority: "P0"
      min_cases: 2
      
    DataConsistency:
      name: "数据一致性"
      trigger: "接口涉及跨系统/跨表操作"
      priority: "P0"
      min_cases: 3
      
    StateMachine:
      name: "状态机"
      trigger: "业务对象有状态流转"
      priority: "P0"
      min_cases: 6
```

---

### 3. Business Patterns（高优先级）

```yaml
business_patterns:
  source: "references/patterns/business-test-patterns.md"
  priority: "LEVEL_2"
  apply_rule: "APPLY when classification = Business"
  
  patterns:
    HappyPath:
      name: "正向流程"
      trigger: "所有业务对象"
      priority: "P0"
      min_cases: 1
      
    ExceptionHandling:
      name: "异常处理"
      trigger: "所有业务对象"
      priority: "P1"
      min_cases: 2
      
    StateMachine:
      name: "状态机"
      trigger: "业务对象有状态流转"
      priority: "P0"
      min_cases: 8
      
    Concurrency:
      name: "并发"
      trigger: "业务涉及多用户同时操作"
      priority: "P0"
      min_cases: 4
      
    DataConsistency:
      name: "数据一致性"
      trigger: "业务涉及关联对象/外部系统"
      priority: "P0"
      min_cases: 4
      
    IntegrationSync:
      name: "平台同步"
      trigger: "业务涉及平台同步"
      priority: "P0"
      min_cases: 5
      
    BoundaryValue:
      name: "边界测试"
      trigger: "业务涉及金额/库存/数量"
      priority: "P1"
      min_cases: 4
```

---

### 4. Error Patterns（中优先级）

```yaml
error_patterns:
  source: "references/patterns/error-patterns.md"
  priority: "LEVEL_3"
  apply_rule: "ALWAYS APPLY"
  
  patterns:
    MissingParameters:
      name: "参数缺失"
      trigger: "所有接口"
      priority: "P0"
      min_cases: 1
      
    InvalidFormat:
      name: "格式错误"
      trigger: "接口有格式约束字段"
      priority: "P0"
      min_cases: 1
      
    InvalidType:
      name: "类型错误"
      trigger: "接口有类型约束字段"
      priority: "P0"
      min_cases: 1
      
    BoundaryViolation:
      name: "边界违反"
      trigger: "接口有数值范围约束"
      priority: "P0"
      min_cases: 3
      
    InvalidEnum:
      name: "枚举错误"
      trigger: "接口有枚举型参数"
      priority: "P0"
      min_cases: 1
      
    AuthenticationFailure:
      name: "认证失败"
      trigger: "PRD提及安全/认证关键词 AND 接口需要登录"
      conditional: true
      keyword_gate: ["安全", "认证", "授权", "权限控制", "越权", "登录验证"]
      priority: "P0"
      min_cases: 2

    AuthorizationFailure:
      name: "授权失败"
      trigger: "PRD提及安全/权限关键词 AND 接口需要特定权限"
      conditional: true
      keyword_gate: ["安全", "认证", "授权", "权限控制", "越权", "登录验证"]
      priority: "P0"
      min_cases: 2
      
    BusinessRuleViolation:
      name: "业务规则违反"
      trigger: "接口有业务规则"
      priority: "P0"
      min_cases: 2
      
    ExternalServiceFailure:
      name: "外部服务失败"
      trigger: "接口依赖外部系统"
      priority: "P1"
      min_cases: 2
      
    TimeoutHandling:
      name: "超时处理"
      trigger: "接口可能执行时间较长"
      priority: "P1"
      min_cases: 1
```

---

### 5. UI Patterns（附加层，高优先级）

```yaml
ui_patterns:
  source: "references/patterns/ui-test-patterns.md"
  priority: "LEVEL_2_5"
  apply_rule: "APPLY when PRD has UI components"
  note: "附加层：在功能用例之后追加UI验证用例，不替代功能Pattern"

  patterns:
    UIComponentVerification:
      name: "UI组件验证"
      trigger: "PRD/图片描述了页面、列表、表单、弹窗"
      priority: "P2"
      min_cases: 3
      must_cover:
        - "字段展示逻辑（正常/空值/超长/兜底）"
        - "按钮文案与PRD一致"
        - "图标/hover提示/下拉内容"
        - "空态/无数据兜底态"
        - "特殊标识（3PL/默认/New标签）"

    CombinationMatrix:
      name: "组合矩阵验证"
      trigger: "功能有N个可配置选项且选项间有联动"
      priority: "P1"
      min_cases: 3
      must_cover:
        - "所有排列组合（笛卡尔积）"
        - "联动禁用/隐藏/清空"
        - "保存时字段清理逻辑"
        - "多维度优先级/继承关系"

    InteractionFlow:
      name: "交互流程验证"
      trigger: "页面包含展开/收起/Tab切换/弹窗确认/按钮状态变化"
      priority: "P1"
      min_cases: 3
      must_cover:
        - "展开/收起初始态+切换+条件触发展开"
        - "按钮状态：正常→Loading→完成→异常恢复"
        - "确认弹窗：取消路径+确认路径"
        - "表单缓存：保留+清空场景"
```

---

## Pattern 冲突解决规则

### 冲突类型

```yaml
conflict_types:
  # 冲突1: 同名 Pattern 在不同文件中定义
  name_conflict:
    example: "StateMachine 在 api-patterns 和 business-patterns 中都有"
    resolution: "优先级高的文件优先"
    rule: "LEVEL_1 > LEVEL_2 > LEVEL_3 > LEVEL_4"
    
  # 冲突2: 相同触发条件的 Pattern
  trigger_conflict:
    example: "Concurrency 在多个文件中都有，触发条件相同"
    resolution: "合并 Pattern，取并集"
    rule: "min_cases = max(all_sources)"
    
  # 冲突3: 优先级冲突
  priority_conflict:
    example: "同一用例被标记为不同优先级"
    resolution: "取最高优先级"
    rule: "P0 > P1 > P2 > P3"
```

---

### 冲突解决矩阵

```yaml
conflict_resolution:
  # 场景1: StateMachine 冲突
  state_machine_conflict:
    sources:
      - "api-test-patterns.md (min_cases: 6)"
      - "business-test-patterns.md (min_cases: 8)"
    resolution:
      action: "合并"
      min_cases: 8  # 取最大值
      priority: "P0"
      
  # 场景2: Concurrency 冲突
  concurrency_conflict:
    sources:
      - "api-test-patterns.md (min_cases: 3)"
      - "business-test-patterns.md (min_cases: 4)"
      - "risk-patterns.md (INV-002, min_cases: 2)"
    resolution:
      action: "合并"
      min_cases: 4  # 取最大值
      priority: "P0"
      risk_override: "INV-002 强制覆盖"
      
  # 场景3: DataConsistency 冲突
  data_consistency_conflict:
    sources:
      - "api-test-patterns.md (min_cases: 3)"
      - "business-test-patterns.md (min_cases: 4)"
    resolution:
      action: "合并"
      min_cases: 4  # 取最大值
      priority: "P0"
```

---

## Pattern 组合规则

### 强制组合

```yaml
mandatory_combinations:
  # 组合1: 订单创建
  order_create:
    patterns:
      - "ParameterValidation (api-patterns)"
      - "BoundaryValue (api-patterns)"
      - "BusinessRules (api-patterns)"
      - "Concurrency (api-patterns)"
      - "Idempotency (api-patterns)"
      - "DataConsistency (api-patterns)"
      - "ORD-001 (risk-patterns)"  # 订单重复创建
      - "ORD-002 (risk-patterns)"  # 订单状态不一致
      - "ORD-003 (risk-patterns)"  # 订单金额计算错误
      - "ORD-004 (risk-patterns)"  # 订单并发冲突
    min_cases: 20
    
  # 组合2: 库存扣减
  inventory_deduct:
    patterns:
      - "ParameterValidation (api-patterns)"
      - "BoundaryValue (api-patterns)"
      - "BusinessRules (api-patterns)"
      - "Concurrency (api-patterns)"
      - "DataConsistency (api-patterns)"
      - "INV-001 (risk-patterns)"  # 库存不同步
      - "INV-002 (risk-patterns)"  # 库存超卖
      - "INV-003 (risk-patterns)"  # 库存并发冲突
    min_cases: 15
    
  # 组合3: 支付
  payment:
    patterns:
      - "ParameterValidation (api-patterns)"
      - "BoundaryValue (api-patterns)"
      - "BusinessRules (api-patterns)"
      - "Authorization (api-patterns)"
      - "Idempotency (api-patterns)"
      - "DataConsistency (api-patterns)"
      - "PAY-001 (risk-patterns)"  # 重复支付
      - "PAY-002 (risk-patterns)"  # 支付金额错误
    min_cases: 15
```

---

### 高风险组合

```yaml
high_risk_combinations:
  # 组合: 并发 + 数据一致性
  concurrency_consistency:
    patterns:
      - "Concurrency (api-patterns)"
      - "DataConsistency (api-patterns)"
      - "INV-002 (risk-patterns)"  # 库存超卖
    min_cases: 5
    
  # 组合: 状态机 + 并发
  state_machine_concurrency:
    patterns:
      - "StateMachine (api-patterns)"
      - "Concurrency (api-patterns)"
      - "ORD-004 (risk-patterns)"  # 订单并发冲突
    min_cases: 3
```

---

## Pattern 查询接口

### 查询规则

```yaml
query_interface:
  # 查询1: 根据业务对象查询 Pattern
  query_by_business_object:
    input: "business_object (Order/Inventory/Payment)"
    output: "所有匹配的 Pattern"
    example:
      input: "Order"
      output:
        - "ParameterValidation"
        - "BoundaryValue"
        - "BusinessRules"
        - "StateMachine"
        - "Concurrency"
        - "ORD-001"
        - "ORD-002"
        - "ORD-003"
        - "ORD-004"
        
  # 查询2: 根据触发条件查询 Pattern
  query_by_trigger:
    input: "trigger_condition"
    output: "所有匹配的 Pattern"
    example:
      input: "并发操作"
      output:
        - "Concurrency (api-patterns)"
        - "INV-002 (risk-patterns)"
        - "INV-003 (risk-patterns)"
        - "ORD-004 (risk-patterns)"
        
  # 查询3: 根据优先级查询 Pattern
  query_by_priority:
    input: "priority (P0/P1/P2/P3)"
    output: "所有匹配的 Pattern"
    example:
      input: "P0"
      output: "所有 P0 Pattern"
```

---

## 专项测试领域 Pattern

### 按需加载规则

当用户输入包含特定关键词时，触发对应专项测试领域的 Pattern 加载。

```yaml
specialized_testing_patterns:
  description: "专项测试领域 Pattern，根据输入关键词智能匹配"
  priority: "LEVEL_2"
  apply_rule: "APPLY when trigger_keywords match"
  
  patterns:
    # 性能测试
    PerformanceTesting:
      name: "性能测试"
      source: "references/performance/performance-testing.md"
      trigger_keywords: ["性能测试", "压力测试", "负载测试", "响应时间要求", "大数据量测试", "吞吐量", "TPS", "QPS", "并发测试", "压测"]
      priority: "P0"
      min_cases: 5
      categories:
        - "大数据量测试"
        - "高并发测试"
        - "响应时间测试"
        - "内存与资源测试"
        
    # 安全测试
    SecurityTesting:
      name: "安全测试"
      source: "references/security/security-testing.md"
      trigger_keywords: ["安全测试", "SQL注入", "XSS攻击", "加密", "越权测试", "认证测试", "授权测试", "CSRF", "敏感数据保护", "安全漏洞", "渗透测试"]
      priority: "P0"
      min_cases: 5
      categories:
        - "身份认证与授权"
        - "数据加密"
        - "SQL注入防护"
        - "XSS防护"
        - "权限控制"
        - "敏感数据保护"
        
    # 财务对账测试
    ReconciliationTesting:
      name: "财务对账测试"
      source: "references/finance/reconciliation-testing.md"
      trigger_keywords: ["对账", "财务", "汇率", "手续费", "结算", "佣金", "退款对账", "平台对账", "金额计算"]
      priority: "P0"
      min_cases: 4
      categories:
        - "平台对账测试"
        - "订单金额校验"
        - "汇率转换测试"
        - "退款对账测试"
        - "手续费测试"
        
    # 商品同步测试
    ProductSyncTesting:
      name: "商品同步测试"
      source: "references/products/product-sync-testing.md"
      trigger_keywords: ["商品同步", "SKU映射", "变种", "多平台同步", "图片上传", "SKU配对", "商品发布"]
      priority: "P0"
      min_cases: 4
      categories:
        - "SKU映射测试"
        - "图片上传测试"
        - "变种处理测试"
        - "多平台商品同步"
        - "商品数据校验"
        
    # 回归测试
    RegressionTesting:
      name: "回归测试"
      source: "references/regression/regression-testing-guide.md"
      trigger_keywords: ["回归", "冒烟测试", "影响分析", "历史缺陷", "版本验证", "全量回归"]
      priority: "P1"
      min_cases: 3
      categories:
        - "回归测试用例选择"
        - "冒烟测试设计"
        - "回归测试执行流程"
        
    # 自动化测试
    AutomationTesting:
      name: "自动化测试"
      source: "references/automation/automation-testing-guide.md"
      trigger_keywords: ["自动化", "脚本转化", "数据驱动", "页面对象", "CI/CD", "Playwright", "Selenium", "自动化框架"]
      priority: "P1"
      min_cases: 3
      categories:
        - "测试用例到自动化脚本转化"
        - "自动化测试框架选择"
        - "测试数据驱动"
        
    # 测试数据生成
    DataGeneration:
      name: "测试数据生成"
      source: "references/data-generation/data-generation-guide.md"
      trigger_keywords: ["测试数据", "数据生成", "数据脱敏", "正交实验", "数据驱动", "边界数据", "异常数据"]
      priority: "P1"
      min_cases: 3
      categories:
        - "测试数据分类"
        - "测试数据生成策略"
        - "测试数据脱敏规范"
        
    # 缺陷管理
    DefectManagement:
      name: "缺陷管理"
      source: "references/defect-management/defect-management-guide.md"
      trigger_keywords: ["缺陷管理", "缺陷报告", "缺陷分级", "缺陷跟踪", "缺陷统计", "缺陷分析"]
      priority: "P2"
      min_cases: 2
      categories:
        - "缺陷分级标准"
        - "缺陷报告模板"
        - "缺陷跟踪流程"
        
    # 兼容性测试
    CompatibilityTesting:
      name: "兼容性测试"
      source: "references/compatibility/compatibility-testing.md"
      trigger_keywords: ["兼容性", "浏览器", "移动端", "分辨率", "操作系统", "浏览器兼容", "设备兼容"]
      priority: "P2"
      min_cases: 2
      categories:
        - "浏览器兼容性测试"
        - "屏幕分辨率适配测试"
        - "移动端兼容性测试"
        - "操作系统兼容性测试"
```

### 关键词匹配优先级

```yaml
keyword_matching_priority:
  rule: "多关键词匹配时，取最高优先级"
  examples:
    - input: "测试订单功能的性能和并发"
      matched: ["PerformanceTesting"]
      reason: "包含'性能'、'并发'关键词"
      
    - input: "商品同步到多平台，需要SKU映射"
      matched: ["ProductSyncTesting"]
      reason: "包含'商品同步'、'SKU映射'、'多平台'关键词"
      
    - input: "财务对账功能的安全测试"
      matched: ["ReconciliationTesting", "SecurityTesting"]
      reason: "同时匹配财务和安全关键词，两者都加载"
```

---

## 技术方案文档触发规则

### 技术方案 Pattern 加载

当检测到技术方案文档包含 API/数据库相关内容时，强制触发以下 Pattern。

```yaml
tech_design_trigger_rules:
  # 触发条件
  trigger_conditions:
    - "input/tech-design/ 目录存在文档"
    - "extracted/tech-design.json 存在 api_definitions"
    - "extracted/tech-design.json 存在 sql_definitions"
    - "extracted/tech-design.md 包含 API 关键词"

  # 强制 Pattern 组合
  mandatory_patterns:
    condition: "技术方案包含API相关内容"
    patterns:
      - level: "LEVEL_1"
        source: "risk-patterns.md"
        rule: "ALWAYS APPLY"

      - level: "LEVEL_2"
        source: "api-test-patterns.md"
        rule: "MUST APPLY when API detected"
        reason: "技术方案包含接口定义"

      - level: "LEVEL_2"
        source: "business-test-patterns.md"
        rule: "MUST APPLY"
        reason: "技术方案包含业务流程"

      - level: "LEVEL_3"
        source: "error-patterns.md"
        rule: "ALWAYS APPLY"

  # 输入分类覆写
  classification_override:
    rule: "检测到API内容时强制设为 Hybrid"
    conditions:
      - "api_definitions.count > 0"
      - "json_schemas.count > 0"
      - "sql_definitions.count > 0"
    action: "classification = 'Hybrid'"

  # SQL表结构触发
  sql_schema_triggers:
    condition: "检测到SQL表定义"
    patterns:
      - name: "DataConsistency"
        source: "api-test-patterns.md"
        min_cases: 3
        reason: "需要验证数据库操作一致性"

      - name: "SchemaValidation"
        source: "api-test-patterns.md"
        min_cases: 2
        reason: "需要验证表结构变更"

  # JSON结构触发
  json_schema_triggers:
    condition: "检测到JSON请求/响应结构"
    patterns:
      - name: "ParameterValidation"
        source: "api-test-patterns.md"
        min_cases: 5
        reason: "JSON字段需要参数校验"

      - name: "BoundaryValue"
        source: "api-test-patterns.md"
        min_cases: 4
        reason: "数值型字段需要边界值测试"
```

### API 内容检测矩阵

```yaml
api_detection_matrix:
  json_request_body:
    indicators: ["referenceNo", "trackingNo", "skuList", "boxList", "warehouse"]
    detected_patterns:
      - "ParameterValidation"
      - "BoundaryValue"
      - "DataConsistency"

  json_response_body:
    indicators: ["code", "message", "data", "requestId"]
    detected_patterns:
      - "ResponseValidation"
      - "ErrorHandling"

  sql_create_table:
    indicators: ["CREATE TABLE", "ENGINE=InnoDB"]
    detected_patterns:
      - "DataConsistency"
      - "SchemaValidation"
      - "INV-*"  # 库存相关风险模式（如果是库存表）

  http_endpoints:
    indicators: ["POST", "GET", "PUT", "DELETE", "/api/"]
    detected_patterns:
      - "Authorization"
      - "Concurrency"
      - "Idempotency"
```

### 路由决策树

```yaml
routing_decision_tree:
  start:
    question: "技术方案文档是否存在？"
    yes: "check_api_content"
    no: "use_prd_classification_only"

  check_api_content:
    question: "是否检测到API相关内容？"
    conditions:
      - "api_definitions.count > 0"
      - "json_schemas.count > 0"
      - "http_methods_detected"
    yes: "route_hybrid"
    no: "use_prd_classification"

  route_hybrid:
    action: "classification = 'Hybrid'"
    patterns:
      - "risk-patterns.md"
      - "api-test-patterns.md"
      - "business-test-patterns.md"
      - "ui-test-patterns.md"
      - "error-patterns.md"
    note: "同时加载API和业务Pattern + UI验证Pattern"

  use_prd_classification_only:
    action: "仅使用PRD分类"
    patterns:
      - "risk-patterns.md"
      - "business-test-patterns.md"  # 或 api-test-patterns.md
      - "ui-test-patterns.md"
      - "error-patterns.md"
```

---

## 注意事项

- 本文档是**Pattern 注册中心**，是 Pattern 的"唯一真相来源"
- 所有 Pattern 必须在此注册
- Pattern 冲突按优先级规则解决
- Risk Pattern 是最高优先级，**强制执行**
- Pattern 组合必须满足最小用例数量要求
- **专项测试领域 Pattern 按需加载**，仅在输入匹配关键词时触发
- **技术方案文档触发规则强制优先**：检测到API内容时，必须加载 api-test-patterns
