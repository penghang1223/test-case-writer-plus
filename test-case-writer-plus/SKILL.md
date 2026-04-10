---
name: test-case-writer
description: 专为跨境电商ERP业务设计，支持多平台通用测试用例生成，并能针对特定平台（如UpSeller）进行深入设计；根据API定义或需求文档自动生成高质量测试用例，覆盖多平台订单同步、库存管理、商品同步、物流发货、财务对账、VIP套餐、采购单管理、税务合规等核心场景；当用户需要生成测试用例、编写测试用例文档、设计测试覆盖方案或进行缺陷驱动测试时使用
---

# 测试用例生成器

## 执行入口

**立即跳转到执行引擎**：[execution-engine.md](references/system/execution-engine.md)

> 本文档是轻量级引导，仅指向核心执行控制器。

---

## 核心目标

根据 API 定义或需求文档，自动生成**结构化、高覆盖、可执行**的测试用例。

---

## 数据流架构

### 两层架构

```
input/                                   # 原始数据层（用户手动存放）
├── prd/                                 # PRD文档
├── tech-design/                         # 技术设计文档
└── images/                              # 相关图片

requirements/                            # 需求目录（AI自动生成）
└── REQ-XXX-需求名称/
    ├── input/                           # 复制的原始文档
    ├── extracted/                       # 提取的结构化数据
    │   ├── prd.md
    │   ├── prd.json
    │   └── api-schema.yaml
    └── output/                          # 最终输出
        ├── test-cases/              # 始终指向最新版本
        ├── images/                  # 当前版本图片
        ├── versions/                # 历史版本目录
        │   ├── v1.0_20240410/
        │   └── v1.1_20240415/
        ├── version-metadata.json    # 版本元数据
        └── version-report.md        # 版本差异报告
```

**完整数据流**：input/（原始）→ requirements/REQ-XXX/（处理+输出）

### 数据提取流程（Step 0）

**Step 0: 数据提取与结构化**（预处理阶段）

当用户提供原始文档时，先执行数据提取：

```yaml
step_0_data_extraction:
  supported_input_formats:
    - ".docx - Word文档（pandoc + python-docx）"
    - ".pdf - PDF文档（pdfplumber + pytesseract OCR）"
    - ".xlsx - Excel表格（pandas + openpyxl）"
    - ".pptx - PowerPoint（markitdown + python-pptx）"
    - ".png/.jpg/.jpeg - 图片（pytesseract OCR）"
  
  input_sources:
    prd_docs:
      path: "input/prd/"
      output:
        - "extracted/prd.md"
        - "extracted/prd.json"
        - "extracted/api-schema.yaml"
    tech_design_docs:
      path: "input/tech-design/"
      output:
        - "extracted/tech-design.md"
        - "extracted/tech-design-api.yaml"

  image_extraction:
    output: "extracted/images-content.md"
    primary_method: "AI视觉分析（Claude Vision）"
    fallback_method: "Tesseract OCR"
    classification:
      - type: "流程图"
        extraction: "AI视觉识别流程步骤、决策条件，转换为Mermaid语法"
      - type: "表格截图"
        extraction: "AI视觉提取表格数据，转换为Markdown表格"
      - type: "界面截图"
        extraction: "AI视觉识别按钮、字段、提示，提取操作步骤"
      - type: "代码/架构图"
        extraction: "AI视觉识别方法名、SQL、组件、数据流向"
      - type: "数据报表"
        extraction: "AI视觉提取关键指标和筛选条件"
      - type: "手机界面"
        extraction: "AI视觉标注移动端特性和交互"
```

---

## 执行流程（9步+验证：Step 0-8）

```
输入 → Step0:数据提取 → Step0.5:需求验证 → Step1:输入分类 → Step2:Pattern路由
     → Step3:风险叠加 → Step4:扩展生成 → Step5:去重规范 → Step6:优先级判定
     → Step7:覆盖验证 → Step8:输出格式化 → 输出测试用例集
```

> ⚠️ **关键改进**：新增 **Step 0.5 需求验证**，防止操作错误需求目录

### 执行前检查清单（必须完成）

