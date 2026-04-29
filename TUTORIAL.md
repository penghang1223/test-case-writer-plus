# 测试用例自动生成系统 - 标准操作手册

> **文档类型**: 操作手册  
> **适用对象**: 测试工程师、测试团队负责人  
> **适用系统**: UpSeller跨境ERP平台测试  
> **文档版本**: v1.3  
> **最后更新**: 2026-04-14

---

## 目录

1. [项目概述](#一项目概述)
   - [1.1 背景](#11-背景)
   - [1.2 目标](#12-目标)
   - [1.3 什么是测试用例自动生成系统](#13-什么是测试用例自动生成系统)
   - [1.4 核心优势](#14-核心优势)
2. [环境准备](#二环境准备)
3. [目录结构](#三目录结构)
4. [核心概念](#四核心概念)
5. [完整工作流程](#五完整工作流程)
6. [使用场景示例](#六使用场景示例)
7. [高级功能](#七高级功能)
8. [常见问题排查](#八常见问题排查)
9. [最佳实践](#九最佳实践)
10. [附录](#附录)

---

## 一、项目概述

### 1.1 背景

在跨境ERP系统（UpSeller平台）的测试工作中，测试团队面临以下挑战：

**业务复杂度**
- 系统涵盖订单、库存、采购、促销、物流等多个核心业务模块
- 业务流程涉及多平台对接（TikTok、Mercado、Shopee等）
- 业务规则频繁变更，测试用例维护成本高

**传统测试用例编写的问题**
- 人工编写效率低：一个中等复杂度的需求需要1-2天编写用例
- 覆盖不全面：容易遗漏边界场景、异常流程、并发场景
- 质量不稳定：依赖个人经验，新人产出质量差异大
- 维护困难：PRD更新后，用例同步更新成本高

**技术文档利用率低**
- 技术方案中的接口定义、SQL设计、流程图未能充分利用
- 图片中的界面元素、流程步骤需要人工识别

### 1.2 目标

本系统旨在建立一个标准化、自动化的测试用例生成流程，实现：

**效率目标**
- 将测试用例编写时间从1-2天缩短至30分钟以内
- 实现PRD文档到测试用例的一站式自动生成
- 支持批量处理，一次处理多个需求文档

**质量目标**
- 确保核心业务场景100%覆盖（P0级别）
- 基于风险模式自动识别异常场景和边界条件
- 通过4项强制质量校验确保用例可执行性

**标准化目标**
- 建立统一的测试用例格式和规范
- 实现版本管理：PRD更新时自动对比差异
- 支持多格式输出（Markdown/XMind/Excel/JSON）

**知识积累目标**
- 构建业务知识库，从每次需求中提取业务实体和规则
- 形成API模式库，复用接口测试经验
- 持续学习，提升后续生成的准确性和覆盖率

### 1.3 什么是测试用例自动生成系统

这是一个基于AI的测试用例生成引擎，专门用于跨境ERP系统（UpSeller平台）的测试。它能够：

- **自动提取** Word/Excel/PDF中的需求文档和技术方案
- **智能识别** 业务对象、API接口、状态机、数据库表结构
- **自动生成** 结构化、高覆盖、可执行的测试用例
- **多格式输出** Markdown、XMind Markdown、Excel、JSON、CSV
- **版本管理** PRD更新时自动对比差异、归档历史版本

### 1.4 核心优势

| 特性 | 说明 |
|------|------|
| **9步执行流程** | 从数据提取到输出生成，标准化流程 |
| **Pattern驱动** | 基于风险模式、API模式、业务模式智能生成 |
| **图片AI分析** | 自动提取PRD截图中的界面元素和流程 |
| **强制质量校验** | 4项校验确保用例质量 |
| **版本隔离** | PRD更新自动生成新版本，保留历史 |

---

## 二、环境准备

### 2.1 系统要求

- **操作系统**: Windows 10/11, macOS, Linux
- **Python**: 3.8+
- **Node.js**: 16+ (用于DOCX生成)

### 2.2 安装依赖

```bash
# 1. 克隆项目
git clone <项目地址>
cd test-case-writer-plus

# 2. 安装Python依赖（基础）
pip install python-docx pyyaml

# 3. 安装OCR依赖（可选，用于图片文字识别）
pip install pytesseract pillow
# Windows还需安装Tesseract-OCR软件:
# https://github.com/UB-Mannheim/tesseract/wiki

# 4. 安装pandoc (文档转换，可选)
# Windows: https://pandoc.org/installing.html
# macOS: brew install pandoc
# Linux: sudo apt-get install pandoc

# 5. 安装Node.js依赖 (可选，用于生成DOCX)
npm install -g docx
```

### 2.3 项目初始化

```bash
# 创建必要目录
mkdir -p input/prd input/tech-design input/images
mkdir -p requirements
```

---

## 三、目录结构

### 3.1 完整目录树

```
test-case-writer-skill/
├── SKILL.md                          # 技能入口（AI读取）
├── QUICKSTART.md                     # 快速开始指南
├── OPERATIONS.md                     # 操作指引
├── TUTORIAL.md                       # 本教程
├── CLAUDE.md                         # AI操作指南
│
├── input/                            # 【用户输入】原始文档
│   ├── prd/                          # PRD需求文档
│   │   └── 订单功能PRD.docx
│   ├── tech-design/                  # 技术方案文档
│   │   └── 订单接口设计.docx
│   └── images/                       # 相关图片（可选）
│
├── requirements/                     # 【AI生成】需求工作区
│   └── REQ-{编号}-{需求名称}/
│       ├── input/                    # 复制的原始文档
│       ├── extracted/                # 提取的结构化数据
│       │   ├── prd.md               # PRD文本
│       │   ├── prd.json             # PRD结构化数据
│       │   ├── tech-design.md       # 技术方案文本
│       │   ├── tech-design.json     # 技术方案结构化数据
│       │   ├── images/              # 提取的图片
│       │   └── images-content.md    # 图片AI分析结果
│       └── output/                   # 生成的测试用例
│           ├── test-cases/          # 最新版本用例
│           ├── images/              # 图片符号链接
│           ├── version-report.md    # 版本差异报告
│           └── versions/            # 历史版本
│               ├── v1.0_20240410/
│               └── v1.1_20240415/
│
├── scripts/                          # 【辅助脚本】
│   ├── extract_docx.py              # Word文档提取工具（Markdown/JSON/YAML/OCR）
│   ├── extract_images.py            # 图片提取工具
│   ├── tech_design_extractor.py     # 技术方案增强提取器
│   └── xmind_generator.py           # XMind文件生成器
│
├── assets/                           # 【模板资源】
│   ├── template.xmind               # XMind空白模板
│   └── templates/                   # 文档模板库
│       ├── test-plan-template.md    # 测试计划模板
│       ├── test-report-template.md  # 测试报告模板
│       ├── xmind-template.md        # XMind格式模板
│       ├── multi-platform-scenarios.md  # 多平台测试场景
│       ├── order-sync-test-cases.md     # 订单同步用例模板
│       ├── inventory-sync-test-cases.md # 库存同步用例模板
│       ├── upseller-vip-subscription-test-cases.md   # VIP套餐用例模板
│       ├── upseller-procurement-test-cases.md        # 采购单用例模板
│       └── upseller-tax-compliance-test-cases.md     # 税务合规用例模板
│
└── test-case-writer-skill/references/                       # 【技能参考文档】
    ├── system/                       # 系统核心（P0必须加载）
    │   ├── execution-engine.md      # 9步执行流程
    │   └── pattern-registry.md      # Pattern路由中心
    │
    ├── patterns/                     # Pattern层（按优先级加载）
    │   ├── risk-patterns.md         # 19种风险模式（LEVEL 1）
    │   ├── api-test-patterns.md     # 8种API模式（LEVEL 2）
    │   ├── business-test-patterns.md# 7种业务模式（LEVEL 2）
    │   ├── error-patterns.md        # 10种错误模式（LEVEL 3）
    │   └── test-patterns.md         # 基础测试模式
    │
    ├── rules/                        # 规则与引擎
    │   ├── generation-engine.md     # 用例生成规则
    │   ├── coverage-engine.md       # 覆盖率验证引擎
    │   ├── priority-engine.md       # 优先级判定引擎
    │   └── version-control-engine.md# 版本控制引擎
    │
    ├── schemas/                      # 格式规范
    │   ├── input-schema.md          # 输入格式规范
    │   ├── output-schema.md         # 输出格式规范
    │   └── modes-config.md          # 工作模式配置（快速/标准/深度）
    │
    ├── quality/                      # 质量保障
    │   ├── quality-checks.md        # 4项强制质量校验
    │   ├── deduplicate-guide.md     # 用例去重策略
    │   └── normalize-guide.md       # 格式规范化
    │
    ├── guides/                       # 操作指南
    │   └── image-extraction-guide.md# 图片提取与分析指南
    │
    ├── base/                         # 测试基础
    │   ├── test-methods.md          # 测试方法论
    │   └── business-models.md       # 业务模型抽象
    │
    ├── platforms/                    # 平台特定规则
    │   ├── platform-specific-testing.md  # 多平台测试指南
    │   └── upseller/                 # UpSeller平台
    │       ├── platform-rules.md    # 平台规则与不变性
    │       ├── business-scenarios.md# 业务场景库
    │       ├── vip-subscription.md  # VIP套餐测试
    │       ├── procurement.md       # 采购单测试
    │       ├── tax-compliance.md    # NF-e/CFDI税务测试
    │       └── faq.md               # 常见问题
    │
    ├── knowledge/                    # 知识支撑
    │   ├── README.md                # 知识库说明
    │   ├── defect-root-causes.md    # 缺陷根因分析
    │   ├── business-entities/       # 业务实体定义
    │   │   ├── index.md             # 实体索引
    │   │   ├── order.md             # 订单实体
    │   │   ├── inventory.md         # 库存实体
    │   │   └── promotion.md         # 促销实体
    │   ├── api-patterns/            # API模式库
    │   │   └── upseller-apis.md     # UpSeller接口规范
    │   └── data-samples/            # 测试数据样本
    │       └── sku-formats.md       # SKU编码格式
    │
    └── [专业领域测试]/               # 专项测试领域
        ├── automation/               # 自动化测试
        │   └── automation-testing-guide.md
        ├── performance/              # 性能测试
        │   └── performance-testing.md
        ├── security/                 # 安全测试
        │   └── security-testing.md
        ├── compatibility/            # 兼容性测试
        │   └── compatibility-testing.md
        ├── finance/                  # 财务对账
        │   └── reconciliation-testing.md
        ├── products/                 # 商品同步
        │   └── product-sync-testing.md
        ├── regression/               # 回归测试
        │   └── regression-testing-guide.md
        ├── defect-management/        # 缺陷管理
        │   └── defect-management-guide.md
        └── data-generation/          # 数据生成
            └── data-generation-guide.md
```

### 3.2 关键文件说明

#### 入口文档

| 文件 | 路径 | 用途 |
|------|------|------|
| `SKILL.md` | `./SKILL.md` | AI执行入口，定义完整流程 |
| `QUICKSTART.md` | `./QUICKSTART.md` | 快速开始指南（5分钟上手） |
| `OPERATIONS.md` | `./OPERATIONS.md` | 操作指引 |
| `TUTORIAL.md` | `./TUTORIAL.md` | 本操作手册 |
| `CLAUDE.md` | `./CLAUDE.md` | AI操作指南（开发参考） |

#### 系统核心（P0必须加载）

| 文件 | 路径 | 用途 |
|------|------|------|
| `execution-engine.md` | `test-case-writer-skill/references/system/` | 9步执行流程详细定义 |
| `pattern-registry.md` | `test-case-writer-skill/references/system/` | Pattern优先级和冲突解决 |

#### Pattern定义（按优先级加载）

| 文件 | 路径 | 用途 |
|------|------|------|
| `risk-patterns.md` | `test-case-writer-skill/references/patterns/` | 19种风险模式（LEVEL 1，强制执行） |
| `api-test-patterns.md` | `test-case-writer-skill/references/patterns/` | 8种API测试模式（LEVEL 2） |
| `business-test-patterns.md` | `test-case-writer-skill/references/patterns/` | 7种业务测试模式（LEVEL 2） |
| `error-patterns.md` | `test-case-writer-skill/references/patterns/` | 10种错误模式（LEVEL 3） |
| `test-patterns.md` | `test-case-writer-skill/references/patterns/` | 基础测试模式 |

#### 规则引擎

| 文件 | 路径 | 用途 |
|------|------|------|
| `generation-engine.md` | `test-case-writer-skill/references/rules/` | 用例生成规则 |
| `coverage-engine.md` | `test-case-writer-skill/references/rules/` | 覆盖率验证引擎 |
| `priority-engine.md` | `test-case-writer-skill/references/rules/` | 优先级判定引擎 |
| `version-control-engine.md` | `test-case-writer-skill/references/rules/` | 版本控制与差异报告 |

#### 质量保障

| 文件 | 路径 | 用途 |
|------|------|------|
| `quality-checks.md` | `test-case-writer-skill/references/quality/` | 4项强制质量校验 |
| `deduplicate-guide.md` | `test-case-writer-skill/references/quality/` | 用例去重策略 |
| `normalize-guide.md` | `test-case-writer-skill/references/quality/` | 格式规范化 |

#### 辅助脚本

| 文件 | 路径 | 用途 |
|------|------|------|
| `extract_docx.py` | `scripts/` | Word→Markdown/JSON/YAML/OCR提取 |
| `extract_images.py` | `scripts/` | 图片提取工具 |
| `tech_design_extractor.py` | `scripts/` | 技术方案增强提取器（API/SQL识别） |
| `xmind_generator.py` | `scripts/` | XMind思维导图文件生成器 |

#### 平台特定规则（UpSeller）

| 文件 | 路径 | 用途 |
|------|------|------|
| `platform-rules.md` | `test-case-writer-skill/references/platforms/upseller/` | 平台规则与不变性 |
| `business-scenarios.md` | `test-case-writer-skill/references/platforms/upseller/` | 业务场景库 |
| `vip-subscription.md` | `test-case-writer-skill/references/platforms/upseller/` | VIP套餐测试指南 |
| `procurement.md` | `test-case-writer-skill/references/platforms/upseller/` | 采购单测试指南 |
| `tax-compliance.md` | `test-case-writer-skill/references/platforms/upseller/` | 税务合规测试（NF-e/CFDI） |
| `faq.md` | `test-case-writer-skill/references/platforms/upseller/` | 常见问题 |
| `platform-specific-testing.md` | `test-case-writer-skill/references/platforms/` | 多平台测试通用指南 |

#### 知识库

| 文件 | 路径 | 用途 |
|------|------|------|
| `README.md` | `test-case-writer-skill/references/knowledge/` | 知识库说明 |
| `defect-root-causes.md` | `test-case-writer-skill/references/knowledge/` | 缺陷根因分析 |
| `order.md` | `test-case-writer-skill/references/knowledge/business-entities/` | 订单实体定义 |
| `inventory.md` | `test-case-writer-skill/references/knowledge/business-entities/` | 库存实体定义 |
| `promotion.md` | `test-case-writer-skill/references/knowledge/business-entities/` | 促销实体定义 |
| `upseller-apis.md` | `test-case-writer-skill/references/knowledge/api-patterns/` | UpSeller接口模式库 |
| `sku-formats.md` | `test-case-writer-skill/references/knowledge/data-samples/` | SKU编码格式样本 |

#### 专业领域测试（按需加载）

| 文件 | 路径 | 用途 |
|------|------|------|
| `automation-testing-guide.md` | `test-case-writer-skill/references/automation/` | 自动化测试指南 |
| `performance-testing.md` | `test-case-writer-skill/references/performance/` | 性能测试指南 |
| `security-testing.md` | `test-case-writer-skill/references/security/` | 安全测试指南 |
| `compatibility-testing.md` | `test-case-writer-skill/references/compatibility/` | 兼容性测试指南 |
| `reconciliation-testing.md` | `test-case-writer-skill/references/finance/` | 财务对账测试 |
| `product-sync-testing.md` | `test-case-writer-skill/references/products/` | 商品同步测试 |
| `regression-testing-guide.md` | `test-case-writer-skill/references/regression/` | 回归测试指南 |
| `defect-management-guide.md` | `test-case-writer-skill/references/defect-management/` | 缺陷管理指南 |
| `data-generation-guide.md` | `test-case-writer-skill/references/data-generation/` | 测试数据生成指南 |

#### 模板资源

| 文件 | 路径 | 用途 |
|------|------|------|
| `template.xmind` | `assets/` | XMind空白模板文件 |
| `test-plan-template.md` | `assets/templates/` | 测试计划模板 |
| `test-report-template.md` | `assets/templates/` | 测试报告模板 |
| `order-sync-test-cases.md` | `assets/templates/` | 订单同步用例模板 |
| `inventory-sync-test-cases.md` | `assets/templates/` | 库存同步用例模板 |
| `upseller-vip-subscription-test-cases.md` | `assets/templates/` | VIP套餐用例模板 |
| `upseller-procurement-test-cases.md` | `assets/templates/` | 采购单用例模板 |
| `upseller-tax-compliance-test-cases.md` | `assets/templates/` | 税务合规用例模板 |
| `multi-platform-scenarios.md` | `assets/templates/` | 多平台测试场景 |

---

## 四、核心概念

### 4.1 9步执行流程

```
输入 → Step0:数据提取 → Step1:输入分类 → Step2:Pattern路由
     → Step3:风险叠加 → Step4:扩展生成 → Step5:去重规范
     → Step6:优先级判定 → Step7:覆盖验证 → Step8:输出格式化
     → Step9:知识提取 → 输出
```

| 步骤 | 名称 | 关键动作 | 输出 |
|------|------|----------|------|
| Step 0 | 数据提取 | Word→Markdown/JSON，图片OCR | extracted/prd.json |
| Step 1 | 输入分类 | 识别业务对象、API、状态机 | classification=Hybrid |
| Step 2 | Pattern路由 | 匹配Risk/API/Business Pattern | matched_patterns |
| Step 3 | 风险叠加 | 应用风险模式生成异常用例 | risk_test_cases |
| Step 4 | 扩展生成 | 应用API/Business模式 | expanded_cases |
| Step 5 | 去重规范 | 去重、格式化 | unique_cases |
| Step 6 | 优先级判定 | 分配P0/P1/P2/P3 | prioritized_cases |
| Step 7 | 覆盖验证 | 4项强制校验 | coverage_report |
| Step 8 | 输出格式化 | 多格式输出、版本控制 | final_output |
| **Step 9** | **知识提取** | **提取业务实体、API模式、更新知识库** | **knowledge_update** |

### 4.2 Pattern优先级

```yaml
LEVEL_1 (P0 OVERRIDE): risk-patterns.md    # 风险模式，强制执行
LEVEL_2 (P0): api-test-patterns.md         # API模式，检测到API时应用
LEVEL_2 (P0): business-test-patterns.md    # 业务模式，业务场景时应用
LEVEL_3 (P1): error-patterns.md            # 错误模式，始终应用
```

### 4.3 输入分类

| 分类 | 触发条件 | 加载的Pattern |
|------|----------|---------------|
| Business | PRD纯业务描述 | risk + business + error |
| API | 包含接口定义 | risk + api + error |
| Hybrid | PRD+技术方案 | risk + api + business + error |
| Risk | 缺陷驱动输入 | risk优先 |

---

## 五、完整工作流程

### 5.1 准备输入文档

#### 5.1.1 PRD文档要求

- **格式**: Word (.docx)
- **内容**: 功能需求、业务规则、界面原型
- **图片**: 界面截图、流程图（会被自动提取分析）

#### 5.1.2 技术方案文档要求（强烈推荐）

- **格式**: Word (.docx)
- **内容**:
  - 接口列表表格（包含接口名称、功能描述）
  - JSON请求/响应示例
  - SQL表结构（CREATE TABLE语句）
  - 业务流程图

**示例：技术方案中的接口表格**

```markdown
| 接口 | 功能描述 | 备注 |
|------|----------|------|
| 创建采购单 | 创建采购单草稿 | 包含箱唛信息 |
| 确认采购 | 推送三方仓 | 状态流转 |
```

### 5.2 Step 0: 数据提取

#### 5.2.1 自动提取（推荐）

只需把文档放入`input/`目录，AI会自动执行提取：

```
用户：为 "input/prd/采购单功能PRD.docx" 生成测试用例
```

AI自动执行：
1. 读取 `input/prd/采购单功能PRD.docx`
2. 生成目录名：`requirements/REQ-XXX-采购单功能/`
3. 复制文档到 `requirements/REQ-XXX/input/prd/`
4. 执行提取生成 `extracted/prd.md` 和 `extracted/prd.json`

#### 5.2.2 手动提取（增强版脚本）

```bash
# PRD文档提取
python scripts/extractors/docx.py \
  "requirements/REQ-001-订单功能/input/prd/订单功能PRD.docx" \
  "requirements/REQ-001-订单功能/extracted/"

# 技术方案提取
python scripts/extractors/docx.py \
  "requirements/REQ-001-订单功能/input/tech-design/接口设计.docx" \
  "requirements/REQ-001-订单功能/extracted/tech-design/"
```

**增强版脚本功能**：

| 功能 | 说明 | 输出 |
|------|------|------|
| **API自动提取** | 从文本中识别API路径和HTTP方法 | `prd.json` 中的 `apis` 字段 |
| **业务对象检测** | 自动识别订单/SKU/库存等业务实体 | `prd.json` 中的 `business_objects` |
| **OCR图片识别** | 提取Word中的图片并识别文字 | `images-content.md` |
| **YAML输出** | 生成OpenAPI 3.0格式API规范 | `api-schema.yaml` |

**提取输出示例**：

```bash
$ python scripts/extractors/docx.py "input/prd/订单功能PRD.docx" "extracted/"

============================================================
DOCX文档提取工具 - 增强版
============================================================
✓ 成功加载文档: 订单功能PRD.docx

开始提取文档内容...
  - 标题: 订单支持更改商品的配对信息
  - 作者: Apache POI
  - 段落数: 206
  - 表格数: 28
  - 图片数: 46

提取结构化信息...
  - 识别业务对象: 8 个
    • Order (订单)
    • Product (商品)
    • SKU (SKU)
    • Inventory (库存)
    • Warehouse (仓库)
    • ...
  - 识别API: 21 个
    • GET /api/order/detail
    • PUT /api/sku-order/edit-relation
    • ...

✓ 提取完成

保存输出文件...
  ✓ 原始数据: extracted/extracted_raw.json
  ✓ Markdown: extracted/prd.md
  ✓ 结构化JSON: extracted/prd.json
  ✓ OpenAPI YAML: extracted/api-schema.yaml
  ✓ OCR结果: extracted/images-content.md
```

#### 5.2.3 提取输出检查

提取完成后，检查以下文件：

```bash
ls requirements/REQ-XXX-订单功能/extracted/
# 应有：
# - prd.md              PRD文本内容（Markdown格式）
# - prd.json            结构化数据（业务对象、API、功能点）
# - extracted_raw.json  完整提取数据
# - api-schema.yaml     OpenAPI 3.0规范（如检测到API）
# - images/             提取的图片
# - images-content.md   图片OCR识别结果
```

**检查结构化数据**（`prd.json`）：

```bash
cat requirements/REQ-XXX/extracted/prd.json
```

预期输出：
```json
{
  "metadata": { ... },
  "business_objects": [
    {"id": "Order", "name": "订单", "attributes": [...]},
    {"id": "SKU", "name": "SKU", ...}
  ],
  "apis": [
    {"endpoint": "/api/order/detail", "method": "GET", ...},
    {"endpoint": "/api/sku-order/edit-relation", "method": "PUT", ...}
  ],
  "data_models": [...],
  "features": [...]
}
```

**检查OpenAPI规范**（`api-schema.yaml`）：

```yaml
openapi: 3.0.0
info:
  title: 订单功能PRD
  version: 1.0.0
paths:
  /api/order/detail:
    get:
      operationId: get_api_order_detail
      responses:
        '200':
          description: Success
```

#### 5.2.4 图片处理

如果PRD包含界面截图，需要额外执行图片分析：

```bash
# 提取并分析图片
python scripts/extractors/docx.py \
  "requirements/REQ-XXX/input/prd/文档.docx" \
  "requirements/REQ-XXX/extracted/"
```

图片分析结果会写入 `extracted/images-content.md`，包含：
- 界面元素识别（按钮、输入框、表格）
- 流程图步骤提取
- 测试场景建议

### 5.3 Step 1-8: 生成测试用例

数据提取完成后，执行测试用例生成：

```
用户：为 requirements/REQ-001-订单功能 生成测试用例
```

AI自动执行：
1. 加载 `execution-engine.md` 获取9步流程
2. 加载 `pattern-registry.md` 获取Pattern路由规则
3. 读取 `extracted/prd.json` 和 `tech-design.json`
4. 识别业务对象（Order/Inventory/Payment等）
5. 检测技术方案中的API定义
6. 分类为 Hybrid（PRD+技术方案）
7. 匹配并应用所有Pattern
8. 生成测试用例
9. 执行4项质量校验
10. 输出多格式文件

### 5.4 指定输出格式

默认输出Markdown格式，可指定其他格式：

```
用户：为 requirements/REQ-XXX 生成测试用例，输出 XMind 格式
用户：为 requirements/REQ-XXX 生成测试用例，输出 Excel 格式
用户：为 requirements/REQ-XXX 生成测试用例，输出 JSON 格式
```

**支持的格式**：
- `Markdown` - 标准文档（默认）
- `XMind (.xmind)` - 思维导图文件（直接用XMind打开）
- `XMind Markdown (.md)` - 思维导图导入格式
- `Excel` - 测试管理工具格式
- `JSON` - CI/CD集成格式
- `CSV` - 数据分析格式

**直接生成 .xmind 文件**：

```bash
# 从Markdown或JSON生成.xmind文件
python scripts/output/xmind.py \
  "requirements/REQ-XXX/output/test-cases/用例.md" \
  "requirements/REQ-XXX/output/test-cases/用例.xmind"

# 或从JSON生成
python scripts/output/xmind.py \
  "requirements/REQ-XXX/output/test-cases/用例.json" \
  "requirements/REQ-XXX/output/test-cases/用例.xmind" \
  --title "采购单测试用例集"
```

生成的 `.xmind` 文件直接用 XMind 8/Zen 打开，包含：
- 优先级标记（P0红色、P1橙色、P2黄色、P3绿色）
- 测试方法图标
- 层次结构：模块 → 子分组 → 用例 → 详细信息
- 统计汇总节点

### 5.5 Step 9: 知识提取（可选）

Step 9 是测试用例生成完成后的**可选但建议执行**的步骤，用于从本次需求中提取业务知识，持续改进知识库。

**目的**：
- 从PRD中提取新的业务实体和字段
- 识别新的API接口模式
- 积累测试数据样本
- 提升后续生成的准确性和覆盖率

**执行时机**：
- 新需求首次生成完成后
- 发现新的业务实体时
- 发现新的API模式时

**知识提取内容**：

| 类型 | 提取内容 | 存储位置 |
|------|----------|----------|
| 业务实体 | 新识别的实体、字段、状态机 | `test-case-writer-skill/references/knowledge/business-entities/` |
| API模式 | 新接口路径、参数模式、响应格式 | `test-case-writer-skill/references/knowledge/api-patterns/` |
| 数据样本 | SKU格式、订单号格式、枚举值 | `test-case-writer-skill/references/knowledge/data-samples/` |

**知识提取报告示例**：

```markdown
# 知识提取报告

## 本次提取摘要

- 需求: REQ-005-采购单支持箱唛信息
- 提取时间: 2026-04-14
- 新增实体: 2个
- 新增API模式: 3个

## 新增业务实体

### CartonLabel (箱唛)
- 来源: PRD-005
- 字段:
  - carton_no: 箱号
  - sku_list: SKU列表
  - status: 状态(草稿/已确认/已打印)

## 新增API模式

- POST /api/procure/create (带箱唛信息)
- POST /api/carton-label/print

## 知识库更新

- [x] business-entities/carton-label.md 已创建
- [x] upseller-apis.md 已更新
```

**使用建议**：
- 首次处理某类业务时务必执行（如首次处理采购单相关需求）
- 知识库积累到一定程度后，后续生成会自动应用已提取的模式
- 定期 review 知识库，合并重复定义

---

## 六、使用场景示例

### 场景1：全新需求（从input开始）

**步骤**：

1. **放置文档**
```bash
cp "采购单功能PRD.docx" input/prd/
cp "采购单接口设计.docx" input/tech-design/
```

2. **执行生成**
```
用户：为 "input/prd/采购单功能PRD.docx" 生成测试用例
```

3. **查看输出**
```bash
cat requirements/REQ-XXX-采购单功能/output/test-cases/采购单功能-测试用例.md
```

### 场景2：已有需求目录（直接生成）

```
用户：为 requirements/REQ-003-库存同步功能 生成测试用例
```

AI检查 `extracted/prd.json`：
- 存在 → 直接生成
- 不存在 → 先执行Step 0提取 → 再生成

### 场景3：PRD更新（版本管理）

```
用户：为 "input/prd/库存同步功能PRD-v2.docx" 重新生成测试用例
```

AI执行：
1. 检测历史版本
2. 提取新版本PRD数据
3. 生成新用例
4. 对比差异
5. 创建版本报告

**版本目录结构**：
```
output/
├── test-cases/                    # 【当前版本】始终指向最新
│   ├── README.md                  # 当前版本说明
│   └── 库存同步功能-测试用例.md    # 文件名不含版本号
├── images/                        # 当前版本图片
├── version-report.md              # 版本差异报告
│
└── versions/                      # 【历史版本】
    ├── 2025-04-10-1/              # 4月10日第1次生成
    │   ├── test-cases/
    │   ├── version-meta.yaml      # 版本元数据
    │   └── execution-log.md       # 执行日志
    └── 2025-04-10-2/              # 4月10日第2次生成
```

**版本号格式**：`YYYY-MM-DD-N`（基于日期）

| 版本 | 含义 | 示例 |
|------|------|------|
| 2025-04-10-1 | 4月10日第1次生成 | 首次生成 |
| 2025-04-10-2 | 4月10日第2次生成 | 同日修改后重新生成 |
| 2025-04-13-1 | 4月13日生成 | 跨天生成 |

**与语义化版本的区别**：
- 基于日期而非功能变更（Major/Minor）
- 自然排序，最新版本始终在最后
- 避免主观判断（什么是"重大变更"）

### 场景4：批量处理

```
用户：把 input/prd/ 目录下所有PRD文档生成测试用例
```

AI自动：
1. 扫描 `input/prd/` 目录
2. 为每个文档创建需求目录
3. 依次执行提取和生成

### 场景5：指定工作模式

```
用户：为 "input/prd/简单功能PRD.docx" 生成测试用例，使用快速模式
用户：为 "input/prd/支付系统PRD.docx" 生成测试用例，使用深度模式
```

**工作模式**：
- **快速模式**（功能点≤3）: 用例精简，适合简单功能
- **标准模式**（功能点4-8）: 平衡覆盖和效率
- **深度模式**（功能点>8或支付/库存核心）: 全面覆盖，含并发/安全测试

---

## 七、高级功能

### 7.1 图片AI分析

当PRD包含界面截图时，启用图片分析：

```bash
python scripts/extractors/docx.py \
  "input/prd/需求文档.docx" \
  "requirements/REQ-XXX/extracted/"
```

**分析内容**：
- 界面截图 → 提取字段、按钮、表单
- 流程图 → 提取步骤、分支条件
- 数据报表 → 提取关键指标

### 7.2 技术方案增强提取

技术方案文档可以使用两个工具提取：

**方式1：使用 extract_docx.py（基础提取）**

```bash
python scripts/extractors/docx.py \
  "input/tech-design/接口设计.docx" \
  "extracted/tech-design/" \
  --mode=tech-design
```

**方式2：使用 tech_design_extractor.py（增强提取，推荐）**

```bash
# 基础用法
python scripts/extractors/tech_design.py \
  "input/tech-design/接口设计.docx" \
  "extracted/tech-design/"

# 启用AI增强识别（自动推断缺失的方法类型）
python scripts/extractors/tech_design.py \
  "input/tech-design/接口设计.docx" \
  "extracted/tech-design/" \
  --ai-enhance

# 指定平台规则（upseller/shopee/tiktok等）
python scripts/extractors/tech_design.py \
  "input/tech-design/接口设计.docx" \
  "extracted/tech-design/" \
  --platform upseller
```

**tech_design_extractor.py 优势**：

| 功能 | extract_docx.py | tech_design_extractor.py |
|------|-----------------|-------------------------|
| API表格识别 | 基础 | 增强（支持合并单元格） |
| SQL CREATE TABLE提取 | 基础 | 完整（含索引、注释） |
| JSON结构识别 | 有 | 有（支持嵌套） |
| HTTP方法推断 | 无 | 有（基于URL和描述） |
| 平台规则校验 | 无 | 有（检查必填字段） |
| OpenAPI生成 | 基础 | 完整（含参数约束） |

**提取内容**：
- API接口列表（从表格识别）
- JSON请求/响应结构
- SQL表结构（CREATE TABLE）
- OpenAPI 3.0规范生成

**JSON文件中的关键字段**：

```json
{
  "api_definitions": [
    {
      "name": "创建采购单",
      "method": "POST",
      "path": "/api/procure/create",
      "description": "创建采购单草稿",
      "parameters": [],
      "responses": []
    }
  ],
  "sql_definitions": [
    {
      "type": "CREATE_TABLE",
      "table_name": "t_warehouse_procure_box",
      "columns": [...],
      "indexes": [...]
    }
  ],
  "code_blocks": [
    {
      "type": "json",
      "source": "table_1",
      "content": {...}
    }
  ]
}
```

### 7.3 自定义Pattern

如需添加自定义测试模式，编辑：

```bash
# 添加风险模式
test-case-writer-skill/references/patterns/risk-patterns.md

# 添加API测试模式
test-case-writer-skill/references/patterns/api-test-patterns.md

# 添加业务模式
test-case-writer-skill/references/patterns/business-test-patterns.md
```

Pattern格式：

```yaml
patterns:
  CUSTOM-001:
    name: "自定义风险"
    trigger: "业务对象 = CustomObject AND 操作 = 特定操作"
    priority: "P0"
    min_cases: 2
```

### 7.4 XMind思维导图生成

使用 `xmind_generator.py` 脚本将测试用例导出为 `.xmind` 文件，支持 XMind Zen / XMind 2020+ 格式。

**基本用法**：

```bash
# 从Markdown生成（推荐）
python scripts/output/xmind.py \
  "requirements/REQ-XXX/output/test-cases/用例.md" \
  "requirements/REQ-XXX/output/test-cases/用例.xmind" \
  --title "采购单测试用例集"
```

> 当前版本仅支持 Markdown 格式输入。JSON 格式支持后续会补充。

**生成的.xmind文件包含**：
- 层次结构：模块 → 子分组 → 用例 → 详细信息
- 用例详情节点：优先级、测试方法、前置条件、测试步骤、预期结果
- 统计汇总节点（各优先级数量）
- 默认分支折叠状态，便于浏览

**与Markdown格式对比**：

| 特性 | Markdown | XMind |
|------|----------|-------|
| 可读性 | 适合评审 | 适合演示 |
| 编辑 | 文本编辑器 | XMind软件 |
| 版本控制 | Git友好 | 二进制，不友好 |
| 打印 | 支持 | 需导出PDF |
| 协作 | 支持Diff | 不支持 |

### 7.5 质量校验配置

4项强制校验在 `test-case-writer-skill/references/quality/quality-checks.md` 中定义：

1. **优先级分布检查** - P0/P1/P2/P3占比合规
2. **风险覆盖检查** - 业务对象对应Risk Pattern触发
3. **参数覆盖检查** - 边界值/枚举/必填/精度覆盖
4. **结构化断言检查** - P0/P1用例含SQL/Response断言

### 7.6 业务知识库

系统会自动从每次需求中提取业务数据，积累到知识库中以提升后续生成质量。

**知识库结构**：
```
test-case-writer-skill/references/knowledge/
├── business-entities/          # 业务实体定义
│   ├── order.md               # 订单实体（字段、状态机）
│   ├── inventory.md           # 库存实体（类型、流水）
│   └── promotion.md           # 促销实体（活动、自动续期）
├── api-patterns/              # API接口模式
│   └── upseller-apis.md       # UpSeller接口规范
└── data-samples/              # 测试数据样本
    └── sku-formats.md         # SKU编码格式
```

**知识库作用**：

| 场景 | 使用效果 |
|------|----------|
| 识别到 Order 实体 | 自动触发订单状态机测试、库存扣减验证 |
| 识别到 Inventory 实体 | 自动触发并发扣减、负库存防护测试 |
| 识别到 Promotion 实体 | 自动触发时间边界、自动续期测试 |
| 构造 SKU 测试数据 | 使用标准格式 SKU-0001-0001 等 |

**知识积累流程**：

1. **Step 1**: 识别PRD中的业务对象
2. **Step 3**: 基于实体匹配知识库中的风险模式
3. **Step 4**: 使用知识库中的字段定义生成测试数据
4. **Step 9**: 提取新知识（新字段、新API模式）更新知识库

---

## 八、常见问题排查

### 8.1 提取阶段问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| API定义为空 | Word表格格式不规范 | 检查技术方案中是否有"接口"列的表格 |
| JSON识别失败 | JSON在表格单元格中 | 使用 `--mode=tech-design` 启用增强识别 |
| 图片未提取 | 图片格式不支持 | 确保图片为PNG/JPG格式，内嵌在Word中 |
| method/path为空 | 技术方案未提供 | 已启用MD fallback，从描述推断 |

**验证提取结果**：

```bash
# 检查API定义
cat extracted/tech-design.json | python -m json.tool | grep -A10 "api_definitions"

# 检查SQL定义
cat extracted/tech-design.json | python -m json.tool | grep -A5 "sql_definitions"
```

### 8.2 生成阶段问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 缺少API测试用例 | 分类为Business而非Hybrid | 确保技术方案文档存在且包含API定义 |
| Risk Pattern未触发 | 业务对象识别错误 | 检查prd.json中business_objects字段 |
| 优先级分布不合理 | P0过多或过少 | 系统会自动调整，或手动指定工作模式 |
| 用例重复 | 多个Pattern生成相似用例 | Step 5会自动去重 |

**检查输入分类**：

```bash
cat extracted/prd.json | grep -A5 "classification"
# 应为 "Hybrid" 才能生成API用例
```

### 8.3 格式问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| XMind导入失败 | Markdown格式不兼容 | 使用XMind 8 Update 8+版本 |
| Excel乱码 | 编码问题 | 确保使用UTF-8编码 |
| 图片引用失效 | 路径错误 | 检查output/images/是否存在 |

### 8.4 临时数据清理

**什么是临时数据**：

AI在生成测试用例过程中会产生临时文件，这些文件在任务完成后不再需要：

| 类型 | 示例 | 清理时机 |
|------|------|----------|
| 会话临时目录 | `temp_images/`, `temp_extract/` | 数据提取完成后 |
| 缓存文件 | `*.tmp`, `*.cache` | 任务完成后 |
| 解压中间文件 | Word/PDF解压的临时XML | 读取完成后 |

**自动清理**：

系统会在任务完成后自动清理临时数据，无需手动操作。

**手动清理（如有需要）**：

```bash
# 清理临时图片目录
rm -rf temp_images/

# 清理所有临时文件
find . -type d -name "temp*" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.tmp" -delete 2>/dev/null
```

**重要提示**：
- 不要清理 `extracted/`, `output/` 目录（这些是正式输出）
- 不要清理 `input/` 目录（用户原始文档）
- 不要清理 `requirements/` 下的工作目录

### 8.5 调试技巧

```bash
# 检查版本元数据
cat output/versions/v1.0_20240410/version-meta.yaml

# 检查执行日志
cat output/versions/v1.0_20240410/execution-log.md
```

**手动触发Pattern**：

```
用户：为 requirements/REQ-XXX 生成测试用例，强制使用深度模式
用户：为 requirements/REQ-XXX 生成测试用例，重点覆盖并发场景
```

---

## 九、最佳实践

### 9.1 文档准备

1. **PRD文档**
   - 明确的功能点列表
   - 业务规则用编号列出（如"规则1：..."）
   - 包含界面截图（如有UI）

2. **技术方案文档**
   - 接口列表用表格呈现
   - 包含JSON请求/响应示例
   - 提供SQL表结构
   - 画出流程图

### 9.2 命名规范

**需求目录命名**：
```
REQ-{编号}-{简短描述}

示例：
REQ-001-订单支持更改商品配对信息
REQ-002-库存同步功能
REQ-003-采购单支持箱唛信息
```

**版本号格式**（基于日期）：
```
{YYYY-MM-DD-N}

示例：
2025-04-10-1    # 2025年4月10日第1次生成
2025-04-10-2    # 2025年4月10日第2次生成
2025-04-13-1    # 2025年4月13日第1次生成
```

**test-cases/ 目录中的文件（当前版本，不含版本号）**：
```
{需求名}-{格式标识}.{扩展名}

示例：
订单支持更改商品配对信息-测试用例.md      # 简洁，方便使用
库存同步功能-xmind.md
支付接口测试-excel.xlsx
```

**versions/ 目录中的文件（历史版本，目录名含版本号）**：
```
versions/2025-04-10-1/test-cases/订单支持更改商品配对信息-测试用例.md
versions/2025-04-10-2/test-cases/订单支持更改商品配对信息-测试用例.md
```

**禁止的命名**（会导致混乱）：
```
❌ 订单支持更改商品配对信息-v3.1-测试用例.md     (test-cases/ 中不需要版本号)
❌ 订单支持更改商品配对信息-完整版-xmind.md     (主观描述)
❌ 补充测试用例-API数据库库存.md               (无法关联需求)
❌ test-cases-final.md                         (无需求名)
```

### 9.3 工作流程建议

**首次生成**：
1. 准备PRD和技术方案文档
2. 放入input/目录
3. 执行生成命令
4. 检查提取结果（prd.json, tech-design.json）
5. 检查生成的用例
6. 如有问题，调整文档后重新生成

**迭代优化**：
1. 评审生成的测试用例
2. 标记缺失的场景
3. 更新PRD补充场景描述
4. 重新生成（会自动创建新版本）
5. 对比版本差异报告

### 9.4 团队协作

**版本控制**：
```bash
# 提交生成的用例到Git
git add requirements/REQ-XXX/output/test-cases/
git commit -m "添加订单功能测试用例 v1.0"

# 历史版本不需要提交（生成代价低）
# 在.gitignore中排除：
echo "requirements/*/output/versions/" >> .gitignore
```

**评审流程**：
1. 开发提供技术方案文档
2. 测试使用系统生成初版用例
3. 测试负责人评审并补充
4. 开发确认接口定义准确性
5. 定稿后进入测试执行阶段

### 9.5 临时数据管理

系统会自动管理临时数据，用户无需手动干预。

**自动化流程**：

```
1. Step 0 数据提取
   └── 临时文件 → 自动清理

2. Step 8 输出生成
   └── 临时文件 → 自动清理

3. 任务完成
   └── 会话临时目录 → 自动清理
```

**用户注意事项**：
- 无需关心临时文件位置
- 正式输出保存在 `extracted/` 和 `output/` 目录
- 如需保留中间文件，可要求AI保留特定目录

---

## 附录

### A. 命令速查表

```bash
# 数据提取（增强版脚本）
python scripts/extractors/docx.py <input.docx> <output_dir>

# 技术方案增强提取（API/SQL识别）
python scripts/extractors/tech_design.py <input.docx> <output_dir>

# XMind文件生成（支持XMind Zen 2020+）
python scripts/output/xmind.py <input.md> <output.xmind> --title "标题"

# 查看帮助
python scripts/extractors/docx.py --help
python scripts/extractors/tech_design.py --help
python scripts/output/xmind.py --help
```

### B. 文件模板

**最小PRD结构**：
```markdown
# 需求名称

## 功能描述
简要描述功能目标

## 业务规则
1. 规则1：...
2. 规则2：...

## 界面说明
（截图+标注）

## 异常处理
- 异常场景1：...
- 异常场景2：...
```

**最小技术方案结构**：
```markdown
# 技术方案

## 接口列表
| 接口 | 功能描述 |
|------|----------|
| 创建订单 | 创建订单草稿 |

## 请求示例
```json
{"orderNo": "xxx"}
```

## 数据库设计
```sql
CREATE TABLE t_order (...)
```
```

### C. 相关文档索引

#### 核心文档
| 文档 | 路径 | 说明 |
|------|------|------|
| SKILL.md | ./SKILL.md | AI执行入口 |
| 执行引擎 | test-case-writer-skill/references/system/execution-engine.md | 9步流程 |
| Pattern注册中心 | test-case-writer-skill/references/system/pattern-registry.md | Pattern路由 |
| 风险模式 | test-case-writer-skill/references/patterns/risk-patterns.md | 19种风险模式 |
| API模式 | test-case-writer-skill/references/patterns/api-test-patterns.md | 8种API模式 |
| 业务模式 | test-case-writer-skill/references/patterns/business-test-patterns.md | 7种业务模式 |
| 质量校验 | test-case-writer-skill/references/quality/quality-checks.md | 4项校验 |

#### 业务知识库（新增）
| 文档 | 路径 | 说明 |
|------|------|------|
| 知识库README | test-case-writer-skill/references/knowledge/README.md | 知识库说明 |
| 订单实体 | test-case-writer-skill/references/knowledge/business-entities/order.md | Order字段、状态机 |
| 库存实体 | test-case-writer-skill/references/knowledge/business-entities/inventory.md | 库存类型、流水 |
| 促销实体 | test-case-writer-skill/references/knowledge/business-entities/promotion.md | 活动状态、自动续期 |
| API模式库 | test-case-writer-skill/references/knowledge/api-patterns/upseller-apis.md | URL规范、接口模式 |
| SKU样本 | test-case-writer-skill/references/knowledge/data-samples/sku-formats.md | SKU编码格式 |

#### 专业领域测试
| 文档 | 路径 | 说明 |
|------|------|------|
| 自动化测试 | test-case-writer-skill/references/automation/automation-testing-guide.md | 自动化测试策略与实现 |
| 性能测试 | test-case-writer-skill/references/performance/performance-testing.md | 性能测试方法与指标 |
| 安全测试 | test-case-writer-skill/references/security/security-testing.md | 安全测试检查清单 |
| 兼容性测试 | test-case-writer-skill/references/compatibility/compatibility-testing.md | 多浏览器/设备兼容性 |
| 财务对账 | test-case-writer-skill/references/finance/reconciliation-testing.md | 财务对账测试方法 |
| 商品同步 | test-case-writer-skill/references/products/product-sync-testing.md | 商品同步测试场景 |
| 回归测试 | test-case-writer-skill/references/regression/regression-testing-guide.md | 回归测试策略 |
| 缺陷管理 | test-case-writer-skill/references/defect-management/defect-management-guide.md | 缺陷管理流程 |
| 数据生成 | test-case-writer-skill/references/data-generation/data-generation-guide.md | 测试数据生成方法 |

#### 平台特定规则
| 文档 | 路径 | 说明 |
|------|------|------|
| 多平台测试 | test-case-writer-skill/references/platforms/platform-specific-testing.md | TikTok/Shopee/Mercado等平台测试 |
| UpSeller平台规则 | test-case-writer-skill/references/platforms/upseller/platform-rules.md | 业务规则与不变性 |
| UpSeller业务场景 | test-case-writer-skill/references/platforms/upseller/business-scenarios.md | 业务场景库 |
| VIP套餐测试 | test-case-writer-skill/references/platforms/upseller/vip-subscription.md | VIP订阅测试指南 |
| 采购单测试 | test-case-writer-skill/references/platforms/upseller/procurement.md | 采购单测试指南 |
| 税务合规 | test-case-writer-skill/references/platforms/upseller/tax-compliance.md | NF-e/CFDI税务测试 |
| FAQ | test-case-writer-skill/references/platforms/upseller/faq.md | 常见问题解答 |

#### 模板资源
| 文档 | 路径 | 说明 |
|------|------|------|
| 测试计划模板 | assets/templates/test-plan-template.md | 标准测试计划格式 |
| 测试报告模板 | assets/templates/test-report-template.md | 测试报告格式 |
| XMind模板 | assets/templates/xmind-template.md | XMind格式规范 |
| 多平台场景 | assets/templates/multi-platform-scenarios.md | 跨平台测试场景 |
| 订单同步用例 | assets/templates/order-sync-test-cases.md | 订单同步用例模板 |
| 库存同步用例 | assets/templates/inventory-sync-test-cases.md | 库存同步用例模板 |
| VIP套餐用例 | assets/templates/upseller-vip-subscription-test-cases.md | VIP套餐用例模板 |
| 采购单用例 | assets/templates/upseller-procurement-test-cases.md | 采购单用例模板 |
| 税务合规用例 | assets/templates/upseller-tax-compliance-test-cases.md | 税务合规用例模板 |

#### 辅助脚本
| 脚本 | 路径 | 功能 |
|------|------|------|
| 文档提取 | scripts/extractors/docx.py | Word→Markdown/JSON/YAML/OCR |
| 技术方案提取 | scripts/extractors/tech_design.py | API/SQL/表结构识别 |
| XMind生成 | scripts/output/xmind.py | 生成.xmind思维导图文件 |

---

**文档版本**: v1.3  
**最后更新**: 2026-04-14  
**适用系统版本**: test-case-writer-plus v2.2+
