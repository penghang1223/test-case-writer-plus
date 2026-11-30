# 数据提取流程（Step 1-3）

> 本文件是 [execution-engine.md](execution-engine.md) 的子文档，涵盖数据准备阶段的完整流程。

- 上一阶段：无（本流程为起始阶段）
- 下一阶段：[图片分析闸门（Step 4-5）](image-gate-flow.md)

---

## Step 1: 知识上下文注入

### 目的
在需求分析前，从知识层（knowledge/）中加载相关模块知识、状态机、缺陷模式，
为后续所有步骤提供结构化业务上下文。避免"临时拼凑答案"。

### 知识来源

| 优先级 | 来源 | 说明 |
|--------|------|------|
| 1 | `knowledge/_index.yaml` | 模块索引，用于关键词匹配 |
| 2 | `knowledge/{module}.md` | 模块知识文件 |
| 3 | `knowledge/state-machines/{entity}-states.md` | 状态机文件 |
| 4 | `raw-knowledge/` | 原始资料层（手动查阅用，不自动加载） |

### 执行流程

```yaml
knowledge_context_injection:
  step_1_extract_keywords:
    source: "prd.json metadata.title + business_objects"
    action: "提取需求关键词（业务实体名、平台、操作类型）"

  step_2_match_index:
    action: "用关键词匹配 knowledge/_index.yaml"
    method: |
      1. 从 prd.json metadata.title 提取关键词
      2. 遍历 _index.yaml 各模块的 keywords 列表
      3. 匹配度最高的 1-3 个模块
    output: "matched_modules list with scores"

  step_3_load_knowledge:
    action: "加载匹配的知识层文件"
    extract:
      - 实体定义、状态机引用、业务规则、缺陷根因
      - API 列表、模块间交互、平台差异
    example: |
      PRD 涉及"产品"、"CHANNEL_A" → 加载 product.md + state-machines/product-states.md
      PRD 涉及"订单"、"配对" → 加载 order.md + state-machines/order-states.md

  step_4_chain_related:
    action: "加载关联模块知识（从模块间交互部分获取）"
    max_additional: 1  # 最多额外加载 1 个关联模块

  step_5_load_defect_patterns:
    action: "从 knowledge/common.md 加载缺陷根因模式（RC-001~RC-009）"

  step_6_inject:
    action: "将知识注入 execution_context.knowledge"
    output:
      - execution_context.knowledge 填充完成
      - knowledge_report.md: 列出加载的知识文件及匹配得分
```

### 冲突处理规则

在生成用例过程中，如果发现知识层内容与 PRD/技术方案 冲突：

```yaml
conflict_resolution:
  rule: "以 PRD/技术方案 为准"
  action: |
    1. 记录冲突项到 output/knowledge-conflicts.md
    2. 以 PRD 描述为准生成测试用例
    3. 在用例生成完成后，提示用户是否需要更新知识层
  conflict_report_format: |
    | 知识文件 | 冲突内容 | PRD 描述 | 处理结果 |
    |----------|----------|----------|----------|
    | product.md | 产品可直接删除 | PRD 规定需先下架 | 以 PRD 为准，记录待更新 |
```

### 输出
- execution_context.knowledge 填充完成
- knowledge_report.md: 列出加载的知识文件及匹配得分
- output/knowledge-conflicts.md（如有冲突）: PRD 与知识层的差异项

---

## Step 2: 数据提取

### 支持格式
- **.docx** - Word文档（pandoc + python-docx）
- **.pdf** - PDF文档（pdfplumber + pytesseract OCR）
- **.xlsx** - Excel表格（pandas + openpyxl）
- **.pptx** - PowerPoint（markitdown + python-pptx）
- **.png/.jpg/.jpeg** - 图片（pytesseract OCR）
- **飞书文档链接** - docx/wiki（`scripts/extractors/feishu.py`，通过飞书开放平台 API 拉取）

### 飞书文档链接处理流程（目录创建强制规范）

