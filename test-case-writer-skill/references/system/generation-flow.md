# 用例生成流程（Step 6-12）

> 本文件是 [execution-engine.md](execution-engine.md) 的子文档，涵盖从 Pattern 路由到覆盖验证的完整用例生成阶段。

- 上一阶段：[图片分析闸门（Step 4-5）](image-gate-flow.md)
- 下一阶段：[输出格式化（Step 13）](output-version-flow.md)

---

## Step 6: 技术方案分析（强制）

### 目的
解决 **PRD JSON 提取不完整导致 API 内容丢失** 的问题。强制分析技术方案文档，检测 API 相关内容。

### 触发条件
```yaml
tech_design_analysis:
  condition: "input/tech-design/ 目录存在 .docx/.md 文件"
  mandatory: true
  blocking: true  # 如存在但未分析，阻塞流程
```

### 分析流程
```yaml
analysis_steps:
  step_1_detect:
    action: "检测技术方案文档存在性"
    check_paths:
      - "extracted/tech-design.md"
      - "extracted/tech-design.json"
      - "input/tech-design/*.docx"
      - "input/tech-design/*.md"

  step_2_extract:
    action: "如未提取，调用增强提取脚本"
    command: |
      python scripts/extractors/docx.py \
        "input/tech-design/技术方案.docx" \
        "extracted/" \
        --mode=tech-design

  step_3_api_detection:
    action: "检测API相关内容"
    detection_rules:
      json_code_blocks:
        indicators: ["\"referenceNo\"", "\"trackingNo\"", "\"skuList\"", "\"boxList\""]
        type: "API_REQUEST/RESPONSE"

      sql_definitions:
        indicators: ["CREATE TABLE", "ENGINE=InnoDB"]
        type: "DATABASE_SCHEMA"

      api_interfaces:
        indicators: ["接口", "API", "POST", "GET", "请求", "响应"]
        type: "API_INTERFACE"

      http_methods:
        patterns: ["POST\\s+/\\w+", "GET\\s+/\\w+", "PUT\\s+/\\w+"]
        type: "HTTP_ENDPOINT"

  step_4_classification_override:
    action: "根据检测结果覆写分类"
    override_rules: |
      IF tech_design.api_definitions.count > 0:
        classification = "Hybrid"  # 强制设为混合类型
        has_api_content = true

      IF tech_design.sql_definitions.count > 0:
        has_database_schema = true

      IF tech_design.code_blocks.count > 0:
        has_structured_data = true

  step_5_merge_inputs:
    action: "合并 PRD + 技术方案输入"
    merge_strategy: |
      primary_input = merged(prd.json, tech-design.json)
      api_definitions = tech-design.api_definitions
      sql_definitions = tech-design.sql_definitions
      business_rules = prd.business_rules + tech-design.business_rules
```

### API 内容检测清单
```yaml
api_detection_checklist:
  json_structures:
    - "请求JSON结构体（含字段名、类型）"
    - "响应JSON结构体"
    - "嵌套对象（如 skuList, boxList）"

  sql_tables:
    - "CREATE TABLE 语句"
    - "字段定义（名称、类型、约束）"
    - "索引定义"

  interface_tables:
    - "接口名称列表"
    - "HTTP方法"
    - "接口路径/URL"
    - "功能描述"
```

### 检测输出
```yaml
output:
  tech_design_analysis_report:
    document_found: true/false
    extraction_success: true/false
    api_content_detected: true/false
    detected_apis: [{name, method, path, description}]
    detected_sql_tables: [{table_name, columns}]
    detected_json_schemas: [{source, structure}]
    classification_override: "Business|API|Hybrid"
```

---

## Step 7: Pattern路由

### 核心原则
**必须通过 pattern-registry.md 获取路由规则**，禁止直接读取 Pattern 文件。