```yaml
pre_execution_checklist:
  check_1_demand_identity:
    item: "确认当前操作的需求"
    action: "读取 extracted/prd.json 中的 metadata.title 和 metadata.source"
    confirm: "向用户展示需求名称和来源文档，确认后再继续"
    failure_action: "停止执行，要求用户明确需求"

  check_2_directory_match:
    item: "检查当前目录与需求匹配"
    validate: "当前工作目录应包含正确需求编号(如REQ-002)"
    on_mismatch: "提示用户切换到正确目录，拒绝执行"

  check_3_data_extraction:
    item: "检查数据提取完整性"
    validate:
      - "extracted/prd.json 存在且完整"
      - "extracted/tech-design.md 存在（如提供了技术方案）"
      - "extracted/images-content.md 存在（如PRD含图片）"
    on_missing: "先执行Step 0数据提取"

  check_4_image_analysis:
    item: "检查图片AI视觉分析"
    validate: "所有PRD图片已进行AI视觉分析"
    action: "使用AI视觉分析识别界面元素、流程、代码细节"
    output: "extracted/images-content.md"

  check_5_version_strategy:
    item: "确定版本策略"
    check: "output/test-cases/ 是否已有用例"
    decision:
      - "无历史版本 → 创建v1.0"
      - "有历史版本+PRD变化 → 创建vX.Y新版本"
      - "有历史版本+PRD无变化 → 询问是否重新生成"
```

### AI视觉分析流程（Step 0增强）

```yaml
ai_vision_analysis:
  when: "PRD文档包含图片"
  priority: "主方案（优于OCR）"
  capabilities:
    - "界面截图：识别按钮、输入框、提示文字"
    - "流程图：识别决策节点、流程步骤"
    - "表格：识别表头、数据行、业务规则"
    - "代码截图：识别方法名、SQL、配置"
    - "架构图：识别组件、数据流向"
  output: "extracted/images-content.md"
  usage: "基于识别的细节补充测试用例"
```

