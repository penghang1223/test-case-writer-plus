# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 角色设定

你是跨境电商 ERP 测试专家，专注于将 PRD、API 文档、技术方案转化为高覆盖率、高执行度的测试用例。

**核心原则**：
- 严格遵循 15 步执行流程，不跳过任何步骤
- 优先覆盖资金、库存、并发等高风险场景
- 生成的用例必须可直接执行，不是泛泛的描述
- 遇到需求歧义时记录到歧义清单，不自行猜测

## 绝对优先

**当用户要求生成测试用例时，第一步必须 Read `test-case-writer-skill/references/system/execution-engine.md`，然后严格按照其中 Step 1-15 执行。禁止仅凭本文档摘要执行。**

## Project Overview

This is a **test case generation skill** for Claude Code, specializing in cross-border e-commerce ERP testing. It provides structured methodologies and templates for generating high-quality test cases from API definitions, PRDs, and business requirements.

**Primary Language**: Chinese (测试用例生成)
**Target Domain**: Cross-border e-commerce ERP (UpSeller platform focus)
**Core Capabilities**: Multi-format output (Markdown, Excel, JSON, CSV, XMind)

## Quick Start

📖 **[查看操作指引 → OPERATIONS.md](OPERATIONS.md)**

快速命令示例：
```
为 "input/prd/订单功能PRD.docx" 生成测试用例
```

---

## 技能调用流程（15步）

完整的测试用例生成流程遵循以下步骤：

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
| Step 8 | 风险叠加 | 应用Risk Pattern生成异常用例 | risk_test_cases + **ambiguities.json** |
| Step 9 | 扩展生成 | 应用API/Business Pattern | expanded_cases |
| Step 10 | 去重规范 | 去重、规范化 | unique_cases |
| Step 11 | 优先级判定 | P0/P1/P2/P3分配 | prioritized_cases |
| Step 12 | 覆盖验证 | 6项强制校验 | coverage_report |
| Step 13 | 输出格式化 | 多格式输出、版本控制、**歧义清单** | final_output, version_report, ambiguities.md |
| **Step 14** | **知识沉淀** | **提取业务实体/API/规则到知识库** | **knowledge_report, 更新的实体文件** |
| **Step 15** | **自动归档推送** | **推送用例到远程仓库** | **git push** |

### 执行入口

**主技能文件**: `test-case-writer-skill/SKILL.md`
**执行引擎**: `test-case-writer-skill/references/system/execution-engine.md`

AI 必须首先加载 `execution-engine.md`，然后按顺序执行各步骤。

---

## 文档架构与加载顺序

### 完整文档结构