### 路由流程
```yaml
pattern_router:
  step_1: "加载 pattern-registry.md"
  step_2: "根据 classification 确定加载顺序"
  
  loading_order:
    api_classification:
      - level_1: "risk-patterns.md (ALWAYS APPLY)"
      - level_2: "api-test-patterns.md"
      - level_3: "error-patterns.md"
      
    business_classification:
      - level_1: "risk-patterns.md (ALWAYS APPLY)"
      - level_2: "business-test-patterns.md"
      - level_3: "error-patterns.md"
      
    hybrid_classification:
      - level_1: "risk-patterns.md"
      - level_2: "api-test-patterns.md, business-test-patterns.md"
      - level_3: "error-patterns.md"

### 知识库上下文增强路由

```yaml
knowledge_enhanced_routing:
  trigger: "Step 6 注入的 knowledge_context"

  risk_level_boost:
    rule: "知识库中标记为 P0 的实体 → 强制加载更多 Risk Pattern"
    example: "Inventory.risk_level = P0 → 自动触发 ConcurrentOperation + BoundaryTesting"

  related_entity_cascade:
    rule: "关联实体涉及跨实体操作时 → 加载关联实体的 Pattern"
    example: "Order + Inventory（编辑配对）→ 同时加载 ORD-* 和 INV-* Pattern"

  api_module_matching:
    rule: "识别到 API 路径后 → 匹配知识库中的 API 模块"
    example: "/api/order/* → 加载 order_module 的接口模式 → 推断参数结构"
```

### 冲突解决
```yaml
conflict_resolution:
  rules:
    - "同名冲突：优先级高的文件优先（LEVEL_1 > LEVEL_2 > LEVEL_3）"
    - "触发条件冲突：合并 Pattern，取并集"
    - "优先级冲突：取最高优先级（P0 > P1 > P2 > P3）"
    - "min_cases 冲突：取最大值"
```

---

## Step 8: 风险叠加

### 职责声明
风险叠加是**强制层**，必须在已有 Pattern 基础上叠加风险场景。

### 智能匹配规则
```yaml
risk_overlay:
  priority_rule: "risk-patterns.md ALWAYS APPLY"
  
  intelligent_matching:
    step_1: "从 [Step 5](image-gate-flow.md) 提取所有业务对象"
    step_2: "遍历每个业务对象，查找 pattern-registry.md 中匹配的 Risk Pattern"
    step_3: "为每个匹配的 Risk Pattern 生成至少 2 条风险驱动用例"
    step_4: "风险用例标记为 P0 优先级"
```

### 知识库缺陷模式驱动（新增）

```yaml
knowledge_defect_driven:
  source: "execution_context.knowledge.defect_patterns"
  trigger: "Step 8 风险叠加"

  rc_matching:
    action: "根据当前业务实体匹配适用的 Root Cause"
    input: "knowledge_context.entities.{entity}.risk_level + related_entities"
    output: "applicable_rc_list"

  example_order:
    entity: "Order"
    applicable_rc: ["RC-001", "RC-006", "RC-008"]
    generated_cases:
      RC-001: "边界值 → 订单字段最大长度、最大数量"
      RC-006: "状态流转 → 二次编辑、非法状态转换"
      RC-008: "并发幂等 → 重复提交编辑、并发修改同一订单"

  example_inventory:
    entity: "Inventory"
    applicable_rc: ["RC-001", "RC-003", "RC-008"]
    generated_cases:
      RC-001: "边界值 → 库存数量为0、最大库存"
      RC-003: "第三方依赖 → 三方仓同步超时、失败"
      RC-008: "并发幂等 → 并发扣减、重复扣减"

  enforcement:
    rule: "每个 applicable_rc 至少生成对应 min_cases 数量的用例"
    min_cases:
      RC-001: 3  # 边界值
      RC-002: 3  # 空指针
      RC-003: 3  # 第三方依赖
      RC-008: 4  # 并发幂等
