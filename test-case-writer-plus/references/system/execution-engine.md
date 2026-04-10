# 执行引擎（Execution Engine）

---

## 概览

本文档是测试用例生成引擎的**唯一执行入口**，定义 9 步执行流程（Step 0-8）。

**核心定位**：
- 不是"知识库"，是"运行时系统"
- AI 必须严格按本文件流程执行
- 不允许跳过任何步骤

---

## 9步执行流程

```
输入 → Step0:数据提取 → Step1:输入分类 → Step2:Pattern路由 → Step3:风险叠加
     → Step4:扩展生成 → Step5:去重规范 → Step6:优先级判定
     → Step7:覆盖验证 → Step8:输出格式化 → 输出测试用例集
```

| 步骤 | 名称 | 职责 | 关键输出 |
|------|------|------|----------|
| Step 0 | 数据提取 | Word→Markdown/JSON/YAML，图片OCR | extracted/prd.json, images-content.md |
| Step 1 | 输入分类 | 识别业务对象、API、状态机 | business_objects, features |
| Step 2 | Pattern路由 | 通过registry匹配Pattern | matched_patterns |
| Step 3 | 风险叠加 | 应用Risk Pattern生成异常用例 | risk_test_cases |
| Step 4 | 扩展生成 | 应用API/Business Pattern | expanded_cases |
| Step 5 | 去重规范 | 去重、规范化 | unique_cases |
| Step 6 | 优先级判定 | P0/P1/P2/P3分配 | prioritized_cases |
| Step 7 | 覆盖验证 | 4项强制校验 | coverage_report |
| Step 8 | 输出格式化 | 多格式输出、版本控制 | final_output, version_report |

---

## Step 0: 数据提取

### 支持格式
- **.docx** - Word文档（pandoc + python-docx）
- **.pdf** - PDF文档（pdfplumber + pytesseract OCR）
- **.xlsx** - Excel表格（pandas + openpyxl）
- **.pptx** - PowerPoint（markitdown + python-pptx）
- **.png/.jpg/.jpeg** - 图片（pytesseract OCR）

### 输出文件
```yaml
extracted/:
  prd.md:           # 完整文本 + 图片引用
  prd.json:         # 结构化数据
  api-schema.yaml:  # API定义（OpenAPI 3.0）
  tech-design.md:   # 技术方案文本（如有）
  tech-design-api.yaml: # 详细接口定义（如有）
  images-content.md:    # 图片OCR内容汇总（新增）
```

### 图片提取规则
```yaml
image_extraction:
  classification:
    - type: "流程图"
      extraction: "转换为Mermaid语法或文字描述"
      content: ["流程步骤", "决策分支", "节点含义"]
      
    - type: "表格截图"
      extraction: "转换为Markdown表格"
      content: ["表头字段", "每行数据", "特殊标记"]
      
    - type: "界面截图"
      extraction: "提取界面元素和操作步骤"
      content: ["界面标题", "输入字段", "操作按钮", "操作步骤"]
      
    - type: "数据报表"
      extraction: "提取关键数据指标"
      content: ["报表标题", "关键指标", "筛选条件"]
      
    - type: "手机界面"
      extraction: "标注移动端特性"
      content: ["页面标题", "列表项内容", "操作按钮"]
      
  output: "extracted/images-content.md"
  append_to_prd: true
```

---

## Step 1: 输入分类

### 分类规则
```yaml
input_classifier:
  api_document:
    condition: "输入包含接口定义（endpoint, method, parameters, response）"
    classification: "API"
    
  prd_document:
    condition: "输入包含功能名称、功能描述、业务规则、操作流程"
    classification: "Business"
    
  hybrid_input:
    condition: "输入同时包含多种类型（API + 业务 + 缺陷）"
    classification: "Hybrid"
    
  defect_driven:
    condition: "输入包含历史缺陷、风险场景、问题记录"
    classification: "Risk"
```

### 业务对象识别
```yaml
business_object_identifier:
  extract_rules:
    - "识别关键词：订单(Order)、库存(Inventory)、支付(Payment)、用户(User)"
    - "识别操作类型：创建、修改、删除、查询、扣减、同步"
    - "识别业务场景：并发、状态流转、跨系统、跨表"
    
  output:
    - "business_objects: [Order, Inventory, Payment, ...]"
    - "operations: [create, update, deduct, sync, ...]"
    - "scenarios: [concurrency, state_machine, data_consistency, ...]"
```

---

## Step 2: Pattern路由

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

## Step 3: 风险叠加

### 职责声明
风险叠加是**强制层**，必须在已有 Pattern 基础上叠加风险场景。

### 智能匹配规则
```yaml
risk_overlay:
  priority_rule: "risk-patterns.md ALWAYS APPLY"
  
  intelligent_matching:
    step_1: "从 Step 1 提取所有业务对象"
    step_2: "遍历每个业务对象，查找 pattern-registry.md 中匹配的 Risk Pattern"
    step_3: "为每个匹配的 Risk Pattern 生成至少 2 条风险驱动用例"
    step_4: "风险用例标记为 P0 优先级"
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

---

## Step 4: 扩展生成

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
```

### 预算检查
```yaml
budget_check:
  quick_mode: "≤ 30 条用例"
  standard_mode: "30-80 条用例"
  deep_mode: "80-150 条用例"
  
  on_overflow: "执行用例删减流程，保留高优先级用例"
```

