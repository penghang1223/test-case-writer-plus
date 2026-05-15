# 执行引擎（Execution Engine）

---

## 概览

本文档是测试用例生成引擎的**唯一执行入口**，定义 15 步执行流程（Step 1 ~ Step 15）。

**核心定位**：
- 不是"知识库"，是"运行时系统"
- AI 必须严格按本文件流程执行
- 不允许跳过任何步骤

---

## 执行流程

```
输入 → Step 1:知识上下文 → Step 2:数据提取 → Step 3:需求验证 → Step 4:图片分析闸门
     → Step 5:输入分类 → Step 6:技术方案分析 → Step 7:Pattern路由 → Step 8:风险叠加 → Step 9:扩展生成
     → Step 10:去重规范 → Step 11:优先级判定 → Step 12:覆盖验证 → Step 13:输出格式化
     → Step 14:知识沉淀 → Step 15:自动归档推送 → 输出测试用例集 + 更新知识库
```

| 步骤 | 名称 | 职责 | 关键输出 |
|------|------|------|----------|
| **Step 1** | **知识上下文** | **加载相关Wiki知识** | **knowledge_context, matched_files** |
| Step 2 | 数据提取 | Word→Markdown/JSON/YAML，图片下载 | extracted/prd.json, extracted/images/ |
| **Step 3** | **需求验证** | **确认当前操作需求，防止误操作** | **验证报告** |
| **Step 4** | **图片分析闸门** | **强制AI视觉分析，不分析不继续** | **extracted/images-content.md** |
| Step 5 | 输入分类 | 识别业务对象、API、状态机 | business_objects, features |
| **Step 6** | **技术方案分析** | **分析技术方案文档，提取API/SQL** | **api-schema.yaml** |
| Step 7 | Pattern路由 | 通过registry匹配Pattern | matched_patterns |
| Step 8 | 风险叠加 | 应用Risk Pattern生成异常用例 | risk_test_cases |
| Step 9 | 扩展生成 | 应用API/Business Pattern | expanded_cases |
| Step 10 | 去重规范 | 去重、规范化 | unique_cases |
| Step 11 | 优先级判定 | P0/P1/P2/P3分配 | prioritized_cases |
| Step 12 | 覆盖验证 | 5项强制校验 | coverage_report |
| Step 13 | 输出格式化 | 多格式输出、版本控制 | final_output, version_report |
| **Step 14** | **知识沉淀** | **提取业务实体/API/规则到知识库** | **knowledge_report, 更新的实体文件** |
| **Step 15** | **自动归档推送** | **推送用例到远程仓库** | **git push** |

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
| 4 | `raw-knowledge/` | 原始知识数据层（手动查阅用，不自动加载） |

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
      PRD 涉及"产品"、"美客多" → 加载 product.md + state-machines/product-states.md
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
      - "5. 通过闸门校验后继续 Step 5"
    fallback_chain: "参见 Step 4 step_6_fallback_strategy"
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
    action: "禁止进入 Step 5"
    message: "请先完成需求验证(Step 3)"

  rule_3:
    name: "版本冲突拦截"
    condition: "output/current/test-cases/已有用例，且用户未明确版本策略"
    action: "询问版本策略(覆盖/新建版本/退出)"
```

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

### 与 Step 9 的联动（图片→用例追溯机制）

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
    action_if_failed: "返回Step 9补充用例"
```

**图片分析结果使用优先级**：
1. PRD界面截图 → UI验证用例、功能测试用例
2. PRD流程图 → 业务流程用例、异常分支用例
3. 技术方案接口图 → API参数/响应用例、边界值用例
4. 技术方案表结构图 → 数据一致性用例、DB断言用例
5. 技术方案架构图 → 集成测试用例、故障场景用例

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
        indicators: ["\"erpNo\"", "\"trackingNo\"", "\"skuList\"", "\"boxList\""]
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
    step_1: "从 Step 5 提取所有业务对象"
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
  quick_mode: "≤ 100 条用例"
  standard_mode: "≤ 300 条用例"
  deep_mode: "≤ 500 条用例"
  full_mode: "不限制，按需生成"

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

## Step 12: 覆盖验证（5项强制校验）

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

### 不达标处理
```yaml
fallback_rules:
  on_validation_failed:
    step_1: "识别缺失项，记录哪些验证项未通过"
    step_2: "返回 Step 9 扩展引擎补充缺失用例"
    step_3: "最多循环 3 次，超过则报告警告并继续"
```