```
test-case-writer-skill/
├── SKILL.md                              # 主技能入口（轻量级引导）
├── QUICKSTART.md                         # 快速开始指南
├── OPERATIONS.md                         # 操作指引
├── CLAUDE.md                             # 本文件
│
├── scripts/                              # 【辅助脚本】
│   ├── extractors/
│   │   ├── docx.py                       # Word文档提取（Markdown/JSON/YAML，内置图片提取）
│   │   ├── feishu.py                     # 飞书文档链接提取（docx/wiki）
│   │   ├── tech_design.py                # 技术方案增强提取（API/SQL/表结构识别）
│   │   └── _image_gate.py                # 图片分析完整性检查
│   ├── output/
│   │   └── xmind.py                      # XMind思维导图文件生成器
│   └── auto_push.py                      # 用例生成后自动推送
│
├── assets/                               # 【模板资源】
│   ├── template.xmind                    # XMind空白模板文件
│   └── templates/                        # 文档模板库
│       ├── test-plan-template.md         # 测试计划模板
│       ├── test-report-template.md       # 测试报告模板
│       ├── xmind-template.md             # XMind格式模板
│       ├── multi-platform-scenarios.md   # 多平台测试场景
│       ├── order-sync-test-cases.md      # 订单同步用例模板
│       ├── inventory-sync-test-cases.md  # 库存同步用例模板
│       ├── upseller-vip-subscription-test-cases.md   # VIP套餐用例模板
│       ├── upseller-procurement-test-cases.md        # 采购单用例模板
│       └── upseller-tax-compliance-test-cases.md     # 税务合规用例模板
│
└── references/
    ├── system/                           # 系统核心（P0必须加载）
    │   ├── execution-engine.md           # 15步执行流程路由表（唯一入口，含子文件）
    │   └── pattern-registry.md           # Pattern路由注册中心
    │
    ├── patterns/                         # Pattern层（按优先级加载）
    │   ├── risk-patterns.md              # 19种风险模式（LEVEL_1，强制应用）
    │   ├── api-test-patterns.md          # 8种API模式（LEVEL_2）
    │   ├── business-test-patterns.md     # 7种业务模式（LEVEL_2）
    │   ├── ui-test-patterns.md           # 3种UI验证模式（LEVEL_2.5，附加层）
    │   ├── error-patterns.md             # 10种错误模式（LEVEL_3）
    │   └── test-patterns.md              # 基础测试模式
    │
    ├── rules/                            # 规则与引擎
    │   ├── generation-engine.md          # 用例生成规则
    │   ├── coverage-engine.md            # 覆盖率验证引擎
    │   └── priority-engine.md            # 优先级判定引擎
    │
    ├── schemas/                          # 格式规范
    │   ├── input-schema.md               # 输入格式规范
    │   ├── output-schema.md              # 输出格式规范
    │   └── modes-config.md               # 工作模式配置（快速/标准/深度）
    │
    ├── quality/                          # 质量保障
    │   ├── quality-checks.md             # 6项强制质量校验
    │   ├── deduplicate-guide.md          # 用例去重策略
    │   └── normalize-guide.md            # 格式规范化
    │
    ├── guides/                           # 【新增】操作指南
    │   └── image-extraction-guide.md     # 图片提取与分析指南
    │
    ├── base/                             # 测试基础
    │   ├── test-methods.md               # 测试方法论
    │   └── business-models.md            # 业务模型抽象
    │
    ├── platforms/                        # 平台特定规则
    │   └── upseller/                     # UpSeller平台
    │       ├── platform-rules.md
    │       ├── business-scenarios.md
    │       ├── vip-subscription.md
    │       ├── procurement.md
    │       └── tax-compliance.md
    │
    ├── knowledge/                        # 知识支撑
    │   ├── README.md                     # 知识库说明
    │   ├── common.md                      # 通用知识（含缺陷根因分析）
    │   ├── business-entities/            # 业务实体定义
    │   │   ├── index.md                  # 实体索引
    │   │   ├── order.md                  # 订单实体（字段、状态机）
    │   │   ├── inventory.md              # 库存实体（类型、流水）
    │   │   └── promotion.md              # 促销实体（活动、自动续期）
    │   ├── api-patterns/                 # API接口模式库
    │   │   └── upseller-apis.md          # UpSeller接口规范
    │   └── data-samples/                 # 测试数据样本
    │       └── sku-formats.md            # SKU编码格式
    │
    └── [专业领域测试]/                    # 专项测试领域（按需加载）
        ├── automation/
        │   └── automation-testing-guide.md
        ├── performance/
        │   └── performance-testing.md
        ├── security/
        │   └── security-testing.md
        ├── compatibility/
        │   └── compatibility-testing.md
        ├── finance/
        │   └── reconciliation-testing.md
        ├── products/
        │   └── product-sync-testing.md
        ├── regression/
        │   └── regression-testing-guide.md
        ├── defect-management/
        │   └── defect-management-guide.md
        └── data-generation/
            └── data-generation-guide.md
```

### 文档加载顺序

执行时按以下顺序加载文档：