```

### 业务对象 → Risk Pattern 映射
```yaml
business_object_mapping:
  inventory:
    condition: "business_object = Inventory"
    patterns: [INV-001, INV-002, INV-003, INV-004]
    min_cases: 8
    
  order:
    condition: "business_object = Order"
    patterns: [ORD-001, ORD-002, ORD-003, ORD-004]
    min_cases: 8
    
  payment:
    condition: "business_object = Payment"
    patterns: [PAY-001, PAY-002]
    min_cases: 4
```

### 歧义收集（非阻塞，随用例输出）

在风险叠加和扩展生成过程中，同步收集歧义项、待确认项、AI 不理解或有疑虑的内容，不阻塞流程。

```yaml
ambiguity_collection:
  trigger: "Step 8 风险叠加 + Step 9 扩展生成全过程"
  source: "分析 PRD/技术方案/图片/知识层时发现的歧义、待确认、AI不理解项"
  collection_points:
    - "PRD 中'等''可能''视情况''适当'等模糊表述"
    - "未定义的计算公式/字段类型/精度/单位"
    - "未说明的异常处理路径或错误码"
    - "未明确的权限/角色/平台边界"
    - "状态流转缺失的条件说明或转换规则"
    - "技术方案与 PRD 描述不一致处"
    - "跨系统交互的超时/重试策略不明确"
    - "AI 无法理解的业务术语、行业概念、缩写（需人工解释）"
    - "AI 认为可能理解有误的逻辑判断（需人工确认是否正确）"
    - "PRD 描述不完整，AI 做了合理假设的部分（需人工验证假设是否正确）"
  output: "extracted/ambiguities.json"
  format:
    - type: "ambiguity（歧义）/ not_understood（不理解）/ needs_confirmation（需确认）"
    - severity: "blocking / non-blocking"
    - location: "文档位置/章节"
    - description: "歧义描述 / AI 不理解的内容 / AI 的理解（待确认）"
    - impact: "影响范围"
    - suggestion: "建议确认方式"
  blocking: false  # 不阻塞后续流程
```

---

## Step 9: 扩展生成

### 扩展维度
```yaml
expansion_dimensions:
  parameter_expansion:
    - "类型变异（string→int, int→array）"
    - "格式变异（email, phone, url）"
    - "长度变异（min, max, overflow）"

  boundary_expansion:
    - "数值边界（min-1, min, max, max+1）"
    - "字符串边界（空, min, max, overflow）"
    - "数组边界（空, min, max, overflow）"

  risk_expansion:
    - "并发场景（并发创建/修改/扣减）"
    - "状态机（合法/非法/回滚转换）"
    - "数据一致性（跨表/跨系统）"

  ui_expansion:
    - "UI组件验证：PRD/图片中的每个按钮、标签、字段、图标 → 至少1条UI验证用例"
    - "组合矩阵：PRD中的配置选项（N选1/开关/下拉）且选项间有联动 → 生成所有排列组合"
    - "交互流程：PRD中的展开/收起/弹窗确认/按钮状态变化 → 至少1条交互流程用例"
    - "空态兜底：列表无数据/未配置/搜索无结果 → 至少1条兜底用例"
    note: "ui_expansion 是附加层，在 parameter/boundary/risk 之后追加，详见 ui-test-patterns.md"
