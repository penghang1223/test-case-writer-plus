# 图片分析闸门与输入分类（Step 4-5）

> 本文件是 [execution-engine.md](execution-engine.md) 的子文档。

- 上一阶段：[数据提取流程（Step 1-3）](data-extraction-flow.md)
- 下一阶段：[用例生成流程（Step 6-12）](generation-flow.md)

---

## Step 4: 图片分析闸门（强制阻断）

### 目的

**解决 "图片已提取但未AI分析" 的系统性遗漏问题。**

本步骤是一个**闸门（Gate）**：图片分析未完成或未通过校验，**禁止进入 Step 5**。

### 触发条件

```yaml
trigger:
  condition: "extracted/images/ 目录存在且包含 .png/.jpg/.jpeg 文件"
  mandatory: true
  blocking: true  # 不通过则阻塞流程
```

### 分析流程

```yaml
step_0_6_analysis:
  step_1_detect_images:
    action: "扫描 extracted/images/ 目录，列出所有图片文件"
    count_images: "统计图片总数"

  step_2_read_prd_references:
    action: "从 extracted/prd.md 中提取所有图片引用标记"
    pattern: "!\[.*\]\(images/.*\)"

  step_3_ai_vision_analysis:
    action: "对每张图片执行AI视觉分析"
    for_each_image:
      - "识别图片类型（界面截图/流程图/表格/架构图/代码）"
      - "识别界面元素：标题、输入字段、按钮、标签、图标"
      - "识别颜色/状态：成功（绿）、警告（黄）、错误（红）"
      - "识别布局结构：卡片、表格、Tab、分割线"
      - "识别交互状态：禁用态、选中态、收起/展开"
      - "提取关键业务文案和提示文本"
      - "输出结构化测试断言建议"
    output_format: "参见下方图片分析输出模板"

  step_4_generate_images_content_md:
    action: "将所有分析结果写入 extracted/images-content.md"
    required_sections:
      - "图片分类总览表（按类型统计）"
      - "每张图片的详细分析（标题、元素、状态、UI细节）"
      - "关键UI断言总结（映射到测试场景）"

  step_5_gate_validation:
    action: "执行闸门校验"
    checks:
      - "extracted/images-content.md 存在且非空"
      - "图片分析数量 >= extracted/images/ 中实际图片数"
      - "界面截图类图片必须识别出字段和按钮"
      - "流程图类图片必须识别出步骤和分支"
    on_fail:
      - "分析不充分：重新分析缺失图片"
      - "文件不存在：立即执行AI视觉分析"
      - "阻塞直到校验通过"

  step_6_fallback_strategy: "【防MCP余额不足】图片分析四层降级策略"
    critical: true
    strategy: "四层降级（MCP→Read Tool→OCR→人工标记）"
    level_1_mcp:
      condition: "MCP视觉分析服务可用"
      tool: "mcp__zai-mcp-server__analyze_image"
      action: "调用MCP分析图片"
      on_fail: "记录错误（HTTP 429/余额不足），降级到 Level 2"
      note: "MCP服务可能因余额不足随时不可用，不可依赖为唯一方案"
    level_2_read_tool:
      condition: "MCP不可用 或 直接作为首选"
      tool: "Read tool（Claude Code 内置原生视觉）"
      action: "用 Read tool 逐张读取图片，Claude自动进行视觉分析"
      pros: "永远可用，无需外部API，Claude多模态能力内置"
      batch_strategy: "图片>10张时可并行发送多个Read tool调用"
      output: "基于Read tool识别结果生成images-content.md"
      on_fail: "降级到 Level 3（几乎不会失败，除非图片文件损坏）"
    level_3_ocr:
      condition: "Read tool也失败（极罕见）"
      action: "使用Tesseract OCR提取文字，生成基础分析"
      command: "python -c \"import pytesseract; from PIL import Image; print(pytesseract.image_to_string(Image.open('img.png'), lang='chi_sim+eng'))\""
      output: "包含文件名+OCR文本+文件尺寸的基础images-content.md"
      quality: "降级但仍可继续（丢失布局/颜色/流程图结构信息）"
      on_fail: "降级到 Level 4"
    level_4_degraded:
      condition: "OCR也失败（极罕见）"
      action: "生成图片清单文件，标记为'待人工分析'"
      output: "图片基础信息表（文件名、尺寸、来源文档、状态=待分析）"
      blocking: false  # 不阻塞，但标记降级
      flag: "⚠️ 图片分析降级模式 - 部分图片未分析，需人工复核"
    decision_tree: |
      MCP可用？
        ├─ 是 → MCP分析 → 成功？→ 通过
        │         └─ 失败 → Read Tool
        └─ 否 → Read Tool（Claude原生视觉）
            ├─ 成功 → 生成images-content.md → 通过
            └─ 失败 → OCR兜底
                ├─ OCR成功 → 降级通过（标记OCR来源）
                └─ OCR失败 → 降级模式（标记待人工）→ 继续但打标
    enforcement: "禁止因MCP失败就跳过图片分析。Read Tool是可靠的必有兜底。"
```