---

## Step 13: 输出格式化

### 版本控制（基于日期的新方案）

**版本号格式**：`YYYY-MM-DD-N`（日期 + 当日序号）

**优点**：
- 一眼看出时间顺序
- 同一天多次生成不冲突
- 与 Git 提交历史对应
- 无需手动决定 major/minor

```yaml
version_control:
  step_1_detect: "检测历史版本（读取 versions/ 目录）"
  step_2_generate_version: "生成新版本号"
    format: "YYYY-MM-DD-N"
    examples:
      - "2025-04-10-1"   # 4月10日第1次生成
      - "2025-04-10-2"   # 4月10日第2次生成
      - "2025-04-13-1"   # 4月13日第1次生成

  step_3_move_current: "归档旧版本到 versions/"
    condition: "current/ 目录已存在（再次生成时）"
    action: "mv current/ versions/{previous_version}/"
    note: "首次生成时 current/ 不存在，跳过此步，不创建冗余副本"

  step_4_create_current: "创建新的 current/ 目录"
    structure:
      current/:               # 【当前版本】固定目录名，始终指向最新
        test-cases/          # 测试用例文件（不含版本号，简化使用）
          {需求名}-{格式标识}.{扩展名}   # 示例: 订单功能-xmind.md
          README.md          # 当前版本说明
        images/              # 图片符号链接

  step_5_generate_report: "生成版本报告"
    output:
      - "version-history.md"   # 所有版本历史总览
      - "version-latest.md"    # 最新版本与前版本的对比
```

### 目录结构对比

**旧方案（混乱）**：
```
output/
├── test-cases/              # 当前版本，但文件名带版本号
│   ├── 需求-v3.1-xmind.md   # 版本号在文件名中
│   └── README.md            # 版本历史
├── versions/
│   ├── v1.0_20250410/       # 版本号格式不一致
│   └── v2.0_20250410/       # 同一天多个版本难以区分顺序
└── version-report.md        # 仅对比两个版本
```

**新方案（清晰）**：
```
output/
├── current/                 # 【当前版本】固定目录名
│   └── test-cases/
│       ├── 需求-xmind.md    # 文件名不含版本号，始终是最新
│       └── README.md        # 当前版本信息
│
├── versions/                # 【历史版本】
│   ├── 2025-04-10-1/        # 第1次生成
│   ├── 2025-04-10-2/        # 第2次生成（同日下午）
│   ├── 2025-04-13-1/        # 4月13日生成
│   └── 2025-04-14-1/        # 4月14日生成
│
├── version-history.md       # 【版本历史总览】所有版本对比
└── version-latest.md        # 【最新对比】本次 vs 上次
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
    default: true
    import_method: "XMind -> 文件 -> 导入 -> Markdown"
    format_spec: "references/schemas/output-schema.md#XMind 思维导图格式"
    critical_rules:
      - "文件必须以 # 一级标题 开头（XMind中心节点），禁止直接从 ## 二级标题开始"
      - "用例必须使用列表形式: `- TC-XXX：`"
      - "优先级放在用例属性中: `  - **优先级**: P0`"
      - "模块带优先级标签: `## 一、[P0] 模块名`"
      - "禁止用标题形式写用例: `### TC-XXX-P0:`"
  
  xmind_file:
    description: "XMind 原生二进制文件"
    use_case: "直接用 XMind 软件打开"
    extension: ".xmind"
    generator: "scripts/output/xmind.py"
```

### 文件头部（强制）

每个测试用例文件必须以 `# 标题` 开头（XMind 思维导图中心节点），格式如下：

```markdown
# {需求名} - 测试用例

> 需求目录: {requirements/REQ-XXX-需求名称}
> 生成日期: {YYYY-MM-DD}
> 模式: {deep/full/fast}

---

## 一、[P0] 模块名
...
```

**禁止直接从 `## 二级标题` 开始**，必须有 `# 一级标题` 作为文件入口。

### 文件命名规范（强制）

**current/ 目录中的文件（无版本号）**：
```
{需求名}-{格式标识}.{扩展名}
```

| 元素 | 格式 | 示例 |
|------|------|------|
| 需求名 | 中文需求名 | `订单支持更改商品配对信息` |
| 格式标识 | xmind/excel/json/csv | `xmind` |
| 扩展名 | .md/.xlsx/.json/.xmind | `.md` |

