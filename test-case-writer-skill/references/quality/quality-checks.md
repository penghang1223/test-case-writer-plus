# 质量校验规则（Quality Checks）

## 概览

本文档定义测试用例生成后的 **6 项强制质量校验**。所有校验在输出前必须执行，任一校验失败必须调整。

---

## 校验 1：优先级分布检查

```yaml
priority_check:
  rule: "统计 P0/P1/P2/P3 占比"
  
  targets_by_mode:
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
      
  on_fail: |
    若 P0 超限：按 边界场景 → UI展示 → 低频异常 → 极端场景 顺序降级
    若 P0 不足：检查是否遗漏核心正向流程或关键异常
```

---

## 校验 2：风险覆盖检查

```yaml
risk_coverage_check:
  rule: "识别输入中的业务对象，确认对应 Risk Pattern 已触发"
  
  mandatory_patterns:
    - "业务对象 = Inventory → 至少触发 INV-001/INV-002/INV-003 中 2 个"
    - "业务对象 = Order → 至少触发 ORD-001/ORD-002/ORD-003 中 2 个"
    - "业务对象 = Payment → 至少触发 PAY-001/PAY-002 中 1 个"
    - "业务对象 = PurchaseOrder → 至少触发 PO-001/PO-002 中 1 个"
    - "涉及并发操作 → 必须有 ≥ 2 条并发用例"
    - "涉及数据写入 → 必须有 ≥ 1 条数据一致性用例"
    
  on_fail: "补充缺失的风险用例后再输出"
```

---

## 校验 3：参数覆盖检查

```yaml
parameter_coverage_check:
  rule: "每个有数值/枚举/长度约束的参数必须覆盖"
  
  mandatory:
    - "边界值：min, max, min-1, max+1（数值型参数）"
    - "枚举值：所有合法值 + 1 个非法值（枚举型参数）"
    - "精度：小数位支持精度验证（金额/数量参数）"
    - "必填：参数缺失场景"
    
  on_fail: "补充参数用例后再输出"
```

---

## 校验 4：结构化断言检查

```yaml
structured_assertion_check:
  rule: "P0/P1 用例必须包含结构化断言"
  
  required: "每条 P0/P1 用例的预期结果中至少包含 1 条 type+query+expected 结构的断言"
  
  assertion_types: 
    - "SQL: 数据库状态验证"
    - "Response: 接口响应验证"
    - "State: 业务状态验证"
    - "DB: 数据一致性验证"
    
  example:
    type: "SQL"
    query: "SELECT status FROM t_order WHERE id = {orderId}"
    expected: "status = 'CONFIRMED'"
    
  on_fail: "将自然语言预期转换为结构化断言后再输出"
```

---

## 校验 5：图片分析覆盖检查

```yaml
image_analysis_coverage_check:
  rule: "提取到的每张图片必须被至少1条测试用例引用"
  input: "extracted/images-content.md（Step 4 生成）"
  mandatory:
    - "未引用图片数 = 0（所有图片分析都被用例使用）"
    - "PRD图片 → 至少生成UI验证/功能测试用例"
    - "技术方案图片 → 至少生成API/数据一致性用例"
    - "流程图图片 → 至少生成业务流程/异常分支用例"
  check_method:
    - "读取 images-content.md 的分析结果"
    - "统计未引用图片数"
    - "验证来源匹配：PRD图片被功能/UI用例引用，技术方案图片被API/DB用例引用"
  output: "coverage_report 中追加图片覆盖章节"
  on_fail:
    step_1: "列出所有未引用的图片及其分析内容"
    step_2: "返回 Step 9 补充对应测试用例"
    step_3: "更新 images-content.md 引用关系"
    max_loops: 3
```

---

## 校验 6：UI 元素覆盖检查

```yaml
ui_element_coverage_check:
  rule: "PRD/图片中出现的每个UI元素必须有对应用例"
  input: "extracted/prd.md + extracted/images-content.md"
  mandatory:
    - "PRD文字描述的每个按钮/标签/字段 → 至少1条UI验证用例"
    - "PRD描述的每个筛选条件 → 至少1条筛选验证用例"
    - "PRD描述的每个配置选项组合 → 覆盖所有排列组合"
    - "PRD描述的展开/收起/弹窗/按钮状态变化 → 至少1条交互流程用例"
    - "PRD描述的空态/未配置态 → 至少1条兜底用例"
  check_method:
    - "从PRD提取所有UI组件清单（按钮、字段、标签、图标、筛选条件、配置选项）"
    - "逐一比对测试用例，确认每个UI组件都有至少1条验证用例"
    - "提取PRD中的配置选项（如库存下限类型×库存上限类型），验证组合矩阵全覆盖"
    - "提取PRD中的交互描述（展开收起、弹窗确认），验证交互流程用例存在"
  output: "coverage_report 中追加UI覆盖章节"
  on_fail:
    step_1: "列出所有未覆盖的UI组件及其PRD位置"
    step_2: "返回 Step 9 补充对应UI验证用例"
    step_3: "更新 coverage_report"
    max_loops: 3
```

---

## 质量校验执行流程

```yaml
execution_flow:
  step_1: "统计 P0/P1/P2/P3 数量，计算占比"
  step_2: "对比各模式目标范围，标记超限/不足"
  step_3: "检查业务对象对应 Risk Pattern 覆盖"
  step_4: "检查参数覆盖完整性"
  step_5: "检查 P0/P1 用例断言结构"
  step_6: "检查图片分析覆盖完整性"
  step_7: "检查UI元素覆盖完整性（按钮/标签/字段/组合矩阵/交互流程）"
  step_8: "生成质量校验报告"
  
  on_check_fail:
    action: "返回执行引擎补充用例"
    max_retry: 3
```

---

## 质量校验报告格式

```yaml
quality_report:
  status: "PASS | FAIL"
  
  priority_check:
    status: "PASS | FAIL"
    distribution:
      P0: "X% (目标: Y%-Z%)"
      P1: "X% (目标: Y%-Z%)"
      P2: "X% (目标: Y%-Z%)"
      P3: "X% (目标: Y%-Z%)"
    issues: []
    
  risk_check:
    status: "PASS | FAIL"
    covered_patterns: []
    missing_patterns: []
    
  parameter_check:
    status: "PASS | FAIL"
    covered_params: []
    missing_params: []
    
  assertion_check:
    status: "PASS | FAIL"
    cases_without_assertion: []

  image_check:
    status: "PASS | FAIL"
    total_images: 0
    referenced_images: 0
    unreferenced_images: []

  ui_check:
    status: "PASS | FAIL"
    total_ui_elements: 0
    covered_elements: 0
    uncovered_elements: []
    uncovered_combinations: []
    uncovered_interactions: []
```

---

## 注意事项

- 本文档是**强制执行的校验规则**，不是建议
- 所有 6 项校验必须在输出前执行
- 任一校验失败必须调整用例集
- 质量校验由 execution-engine.md Step 12 调用