---

## Step 5: 去重规范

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

## Step 6: 优先级判定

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

### 优先级分布要求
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

## Step 7: 覆盖验证（4项强制校验）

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

### 不达标处理
```yaml
fallback_rules:
  on_validation_failed:
    step_1: "识别缺失项，记录哪些验证项未通过"
    step_2: "返回 Step 4 扩展引擎补充缺失用例"
    step_3: "最多循环 3 次，超过则报告警告并继续"
```

---

## Step 8: 输出格式化

### 版本控制
```yaml
version_control:
  step_1_detect: "检测历史版本（读取 version-metadata.json）"
  step_2_bump: "生成新版本号（自动递增 v1.0 → v1.1）"
  step_3_create: "创建版本目录（versions/v{X.Y}_{date}/）"
  step_4_diff: "对比新旧版本差异"
  step_5_output: "输出版本相关文件"
```

### 输出格式
```yaml
output_formats:
  markdown:
    description: "标准 Markdown 格式"
    use_case: "文档化展示、Git 管理"
    
  xmind_markdown:
    description: "XMind 可导入的 Markdown 格式"
    use_case: "思维导图展示、评审"
    import_method: "XMind -> 文件 -> 导入 -> Markdown"
```

### 输出结构
```yaml
output_structure:
  output/:
    test-cases/:              # 始终指向最新版本
      {需求名}-v{版本号}-{格式标识}.{扩展名}   # 规范命名
      README.md                # 当前版本说明
    images/:                  # 符号链接到 extracted/images/
    version-report.md:        # 版本差异报告
    version-metadata.json:    # 版本元数据
    versions/:                # 版本历史
      v1.0_20240410/:
        test-cases/
        extracted/             # 该版本的源数据
        version-meta.yaml
```

### 文件命名规范（强制）

**命名格式**：
```
{需求名}-v{版本号}-{格式标识}.{扩展名}
```

**命名元素**：
| 元素 | 格式 | 示例 |
|------|------|------|
| 需求名 | 中文需求名 | `订单支持更改商品配对信息` |
| 版本号 | v{major}.{minor} | `v2.0`, `v1.1` |
| 格式标识 | xmind/excel/json/csv | `xmind` |
| 扩展名 | .md/.xlsx/.json | `.md` |

**正确示例**：
```
订单支持更改商品配对信息-v2.0-xmind.md
库存同步功能-v1.1-excel.xlsx
支付接口测试-v2.0-json.json
```

**禁止的命名**（会导致混乱）：
```
❌ 订单支持更改商品配对信息-XMind格式.md        (无版本号)
❌ 订单支持更改商品配对信息-完整版-XMind格式.md  (主观描述)
❌ 补充测试用例-API数据库库存.md               (无法关联需求)
❌ test-cases-final.md                         (无需求名)
```

---

## 强制约束

| 约束 | 规则 | 违规后果 |
|------|------|----------|
| 约束1 | 必须从 pattern-registry.md 获取路由规则 | 执行失败 |
| 约束2 | 不允许跳过步骤 | 执行失败 |
| 约束3 | Risk Pattern 必须智能匹配 | 执行失败 |
| 约束4 | 覆盖率验证必须执行 | 执行失败 |
| 约束5 | Pattern 冲突必须通过 registry 解决 | 执行失败 |
| 约束6 | 输出文件必须遵循命名规范 | 执行失败 |
| 约束7 | test-cases/ 目录必须包含 README.md | 警告 |

---

## 执行检查清单

- [ ] Step 0: 数据提取完成？图片OCR完成？
- [ ] Step 1: 输入分类完成？业务对象识别完成？
- [ ] Step 2: 从 pattern-registry.md 获取路由规则？
- [ ] Step 3: Risk Pattern 智能匹配完成？
- [ ] Step 4: 扩展引擎执行完成？预算检查通过？
- [ ] Step 5: 去重与规范化完成？
- [ ] Step 6: 优先级判定完成？分布达标？
 [ ] Step 7: 4项覆盖率验证完成？达标？
- [ ] Step 8: 版本控制完成？格式化输出完成？
- [ ] Step 8: 输出文件命名符合规范？
- [ ] Step 8: test-cases/README.md 已创建？

---

## 文档加载顺序

执行时按以下顺序加载文档：

1. **execution-engine.md** — 执行入口，读取执行流程
2. **pattern-registry.md** — 获取 Pattern 路由和冲突解决规则
3. **quality-checks.md** — 加载4项强制校验规则
4. **risk-patterns.md** — 加载风险模式（Level 1）
5. **api-test-patterns.md** / **business-test-patterns.md** — 按输入类型加载（Level 2）
6. **error-patterns.md** — 加载错误模式（Level 3）
7. **deduplicate-guide.md** / **normalize-guide.md** — 加载去重和规范化规则

---

## 注意事项

- 本文档是**唯一执行入口**，是整个系统的"大脑"
- AI 必须**严格按本文件定义的流程执行**
- 不允许跳过任何步骤，不允许更改执行顺序
- **必须从 pattern-registry.md 获取路由规则**
- **Risk Pattern 必须智能匹配**
- **覆盖率验证必须执行（4项强制校验）**