```

### 知识库上下文驱动生成（新增）

```yaml
knowledge_driven_generation:
  source: "execution_context.knowledge"
  trigger: "Step 9 扩展生成"

  field_based_expansion:
    action: "使用知识库中的字段定义生成边界值用例"
    input: "knowledge.entities.{entity}.fields"
    output: "边界值测试用例"
    example:
      field: "availableQty (integer, >=0)"
      generated:
        - "值为 0 → 边界值测试"
        - "值为 -1 → 非法值测试"
        - "值为 null → 空值测试"

  state_machine_expansion:
    action: "使用知识库中的状态机生成状态流转用例"
    input: "knowledge.entities.{entity}.state_machine"
    output: "状态机测试用例"
    example:
      entity: "Order"
      states: ["pending", "invoice_pending", "shipped", "completed"]
      generated:
        - "正常流: pending → invoice_pending → shipped → completed"
        - "非法转换: shipped → pending（应拦截）"
        - "重复状态: pending → pending（幂等）"

  rule_based_expansion:
    action: "使用知识库中的业务规则生成规则验证用例"
    input: "knowledge.entities.{entity}.rules"
    output: "规则验证用例"
    example:
      rule: "ORDER-EDIT-001: 开票后禁止编辑"
      generated:
        - "已开票订单编辑 → 应拦截"
        - "未开票订单编辑 → 应允许"

  api_pattern_expansion:
    action: "使用知识库中的 API 模式生成接口测试用例"
    input: "knowledge.api_patterns.{module}"
    output: "接口测试用例"
    example:
      api: "/api/order/detail (GET)"
      generated:
        - "正常请求 → 返回订单详情"
        - "orderId 为空 → 参数校验"
        - "orderId 不存在 → 404"
        - "无权限订单 → 403"

  ambiguity_from_generation:
    rule: "生成用例时发现 PRD 未覆盖的场景 → 追加到 ambiguities.json"
    append_to: "extracted/ambiguities.json"
    trigger: "用例生成中发现需要人工确认但 PRD 未定义的场景"
```

### 预算检查
```yaml
budget_check:
  quick_mode: "优先交付核心功能与高风险场景"
  standard_mode: "覆盖全部明确适用的业务规则与主要异常"
  deep_mode: "结合需求补齐高风险组合和专项场景"

  on_overflow: "不删减，按需继续生成"
```

---

## Step 10: 去重规范

### 去重规则
```yaml
dedup_rules:
  source: "references/quality/deduplicate-guide.md"
  
  criteria:
    - "验证点相似度 >= 80%"
    - "仅参数不同，逻辑相同"
    - "断言逻辑完全一致"
    
  strategy:
    - "优先保留 P0 用例"
    - "优先保留覆盖更高维度的用例"
    - "优先保留更复杂组合的用例"
```

### 规范化规则
```yaml
normalize_rules:
  source: "references/quality/normalize-guide.md"
  
  content:
    - "命名规范：TC-[模块]-[序号]-P[优先级]"
    - "标题规范：功能_条件_预期结果"
    - "术语规范：统一操作动词"
    - "格式规范：符合 output-schema.md"
```

---

## Step 11: 优先级判定

### P0 强制判定规则
```yaml
p0_rules:
  - "涉及资金（支付/退款/金额）"
  - "涉及库存（扣减/预占/回滚）"
  - "涉及状态流转（订单/物流/支付状态）"
  - "涉及不可逆操作（删除/清空）"
  - "涉及权限控制（登录/鉴权/越权）"
  - "涉及并发（并发创建/修改/扣减）"
  - "涉及数据一致性（跨表/跨系统）"
```

### 优先级分布参考

分布只告警。优先级以风险和影响为准。
```yaml
distribution:
  quick:
    P0: "≤ 45%"
    P1: "≥ 30%"
    P2: "≥ 15%"
    P3: "≥ 0%"
    
  standard:
    P0: "25% ~ 40%"
    P1: "30% ~ 45%"
    P2: "15% ~ 30%"
    P3: "5% ~ 15%"
    
  deep:
    P0: "20% ~ 30%"
    P1: "25% ~ 35%"
    P2: "20% ~ 30%"
    P3: "15% ~ 25%"
```

---

## Step 12: 覆盖验证（6项强制校验）

### 校验 1：优先级分布检查
```yaml
priority_check:
  rule: "统计 P0/P1/P2/P3 占比"
  on_fail: |
    若 P0 超限：按 边界场景 → UI展示 → 低频异常 → 极端场景 顺序降级
    若 P0 不足：检查是否遗漏核心正向流程或关键异常
