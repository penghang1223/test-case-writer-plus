# 质量校验规则（Quality Checks）

## 概览

本文档定义测试用例生成后的 **5 项强制质量校验**。所有校验在输出前必须执行，任一校验失败必须调整。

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
  rule: "识别输入中的实体特征，确认对应 Risk Pattern 已触发"

  # 根据实体特征自动匹配风险模式
  mandatory_by_feature:
    # 有状态流转的实体
    stateful_entity:
      detected_by: "状态/阶段/生命周期/审批/生效/失效/激活"
      required_patterns: ["STATE-001", "STATE-003"]
      min_cases_each: 2

    # 有数值型字段的实体
    numeric_entity:
      detected_by: "金额/数量/余额/配额/计数器/限额/精度"
      required_patterns: ["BOUNDARY-001", "CONCUR-002"]
      min_cases_each: 2

    # 有唯一性约束的实体
    unique_entity:
      detected_by: "唯一/不重复/编号/编码/主键"
      required_patterns: ["CONCUR-003", "REL-001"]
      min_cases_each: 2

    # 涉及外部调用的操作
    external_call_operation:
      detected_by: "第三方/外部/API/集成/对接/同步"
      required_patterns: ["REL-002", "DATA-001"]
      min_cases_each: 2

    # 多用户/多租户系统
    multi_tenant_system:
      detected_by: "权限/角色/租户/账号/组织/部门"
      required_patterns: ["SEC-001"]
      min_cases_each: 2

    # 通用强制规则
    concurrency_detected:
      detected_by: "同时/并发/多人操作"
      min_concurrency_cases: 2

    data_write_detected:
      detected_by: "写入/保存/创建/更新/删除/同步"
      min_consistency_cases: 1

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
    - "必填：参数缺失场景"
    - "类型：错误类型值场景"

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
    query: "SELECT status FROM {table_name} WHERE id = {entityId}"
    expected: "status = '{expected_state}'"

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

## 质量校验执行流程

```yaml
execution_flow:
  step_1: "统计 P0/P1/P2/P3 数量，计算占比"
  step_2: "识别实体特征，匹配风险模式覆盖"
  step_3: "检查参数覆盖完整性"
  step_4: "检查 P0/P1 用例断言结构"
  step_5: "检查图片分析覆盖完整性"
  step_6: "生成质量校验报告"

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
    detected_entity_features: []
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
```

---

## 注意事项

- 本文档是**强制执行的校验规则**，不是建议
- 所有 5 项校验必须在输出前执行
- 任一校验失败必须调整用例集
- 质量校验由 execution-engine.md Step 12 调用