**正确示例（current/ 目录）**：
```
订单支持更改商品配对信息-xmind.md
库存同步功能-excel.xlsx
支付接口测试-json.json
```

**versions/ 目录中的文件（保留版本号）**：
```
versions/2025-04-10-1/test-cases/订单支持更改商品配对信息-xmind.md
versions/2025-04-10-2/test-cases/订单支持更改商品配对信息-xmind.md
```

**禁止的命名**（会导致混乱）：
```
❌ 订单支持更改商品配对信息-v3.1-xmind.md     (current/ 中不需要版本号)
❌ 订单支持更改商品配对信息-XMind格式.md       (主观描述)
❌ 补充测试用例-API数据库库存.md              (无法关联需求)
❌ test-cases-final.md                        (无需求名)
```

### 歧义清单输出（非阻塞，内联到用例文件）

Step 13 输出测试用例时，如存在歧义清单则追加到用例文件末尾，作为独立模块。
清单需按类型分组展示：歧义（ambiguity）、AI 不理解（not_understood）、需确认（needs_confirmation）。

```yaml
ambiguity_output:
  condition: "extracted/ambiguities.json 存在且非空"
  action: |
    1. 读取 extracted/ambiguities.json
    2. 按 type 分组：歧义 → AI不理解 → 需确认
    3. 追加到测试用例文件末尾，作为独立章节（如 "## 十一、歧义问题清单"）
    4. 格式：AMB-XXX 编号，列表嵌套结构（类型/严重度/位置/问题/影响/建议确认方式）
    5. AI不理解项标注为"AI 不理解，需人工解答"；需确认项标注为"AI 的理解（待确认）"
    6. 不使用表格，格式与用例保持一致
  output_file: "同测试用例文件（如 需求名-xmind.md）"
  on_empty: "不生成歧义模块，不提示"
  blocking: false  # 不阻塞流程
```

---

## 强制约束

| 约束 | 规则 | 违规后果 |
|------|------|----------|
| 约束1 | 必须从 pattern-registry.md 获取路由规则 | 执行失败 |
| 约束2 | 不允许跳过步骤 | 执行失败 |
| **约束2.5** | **【新增】Step 6 技术方案分析必须执行** | **执行失败** |
| **约束2.6** | **【新增】Step 4 图片分析闸门必须通过** | **执行失败** |
| 约束3 | Risk Pattern 必须智能匹配 | 执行失败 |
| 约束4 | 覆盖率验证必须执行 | 执行失败 |
| 约束5 | Pattern 冲突必须通过 registry 解决 | 执行失败 |
| 约束6 | 输出文件必须遵循命名规范 | 执行失败 |
| 约束7 | test-cases/ 目录必须包含 README.md | 警告 |
| **约束8** | **【新增】检测到API内容时必须加载 api-test-patterns** | **执行失败** |
| **约束9** | **【新增】Step 14 知识沉淀必须执行** | **执行失败** |

---

## 执行日志输出规范（回答用户问题5）

### 目的
确保用户能实时验证每一步是否真正执行，防止"虚报"。

### 日志格式

```yaml
execution_log:
  format: |
    === Step {编号}: {名称} ===
    [时间] {YYYY-MM-DD HH:MM:SS}
    [状态] {进行中/已完成/失败/跳过}
    [输入] {本步骤的输入数据摘要}
    [动作] {具体执行的操作}
    [输出] {本步骤产出的文件/数据}
    [校验] {是否通过强制检查}
    [耗时] {秒数}
    ---

  example: |
    === Step 2: 数据提取 ===
    [时间] 2026-04-21 14:32:15
    [状态] 已完成
    [输入] 飞书wiki链接: https://upseller.feishu.cn/wiki/xxx
    [动作]
      1. 解析URL → wiki类型, token=xxx
      2. 获取tenant_access_token ✓
      3. 查询文档元数据 → 标题="库存同步诊断", 字数=3520
      4. 获取所有blocks → 共87个block
      5. 渲染Markdown → 3520字符 ✓
      6. 提取图片 → 发现7张图片
      7. 下载图片 → 7/7 成功
    [输出]
      - extracted/prd.md (3520字符)
      - extracted/prd.json (87个block)
      - extracted/images/prd/ (7张图片)
      - extracted/extraction-report.md
    [校验]
      ✓ Block数量校验: 87/87 通过
      ✓ 内容长度校验: 3520/3800 通过(92.6%)
      ✓ 图片数量校验: 7/7 通过
    [耗时] 12.3秒
    ---
```