当用户提供**飞书文档链接**（`.feishu.cn/docx/` 或 `.feishu.cn/wiki/`）时，必须按以下流程执行，**禁止直接在项目根目录或 skill 目录创建 `extracted/`**：

```yaml
feishu_link_processing:
  step_0_dedup_check:
    action: "【强制】去重检查：同一文档不创建两个 REQ 目录"
    critical: true
    method: "扫描 requirements/*/extracted/prd.json 的 metadata.source 和 metadata.title"
    command: |
      for f in requirements/REQ-*/extracted/prd.json; do
        echo "$f: $(python3 -c "import json; d=json.load(open('$f')); print(d.get('metadata',{}).get('source','')[:60])")"
      done
    rule: "如果已有 REQ 目录的 metadata.source 包含当前 URL 的 token，或 metadata.title 与当前文档高度相似（>80%），则复用已有目录，不新建"
    on_duplicate: "提示用户：该文档已存在于 REQ-XXX-xxx，是否重新生成用例还是退出？"

  step_1_preview_extraction:
    action: "预提取文档获取标题"
    command: "python scripts/extractors/feishu.py <feishu_url>"
    note: "不传递 requirements_dir，仅获取 JSON 结果"
    output: "文档标题、图片数量、block 数量"

  step_2_generate_directory_name:
    action: "生成需求目录名"
    rules:
      - "目录格式: requirements/REQ-{编号}-{需求名称}/"
      - "编号规则: **必须使用 shell 命令扫描后计算，禁止凭记忆或上下文推断**"
      - "编号计算方法: `ls requirements/ | grep -oP 'REQ-\\d+' | sort -t- -k2 -n | tail -1`，取结果 +1"
      - "如果 requirements/ 下无任何 REQ-XXX 目录: 从 REQ-001 开始"
      - "需求名称: **必须严格从飞书文档 metadata.title 提取**，去除特殊字符即可"
      - "**禁止 AI 自行推断、概括、改写或受用户聊天描述影响**"
      - "用户聊天描述与文档标题不一致时：以文档标题为准"
      - "去重检查: 创建前检查是否已存在相同 metadata.title 的 REQ 目录，如存在则复用而非新建"
    examples:
      - "飞书标题: '多平台拆合单功能测试点文档' → REQ-027-多平台拆合单功能"
      - "飞书标题: 'ML User Product批量编辑' → REQ-008-ML User Product批量编辑"
      - "飞书标题: '采购单支持箱唛信息' → REQ-005-采购单支持箱唛信息"
    anti_pattern:
      - "错误：用户说'测一下库存同步'，但文档标题是'拆合单功能' → 目录名用了'库存同步' ❌"
      - "错误：AI 自行概括为'多平台订单测试' → 未使用文档原标题 ❌"
      - "错误：AI 凭记忆给 REQ-018，但实际已有 REQ-018 → 序号重复 ❌"
      - "错误：同一文档两个链接（wiki+docx）生成了两个不同 REQ 目录 → 未做去重 ❌"

  step_3_create_directory_structure:
    action: "创建完整目录结构"
    command: |
      mkdir -p requirements/REQ-{编号}-{需求名称}/{input,extracted,output/{test-cases,images,versions}}
    validate: "目录存在且权限正确"

  step_4_formal_extraction:
    action: "正式提取到正确目录"
    command: "python scripts/extractors/feishu.py <feishu_url> requirements/REQ-{编号}-{需求名称}/"
    output:
      - "requirements/REQ-{编号}-{需求名称}/extracted/prd.md"
      - "requirements/REQ-{编号}-{需求名称}/extracted/prd.json"
      - "requirements/REQ-{编号}-{需求名称}/extracted/images/feishu/"

  step_5_validate_location:
    action: "验证提取位置正确性"
    checks:
      - "项目根目录下不存在 extracted/ 目录"
      - "skill 目录下不存在 extracted/ 目录"
      - "prd.md 必须位于 requirements/REQ-XXX/extracted/ 下"
      - "【强制】目录名必须包含 metadata.title 的核心关键词（禁止 AI 自行推断命名）"
    validate_naming:
      critical: true
      rule: "提取目录名中的需求名称部分必须与 feishu.py 返回的 metadata.title 核心关键词一致"
      method: "对比目录名是否包含 metadata.title 去除特殊字符后的主体内容"
      on_mismatch: "删除错误目录，使用 metadata.title 重新创建正确目录，重新提取"
      examples:
        - "metadata.title='多平台拆合单功能测试点文档' → 目录名必须包含'拆合单'关键词"
        - "metadata.title='采购单支持箱唛信息' → 目录名必须包含'采购单'或'箱唛'关键词"
    on_fail: "删除错误位置的文件，重新执行 step_4"

  step_5_5_handle_image_warning:
    action: "处理 feishu.py 返回的 IMAGE_ANALYSIS_REQUIRED 警告"
    condition: "feishu.py 返回 success=True 且 warning=IMAGE_ANALYSIS_REQUIRED"
    critical: true
    note: "feishu.py 不再 exit(1) 阻断，改为返回警告由 Claude Code 处理"
    process:
      - "1. 读取返回 JSON 中的 images_dir 和 content_md 字段"
      - "2. 列出 images_dir 下所有图片文件"
      - "3. 按降级链逐张分析（见 Step 4 level_2_read_tool）"
      - "4. 生成 extracted/images-content.md"
      - "5. 通过闸门校验后继续 [Step 5](image-gate-flow.md)"
    fallback_chain: "参见 [Step 4](image-gate-flow.md) step_6_fallback_strategy"
    enforcement: "禁止跳过，禁止直接设置 SKIP_IMAGE_GATE=1"
```