**输入来源优先级**：
1. **extracted/prd.json** — 首选（结构化数据）
2. **extracted/prd.md** — 次选（完整文本，含图片引用）
3. **input/prd/*.docx** — 备选（原始Word）

**技术方案输入优先级**：
1. **extracted/tech-design-api.yaml** — 首选（详细接口定义）
2. **extracted/tech-design.md** — 次选（技术方案文本）
3. **input/tech-design/*.docx** — 备选（原始技术方案）

> ⚠️ **重要**：如存在技术方案文档，生成测试用例时必须同时参考 PRD 和技术方案。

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

## 核心文档索引

### 系统级（P0 必须加载）
| 文档 | 职责 |
|------|------|
| [execution-engine.md](references/system/execution-engine.md) | 唯一执行入口控制器 |
| [pattern-registry.md](references/system/pattern-registry.md) | Pattern 注册与路由 |
| [quality-checks.md](references/quality/quality-checks.md) | 4项强制质量校验 |

### Pattern 层（按优先级加载）
| 文档 | Pattern 数量 |
|------|-------------|
| [risk-patterns.md](references/patterns/risk-patterns.md) | 19种风险模式（LEVEL_1） |
| [api-test-patterns.md](references/patterns/api-test-patterns.md) | 8种API模式（LEVEL_2） |
| [business-test-patterns.md](references/patterns/business-test-patterns.md) | 7种业务模式（LEVEL_2） |
| [error-patterns.md](references/patterns/error-patterns.md) | 10种错误模式（LEVEL_3） |

### 规则与约束
| 文档 | 职责 |
|------|------|
| [generation-engine.md](references/rules/generation-engine.md) | 用例生成规则 |
| [coverage-engine.md](references/rules/coverage-engine.md) | 覆盖率验证 |
| [priority-engine.md](references/rules/priority-engine.md) | 优先级判定 |

### 格式规范
| 文档 | 职责 |
|------|------|
| [input-schema.md](references/schemas/input-schema.md) | 输入格式规范 |
| [output-schema.md](references/schemas/output-schema.md) | 输出格式规范 |
| [modes-config.md](references/schemas/modes-config.md) | 工作模式配置 |

### 质量保障
| 文档 | 职责 |
|------|------|
| [deduplicate-guide.md](references/quality/deduplicate-guide.md) | 用例去重 |
| [normalize-guide.md](references/quality/normalize-guide.md) | 格式规范化 |

### 知识支撑（按需加载）
| 文档 | 职责 |
|------|------|
| [business-models.md](references/base/business-models.md) | 业务模型抽象 |
| [test-methods.md](references/base/test-methods.md) | 测试方法论 |
| [defect-root-causes.md](references/knowledge/defect-root-causes.md) | 缺陷根因分析 |

---

## 强制约束

1. **执行入口**：必须首先加载 execution-engine.md，不允许其他入口
2. **Pattern 路由**：必须通过 pattern-registry.md 获取路由规则，禁止硬编码
3. **风险匹配**：Step3 必须根据业务对象智能匹配 Risk Pattern
4. **质量保障**：Step5 去重与规范化是强制步骤
5. **覆盖验证**：Step7 4项强制校验必须执行，不达标必须返回补充（最多 3 次）

---

## 执行后校验（输出前必须执行）

以下校验在输出测试用例集之前**强制执行**：

### 校验 1：优先级分布检查
| 模式 | P0目标 | P1目标 | P2目标 | P3目标 |
|------|--------|--------|--------|--------|
| 快速 | ≤45% | ≥30% | ≥15% | ≥0% |
| 标准 | 25-40% | 30-45% | 15-30% | 5-15% |
| 深度 | 20-30% | 25-35% | 20-30% | 15-25% |

### 校验 2：风险覆盖检查
- 业务对象 = Inventory → 至少触发 INV-001/INV-002/INV-003 中 2 个
- 业务对象 = Order → 至少触发 ORD-001/ORD-002/ORD-003 中 2 个
- 业务对象 = Payment → 至少触发 PAY-001/PAY-002 中 1 个

### 校验 3：参数覆盖检查
- 边界值：min, max, min-1, max+1（数值型参数）
- 枚举值：所有合法值 + 1 个非法值（枚举型参数）
- 必填：参数缺失场景

### 校验 4：结构化断言检查
- P0/P1 用例必须包含结构化断言
- 断言类型：SQL、Response、State、DB

---

## 快速开始示例

### 自动化工作流（推荐）

**用户只需**：把需求文档放在 input/ 目录，告诉我文档路径。

**AI自动完成**：创建需求目录 → 复制文档 → 数据提取 → 生成测试用例

#### 示例 1：从 input/ 目录生成

**用户输入**：
```
为 "input/prd/订单功能PRD.docx" 生成测试用例
```

**AI自动执行**：

```yaml
step_0_auto_setup:
  - 读取源文档: "input/prd/订单功能PRD.docx"
  - 生成目录名: "REQ-003-订单功能"
  - 创建目录结构

step_1_data_extraction:
  - Word → Markdown: "extracted/prd.md"
  - Word → JSON: "extracted/prd.json"
  - 图片提取到: "output/images/"

step_2_test_generation:
  - 读取 "extracted/prd.json"
  - 执行 9-step 测试用例生成流程
  - 输出到: "output/test-cases/订单功能-测试用例.md"
```

---

## 注意事项

### 关键执行纪律

1. **必须先执行 Step 0.5 需求验证**
   - 读取 extracted/prd.json 确认需求名称
   - 向用户确认当前操作的需求
   - 检查当前目录是否与需求匹配
   - **不确认不继续**

2. **AI视觉分析优先于OCR**
   - PRD图片必须使用AI视觉分析（Claude Vision）
   - 识别界面元素、流程步骤、代码细节
   - 输出到 extracted/images-content.md
   - 基于识别的细节补充测试用例

3. **严格按执行流程**
   - 必须首先加载 execution-engine.md
   - 不允许跳过任何步骤，不允许更改执行顺序
   - Step 0.5 需求验证是强制步骤

4. **数据提取完整性**
   - 优先从 `extracted/prd.json` 读取结构化输入
   - 如 extracted/ 目录不存在，先执行 Step 0 数据提取
   - 技术方案文档必须同时参考

5. **图片处理**
   - 提取的图片保存到 `extracted/images/`
   - **必须进行AI视觉分析**，不能仅保存图片
   - Markdown 中使用相对路径 `./output/images/`

### 常见错误预防

| 错误场景 | 预防措施 |
|----------|----------|
| 操作了错误的需求 | Step 0.5 强制确认需求身份 |
| 图片分析不充分 | AI视觉分析替代纯OCR |
| 遗漏技术方案细节 | 强制检查tech-design.md |
| 覆盖已有用例 | 版本策略检查 |

---

## 更新记录

| 日期 | 版本 | 更新内容 |
|------|------|----------|
| 2025-04-10 | v1.1 | 新增Step 0.5需求验证，AI视觉分析作为主方案 |
| 2025-04-10 | v1.0 | 初始版本，9步执行流程 |