### 每步必须打印的信息

| 步骤 | 必须打印 |
|------|----------|
| **Step 2 前置** | **去重检查结果（是否已有相同文档）、当前最大 REQ 编号、新分配的编号** |
| Step 2 | 文档标题、字数、block数、图片数、提取校验结果 |
| Step 3 | 需求名称、来源、向你确认的对话 |
| Step 4 | 图片总数、分析完成数、images-content.md路径、闸门状态 |
| Step 5 | 识别的业务对象列表、输入分类结果 |
| Step 6 | 检测到的API数、SQL表数、分类修正结果 |
| Step 7 | 加载的Pattern文件列表、匹配到的Pattern |
| Step 8 | 触发的Risk Pattern、生成的风险用例数、发现的歧义数量、blocking 项数 |
| Step 9 | 扩展生成的用例数、预算检查状态、UI断言来源 |
| Step 10 | 去重前/后数量、规范化完成状态 |
| Step 11 | P0/P1/P2/P3分布、是否达标 |
| Step 12 | 5项校验结果（通过/失败项列表，含图片覆盖） |
| Step 13 | 版本号、输出文件路径、README.md路径、歧义清单是否生成 |
| **Step 14** | **提取的实体清单、新增/变更字段、更新的知识库文件** |

### 用户可见的输出

每完成一步，向用户输出：
1. **步骤名称和状态**（绿勾/红叉）
2. **关键数据摘要**（数量、文件路径）
3. **校验结果**（通过/失败的检查项）
4. **下一步预告**

---

## 执行检查清单

### Step 2 数据提取（关键检查点）
- [ ] **【强制】去重检查：requirements/ 下是否已有相同飞书文档的提取结果？如有则复用**
- [ ] **【强制】序号唯一：使用 shell 扫描 requirements/ 取最大 REQ 编号 +1，禁止凭记忆**
- [ ] **【强制】Word/PDF文档已提取为Markdown**
- [ ] **【强制】JSON结构化数据已生成**
- [ ] **【强制】JSON结构化数据已生成**
- [ ] **【强制】检测源文档是否包含图片 → 如有则继续以下检查**
- [ ] **【强制】图片已提取到 extracted/images/ 目录**
- [ ] **【强制】图片已复制/链接到 output/images/ 目录**

### Step 4 图片分析闸门（强制阻断）
- [ ] **【强制】AI视觉分析已完成，结果保存到 extracted/images-content.md**
- [ ] **【强制】界面截图识别出字段、按钮、表单**
- [ ] **【强制】流程图识别出步骤、分支、异常路径**
- [ ] **【强制】图片分析数量 >= 实际图片数量**
- [ ] **【强制】图片分析结果已整合到prd.md或单独可用**
- [ ] **【闸门】images-content.md 不存在或为空 → 禁止进入 Step 5**

### Step 5-8 分析与路由
- [ ] Step 5: 输入分类完成？业务对象识别完成？
- [ ] **Step 6: 技术方案分析完成？【强制】**
  - [ ] 技术方案文档已提取？
  - [ ] API定义已识别？（api_definitions）
  - [ ] SQL定义已识别？（sql_definitions）
  - [ ] 分类已修正为Hybrid（如检测到API）？
- [ ] Step 7: 从 pattern-registry.md 获取路由规则？
  - [ ] 如为Hybrid类型，同时加载 api-test-patterns + business-test-patterns？
- [ ] Step 8: Risk Pattern 智能匹配完成？

### Step 9-11 生成与优化
- [ ] Step 9: 扩展引擎执行完成？预算检查通过？**【必须参考images-content.md生成UI断言用例】**
  - [ ] 界面截图中的每个字段/按钮是否生成对应测试用例？
  - [ ] 颜色/状态标识（绿/黄/红）是否有对应验证用例？
  - [ ] 收起/展开交互是否有测试覆盖？
  - [ ] 诊断建议/提示文案是否作为预期结果验证？
- [ ] **Step 8-9: 歧义问题是否已收集到 extracted/ambiguities.json？**
- [ ] Step 10: 去重与规范化完成？
- [ ] Step 11: 优先级判定完成？分布达标？