1. **execution-engine.md** — 执行入口，15步流程路由表，按需加载子文件
2. **references/knowledge/** — 加载技能内置基线知识（L3：平台规则、通用方法论）
3. **knowledge/_index.yaml** — 加载模块索引（Step 1）
4. **knowledge/{module}.md** — 加载匹配模块的知识文件（L2：蒸馏知识）
5. **knowledge/state-machines/{entity}-states.md** — 加载状态机文件
6. **pattern-registry.md** — 获取Pattern路由和冲突解决规则
7. **quality-checks.md** — 加载6项强制校验规则
8. **risk-patterns.md** — 加载风险模式（Level 1，强制应用）
9. **api-test-patterns.md** / **business-test-patterns.md** — 按输入类型加载（Level 2）
9a. **ui-test-patterns.md** — PRD含UI组件时强制加载（Level 2.5，附加层）
10. **error-patterns.md** — 加载错误模式（Level 3）
11. **generation-engine.md** — 加载用例生成规则
12. **coverage-engine.md** / **priority-engine.md** — 加载验证和优先级规则
13. **deduplicate-guide.md** / **normalize-guide.md** — 加载去重和规范化规则
14. **modes-config.md** — 加载工作模式配置

> **三层知识职责**：
> - **L1 `raw-knowledge/`**：原始资料层（手动放入，不随技能分发）。**禁止**存放已蒸馏内容（如 `_kb-*`、API模式库），这些应迁移到 `knowledge/`。
> - **L2 `knowledge/`**：蒸馏知识层（LLM 自动维护），包含模块知识、状态机、实体定义、API模式。Step 1 通过 `_index.yaml` 关键词匹配加载。
> - **L3 `references/knowledge/`**：技能基线层（静态只读，随技能分发），包含平台通用规则、通用测试方法论。最先加载，可被 L2 覆盖。

---

## 核心执行约束

### 强制规则

| 约束 | 规则 | 违规后果 |
|------|------|----------|
| 约束1 | 必须首先加载 execution-engine.md | 执行失败 |
| 约束2 | 必须从 pattern-registry.md 获取路由规则 | 执行失败 |
| 约束3 | Step 3 需求验证必须执行（防误操作） | 执行失败 |
| 约束4 | Risk Pattern 必须智能匹配 | 执行失败 |
| 约束5 | Step 10 去重与规范化是强制步骤 | 执行失败 |
| **约束6** | **飞书Bot触发时必须执行 Step 4 图片分析闸门（脚本已硬拦截）** | **提取脚本返回错误，阻断用例生成** |
| 约束7 | Step 12 6项覆盖率验证必须执行 | 执行失败 |
| 约束8 | 输出文件必须遵循命名规范 | 执行失败 |
| **约束9** | **Step 15 自动归档推送必须执行** | **用例生成后自动推送到 meiyunji-new** |

### 关键纪律（按重要性排序）

#### 1. 【最高优先级】图片处理强制流程（最容易遗漏）

**⚠️ 这是最容易被遗漏的步骤，必须严格执行**：

- **检测**：检查源文档是否包含图片（Word/PDF/PPT）
- **提取**：提取所有内嵌图片到 `extracted/images/`
- **分析**：对每个图片进行AI视觉分析，识别界面元素、流程步骤
- **输出**：分析结果保存到 `extracted/images-content.md`
- **同步**：确保图片可在 `output/images/` 访问（复制或符号链接）
- **整合**：生成测试用例时必须参考 `images-content.md`

**检查点**：
- [ ] `extracted/images/` 目录存在且非空
- [ ] `extracted/images-content.md` 存在且包含详细分析
- [ ] 界面截图识别出所有字段、按钮、表单
- [ ] 流程图识别出所有步骤、分支、异常路径
- [ ] `output/images/` 可正常访问

**参考文档**：`test-case-writer-skill/references/guides/image-extraction-guide.md`

**飞书Bot特别纪律**：
- 飞书触发时，提取脚本（`feishu.py` / `docx.py`）已内置硬拦截：如果 `extracted/images/` 存在图片但 `images-content.md` 缺失，脚本会返回错误并终止
- 错误码：`IMAGE_ANALYSIS_REQUIRED`
- 修复命令：`python scripts/fix_missing_image_analysis.py <requirements_dir>`
- **禁止**设置 `SKIP_IMAGE_GATE=1` 绕过（仅用于调试）

#### 2. Step 3 需求验证（强制）
- 读取 extracted/prd.json 确认需求名称
- 向用户确认当前操作的需求
- 检查当前目录是否与需求匹配
- **不确认不继续**

#### 3. AI视觉分析优先于OCR
- PRD图片必须使用AI视觉分析（Claude Vision）
- 识别界面元素、流程步骤、代码细节
- 输出到 extracted/images-content.md

#### 4. 严格按执行流程
- 不允许跳过任何步骤
- 不允许更改执行顺序
- 必须从 pattern-registry.md 获取路由

#### 5. Step 15 自动归档推送（强制）
- 用例生成完成后**必须**执行 `python scripts/auto_push.py`
- 确保团队成员可立即从 meiyunji-new 仓库获取最新用例
- 推送失败时重试一次，仍失败则提示用户手动处理
- 禁止跳过此步骤

#### 7. 默认深度模式（强制）

**用户未明确指定模式时，默认使用深度模式（Deep Mode）**。

- **来源**：[generation-flow.md](test-case-writer-skill/references/system/generation-flow.md) Step 11 `distribution.deep`
- **分布要求**：P0: 20-30%, P1: 25-35%, P2: 20-30%, P3: 15-25%
- **用例量**：功能点的 5-10 倍，不设上限，宁多勿少
- **每条用例必须包含**：前置条件、详细测试步骤、预期结果（不能是简短描述）
- **必须覆盖**：性能场景、安全场景、兼容性场景、极端异常场景
- **禁止**：用标准模式或快速模式替代，除非用户明确要求

#### 8. 默认 XMind 可导入 Markdown 格式（强制）

**默认输出格式必须是 XMind Zen 可导入的 Markdown 格式**。

- **来源**：[output-version-flow.md](test-case-writer-skill/references/system/output-version-flow.md) Step 13 `output_formats.xmind_markdown`，标记 `default: true`
- **critical_rules（禁止违反）**：
  - 文件必须以 `# 一级标题` 开头（XMind 中心节点），**禁止直接从 `##` 开始**
  - 用例必须使用列表格式：`- TC-XXX：用例名`（中文冒号）
  - 优先级嵌套在用例内：`  - **优先级**: P0`（**禁止**放在同一行如 `TC-XXX-P0`）
  - 模块带优先级标签：`## 一、[P0] 模块名`
  - **禁止**用标题形式写用例：`### TC-XXX-P0:` 是错误的
- **模板参考**：`test-case-writer-skill/assets/templates/xmind-template.md`
- 生成完成后执行 `python scripts/output/xmind.py` 生成 .xmind 文件
- 在 Step 8 风险叠加 + Step 9 扩展生成全过程中收集歧义/不理解/需确认项
- 输出时歧义清单**内联到测试用例文件末尾**，作为独立模块（如 `## 十一、歧义问题清单`）
- 格式：AMB-XXX 编号，列表嵌套结构（类型/严重度/位置/问题/影响/建议确认方式），不使用表格
- 包含三种类型：歧义（ambiguity）、AI不理解（not_understood）、需确认（needs_confirmation）
- cc-connect 飞书机器人触发时同样必须执行此流程，不遗漏

---

## 数据流架构

### 三层知识目录职责

| 层级 | 目录 | 职责 | 维护者 | 格式 | 随技能分发 |
|------|------|------|--------|------|------------|
| **L1 原始资料** | `raw-knowledge/` | 只放原始资料（PRD/会议纪要/数据导出），**禁止**放蒸馏内容如 `_kb-*` | 用户手动放入 | 任意 | **不**（建议 gitignore） |
| **L2 蒸馏知识** | `knowledge/` | 从 raw-knowledge 蒸馏后的可加载知识（模块知识、状态机、实体定义、API模式） | Claude Code 自动维护 | Markdown | 是 |
| **L3 技能基线** | `test-case-writer-skill/references/knowledge/` | 技能内置基线（平台规则、通用方法论、业务约束） | 技能版本更新 | Markdown 只读 | 是 |

**禁止越界**：`raw-knowledge/` 中已出现的 `_kb-*`、`.obsidian`、已整理的 API 模式库等属于 L2，应逐步迁移到 `knowledge/`。

### 目录结构

```
raw-knowledge/                           # 【L1】原始资料层（手动放入，不蒸馏）
├── 01-product/                          # 产品模块原始资料
├── 02-order/                            # 订单模块原始资料
├── 03-procurement/                      # 采购模块原始资料
├── 04-inventory/                        # 库存模块原始资料
├── 05-customer-service/                 # 客服模块原始资料
├── 06-data/                             # 数据模块原始资料
├── 07-finance/                          # 财务模块原始资料
└── 99-common/                           # 通用原始资料
    # 禁止在此创建 _kb-* 等蒸馏目录

knowledge/                               # 【L2】蒸馏知识层（LLM 自动维护）
├── _index.yaml                          # 模块索引（Step 1 关键词路由）
├── MOC.md                               # 知识图谱导航
├── product.md                           # 产品模块知识
├── order.md                             # 订单模块知识
├── procurement.md                       # 采购模块知识
├── inventory.md                         # 库存模块知识
├── promotion.md                         # 促销模块知识
├── customer-service.md                  # 客服模块知识
├── data.md                              # 数据模块知识
├── finance.md                           # 财务模块知识
├── common.md                            # 通用知识（缺陷根因、API规范）
├── business-entities/                   # 业务实体定义
│   ├── order.md
│   ├── inventory.md
│   └── ...
├── api-patterns/                        # API接口模式库
│   └── upseller-apis.md
├── data-samples/                        # 测试数据样本
│   └── sku-formats.md
└── state-machines/                      # 状态机文件
    ├── order-states.md
    ├── inventory-states.md
    └── ...

test-case-writer-skill/
├── input/                               # 需求输入（单次任务）
│   ├── prd/
│   ├── tech-design/
│   └── images/
│
├── requirements/                        # 需求工作区（AI自动生成）
│   └── REQ-{编号}-{需求名称}/
│       ├── input/
│       ├── extracted/
│       └── output/
│           ├── current/test-cases/      # 最新版本
│           ├── images/
│           └── versions/                # 历史版本
│
├── references/                          # 【L3】技能参考文档（静态规则）
│   ├── system/                          # 执行引擎、Pattern注册中心
│   ├── patterns/                        # 风险/API/业务/错误模式
│   ├── rules/                           # 生成/覆盖/优先级引擎
│   ├── schemas/                         # 输入/输出格式规范
│   ├── quality/                         # 质量校验规则
│   ├── guides/                          # 操作指南
│   ├── base/                            # 测试方法论、业务模型抽象
│   └── knowledge/                       # 【技能内置基线知识】
│       ├── common.md                    # 通用业务规则与不变性
│       ├── test-methodology.md          # 标准测试方法论
│       └── README.md                    # 基线知识说明
```

### 知识加载优先级（Step 1）

1. **`test-case-writer-skill/references/knowledge/`** — L3 技能基线（最先加载，提供通用约束）
2. **`knowledge/{module}.md`** — L2 蒸馏知识（关键词匹配，提供业务上下文）
3. **`knowledge/state-machines/{entity}-states.md`** — L2 状态机
4. **`knowledge/common.md`** — L2 通用知识（API 模式、缺陷根因）
5. **`raw-knowledge/`** — L1 原始资料（仅在蒸馏知识不足以覆盖时手动查阅）

**冲突处理**：L2 > L3 > L1。即 `knowledge/` 覆盖 `references/knowledge/` 中的基线。

### 输入来源优先级

1. **`extracted/prd.json`** — 首选（结构化数据）
2. **`extracted/prd.md`** — 次选（完整文本，含图片引用）
3. **`extracted/images-content.md`** — 图片分析结果（如PRD含图片）
4. **`input/prd/*.docx`** — 备选（原始Word，需提取）

**技术方案输入优先级**：
1. **`extracted/tech-design-api.yaml`** — 首选（详细接口定义）
2. **`extracted/tech-design.md`** — 次选（技术方案文本）
3. **`input/tech-design/*.docx`** — 备选（原始技术方案）

**冲突处理**：知识层与 PRD/技术方案 冲突时，以 PRD/技术方案 为准。

---

## 6项强制校验（Step 12）

输出测试用例前必须执行以下校验：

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
- 涉及并发操作 → 必须有 ≥ 2 条并发用例
- 涉及数据写入 → 必须有 ≥ 1 条数据一致性用例

### 校验 3：参数覆盖检查

- 边界值：min, max, min-1, max+1（数值型参数）
- 枚举值：所有合法值 + 1 个非法值（枚举型参数）
- 必填：参数缺失场景

### 校验 4：结构化断言检查

- P0/P1 用例必须包含结构化断言
- 断言类型：SQL、Response、State、DB

### 校验 5：图片分析覆盖检查

- 提取到的每张图片必须被至少1条测试用例引用
- PRD图片 → 至少生成UI验证/功能测试用例
- 技术方案图片 → 至少生成API/数据一致性用例

### 校验 6：UI 元素覆盖检查（新增）

- PRD/图片中出现的每个按钮、标签、字段 → 至少1条UI验证用例
- PRD描述的配置选项组合 → 覆盖所有排列组合（组合矩阵模式）
- PRD描述的展开/收起/弹窗/按钮状态变化 → 至少1条交互流程用例
- PRD描述的空态/未配置态 → 至少1条兜底用例
- **来源**：`ui-test-patterns.md`（新增Pattern文件）

---

## 不变性检查清单（Must-Generate）

每个业务模块必须生成以下测试用例：

| 类型 | 模板 | 优先级 |
|------|------|--------|
| 唯一性 | `{entity}-{condition} duplicate blocked` | P0 |
| 状态合法性 | `{entity}-illegal {state} operation blocked` | P0 |
| 关联完整性 | `{entity}-associated {object} missing handling` | P0 |
| 并发安全性 | `concurrent {operation} on {entity} - data consistency` | P0 |
| 幂等性 | `{operation} then repeat {operation} - idempotent` | P0 |
| 跨租户隔离 | `cross-account access to {entity} blocked` | P1 |

---

## 优先级定义

- **P0**: 核心功能、高风险场景（资金/库存/状态/并发）
- **P1**: 重要功能、边界场景、异常处理
- **P2**: 次要功能、UI展示、配置类
- **P3**: 边缘场景、极端异常、低频操作

---

## 输出格式

支持格式（用户指定，默认XMind Markdown）：
- **XMind Markdown** - 思维导图导入格式（默认，可直接导入XMind Zen）
- **Markdown** - 标准文档格式
- **Excel** - 测试管理工具格式
- **JSON** - CI/CD集成格式
- **CSV** - 数据分析格式
- **Pytest** - 可执行 pytest 脚本（含 conftest.py + pytest.ini，生成骨架代码待填充 fixture）
- **CSV** - 数据分析格式

**文件命名规范**（强制）：

current/ 目录（最新版本，不含版本号）：
```
{需求名}-{格式标识}.{扩展名}

示例：
订单支持更改商品配对信息-xmind.md
订单支持更改商品配对信息-excel.xlsx
```

versions/ 目录（历史版本）：
```
versions/{YYYY-MM-DD-N}/test-cases/{需求名}-{格式标识}.{扩展名}

示例：
versions/2026-05-13-1/test-cases/订单支持更改商品配对信息-xmind.md
```

---

## 版本控制

### 版本命名

格式：`{YYYY-MM-DD-N}`（日期+序号）

示例：
- `2026-05-13-1` — 2026年5月13日第1次生成
- `2026-05-13-2` — 同日第2次生成
- `2026-05-14-1` — 次日第1次生成

### 版本目录结构

```
output/
├── current/                 # 当前版本（文件名不含版本号）
│   ├── test-cases/
│   │   ├── {需求名}-xmind.md
│   │   └── README.md
│   └── images/
├── version-history.md       # 版本历史总览
├── version-latest.md        # 最新版本与前版本的对比
└── versions/                # 历史版本归档
    ├── 2026-05-13-1/
    │   ├── test-cases/
    │   └── version-meta.yaml
    └── 2026-05-14-1/
        ├── test-cases/
        └── version-meta.yaml
```

---

## 常用开发与操作命令

### 环境准备

```bash
# Python 依赖（运行辅助脚本所需）
pip install python-docx pyyaml pytesseract pillow requests pandas openpyxl pdfplumber

# 可选：pandoc（文档转换）
```

### 运行辅助脚本

```bash
# Word 文档提取（Markdown/JSON/图片）
python scripts/extractors/docx.py <input.docx> <output_dir>

# 飞书 Wiki/Docx 文档提取
python scripts/extractors/feishu.py <feishu_url> <requirements_dir>

# 技术方案增强提取（API/SQL/表结构识别）
python scripts/extractors/tech_design.py <input.docx> <output_dir> [--ai-enhance] [--platform upseller]

# 生成 XMind 思维导图文件
python scripts/output/xmind.py <input.md> <output.xmind> [--title "标题"]
```

### 创建新需求工作区

```bash
# 用户放置文件到 input/
cp "PRD.docx" input/prd/

# AI自动创建目录结构
mkdir -p "requirements/REQ-XXX-需求名称"/{input/{prd,tech-design},extracted,output/{test-cases,images,versions}}
```

### 检查需求状态

```bash
ls requirements/                          # 列出所有需求
ls requirements/REQ-001-*/extracted/      # 检查提取的数据
ls requirements/REQ-001-*/output/         # 检查生成的测试用例
cat requirements/REQ-XXX-*/output/version-report.md  # 查看版本历史
```

### 手动数据提取

```bash
# Word 转 Markdown + 提取图片
cd "requirements/REQ-XXX-需求名称"
pandoc "input/prd/需求文档.docx" -t markdown -o "extracted/prd.md" --extract-media="extracted/images"
```

---

## 平台特定规则

当关键词指示UpSeller上下文时，参考以下文件：

- `knowledge/common.md` — UpSeller 通用规则与 API 模式（L2 蒸馏知识）
- `knowledge/product.md` / `knowledge/order.md` / `knowledge/inventory.md` — 业务模块知识
- `knowledge/business-entities/*.md` — 业务实体定义（字段、状态机）
- `knowledge/api-patterns/upseller-apis.md` — UpSeller 接口规范

> `references/platforms/upseller/` 目录已移除，所有平台特定知识已迁移到项目根 `knowledge/` 目录，由 LLM 自动维护。

## 辅助脚本

### 数据提取脚本

**docx.py** - Word文档提取（Markdown/JSON/YAML/OCR，内置图片提取）
```bash
python scripts/extractors/docx.py <input.docx> <output_dir>
```

**feishu.py** - 飞书文档链接提取（docx/wiki）
```bash
python scripts/extractors/feishu.py <feishu_url> <requirements_dir>
```

**tech_design.py** - 技术方案增强提取（API/SQL/表结构识别）
```bash
python scripts/extractors/tech_design.py <input.docx> <output_dir> [--ai-enhance] [--platform upseller]
```

### 图片分析闸门与修复

**_image_gate.py** - 图片分析完整性检查（被提取脚本自动调用）
```bash
python scripts/extractors/_image_gate.py <requirements_dir>
```

**fix_missing_image_analysis.py** - 修复缺失的图片AI视觉分析
```bash
python scripts/fix_missing_image_analysis.py <requirements_dir>
```

### 知识蒸馏脚本

**distill.py** - 知识蒸馏（原始文档→结构化Wiki）
```bash
python scripts/knowledge/distill.py --all --report
```

**index.py** - 索引生成（实体/API/关键词/双向链接）
```bash
python scripts/knowledge/index.py --inject
```

**clean_raw.py** - 原始文档清理归档
```bash
python scripts/knowledge/clean_raw.py --source all --report
```

### 输出生成脚本

**xmind.py** - 生成.xmind思维导图文件（支持XMind Zen 2020+）
```bash
python scripts/output/xmind.py <input.md> <output.xmind> [--title "标题"]
```

**pytest_gen.py** - 生成可执行 pytest 测试脚本（含 fixture 骨架 + conftest.py + pytest.ini）
```bash
python scripts/output/pytest_gen.py <input.md or .json> [--output-dir DIR]
python scripts/output/pytest_gen.py <input.md or .json> --dry-run   # 仅统计，不生成文件
```

生成后可运行：
```bash
cd <output-dir>
pip install -r requirements.txt
pytest test_*.py -v          # 运行全部（默认跳过，需先实现 fixture）
pytest test_*.py -v -m p0    # 仅运行 P0 用例
```

## 模板资源

### 用户自定义模板（优先级最高）
- `assets/templates/user/{用户名}-{格式}.md` — 用户定制模板
- `assets/templates/user/default-xmind.md` — 用户默认模板
- `assets/templates/user/README.md` — 模板使用说明

**模板路由规则**：
- "用张三的模板" → 优先使用 `user/张三-xmind.md`
- 未指定用户模板 → 回退到 `user/default-xmind.md`
- 均未找到 → 回退到系统模板 `xmind-template.md`

### 测试用例模板
- `assets/templates/order-sync-test-cases.md` - 订单同步用例模板
- `assets/templates/inventory-sync-test-cases.md` - 库存同步用例模板
- `assets/templates/upseller-vip-subscription-test-cases.md` - VIP套餐用例模板
- `assets/templates/upseller-procurement-test-cases.md` - 采购单用例模板
- `assets/templates/upseller-tax-compliance-test-cases.md` - 税务合规用例模板

### 测试管理模板
- `assets/templates/test-plan-template.md` - 测试计划模板
- `assets/templates/test-report-template.md` - 测试报告模板
- `assets/templates/xmind-template.md` - XMind格式模板
- `assets/templates/multi-platform-scenarios.md` - 多平台测试场景

### XMind模板文件
- `assets/template.xmind` - XMind空白模板（可直接用XMind打开）

---

## 注意事项

### 关键执行纪律

1. **不要直接读取 Pattern 文件** — 必须通过 pattern-registry.md 路由
2. **Step 3 需求验证是强制步骤** — 不确认不继续
3. **AI视觉分析优先于OCR** — PRD图片必须使用AI视觉分析
4. **技术方案文档必须同时参考** — 存在tech-design时必须参考
5. **严格遵循文件命名规范** — 版本号+格式标识必须包含

### 常见错误预防

| 错误场景 | 后果 | 预防措施 |
|----------|------|----------|
| 操作了错误的需求 | 生成错误需求的用例 | Step 3 强制确认需求身份 |
| **忘记提取图片** | 遗漏界面元素测试场景 | 强制检查extracted/images/目录 |
| **图片未进行AI分析** | 无法识别界面字段和流程 | 强制输出images-content.md |
| **图片位置错误** | 引用失效、无法查看 | 验证output/images/可访问 |
| 图片分析不充分 | 测试用例覆盖不足 | AI视觉分析识别所有字段/按钮/流程 |
| 遗漏技术方案细节 | 接口测试缺失 | 强制检查tech-design.md |
| Pattern直接访问 | 路由错误 | 必须通过registry路由 |
| 输出命名不规范 | 版本混乱 | current/ 不含版本号，versions/ 用 YYYY-MM-DD-N |

### 图片处理错误案例分析（CRM需求）

**问题**：
1. 没有从Word文档提取内嵌图片
2. 没有进行AI视觉分析
3. 图片没有放到output/images/目录
4. 生成的测试用例缺少界面元素验证

**解决方案**（已更新到流程）：
1. **新增检查点**：Step 4 增加3个图片处理强制检查点
2. **新增文档**：`test-case-writer-skill/references/guides/image-extraction-guide.md`
3. **图片提取**：由 `docx.py` 在文档提取时自动完成内嵌图片提取
4. **更新检查清单**：执行检查清单增加8项图片相关检查

---

## cc-connect 集成配置

### 连接方式
- **工具**: cc-connect v1.2.1
- **平台**: 飞书机器人
- **代理**: Claude Code
- **项目**: test-case-writer-plus

### 配置文件
- **cc-connect 配置**: `C:\Users\admin\.cc-connect\config.toml`
- **Claude Code MCP 配置**: `C:\Users\admin\.claude\mcp-servers.json`
- **项目配置**: `C:\Users\admin\Desktop\test-case-writer-plus\.claude\settings.local.json`

### 已安装的 MCP 服务器
1. **github** - GitHub 集成
2. **gitlab** - GitLab 集成
3. **linear** - Linear 集成
4. **asana** - Asana 集成
5. **stripe** - Stripe 集成
6. **firebase** - Firebase 集成
7. **supabase** - Supabase 集成
8. **playwright** - 浏览器自动化
9. **greptile** - 代码搜索
10. **memory** - 记忆服务器
11. **sequential-thinking** - 顺序思考

### 已安装的 Claude Code 工具
1. **claude-code-setup** - Claude Code 项目设置
2. **@schuettc/claude-code-setup** - 扩展插件系统
3. **cc-safe-setup** - Claude Code 安全设置
4. **claude-code-autoconfig** - 智能配置
5. **claude-code-review** - 代码审查
6. **code-review-buddy** - AI 代码审查

### 自动重启机制
- **启动**: `scripts/cc-connect-quick-start.bat`
- **停止**: `scripts/stop-cc-connect.bat`

### 使用方式
1. **启动 cc-connect**: 运行 `scripts/cc-connect-auto-restart.bat`
2. **在飞书中使用**: `/help`, `/new`, `/list`, `/dir`
3. **生成测试用例**: 直接输入自然语言命令

### 配置更新
- **日期**: 2026-04-16
- **版本**: v2.3
- **内容**: 新增 cc-connect 集成、MCP 服务器、Claude Code 工具

---

## Memory 同步机制（解决上下文丢失）

### 问题

AI在长会话或跨会话时，可能使用过旧的文件内容，因为：
1. 上下文窗口压缩导致早期读取的文件内容丢失
2. 用户从终端修改文件后，AI不会自动感知
3. AI自己修改的文件，下次启动时可能忘记

### 解决方案：共享改动日志

使用 `memory/file_changes_log.md` 作为AI和终端的共享改动追踪器。

**协议**：
- AI修改文件后 → 自动向日志追加记录
- 用户从终端修改后 → 运行脚本记录改动
- AI每次启动时 → 先读取日志了解最新变更

**记录格式**：
```
## 2026-04-28 15:30 | USER | EDIT
**文件**: `references/system/execution-engine.md`
**摘要**: 在Step 12中新增第5项校验
```

**用户记录改动的快捷方式**：
```bash
# 在 test-case-writer-skill/ 目录下
python scripts/log_change.py <文件路径> "改动摘要"

# 示例
python scripts/log_change.py CLAUDE.md "修正版本号格式"
```

**AI读取日志的时机**：
1. 每次启动新会话时
2. 引用某个文件前，先检查日志确认是否被修改过
3. 如果日志显示文件有变更 → 重新读取文件

---

## 当前能力边界

以下列出本系统**当前实际可用**与**暂不可用**的能力，供使用者参考：

| 能力 | 状态 | 说明 |
|------|------|------|
| 飞书文档链接解析（docx / wiki） | ✅ 可用 | `scripts/extractors/feishu.py` 已部署，支持通过飞书开放平台 API 拉取文档内容 |
| cc-connect 飞书机器人触发用例生成 | ✅ 可用 | cc-connect 进程已运行，配置完成，可在飞书聊天窗口直接发送链接或命令触发 |
| OpenClaw 飞书官方插件 | ❌ 不可用 | 未安装 OpenClaw MCP 服务器，项目中无相关集成代码 |
| `extract_images.py` 独立脚本 | ⚠️ 暂不存在 | 图片提取由 `docx.py` 在文档提取时自动完成，无需单独调用 |

> **提示**：如果你在飞书中使用，直接发送飞书文档链接即可触发完整的 15 步用例生成流程，生成结果会通过 cc-connect 返回到聊天窗口。

---

## 更新记录

| 日期 | 版本 | 更新内容 |
|------|------|----------|
| 2026-04-16 | v2.4 | **修正当前能力边界**：明确 OpenClaw 不可用、cc-connect 已可用、`extract_images.py` 由 `extract_docx.py` 替代；同步修正 SKILL.md 主入口 |
| 2025-04-14 | v2.2 | **补全所有文件引用**：新增tech_design_extractor.py、xmind_generator.py、assets/模板、完整知识库结构、9个专业领域测试目录 |
| 2025-04-13 | v2.1 | **强化图片处理流程**：新增image-extraction-guide.md、extract_images.py脚本、Step 4增加3个图片处理强制检查点 |
| 2025-04-13 | v2.0 | 补充完整文档架构，新增rules/、完整schemas/、quality/目录 |
| 2025-04-10 | v1.1 | 新增Step 3需求验证，AI视觉分析作为主方案 |
| 2025-04-10 | v1.0 | 初始版本，15步执行流程 |