**认证方式（强制）**：
- **唯一认证方式**：`tenant_access_token`（机器人内部凭证）
- **凭证来源**：`~/.cc-connect/config.toml` 中的 `app_id` / `app_secret`
- **自动获取**：`feishu.py` 每次调用会自动向飞书 API 申请 token（有效期 2 小时），无需手动维护
- **禁止使用的旧方案**：
  - 禁止读取 `feishu_user_token.json`（已删除，user_access_token 已过期）
  - 禁止调用 `fetch_doc.py`（已删除，依赖过期的 user_access_token）
  - 禁止调用 `feishu_oauth_auth.py`（旧版 user_access_token 获取脚本，新流程不需要）

**关键纪律**：
- **禁止**在项目根目录（`test-case-writer-plus/`）创建 `extracted/`
- **禁止**在 skill 目录（`test-case-writer-skill/`）创建 `extracted/`
- 必须通过 `requirements_dir` 参数指定目标目录，不允许省略
- 如果目录已存在（如重复提取同一需求），复用已有目录，升级版本号

### 输出文件

```yaml
extracted/:
  prd.md:           # 完整文本 + 图片引用
  prd.json:         # 结构化数据
  api-schema.yaml:  # API定义（OpenAPI 3.0）
  tech-design.md:   # 技术方案文本（如有）
  tech-design.json: # 技术方案结构化数据（如有）
  tech-design-api.yaml: # 详细接口定义（如有）
  images-content.md:    # 图片AI视觉分析结果（新增）
  extraction-report.md: # 【新增】提取完整性报告
  images/:
    prd/:           # PRD文档提取的图片（按来源隔离）
    tech-design/:   # 技术方案文档提取的图片（按来源隔离）
    feishu/:        # 飞书文档提取的图片（遗留兼容）

output/:
  images/:
    prd/:           # PRD图片（从extracted复制/链接）
    tech-design/:   # 技术方案图片（从extracted复制/链接）
    feishu/:        # 飞书文档图片（从extracted复制/链接）
```

### 图片提取与分析规则（强制步骤）