### Step 12-13 验证与输出
- [ ] Step 12: 5项覆盖率验证完成？达标？
- [ ] Step 13: 版本控制完成？
  - [ ] 版本号生成正确（YYYY-MM-DD-N 格式）？
  - [ ] 旧版本已移入 versions/{日期}/？
  - [ ] current/ 目录创建成功？
  - [ ] current/test-cases/ 文件名**不含版本号**？
  - [ ] version-history.md 已更新？
- [ ] Step 13: 输出文件命名符合规范？
- [ ] Step 13: current/README.md 已创建？

### Step 14 知识沉淀（强制 + 自动化）
- [ ] Step 14: 识别新的业务实体？
- [ ] Step 14: 识别新的 API 模式？
- [ ] Step 14: 提取测试数据样本？
- [ ] Step 14: 更新知识库文件？
- [ ] Step 14: 生成知识提取报告？
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/distill.py --all --report`
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/index.py --inject`
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/core.py`

### Step 14 输出校验
```yaml
step_9_validation:
  checks:
    - "knowledge-core.md 已更新"
    - "_indexes/ 下的索引文件已重建"
    - "涉及的实体文件已更新（updated_at 字段变化）"
    - "skill 知识副本已同步"
```

---

## 文档加载顺序

执行时按以下顺序加载文档：

### 强制加载（必须加载）

1. **execution-engine.md** — 执行入口，读取执行流程
2. **pattern-registry.md** — 获取 Pattern 路由和冲突解决规则
3. **quality-checks.md** — 加载5项强制校验规则
4. **risk-patterns.md** — 加载风险模式（Level 1）
5. **api-test-patterns.md** / **business-test-patterns.md** — 按输入类型加载（Level 2）
6. **error-patterns.md** — 加载错误模式（Level 3）
7. **deduplicate-guide.md** / **normalize-guide.md** — 加载去重和规范化规则

### 知识库上下文注入（Step 6 技术方案分析阶段）【核心增强】

**定位**：知识库不再是"被参考的文档"，而是"注入执行上下文的结构化数据"。AI 在生成用例时直接消费知识库中的字段定义、状态机、业务规则。

```yaml
knowledge_base_context_injection:
  vault_path: "knowledge/"
  trigger: "Step 6 技术方案分析"

  step_1_detect_entities:
    source: "prd.json 的 business_objects"
    action: "识别本次需求涉及的业务实体"
    example: ["Order", "Inventory"]

  step_2_load_entity_files:
    action: "读取知识库中对应实体的 YAML frontmatter + 关键内容"
    path_pattern: "knowledge/{module}.md"
    extract_from_frontmatter:
      - entity_type      # 实体类型
      - platform         # 所属平台
      - risk_level       # 风险等级 (P0/P1/P2)
      - status           # active/deprecated
      - related_entities # 关联实体列表
    extract_from_content:
      - fields           # 字段定义表格
      - state_machine    # 状态机定义
      - rules            # 业务规则 (yaml block)
      - api_list         # API 接口清单
      - defect_patterns  # 历史缺陷模式

  step_3_chain_load:
    action: "加载关联实体（related_entities 链式展开，最多2层）"
    example: "Order.related_entities = [Inventory, Product] → 同时加载 Inventory, Product"
    max_depth: 2
    purpose: "确保跨实体业务规则（如订单-库存联动）被完整覆盖"

  step_4_load_api_patterns:
    action: "读取 API 模式文件"
    path: "knowledge/common.md"
    extract:
      - module_api_list    # 按模块的接口列表
      - common_parameters  # 通用参数模式
      - response_codes     # 响应码定义

  step_5_load_defect_patterns:
    action: "读取缺陷根因库"
    path: "knowledge/common.md"
    extract:
      - root_cause_categories  # RC-001 ~ RC-009
      - applicable_mapping     # 根因与实体的映射关系

  step_6_inject_context:
    action: "将提取的数据注入 execution_context.knowledge"
    output_structure:
      execution_context:
        knowledge:
          entities:
            Order:
              risk_level: "P0"
              fields: [...]           # 字段定义
              state_machine: {...}    # 状态流转
              rules: [...]            # 业务规则
              related: ["Inventory", "Product"]
            Inventory:
              risk_level: "P0"
              fields: [...]
              state_machine: {...}
              rules: [...]
          api_patterns:
            order_module: [...]
          defect_patterns:
            applicable_rc: ["RC-001", "RC-006", "RC-008"]
          loaded_at: "2026-04-23T16:50:00"