### 图片分析输出模板

每张图片的分析结果必须包含以下结构：

```markdown
## 图片N：{图片标题/用途} ({文件名})

**来源文档**：PRD / 技术方案（必填，与 extracted/images/prd/ 或 tech-design/ 对应）
**图片路径**：extracted/images/{prd或tech-design}/{文件名}

**界面标题**：{界面/文档标题}

**核心元素**：
- 标题区域："{标题文案}"
- 输入字段：[{名称}, {类型}, {placeholder}, {约束}]
- 按钮/操作：[{按钮文案}, {状态（可用/禁用）}]
- 状态标识：{图标/颜色/文案}

**交互状态**：
- {描述默认状态、选中态、禁用态等}

**UI细节**：
- {颜色主题、布局样式、分割线、hover效果等}

**关键业务断言**：
- 断言1：{可验证的UI断言}
- 断言2：{可验证的UI断言}

**关联用例编号**：{Step 9 回填，确保每张图片至少被1条用例引用}
```

### 与 [Step 9](generation-flow.md) 的联动（图片→用例追溯机制）

Step 9 扩展生成**必须参考** `images-content.md` 中的分析结果，并建立**追溯关系**：

**生成规则**：
- PRD图片中的每个字段/按钮 → 至少1条UI验证用例
- PRD图片中的颜色/状态标识（绿/黄/红） → 状态验证用例
- PRD图片中的收起/展开交互 → 交互测试用例
- 技术方案图片中的接口定义 → API测试用例（参数/响应断言）
- 技术方案图片中的表结构 → 数据一致性用例
- 技术方案图片中的架构图 → 集成测试/异常场景用例

**追溯机制（强制）**：
```yaml
image_to_test_case_traceability:
  output: "extracted/image-usage-report.md"
  rule: "每张图片的分析结果必须被至少1条用例引用"
  columns:
    - "图片文件名"
    - "来源文档（PRD/技术方案）"
    - "识别的关键元素"
    - "引用该图片的用例编号列表"
    - "引用状态（已引用/未引用）"

  check_before_step_5:
    condition: "存在状态=未引用的图片"
    action: "补充生成对应用例，确保每张图片至少产生1条测试用例"
    blocking: true

  check_in_step_7:
    item: "图片分析覆盖率检查"
    pass_criteria: "未引用图片数 = 0"
    action_if_failed: "返回 [Step 9](generation-flow.md) 补充用例"
```

**图片分析结果使用优先级**：
1. PRD界面截图 → UI验证用例、功能测试用例
2. PRD流程图 → 业务流程用例、异常分支用例
3. 技术方案接口图 → API参数/响应用例、边界值用例
4. 技术方案表结构图 → 数据一致性用例、DB断言用例
5. 技术方案架构图 → 集成测试用例、故障场景用例

## Step 5: 输入分类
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