```yaml
image_extraction:
  step_1_detect: "检测源文档是否包含图片（Word/PDF/PPT）"
  step_2_auto_extract: "自动调用脚本提取图片"
    scripts:
      - "scripts/extractors/docx.py（内置图片提取）- 提取Word/PDF中的内嵌图片"
    output: "extracted/images/"
  step_3_auto_docx: "自动调用脚本提取文档内容"
    scripts:
      - "scripts/extractors/docx.py - Word转Markdown/JSON"
    output: "extracted/prd.md, extracted/prd.json"
  step_4_metadata: "生成图片基础信息（尺寸、格式、文件名）"
  step_5_analysis: "AI视觉分析识别图片内容（主方案），OCR备选"
  step_6_document: "输出到 extracted/images-content.md"

  classification:
    - type: "流程图"
      extraction: "AI视觉分析流程步骤，转换为Mermaid语法"
      content: ["流程步骤序列", "决策分支条件", "各节点业务含义", "异常处理路径"]

    - type: "表格截图"
      extraction: "AI视觉提取表格数据，转换为Markdown表格"
      content: ["表头字段", "每行数据值", "单元格特殊标记", "表格业务含义"]

    - type: "界面截图"
      extraction: "AI视觉提取界面元素和操作步骤"
      content: ["界面标题和用途", "输入字段列表（名称、类型、约束）", "按钮/操作元素", "操作步骤流程", "关键业务规则提示"]

    - type: "数据报表"
      extraction: "AI视觉提取关键数据指标"
      content: ["报表标题和维度", "关键指标数值", "筛选条件", "数据对应业务含义"]

    - type: "手机界面"
      extraction: "AI视觉标注移动端特性"
      content: ["页面标题", "列表项内容", "操作按钮", "移动端特有交互"]

    - type: "代码/架构图"
      extraction: "AI视觉分析技术实现细节"
      content: ["代码方法名", "关键SQL/配置", "架构组件", "数据流向"]

  output_structure:
    file: "extracted/images-content.md"
    sections:
      - "图片分类总览表（按来源+类型统计）"
      - "关键图片速查表（按测试场景索引）"
      - "## PRD 文档图片分析（来源: extracted/images/prd/）"
      - "  - 每张PRD图片的AI视觉分析结果（尺寸、类型、内容描述、关键字段）"
      - "## 技术方案文档图片分析（来源: extracted/images/tech-design/）"
      - "  - 每张技术方案图片的AI视觉分析结果（接口定义、表结构、架构图、SQL）"
      - "## 图片→用例追溯表（Step 4 回填）"
      - "  - 图片文件名 → 引用的用例编号列表"
      - "待办事项（需进一步分析的图片列表）"

  analysis_methods:
    - method: "AI视觉分析（主方案）"
      tool: "Claude Vision / GPT-4V"
      capability: ["界面元素识别", "流程图理解", "表格提取", "代码识别", "架构分析"]
      prompt_template: |
        分析这张图片并提供以下信息：
        1. 图片类型（流程图/界面截图/表格/代码/架构图）
        2. 主要内容描述
        3. 识别的关键字段/按钮/流程步骤
        4. 对应的测试场景建议
      output_format: "结构化Markdown"
      priority: 1
      mandatory: true

    - method: "OCR文字识别（备选）"
      tool: "Tesseract OCR"
      capability: ["文字提取", "数字识别"]
      command: "tesseract image.png output -l chi_sim+eng"
      priority: 2
      when_to_use: "AI视觉分析不可用时作为备选"

    - method: "Python+PIL（辅助）"
      tool: "PIL/Pillow"
      capability: ["元数据提取", "图片分类", "缩略图生成"]
      priority: 3

  mandatory_output: true  # 强制输出，不可跳过
  append_to_prd: true

  quality_check:
    - "每张图片必须有AI视觉分析结果"
    - "分析结果必须包含关键字段/元素识别"
    - "流程图必须识别决策条件和分支"
    - "界面截图必须识别输入字段和按钮"
    - "代码截图必须识别方法名和SQL"
```

### Step 2 输出校验（强制检查点）