```

### 按需加载（根据输入关键词智能匹配）

在 Step 5 输入分类阶段，分析用户输入的关键词，匹配以下专项测试文档：

```yaml
on_demand_loading:
  trigger_keywords:
    performance:
      keywords: ["性能", "并发", "大数据量", "响应时间", "压力测试", "负载测试"]
      document: "references/performance/performance-testing.md"
      priority: "P0"
      
    security:
      keywords: ["安全", "SQL注入", "XSS", "权限", "加密", "越权", "认证", "授权"]
      document: "references/security/security-testing.md"
      priority: "P0"
      
    reconciliation:
      keywords: ["对账", "财务", "汇率", "手续费", "结算", "佣金", "退款对账"]
      document: "references/finance/reconciliation-testing.md"
      priority: "P0"
      
    product_sync:
      keywords: ["商品同步", "SKU映射", "变种", "多平台同步", "图片上传", "SKU配对"]
      document: "references/products/product-sync-testing.md"
      priority: "P0"
      
    regression:
      keywords: ["回归", "冒烟测试", "影响分析", "历史缺陷", "版本验证"]
      document: "references/regression/regression-testing-guide.md"
      priority: "P1"
      
    automation:
      keywords: ["自动化", "脚本转化", "数据驱动", "页面对象", "CI/CD", "Playwright", "Selenium"]
      document: "references/automation/automation-testing-guide.md"
      priority: "P1"
      
    data_generation:
      keywords: ["测试数据", "数据生成", "数据脱敏", "正交实验", "数据驱动"]
      document: "references/data-generation/data-generation-guide.md"
      priority: "P1"
      
    defect_management:
      keywords: ["缺陷管理", "缺陷报告", "缺陷分级", "缺陷跟踪", "缺陷统计"]
      document: "references/defect-management/defect-management-guide.md"
      priority: "P2"
      
    compatibility:
      keywords: ["兼容性", "浏览器", "移动端", "分辨率", "操作系统", "浏览器兼容"]
      document: "references/compatibility/compatibility-testing.md"
      priority: "P2"
```

---

## 任务完成后清理（必须执行）

**原则**：AI 在执行任务过程中产生的临时数据，必须在任务完成后清理，不在用户本地保留。

### 清理清单

```yaml
cleanup_on_task_complete:
  temp_directories:
    - path: "temp_images/"
      description: "图片提取临时目录"
      condition: "确认图片已归档到 extracted/images/ 后可删除"
    
    - path: "/tmp/docx_extract_*/"
      description: "文档解压临时目录"
      condition: "提取完成后立即删除"
    
    - path: "output/temp/"
      description: "输出生成临时文件"
      condition: "生成完成后立即删除"
  
  temp_files:
    - pattern: "*.tmp"
      description: "所有临时文件"
    - pattern: "*.temp"
      description: "临时数据文件"
    - pattern: "*~"
      description: "备份文件"
  
  process_temp:
    - "pandoc 中间文件"
    - "Python 缓存文件 (__pycache__, *.pyc)"
    - "解压的文档内容（已提取所需数据后）"
```

### 清理命令

```bash
# 清理项目根目录下的临时目录
rm -rf temp_images/ 2>/dev/null
rm -rf output/temp/ 2>/dev/null

# 清理系统临时目录中的相关文件
rm -rf /tmp/docx_extract_* 2>/dev/null
rm -rf /tmp/test-case-* 2>/dev/null

