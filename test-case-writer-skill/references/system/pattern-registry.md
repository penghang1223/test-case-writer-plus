# Pattern 注册中心（Pattern Registry）

## 概览

本文档是测试用例生成引擎的**统一 Pattern 注册中心**，解决 Pattern 分散、重叠、冲突问题。

**核心定位**：
- 不是"Pattern 定义"
- 是"Pattern 注册表 + 冲突解决器"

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
    # 状态类
    STATE-001:
      name: "非法状态流转"
      trigger: "实体有状态/生命周期/阶段"
      priority: "P0"
      min_cases: 3

    STATE-002:
      name: "状态更新丢失（异步）"
      trigger: "实体使用异步/消息/事件更新状态"
      priority: "P0"
      min_cases: 2

    STATE-003:
      name: "状态与关联数据不一致"
      trigger: "实体与其他实体存在关联/绑定关系"
      priority: "P0"
      min_cases: 2

    # 并发类
    CONCUR-001:
      name: "并发写入数据覆盖"
      trigger: "实体支持编辑/修改操作"
      priority: "P0"
      min_cases: 2

    CONCUR-002:
      name: "读-改-写并发竞争"
      trigger: "实体存在数值型字段且支持增减"
      priority: "P0"
      min_cases: 2

    CONCUR-003:
      name: "并发创建重复实体"
      trigger: "实体有唯一性约束"
      priority: "P0"
      min_cases: 2

    # 数据类
    DATA-001:
      name: "分布式写入不一致"
      trigger: "操作涉及跨表/跨服务/跨系统写入"
      priority: "P0"
      min_cases: 2

    DATA-002:
      name: "数据精度/格式丢失"
      trigger: "处理高精度数值或格式化字符串"
      priority: "P1"
      min_cases: 1

    DATA-003:
      name: "历史数据兼容性"
      trigger: "系统存在数据模型变更"
      priority: "P1"
      min_cases: 1

    # 边界类
    BOUNDARY-001:
      name: "数值/长度边界"
      trigger: "参数有数值/长度/范围约束"
      priority: "P0"
      min_cases: 3

    BOUNDARY-002:
      name: "枚举值/集合边界"
      trigger: "参数是枚举型/选择类"
      priority: "P1"
      min_cases: 2

    # 可靠性类
    REL-001:
      name: "操作幂等性缺失"
      trigger: "写操作支持重试/重复提交"
      priority: "P0"
      min_cases: 2

    REL-002:
      name: "外部依赖异常"
      trigger: "依赖外部服务/API/第三方系统"
      priority: "P0"
      min_cases: 2

    REL-003:
      name: "资源未及时释放"
      trigger: "系统存在预占/锁定/会话机制"
      priority: "P1"
      min_cases: 1

    # 安全类
    SEC-001:
      name: "越权访问"
      trigger: "系统存在多用户/多租户/多角色"
      priority: "P0"
      min_cases: 2

    SEC-002:
      name: "敏感数据泄露"
      trigger: "系统处理敏感数据"
      priority: "P1"
      min_cases: 1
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
      trigger: "写操作接口"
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
      name: "外部集成同步"
      trigger: "业务涉及外部系统数据同步"
      priority: "P0"
      min_cases: 5

    BoundaryValue:
      name: "边界测试"
      trigger: "业务涉及数值/数量/长度约束"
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
      trigger: "接口需要登录"
      priority: "P0"
      min_cases: 2

    AuthorizationFailure:
      name: "授权失败"
      trigger: "接口需要特定权限"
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

## Pattern 冲突解决规则

### 冲突类型

```yaml
conflict_types:
  name_conflict:
    example: "StateMachine 在 api-patterns 和 business-patterns 中都有"
    resolution: "优先级高的文件优先"
    rule: "LEVEL_1 > LEVEL_2 > LEVEL_3 > LEVEL_4"

  trigger_conflict:
    example: "Concurrency 在多个文件中都有，触发条件相同"
    resolution: "合并 Pattern，取并集"
    rule: "min_cases = max(all_sources)"

  priority_conflict:
    example: "同一用例被标记为不同优先级"
    resolution: "取最高优先级"
    rule: "P0 > P1 > P2 > P3"
```

---

### 冲突解决矩阵