```yaml
step_0_validation:
  check_0_extraction_completeness:
    item: "【强制】文档提取完整性校验（回答用户问题1）"
    critical: true
    method: "三重校验法"
    validations:
      - name: "Block数量校验"
        description: "飞书API返回的block总数 vs 实际写入的block数"
        action: "对比API返回的has_more和实际提取数量"
        pass_criteria: "提取block数 >= API返回总数"
      - name: "内容长度校验"
        description: "prd.md字符数 vs 原始文档预估字符数"
        action: "统计prd.md字数，与飞书API返回的文档字数元数据对比"
        pass_criteria: "提取字数 >= 原始文档字数的90%"
      - name: "结构完整性校验"
        description: "检查标题层级是否连续、段落是否完整"
        action: "扫描prd.md中的标题结构(# ## ###)和段落"
        pass_criteria: "标题层级连续，无大面积空白段落"
    output: "extracted/extraction-report.md（包含校验结果和差异说明）"
    action_if_failed: "标记差异项，重新提取缺失部分，不能跳过"
    blocking: true

  check_1:
    item: "extracted/prd.md 存在且非空"
    action: "如不存在，重新执行Word→Markdown转换"

  check_2:
    item: "extracted/prd.json 存在且格式正确"
    action: "如不存在，从prd.md提取结构化数据"

  check_3:
    item: "extracted/tech-design.md 存在（如提供技术方案）"
    action: "如input/tech-design/有文件但未提取，重新提取"

  check_3_enhanced:
    item: "【强制】技术方案文档API提取"
    critical: true
    condition: "input/tech-design/ 目录非空"
    validations:
      - "extracted/tech-design.json 存在"
      - "JSON中包含 api_definitions 或 sql_definitions"
      - "代码块识别完整（JSON/SQL）"
    action_if_failed: |
      1. 使用增强提取模式重新提取：
         python scripts/extractors/docx.py input/tech-design/xxx.docx extracted/ --mode=tech-design
      2. 检查提取结果中的 api_definitions
      3. 如仍失败，手动分析tech-design.md内容
    blocking: true

  check_4_image_extraction:
    item: "【强制】图片提取完整性检查（回答用户问题2）"
    critical: true
    method: "双重校验法"
    validations:
      - name: "图片目录隔离校验"
        description: "PRD和技术方案图片必须分目录存放（回答用户问题3）"
        paths:
          prd: "extracted/images/prd/"
          tech_design: "extracted/images/tech-design/"
        pass_criteria: "两个目录独立存在，图片不混放"
      - name: "图片数量校验"
        description: "飞书API返回的图片block数 vs 实际下载的图片文件数"
        action: "统计API返回的image类型block数量，对比目录中实际文件数"
        pass_criteria: "实际文件数 >= API返回图片block数"
      - name: "图片可读性校验"
        description: "确认每个图片文件实际可读、非空"
        action: "逐文件检查文件大小 > 0 bytes，且格式正确"
        pass_criteria: "所有图片文件大小 > 0，格式为png/jpg/jpeg"
    output: "图片提取清单（文件名、来源文档、尺寸、md5）"
    action_if_missing: "重新下载缺失图片，不能跳过"
    blocking: true

  check_5_image_analysis:
    item: "【强制】图片AI视觉分析检查"
    critical: true
    validations:
      - "extracted/images-content.md 存在且非空"
      - "包含所有关键图片的分析结果"
      - "界面截图识别出字段和按钮"
      - "流程图识别出步骤和分支"
    content_requirements:
      - "图片分类总览表"
      - "关键图片速查表"
      - "每张图片的AI视觉分析结果"
      - "识别出的界面元素、流程步骤、数据字段"
      - "关联测试用例编号（可后续补充）"
    action_if_missing: "必须执行AI视觉分析，不能跳过"
    blocking: true

  check_6_image_output:
    item: "【强制】图片输出位置检查"
    critical: true
    validations:
      - "output/images/ 目录存在（或符号链接）"
      - "图片可从output/目录访问"
    action_if_missing: "创建符号链接或复制图片到output/images/"
    blocking: true

  fallback:
    condition: "AI视觉分析不可用"
    action: "使用tesseract OCR作为备选，创建基础images-content.md"
    note: "即使使用OCR，也必须完成图片分析，不能跳过"
```

