# 质量校验规则（Quality Checks）

## 概览

本文档定义测试用例生成后的 **4 项强制质量校验**。所有校验在输出前必须执行，任一校验失败必须调整。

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

## 质量校验执行流程

```yaml
execution_flow:
  step_1: "统计 P0/P1/P2/P3 数量，计算占比"
  step_2: "对比各模式目标范围，标记超限/不足"
  step_3: "检查业务对象对应 Risk Pattern 覆盖"
  step_4: "检查参数覆盖完整性"
  step_5: "检查 P0/P1 用例断言结构"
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
    covered_patterns: []
    missing_patterns: []
    
  parameter_check:
    status: "PASS | FAIL"
    covered_params: []
    missing_params: []
    
  assertion_check:
    status: "PASS | FAIL"
    cases_without_assertion: []
```

---

## 注意事项

- 本文档是**强制执行的校验规则**，不是建议
- 所有 4 项校验必须在输出前执行
- 任一校验失败必须调整用例集
- 质量校验由 execution-engine.md Step 7 调用