```

### 校验 2：风险覆盖检查
```yaml
risk_coverage_check:
  rule: "识别输入中的业务对象，确认对应 Risk Pattern 已触发"
  mandatory:
    - "业务对象 = Inventory → 至少触发 INV-001/INV-002/INV-003 中 2 个"
    - "业务对象 = Order → 至少触发 ORD-001/ORD-002/ORD-003 中 2 个"
    - "业务对象 = Payment → 至少触发 PAY-001/PAY-002 中 1 个"
    - "涉及并发操作 → 必须有 ≥ 2 条并发用例"
    - "涉及数据写入 → 必须有 ≥ 1 条数据一致性用例"
  on_fail: "补充缺失的风险用例后再输出"
```

### 校验 3：参数覆盖检查
```yaml
parameter_coverage_check:
  rule: "每个有数值/枚举/长度约束的参数必须覆盖"
  mandatory:
    - "边界值：min, max, min-1, max+1（数值型参数）"
    - "枚举值：所有合法值 + 1 个非法值（枚举型参数）"
    - "必填：参数缺失场景"
  on_fail: "补充参数用例后再输出"
```

### 校验 4：结构化断言检查
```yaml
structured_assertion_check:
  rule: "P0/P1 用例必须包含结构化断言"
  required: "每条 P0/P1 用例的预期结果中至少包含 1 条 type+query+expected 结构的断言"
  assertion_types: ["SQL", "Response", "State", "DB"]
  on_fail: "将自然语言预期转换为结构化断言后再输出"
```

### 校验 5：图片分析覆盖检查【新增】
```yaml
image_analysis_coverage_check:
  rule: "提取到的每张图片必须被至少1条测试用例引用"
  input: "extracted/image-usage-report.md（Step 9生成）"
  mandatory:
    - "未引用图片数 = 0（所有图片分析都被用例使用）"
    - "PRD图片 → 至少生成UI验证/功能测试用例"
    - "技术方案图片 → 至少生成API/数据一致性用例"
    - "流程图图片 → 至少生成业务流程/异常分支用例"
  check_method:
    - "读取 image-usage-report.md 的引用状态列"
    - "统计未引用图片数"
    - "验证来源匹配：PRD图片被功能/UI用例引用，技术方案图片被API/DB用例引用"
  output: "coverage_report 中追加图片覆盖章节"
  on_fail:
    step_1: "列出所有未引用的图片及其分析内容"
    step_2: "返回 Step 9 补充对应测试用例"
    step_3: "更新 image-usage-report.md 引用关系"
    max_loops: 3
```

### 校验 6：UI 元素覆盖检查【新增】
```yaml
ui_element_coverage_check:
  rule: "PRD/图片中出现的每个UI元素必须有对应用例"
  input: "extracted/prd.md + extracted/images-content.md"
  mandatory:
    - "PRD文字描述的每个按钮/标签/字段 → 至少1条UI验证用例"
    - "PRD描述的每个筛选条件 → 至少1条筛选验证用例"
    - "PRD描述的配置选项组合 → 覆盖所有排列组合"
    - "PRD描述的展开/收起/弹窗/按钮状态变化 → 至少1条交互流程用例"
    - "PRD描述的空态/未配置态 → 至少1条兜底用例"
  check_method:
    - "从PRD提取所有UI组件清单"
    - "逐一比对测试用例，确认每个UI组件都有至少1条验证用例"
    - "提取配置选项组合，验证组合矩阵全覆盖"
  output: "coverage_report 中追加UI覆盖章节"
  on_fail:
    step_1: "列出所有未覆盖的UI组件及其PRD位置"
    step_2: "返回 Step 9 补充对应UI验证用例"
    step_3: "更新 coverage_report"
    max_loops: 3
```

### 不达标处理
```yaml
fallback_rules:
  on_validation_failed:
    step_1: "识别缺失项，记录哪些验证项未通过"
    step_2: "返回 Step 9 扩展引擎补充缺失用例"
    step_3: "最多循环 3 次，超过则报告警告并继续"
```

---