### Step 2 常见错误预防清单

```yaml
common_mistakes_prevention:
  mistake_1:
    description: "忘记提取Word/PDF中的内嵌图片"
    prevention: "使用python-docx或pypdf提取所有内嵌图片"
    check: "提取完成后统计图片数量，与文档中描述的图片数量对比"

  mistake_2:
    description: "图片提取后没有进行AI视觉分析"
    prevention: "强制要求对每个图片进行AI视觉分析，输出结构化结果"
    check: "images-content.md必须存在且包含分析结果"

  mistake_3:
    description: "图片放到了错误的位置"
    prevention: "extracted/images/存放原始图片，output/images/提供访问"
    check: "验证图片在output/images/中可访问"

  mistake_4:
    description: "图片分析结果没有用于生成测试用例"
    prevention: "Step 9扩展生成时必须参考images-content.md"
    check: "界面元素、流程步骤必须在测试用例中体现"
```

### Step 2 提取失败处理（飞书文档专用）

当输入为飞书文档链接时，`scripts/extractors/feishu.py` 返回结构化结果。若提取失败，必须按以下流程处理：

```yaml
step_0_error_handling:
  trigger: "extract_feishu_document() 返回 success = false"
  action: "停止执行，不向用户输出任何不完整或假设性的测试用例"

  error_response_format:
    required_fields:
      - "error_code: 错误码（见下方列表）"
      - "error_message: 错误描述"
      - "suggestion: 给用户的解决建议"
    output_target: "飞书聊天窗口（直接返回给用户）"
    forbidden: "禁止输出技术堆栈、HTTP状态码、API内部错误细节"

  error_code_reference:
    CONFIG_NOT_FOUND:
      message: "未找到 cc-connect 配置文件"
      user_action: "检查 ~/.cc-connect/config.toml 是否存在"
    CONFIG_MISSING_APP_ID:
      message: "配置文件中缺少 app_id"
      user_action: "补全 config.toml 中的 app_id"
    CONFIG_MISSING_APP_SECRET:
      message: "配置文件中缺少 app_secret"
      user_action: "补全 config.toml 中的 app_secret"
    AUTH_FAILED:
      message: "飞书认证失败"
      user_action: "检查 app_id/app_secret 是否正确，确认飞书应用未被停用"
    INVALID_URL:
      message: "链接格式不正确"
      user_action: "发送有效的飞书 docx 或 wiki 链接"
    DOC_NOT_FOUND:
      message: "文档不存在或已被删除"
      user_action: "检查链接是否正确，确认文档未被删除或移动"
    DOC_NO_PERMISSION:
      message: "没有权限访问此文档"
      user_action: "在飞书文档中将机器人添加为协作者（分享 → 添加协作者）"
    DOC_EMPTY:
      message: "文档内容为空"
      user_action: "确认文档中有实际内容后再试"
    WIKI_NOT_DOCX:
      message: "Wiki 节点类型不是 docx"
      user_action: "将 wiki 内容转为 docx 类型，或直接发送 docx 链接"
    WIKI_NODE_NOT_FOUND:
      message: "Wiki 节点不存在"
      user_action: "检查 wiki 链接是否正确"
    API_RATE_LIMIT:
      message: "飞书 API 调用频率超限"
      user_action: "稍等几秒后重试"
    API_ERROR:
      message: "飞书 API 返回未知错误"
      user_action: "稍后重试"
    NETWORK_ERROR:
      message: "网络连接失败"
      user_action: "检查网络连接"
    TIMEOUT:
      message: "请求飞书 API 超时"
      user_action: "稍后重试"
    PAGE_BLOCK_NOT_FOUND:
      message: "文档结构异常"
      user_action: "文档可能已损坏，尝试在飞书中重新创建"

  flow_chart: |
    用户发送飞书链接
      │
      ▼
    调用 extract_feishu_document()
      │
      ├── success = true, 无 warning ──→ 继续 Step 3:需求验证
      │
      ├── success = true, warning = IMAGE_ANALYSIS_REQUIRED
      │     │
      │     ▼
      │   列出 images_dir 下所有图片
      │     │
      │     ▼
      │   按降级链逐张分析（Read Tool → OCR）
      │     │
      │     ▼
      │   生成 images-content.md → 通过闸门 → 继续 Step 3
      │
      └── success = false
            │
            ▼
      读取 error_code → 匹配错误码表
            │
            ▼
      构造用户反馈：error_message + suggestion
            │
            ▼
      发送到飞书聊天窗口
            │
            ▼
      ❌ 终止执行，不生成测试用例
```