# 清理Python缓存
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete 2>/dev/null
find . -type f -name "*.tmp" -delete 2>/dev/null
```

### 清理确认

任务结束前必须执行：
- [ ] 检查项目根目录是否有 `temp_images/` 残留
- [ ] 检查是否有 `.tmp`、`.temp` 文件残留
- [ ] 检查 `/tmp/` 中是否遗留了本次任务的临时目录
- [ ] 确认所有临时数据已清理后再结束任务

---

## Step 14: 知识提取（持续学习）

### 目的

从每次生成的测试用例中提取有价值的业务数据，沉淀到知识库，用于持续提升后续生成的准确性和覆盖率。

### 触发时机

- Step 13 输出格式化完成后

### 提取内容

```yaml
knowledge_extraction:
  business_entities:
    source: "prd.json, tech-design.json, 生成的测试用例"
    extract_fields:
      - 实体名称和描述
      - 字段列表（名称、类型、约束）
      - 状态机定义
      - 业务规则
    output: "knowledge/{module}.md"
    format: "Obsidian YAML frontmatter + Markdown"

  api_patterns:
    source: "tech-design.json 中的 api_definitions"
    extract_fields:
      - URL 模式（/api/{module}/{action}）
      - 请求参数结构
      - 响应格式
      - 错误码模式
    output: "knowledge/common.md"
    format: "Obsidian YAML frontmatter + Markdown"

  data_samples:
    source: "测试用例中的测试数据"
    extract_fields:
      - SKU 编码格式
      - 订单号格式
      - 典型测试数据值
      - 边界值样本
    output: "knowledge/{module}.md"

  platform_rules:
    source: "业务规则、校验逻辑"
    extract_fields:
      - 字段长度限制
      - 数值范围限制
      - 状态流转规则
      - 平台特定约束
    output: "knowledge/{module}.md"

  extraction_report:
    source: "本次知识提取全过程"
    output: "knowledge/reports/{YYYYMMDD}-{req_id}-知识提取.md"
    format: "Obsidian YAML frontmatter + Markdown"
```

### 提取流程

```yaml
extraction_steps:
  step_1_analyze_input:
    action: "分析本次输入的 PRD 和技术方案"
    extract:
      - 识别业务实体（Order, Inventory, Promotion等）
      - 识别 API 接口列表
      - 识别字段定义和约束
    
  step_2_compare_existing:
    action: "与现有知识库对比"
    check:
      - 实体是否已存在？
      - 字段是否有新增？
      - 规则是否有变更？
    
  step_3_update_knowledge_base:
    action: "更新知识库文件"
    rules:
      - 新实体: 创建新的 .md 文件
      - 字段新增: 追加到现有实体文件
      - 规则变更: 追加新规则，保留历史
      - API模式: 补充到 api-patterns 文件
    
  step_4_generate_report:
    action: "生成知识提取报告"
    output:
      - 本次提取的实体清单
      - 新增/变更的字段
      - 新增的业务规则
      - 更新的知识库文件列表
```

### 知识库文件更新示例

**更新 Order 实体**:
```markdown
## 新增字段（来自 REQ-XXX）

| 字段名 | 类型 | 必填 | 说明 | 来源 |
|--------|------|------|------|------|
| newField | string | N | 新字段说明 | REQ-XXX |

## 新增业务规则（来自 REQ-XXX）

```yaml
rule_id: ORDER-NEW-001
name: 新规则名称
source: REQ-XXX
description: 规则描述
```
```

### 与 Pattern 的联动

```yaml
知识驱动 Pattern 优化:
  场景: 从知识库识别到 Order 实体
  动作:
    - 自动触发 Order Risk Pattern
    - 自动触发 Inventory Risk Pattern（如有关联）
    - 自动应用订单状态机测试
    - 自动应用库存扣减测试
  
  场景: 从知识库识别到 promotion 接口
  动作:
    - 自动识别为 TK 促销活动
    - 自动应用时间边界测试
    - 自动应用自动延续测试
```

### 使用知识库提升生成质量

```yaml
场景1_字段类型识别:
  输入: "skuId 字段"
  知识库: sku-formats.md
  提升: 自动生成合法的 SKU 测试数据

场景2_状态机生成:
  输入: "订单状态流转"
  知识库: order.md 中的状态机定义
  提升: 自动生成完整的状态流转用例

场景3_API 模式识别:
  输入: "/api/order/edit-relation"
  知识库: upseller-apis.md
  提升: 自动识别为编辑配对接口，触发关联测试

场景4_业务规则应用:
  输入: "库存扣减"
  知识库: inventory.md 中的扣减规则
  提升: 自动生成并发扣减、幂等性测试
```

### 提取报告模板

```markdown
# 知识提取报告

## 本次提取摘要

- **需求**: REQ-XXX-需求名称
- **提取时间**: YYYY-MM-DD HH:mm:ss
- **知识库版本**: v1.X

## 实体更新