```yaml
conflict_resolution:
  state_machine_conflict:
    sources:
      - "api-test-patterns.md (min_cases: 6)"
      - "business-test-patterns.md (min_cases: 8)"
    resolution:
      action: "合并"
      min_cases: 8
      priority: "P0"

  concurrency_conflict:
    sources:
      - "api-test-patterns.md (min_cases: 3)"
      - "business-test-patterns.md (min_cases: 4)"
      - "risk-patterns.md (CONCUR-002, min_cases: 2)"
    resolution:
      action: "合并"
      min_cases: 4
      priority: "P0"
      risk_override: "CONCUR-002 强制覆盖"

  data_consistency_conflict:
    sources:
      - "api-test-patterns.md (min_cases: 3)"
      - "business-test-patterns.md (min_cases: 4)"
    resolution:
      action: "合并"
      min_cases: 4
      priority: "P0"
```

---

## Pattern 组合规则

### 通用组合模板

组合规则按**操作语义**匹配，而非按具体业务对象匹配。

```yaml
generic_combination_templates:
  # 模板1: 创建类操作
  create_operation:
    trigger: "操作名称包含：创建/新建/提交/生成/注册/添加"
    patterns:
      - "ParameterValidation (api-patterns)"
      - "BoundaryValue (api-patterns)"
      - "BusinessRules (api-patterns)"
      - "CONCUR-003 (risk-patterns)"     # 并发创建重复
      - "REL-001 (risk-patterns)"        # 幂等性
      - "DataConsistency (api-patterns)" # 数据一致性
    min_cases: 15

  # 模板2: 修改类操作
  update_operation:
    trigger: "操作名称包含：编辑/修改/更新/变更/调整"
    patterns:
      - "ParameterValidation (api-patterns)"
      - "STATE-001 (risk-patterns)"      # 非法状态流转
      - "CONCUR-001 (risk-patterns)"     # 并发写入覆盖
      - "DataConsistency (api-patterns)"
    min_cases: 10

  # 模板3: 数值增减类操作
  numeric_adjustment_operation:
    trigger: "操作涉及数值型字段增减（余额/配额/计数器/积分等）"
    patterns:
      - "CONCUR-002 (risk-patterns)"     # 读-改-写并发
      - "BOUNDARY-001 (risk-patterns)"   # 数值边界
      - "DATA-002 (risk-patterns)"       # 数据精度
      - "DataConsistency (api-patterns)"
    min_cases: 10

  # 模板4: 跨系统/分布式操作
  distributed_operation:
    trigger: "操作涉及跨系统/跨服务/跨表写入"
    patterns:
      - "DATA-001 (risk-patterns)"       # 分布式写入不一致
      - "REL-002 (risk-patterns)"        # 外部依赖异常
      - "IntegrationSync (business-patterns)"
      - "DataConsistency (api-patterns)"
    min_cases: 10

  # 模板5: 状态流转类操作
  state_transition_operation:
    trigger: "操作涉及状态变更/审批/生效/失效"
    patterns:
      - "STATE-001 (risk-patterns)"      # 非法状态流转
      - "StateMachine (api-patterns)"
      - "StateMachine (business-patterns)"
    min_cases: 10

  # 模板6: 查询类操作
  query_operation:
    trigger: "操作名称包含：查询/搜索/列表/详情/获取"
    patterns:
      - "ParameterValidation (api-patterns)"
      - "Authorization (api-patterns)"
      - "SEC-001 (risk-patterns)"        # 越权访问
    min_cases: 6
```

---

### 高风险组合

```yaml
high_risk_combinations:
  concurrency_consistency:
    trigger: "并发 + 数据写入"
    patterns:
      - "Concurrency (api-patterns)"
      - "DataConsistency (api-patterns)"
      - "CONCUR-002 (risk-patterns)"
    min_cases: 5

  state_machine_concurrency:
    trigger: "状态流转 + 并发操作"
    patterns:
      - "StateMachine (api-patterns)"
      - "Concurrency (api-patterns)"
      - "CONCUR-001 (risk-patterns)"
    min_cases: 3
```

---

## Pattern 查询接口

### 查询规则