**关键纪律**：
- 提取失败 = 整个流程终止，**不允许**基于假设或部分信息继续生成用例
- 图片分析缺失 ≠ 提取失败；feishu.py 返回 success=True + warning，由 Claude Code 用 Read Tool 降级链完成分析
- 错误信息必须友好、可操作，用户能根据建议自行解决
- 不要在飞书中暴露 HTTP 状态码、API 内部错误码、Python 异常堆栈

---

## Step 3: 需求验证（防误操作）

### 目的
防止操作错误的需求目录，确保所有后续步骤作用于正确的需求。

### 验证流程

```yaml
demand_verification:
  step_1_extract_demand_info:
    action: "从prd.json提取需求标识信息"
    extract_fields:
      - "metadata.title"
      - "metadata.source"
      - "metadata.platform"
      - "metadata.marketplace"
    
  step_2_confirm_current_demand:
    action: "向用户确认当前操作需求"
    confirm_content: |
      即将为以下需求生成测试用例：
      - 需求名称: {metadata.title}
      - 来源文档: {metadata.source}
      - 平台: {metadata.platform}
      - 市场: {metadata.marketplace}
      
      确认继续？(是/否)
    
  step_3_validate_demand_directory:
    check_items:
      - item: "当前工作目录是否匹配需求目录"
        validate: "cwd包含需求编号(REQ-XXX)"
        on_mismatch: "提示用户切换到正确目录"
      
      - item: "需求目录结构是否完整"
        validate: "extracted/和output/目录存在"
        on_missing: "自动创建缺失目录"
      
      - item: "是否已有历史版本"
        validate: "检查output/versions/目录"
        has_history: "执行版本对比流程"
  
  step_4_check_existing_test_cases:
    action: "检查是否已有测试用例"
    check_locations:
      - "output/current/test-cases/*.md"
      - "output/versions/*/test-cases/*.md"
    decision_matrix:
      - condition: "无历史版本"
        action: "创建版本 (YYYY-MM-DD-N)"
      - condition: "有历史版本，PRD无变化"
        action: "询问是否重新生成或退出"
      - condition: "有历史版本，PRD有变化"
        action: "创建新版本(vX.Y)，生成差异报告"
```

### 误操作防护规则

```yaml
misoperation_protection:
  rule_1:
    name: "目录不匹配拦截"
    condition: "用户要求生成REQ-002，但当前在REQ-001目录"
    action: "拒绝执行，提示切换到正确目录"
    message: "当前目录为REQ-001，如需生成REQ-002，请切换到requirements/REQ-002-XXX目录"

  rule_2:
    name: "未确认拦截"
    condition: "Step 3未完成需求确认"
    action: "禁止进入 [Step 5](image-gate-flow.md)"
    message: "请先完成需求验证(Step 3)"

  rule_3:
    name: "版本冲突拦截"
    condition: "output/current/test-cases/已有用例，且用户未明确版本策略"
    action: "询问版本策略(覆盖/新建版本/退出)"
```

---