| 实体 | 操作 | 变更内容 |
|------|------|----------|
| Order | 更新 | 新增字段 xxx |
| Promotion | 新增 | 创建新实体文件 |

## API 模式更新

| 模块 | 新增接口 | 模式识别 |
|------|----------|----------|
| 订单 | /api/order/xxx | 编辑类接口 |

## 数据样本更新

| 类型 | 新增样本数 |
|------|-----------|
| SKU 编码 | 5 个 |

## 文件变更清单

- `business-entities/order.md` - 更新
- `business-entities/promotion.md` - 新增
- `api-patterns/upseller-apis.md` - 更新
```

---

## 任务完成后清理（必须执行）

**原则**：AI 在执行任务过程中产生的临时数据，必须在任务完成后清理，不在用户本地保留。

### 清理清单

```yaml
cleanup_on_task_complete:
  temp_directories:
    - path: "temp_images/"
      description: "图片提取临时目录"
      condition: "确认图片已归档到 extracted/images/ 后可删除"
    
    - path: "/tmp/docx_extract_*/"
      description: "文档解压临时目录"
      condition: "提取完成后立即删除"
    
    - path: "output/temp/"
      description: "输出生成临时文件"
      condition: "生成完成后立即删除"
  
  temp_files:
    - pattern: "*.tmp"
      description: "所有临时文件"
    - pattern: "*.temp"
      description: "临时数据文件"
    - pattern: "*~"
      description: "备份文件"
  
  process_temp:
    - "pandoc 中间文件"
    - "Python 缓存文件 (__pycache__, *.pyc)"
    - "解压的文档内容（已提取所需数据后）"
```

### 清理命令

```bash
# 清理项目根目录下的临时目录
rm -rf temp_images/ 2>/dev/null
rm -rf output/temp/ 2>/dev/null

# 清理系统临时目录中的相关文件
rm -rf /tmp/docx_extract_* 2>/dev/null
rm -rf /tmp/test-case-* 2>/dev/null

# 清理Python缓存
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete 2>/dev/null
find . -type f -name "*.tmp" -delete 2>/dev/null
```

### 清理确认

任务结束前必须执行：
- [ ] 检查项目根目录是否有 `temp_images/` 残留
- [ ] 检查是否有 `.tmp`、`.temp` 文件残留
- [ ] 检查 `/tmp/` 中是否遗留了本次任务的临时目录
- [ ] 确认所有临时数据已清理后再结束任务

---

## Step 15: 自动归档推送（强制）

### 目的

每次生成测试用例后，自动将本次工作成果（requirements/ 下的用例文件、图片分析、版本报告等）推送到远程仓库，确保团队其他成员可以立即获取最新用例。

### 触发时机

- Step 13 输出格式化完成后
- Step 14 知识沉淀完成后
- **强制执行，不可跳过**

### 执行命令

```bash
# 方式1: 自动检测变更并推送
python scripts/auto_push.py

# 方式2: 指定需求目录推送
python scripts/auto_push.py requirements/REQ-XXX-需求名称
```

### 推送范围

```yaml
auto_push_scope:
  include:
    - "requirements/REQ-*/**"      # 所有需求工作区
    - "test-case-writer-skill/references/knowledge/**"  # 知识库更新
  exclude:
    - "temp_images/"
    - "*.tmp"
    - "__pycache__/"
```

### 失败处理

| 失败场景 | 处理方式 |
|----------|----------|
| 无 meiyunji-new remote | 跳过推送，提示用户手动配置 |
| 无变更 | 正常结束，不提交空 commit |
| pull 冲突 | 优先保留本地新生成的用例，自动合并后推送 |
| push 被拒 | 重试一次，仍失败则提示用户手动处理 |

### 成功确认

推送完成后必须确认：
- [ ] `git log meiyunji-new/main --oneline -1` 显示最新 commit
- [ ] commit 信息包含本次 REQ 名称

---

## 注意事项

- 本文档是**唯一执行入口**，是整个系统的"大脑"
- AI 必须**严格按本文件定义的流程执行**
- 不允许跳过任何步骤，不允许更改执行顺序
- **必须从 pattern-registry.md 获取路由规则**
- **Risk Pattern 必须智能匹配**
- **覆盖率验证必须执行（5项强制校验）**
- **任务完成后必须清理临时数据，不在用户本地保留**
- **Step 14 知识提取可提升后续生成质量，建议执行**