```yaml
query_interface:
  # 查询1: 根据实体特征查询 Pattern
  query_by_entity_features:
    input: "实体特征描述"
    output: "所有匹配的 Pattern"
    example:
      input: "实体有状态流转，涉及数值计算，多用户可编辑"
      output:
        - "STATE-001 (非法状态流转)"
        - "CONCUR-001 (并发写入覆盖)"
        - "CONCUR-002 (读-改-写并发)"
        - "BOUNDARY-001 (数值边界)"
        - "DATA-002 (数据精度)"

  # 查询2: 根据触发条件查询 Pattern
  query_by_trigger:
    input: "trigger_condition"
    output: "所有匹配的 Pattern"
    example:
      input: "并发操作"
      output:
        - "Concurrency (api-patterns)"
        - "CONCUR-001 (risk-patterns)"
        - "CONCUR-002 (risk-patterns)"
        - "CONCUR-003 (risk-patterns)"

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
      trigger_keywords: ["性能", "并发", "大数据量", "响应时间", "压力测试", "负载测试", "吞吐量", "TPS", "QPS"]
      priority: "P0"
      min_cases: 5

    # 安全测试
    SecurityTesting:
      name: "安全测试"
      source: "references/security/security-testing.md"
      trigger_keywords: ["安全", "SQL注入", "XSS", "权限", "加密", "越权", "认证", "授权", "CSRF", "敏感数据"]
      priority: "P0"
      min_cases: 5

    # 回归测试
    RegressionTesting:
      name: "回归测试"
      source: "references/regression/regression-testing-guide.md"
      trigger_keywords: ["回归", "冒烟测试", "影响分析", "历史缺陷", "版本验证", "全量回归"]
      priority: "P1"
      min_cases: 3

    # 自动化测试
    AutomationTesting:
      name: "自动化测试"
      source: "references/automation/automation-testing-guide.md"
      trigger_keywords: ["自动化", "脚本转化", "数据驱动", "页面对象", "CI/CD"]
      priority: "P1"
      min_cases: 3

    # 测试数据生成
    DataGeneration:
      name: "测试数据生成"
      source: "references/data-generation/data-generation-guide.md"
      trigger_keywords: ["测试数据", "数据生成", "数据脱敏", "正交实验", "边界数据", "异常数据"]
      priority: "P1"
      min_cases: 3

    # 缺陷管理
    DefectManagement:
      name: "缺陷管理"
      source: "references/defect-management/defect-management-guide.md"
      trigger_keywords: ["缺陷管理", "缺陷报告", "缺陷分级", "缺陷跟踪"]
      priority: "P2"
      min_cases: 2

    # 兼容性测试
    CompatibilityTesting:
      name: "兼容性测试"
      source: "references/compatibility/compatibility-testing.md"
      trigger_keywords: ["兼容性", "浏览器", "移动端", "分辨率", "操作系统", "设备兼容"]
      priority: "P2"
      min_cases: 2
```

### 关键词匹配优先级

```yaml
keyword_matching_priority:
  rule: "多关键词匹配时，取最高优先级"
  examples:
    - input: "测试某功能的性能和并发"
      matched: ["PerformanceTesting"]

    - input: "财务对账功能的安全测试"
      matched: ["SecurityTesting"]
```

---

## 技术方案文档触发规则

### 技术方案 Pattern 加载

当检测到技术方案文档包含 API/数据库相关内容时，强制触发以下 Pattern。

```yaml
tech_design_trigger_rules:
  trigger_conditions:
    - "input/tech-design/ 目录存在文档"
    - "extracted/tech-design.json 存在 api_definitions"
    - "extracted/tech-design.json 存在 sql_definitions"

  mandatory_patterns:
    condition: "技术方案包含API相关内容"
    patterns:
      - level: "LEVEL_1"
        source: "risk-patterns.md"
        rule: "ALWAYS APPLY"

      - level: "LEVEL_2"
        source: "api-test-patterns.md"
        rule: "MUST APPLY when API detected"

      - level: "LEVEL_2"
        source: "business-test-patterns.md"
        rule: "MUST APPLY"

      - level: "LEVEL_3"
        source: "error-patterns.md"
        rule: "ALWAYS APPLY"

  classification_override:
    rule: "检测到API内容时强制设为 Hybrid"
    conditions:
      - "api_definitions.count > 0"
      - "json_schemas.count > 0"
      - "sql_definitions.count > 0"
    action: "classification = 'Hybrid'"

  sql_schema_triggers:
    condition: "检测到SQL表定义"
    patterns:
      - name: "DataConsistency"
        source: "api-test-patterns.md"
        min_cases: 3

      - name: "SchemaValidation"
        source: "api-test-patterns.md"
        min_cases: 2

  json_schema_triggers:
    condition: "检测到JSON请求/响应结构"
    patterns:
      - name: "ParameterValidation"
        source: "api-test-patterns.md"
        min_cases: 5

      - name: "BoundaryValue"
        source: "api-test-patterns.md"
        min_cases: 4
```

### API 内容检测矩阵

```yaml
api_detection_matrix:
  json_request_body:
    indicators: ["id", "name", "status", "type", "list", "data"]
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
      - "error-patterns.md"

  use_prd_classification_only:
    action: "仅使用PRD分类"
    patterns:
      - "risk-patterns.md"
      - "business-test-patterns.md"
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
