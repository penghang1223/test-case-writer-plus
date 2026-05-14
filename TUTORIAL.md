# 测试用例自动生成系统 - 标准操作手册

> **文档类型**: 操作手册  
> **适用对象**: 测试工程师、测试团队负责人  
> **适用系统**: UpSeller跨境ERP平台测试  
> **文档版本**: v2.4  
> **最后更新**: 2026-05-08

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
- 系统涵盖订单、库存、采购、促销、物流、发票等多个核心业务模块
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
- 通过5项强制质量校验确保用例可执行性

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

- **自动提取** Word/飞书文档/PDF中的需求文档和技术方案
- **智能识别** 业务对象、API接口、状态机、数据库表结构
- **自动生成** 结构化、高覆盖、可执行的测试用例
- **多格式输出** Markdown、XMind Markdown、.xmind 文件、Excel、JSON、CSV
- **版本管理** PRD更新时自动对比差异、归档历史版本
- **飞书集成** 通过 cc-connect 飞书机器人直接在聊天窗口触发用例生成
- **深度模式默认** 默认使用深度模式，80-150 条用例全覆盖

### 1.4 核心优势

| 特性 | 说明 |
|------|------|
| **15步执行流程** | 从知识上下文到自动归档推送，标准化流程（Step 1 ~ Step 15） |
| **Pattern驱动** | 基于19种风险模式、8种API模式、7种业务模式智能生成 |
| **图片AI分析** | 自动提取PRD截图中的界面元素和流程 |
| **强制质量校验** | 5项校验确保用例质量 |
| **版本隔离** | PRD更新自动生成新版本，保留历史 |
| **飞书机器人** | 通过 cc-connect 在飞书聊天中直接触发用例生成 |
| **深度模式默认** | 默认全面覆盖，减少遗漏风险 |

---

## 二、环境准备

### 2.1 系统要求

- **操作系统**: Windows 10/11, macOS, Linux
- **Python**: 3.8+
- **Node.js**: 16+ (可选，用于DOCX生成)

### 2.2 安装依赖

```bash
# 1. 克隆项目
git clone <项目地址>
cd test-case-writer-plus

# 2. 安装Python依赖
pip install python-docx pyyaml pytesseract pillow pandas openpyxl pdfplumber

# 3. 安装Tesseract-OCR软件（可选，用于图片文字识别）
# Windows: https://github.com/UB-Mannheim/tesseract/wiki

# 4. 安装pandoc（文档转换，可选）
# Windows: https://pandoc.org/installing.html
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
test-case-writer-plus/
├── input/                            # 【用户输入】原始文档
│   ├── prd/                          # PRD需求文档
│   ├── tech-design/                  # 技术方案文档
│   └── images/                       # 相关图片（可选）
│
├── requirements/                     # 【AI生成】需求工作区（不纳入版本控制）
│   └── REQ-{编号}-{需求名称}/
│       ├── input/                    # 复制的原始文档
│       ├── extracted/                # 提取的结构化数据
│       │   ├── prd/                  # PRD提取结果
│       │   ├── tech-design/          # 技术方案提取结果
│       │   ├── images/               # 提取的图片
│       │   └── images-content.md     # 图片AI分析结果
│       └── output/                   # 生成的测试用例
│           ├── test-cases/           # 最新版本用例
│           ├── images/               # 图片符号链接
│           ├── version-report.md     # 版本差异报告
│           └── versions/             # 历史版本
│               ├── v1.0_20240410/
│               └── v1.1_20240415/
│
├── scripts/                          # 【辅助脚本】
│   ├── extractors/
│   │   ├── docx.py                   # Word文档提取
│   │   ├── feishu.py                 # 飞书文档提取
│   │   └── tech_design.py            # 技术方案增强提取
│   ├── output/
│   │   └── xmind.py                  # XMind文件生成
│   └── knowledge/
│       ├── distill.py                # 知识蒸馏
│       ├── index.py                  # 索引生成
│       └── clean_raw.py              # 原始文档清理
│
├── assets/                           # 【模板资源】
│   ├── template.xmind                # XMind空白模板
│   └── templates/                    # 文档模板库
│
├── test-case-writer-skill/           # 【Skill 核心目录】
│   ├── SKILL.md                      # AI 执行入口
│   ├── QUICKSTART.md                 # 快速开始指南
│   ├── OPERATIONS.md                 # 操作指引
│   ├── references/                   # 技能参考文档
│   │   ├── system/                   # 系统核心（执行引擎、Pattern路由）
│   │   ├── patterns/                 # Pattern层（风险/API/业务/错误）
│   │   ├── rules/                    # 规则与引擎
│   │   ├── schemas/                  # 格式规范
│   │   ├── quality/                  # 质量保障（5项强制校验）
│   │   ├── guides/                   # 操作指南
│   │   ├── base/                     # 测试基础
│   │   ├── platforms/upseller/       # UpSeller平台规则
│   │   ├── knowledge/                # 业务知识库
│   │   └── ...                       # 其他专业领域
│   └── scripts/                      # Skill内部脚本
│
├── TUTORIAL.md                       # 本操作手册
├── CLAUDE.md                         # AI开发指南
└── README.md                         # 项目说明
```

### 3.2 关键文件说明

#### 入口文档

| 文件 | 路径 | 用途 |
|------|------|------|
| `SKILL.md` | `test-case-writer-skill/SKILL.md` | AI执行入口，定义完整流程 |
| `QUICKSTART.md` | `test-case-writer-skill/QUICKSTART.md` | 快速开始指南（5分钟上手） |
| `OPERATIONS.md` | `OPERATIONS.md` | 操作指引 |
| `TUTORIAL.md` | `TUTORIAL.md` | 本操作手册 |
| `CLAUDE.md` | `CLAUDE.md` | AI操作指南（开发参考） |

#### 系统核心（P0必须加载）

| 文件 | 路径 | 用途 |
|------|------|------|
| `execution-engine.md` | `test-case-writer-skill/references/system/` | 15步执行流程详细定义 |
| `pattern-registry.md` | `test-case-writer-skill/references/system/` | Pattern优先级和冲突解决 |
| `quality-checks.md` | `test-case-writer-skill/references/quality/` | 5项强制质量校验 |

#### Pattern定义（按优先级加载）

| 文件 | 路径 | 用途 |
|------|------|------|
| `risk-patterns.md` | `test-case-writer-skill/references/patterns/` | 19种风险模式（LEVEL 1，强制执行） |
| `api-test-patterns.md` | `test-case-writer-skill/references/patterns/` | 8种API测试模式（LEVEL 2） |
| `business-test-patterns.md` | `test-case-writer-skill/references/patterns/` | 7种业务测试模式（LEVEL 2） |
| `error-patterns.md` | `test-case-writer-skill/references/patterns/` | 10种错误模式（LEVEL 3） |

#### 辅助脚本

| 文件 | 路径 | 用途 |
|------|------|------|
| `docx.py` | `scripts/extractors/` | Word→Markdown/JSON/YAML/OCR提取 |
| `feishu.py` | `scripts/extractors/` | 飞书文档提取（docx/wiki） |
| `feishu_doc_v2.py` | `scripts/` | 飞书文档提取V2（增强版，支持完整渲染） |
| `tech_design.py` | `scripts/extractors/` | 技术方案增强提取器（API/SQL识别） |
| `xmind.py` | `scripts/output/` | XMind思维导图文件生成器 |
| `distill.py` | `scripts/knowledge/` | 知识蒸馏（原始文档→结构化Wiki） |

#### 平台特定规则（UpSeller）

| 文件 | 路径 | 用途 |
|------|------|------|
| `platform-rules.md` | `test-case-writer-skill/references/platforms/upseller/` | 平台规则与不变性 |
| `business-scenarios.md` | `test-case-writer-skill/references/platforms/upseller/` | 业务场景库 |
| `vip-subscription.md` | `test-case-writer-skill/references/platforms/upseller/` | VIP套餐测试指南 |
| `procurement.md` | `test-case-writer-skill/references/platforms/upseller/` | 采购单测试指南 |
| `tax-compliance.md` | `test-case-writer-skill/references/platforms/upseller/` | NF-e/CFDI税务测试 |

---

## 四、核心概念

### 4.1 15步执行流程

```
输入 → Step 1:知识上下文 → Step 2:数据提取 → Step 3:需求验证 → Step 4:图片分析闸门
     → Step 5:输入分类 → Step 6:技术方案分析 → Step 7:Pattern路由 → Step 8:风险叠加 → Step 9:扩展生成
     → Step 10:去重规范 → Step 11:优先级判定 → Step 12:覆盖验证 → Step 13:输出格式化
     → Step 14:知识沉淀 → Step 15:自动归档推送 → 输出测试用例集 + 更新知识库
```

| 步骤 | 名称 | 关键动作 | 输出 |
|------|------|----------|------|
| **Step 1** | **知识上下文** | **从Wiki加载相关实体/API/规则** | **knowledge_context, matched_files** |
| Step 2 | 数据提取 | Word/飞书→Markdown/JSON，图片下载 | extracted/prd.json, extracted/images/ |
| **Step 3** | **需求验证** | **确认需求身份，防误操作** | **验证报告** |
| **Step 4** | **图片分析闸门** | **强制AI视觉分析** | **extracted/images-content.md** |
| Step 5 | 输入分类 | 识别业务对象、API、状态机 | classification=Hybrid/Business/API |
| **Step 6** | **技术方案分析** | **分析技术方案文档，提取API/SQL** | **api-schema.yaml** |
| Step 7 | Pattern路由 | 匹配Risk/API/Business Pattern | matched_patterns |
| Step 8 | 风险叠加 | 应用风险模式生成异常用例 | risk_test_cases + **ambiguities.json** |
| Step 9 | 扩展生成 | 应用API/Business模式 | expanded_cases |
| Step 10 | 去重规范 | 去重、规范化 | unique_cases |
| Step 11 | 优先级判定 | 分配P0/P1/P2/P3 | prioritized_cases |
| Step 12 | 覆盖验证 | 5项强制校验 | coverage_report |
| Step 13 | 输出格式化 | 多格式输出、版本控制、**歧义清单** | final_output, version_report, ambiguities.md |
| **Step 14** | **知识沉淀** | **提取业务实体/API/规则到知识库** | **knowledge_report** |
| **Step 15** | **自动归档推送** | **推送用例到远程仓库** | **git push** |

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

### 4.4 工作模式

| 模式 | 用例数量 | P0分布 | 适用场景 |
|------|----------|--------|----------|
| 快速模式 | ≤ 30 条 | ≤ 45% | 紧急上线、冒烟测试 |
| 标准模式 | 30-80 条 | 25-40% | 版本迭代、回归测试 |
| **深度模式（默认）** | 80-150 条 | 20-30% | 重大发布、新功能全面测试 |

---

## 五、完整工作流程

### 5.1 准备输入文档

#### 5.1.1 PRD文档要求

- **格式**: Word (.docx) 或 飞书文档链接
- **内容**: 功能需求、业务规则、界面原型
- **图片**: 界面截图、流程图（会被自动提取分析）

#### 5.1.2 技术方案文档要求（强烈推荐）

- **格式**: Word (.docx) 或 飞书文档链接
- **内容**:
  - 接口列表表格（包含接口名称、功能描述）
  - JSON请求/响应示例
  - SQL表结构（CREATE TABLE语句）
  - 业务流程图

### 5.2 Step 0: 数据提取

#### 5.2.1 自动提取（推荐）

只需把文档放入`input/`目录或发送飞书链接，AI会自动执行提取：

```
用户：为 "input/prd/采购单功能PRD.docx" 生成测试用例
```

AI自动执行：
1. 读取 `input/prd/采购单功能PRD.docx`
2. 生成目录名：`requirements/REQ-XXX-采购单功能/`
3. 复制文档到 `requirements/REQ-XXX/input/prd/`
4. 执行提取生成 `extracted/prd.md` 和 `extracted/prd.json`

**飞书文档提取**：
```
用户：为 https://xxx.feishu.cn/docx/xxx 生成测试用例
```

AI自动通过飞书开放平台API拉取文档内容，提取图片到 `extracted/images/feishu/`。

#### 5.2.2 手动提取

```bash
# PRD文档提取
python scripts/extractors/docx.py \
  "requirements/REQ-001-订单功能/input/prd/订单功能PRD.docx" \
  "requirements/REQ-001-订单功能/extracted/"

# 飞书文档提取
python scripts/extractors/feishu.py \
  "https://xxx.feishu.cn/docx/xxx" \
  "requirements/REQ-001-订单功能/extracted/"

# 技术方案增强提取
python scripts/extractors/tech_design.py \
  "requirements/REQ-001-订单功能/input/tech-design/接口设计.docx" \
  "requirements/REQ-001-订单功能/extracted/tech-design/"
```

#### 5.2.3 提取输出检查

提取完成后，检查以下文件：

```bash
ls requirements/REQ-XXX-订单功能/extracted/
# 应有：
# - prd/prd.md            PRD文本内容
# - prd/prd.json          结构化数据
# - images/               提取的图片
# - images-content.md     图片AI分析结果
# - tech-design/          技术方案提取结果（如有）
```

### 5.3 Step 3: 需求验证

读取 `extracted/prd.json` 中的 `metadata.title` 和 `metadata.source`，向用户确认需求名称和来源，防止误操作。

### 5.4 Step 4: 图片分析闸门

如果源文档包含图片，强制进行AI视觉分析，输出到 `extracted/images-content.md`。未分析不继续。

### 5.5 Step 5-15: 生成测试用例

数据提取完成后，执行测试用例生成：

```
用户：为 requirements/REQ-001-订单功能 生成测试用例
```

AI自动执行：
1. 加载 `execution-engine.md` 获取15步流程
2. 加载 `pattern-registry.md` 获取Pattern路由规则
3. 读取 `extracted/prd.json` 和 `tech-design.json`
4. 识别业务对象（Order/Inventory/Payment等）
5. 检测技术方案中的API定义
6. 分类为 Hybrid（PRD+技术方案）
7. 匹配并应用所有Pattern
8. 生成测试用例
9. 执行5项质量校验
10. 输出多格式文件（默认XMind Markdown）
11. 推送至 meiyunji-new 仓库

### 5.6 指定输出格式

默认输出 **XMind Markdown** 格式，可指定其他格式：

```
用户：为 requirements/REQ-XXX 生成测试用例，输出 Markdown 格式
用户：为 requirements/REQ-XXX 生成测试用例，输出 Excel 格式
用户：为 requirements/REQ-XXX 生成测试用例，输出 JSON 格式
用户：为 requirements/REQ-XXX 生成测试用例，输出 XMind 文件
```

**支持的格式**：
- `XMind Markdown` - 思维导图导入格式（默认）
- `.xmind` - 思维导图文件（直接用XMind打开）
- `Markdown` - 标准文档
- `Excel` - 测试管理工具格式
- `JSON` - CI/CD集成格式
- `CSV` - 数据分析格式

**直接生成 .xmind 文件**：

```bash
python scripts/output/xmind.py \
  "requirements/REQ-XXX/output/test-cases/用例.md" \
  "requirements/REQ-XXX/output/test-cases/用例.xmind" \
  --title "采购单测试用例集"
```

### 5.7 Step 9: 知识沉淀（可选）

测试用例生成完成后，从本次需求中提取业务知识，持续改进知识库。

**知识提取内容**：

| 类型 | 提取内容 | 存储位置 |
|------|----------|----------|
| 业务实体 | 新识别的实体、字段、状态机 | `knowledge/{module}.md` |
| API模式 | 新接口路径、参数模式、响应格式 | `knowledge/common.md` |
| 数据样本 | SKU格式、订单号格式、枚举值 | `knowledge/{module}.md` |
| 缺陷根因 | 测试中发现的缺陷分析 | `knowledge/common.md` |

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
cat requirements/REQ-XXX-采购单功能/output/test-cases/采购单功能-xmind.md
```

### 场景2：飞书文档直接生成

```
用户：为 https://xxx.feishu.cn/docx/xxx 生成测试用例
```

AI自动通过飞书API拉取文档、提取图片、分析生成。

### 场景3：已有需求目录（直接生成）

```
用户：为 requirements/REQ-003-库存同步功能 生成测试用例
```

AI检查 `extracted/prd.json`：
- 存在 → 直接生成
- 不存在 → 先执行Step 0提取 → 再生成

### 场景4：PRD更新（版本管理）

```
用户：为 "input/prd/库存同步功能PRD-v2.docx" 重新生成测试用例
```

AI执行：
1. 检测历史版本
2. 提取新版本PRD数据
3. 生成新用例
4. 对比差异
5. 创建版本报告

### 场景5：指定工作模式

```
用户：为 "input/prd/简单功能PRD.docx" 生成测试用例，使用快速模式
用户：为 "input/prd/支付系统PRD.docx" 生成测试用例，使用深度模式
```

**工作模式**：
- **快速模式**: 用例精简，适合简单功能（≤ 30 条）
- **标准模式**: 平衡覆盖和效率（30-80 条）
- **深度模式（默认）**: 全面覆盖，含并发/安全/性能测试（80-150 条）

---

## 七、高级功能

### 7.1 图片AI分析

当PRD包含界面截图时，启用图片分析：

```bash
# 文档提取时自动触发图片分析
python scripts/extractors/docx.py \
  "input/prd/需求文档.docx" \
  "requirements/REQ-XXX/extracted/"
```

**分析内容**：
- 界面截图 → 提取字段、按钮、表单
- 流程图 → 提取步骤、分支条件
- 数据报表 → 提取关键指标

### 7.2 技术方案增强提取

```bash
# 基础用法
python scripts/extractors/tech_design.py \
  "input/tech-design/接口设计.docx" \
  "extracted/tech-design/"

# 启用AI增强识别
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

使用 `xmind.py` 脚本将测试用例导出为 `.xmind` 文件。

```bash
python scripts/output/xmind.py \
  "requirements/REQ-XXX/output/test-cases/用例.md" \
  "requirements/REQ-XXX/output/test-cases/用例.xmind" \
  --title "采购单测试用例集"
```

**生成的.xmind文件包含**：
- 层次结构：模块 → 子分组 → 用例 → 详细信息
- 用例详情节点：优先级、测试方法、前置条件、测试步骤、预期结果
- 统计汇总节点（各优先级数量）

### 7.5 质量校验配置

5项强制校验在 `test-case-writer-skill/references/quality/quality-checks.md` 中定义：

1. **优先级分布检查** - P0/P1/P2/P3占比合规
2. **风险覆盖检查** - 业务对象对应Risk Pattern触发
3. **参数覆盖检查** - 边界值/枚举/必填/精度覆盖
4. **结构化断言检查** - P0/P1用例含SQL/Response断言
5. **图片分析覆盖检查** - 每张图片至少被1条用例引用

### 7.6 业务知识库

系统会自动从每次需求中提取业务数据，积累到知识库中以提升后续生成质量。

**知识库结构**：
```
raw-knowledge/                    # 原始知识数据层（手动放入）
├── 01-product/                   # 产品模块原始数据
├── 02-order/                     # 订单模块原始数据
├── 03-procurement/               # 采购模块原始数据
├── 04-inventory/                 # 库存模块原始数据
├── 05-customer-service/          # 客服模块原始数据
├── 06-data/                      # 数据模块原始数据
├── 07-finance/                   # 财务模块原始数据
└── 99-common/                    # 通用知识

knowledge/                        # LLM维护的知识层
├── _index.yaml                   # 模块索引
├── product.md                    # 产品模块知识
├── order.md                      # 订单模块知识
├── procurement.md                # 采购模块知识
├── inventory.md                  # 库存模块知识
├── common.md                     # 通用知识
└── state-machines/               # 状态机文件
```

**知识积累流程**：

1. **Step 1**: 从Wiki加载相关实体和API模式
2. **Step 8**: 基于实体匹配风险模式
3. **Step 9**: 使用知识库中的字段定义生成测试数据
4. **Step 14**: 提取新知识更新知识库

---

## 八、常见问题排查

### 8.1 提取阶段问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| API定义为空 | Word表格格式不规范 | 检查技术方案中是否有"接口"列的表格 |
| JSON识别失败 | JSON在表格单元格中 | 使用 `--ai-enhance` 启用增强识别 |
| 图片未提取 | 图片格式不支持 | 确保图片为PNG/JPG格式，内嵌在Word中 |
| 飞书文档拉取失败 | token过期或网络问题 | 检查 ~/.cc-connect/config.toml 中的凭证 |

### 8.2 生成阶段问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 缺少API测试用例 | 分类为Business而非Hybrid | 确保技术方案文档存在且包含API定义 |
| Risk Pattern未触发 | 业务对象识别错误 | 检查prd.json中business_objects字段 |
| 优先级分布不合理 | P0过多或过少 | 系统会自动调整，或手动指定工作模式 |
| 用例重复 | 多个Pattern生成相似用例 | Step 5会自动去重 |

### 8.3 格式问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| XMind导入失败 | Markdown格式不兼容 | 使用XMind 8 Update 8+版本 |
| Excel乱码 | 编码问题 | 确保使用UTF-8编码 |
| 图片引用失效 | 路径错误 | 检查output/images/是否存在 |

### 8.4 调试技巧

```bash
# 检查版本元数据
cat requirements/REQ-XXX/output/versions/v1.0_20240410/version-meta.yaml

# 检查版本差异报告
cat requirements/REQ-XXX/output/version-report.md
```

**手动触发特定模式**：

```
用户：为 requirements/REQ-XXX 生成测试用例，强制使用深度模式
用户：为 requirements/REQ-XXX 生成测试用例，重点覆盖并发场景
用户：为 requirements/REQ-XXX 生成测试用例，使用快速模式
```

---

## 九、最佳实践

### 9.1 文档准备

1. **PRD文档**
   - 明确的功能点列表
   - 业务规则用编号列出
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
REQ-010-订单添加销售终端选项
```

**版本号格式**：
```
v{major}.{minor}_{YYYYMMDD}

示例：
v1.0_20260410    # 首次生成
v1.1_20260415    # 功能增强
v2.0_20260420    # 重大变更
```

### 9.3 工作流程建议

**首次生成**：
1. 准备PRD和技术方案文档
2. 放入input/目录 或 发送飞书链接
3. 执行生成命令
4. 检查提取结果（prd.json, images-content.md）
5. 检查生成的用例
6. 如有问题，调整文档后重新生成

**迭代优化**：
1. 评审生成的测试用例
2. 标记缺失的场景
3. 更新PRD补充场景描述
4. 重新生成（会自动创建新版本）
5. 对比版本差异报告

### 9.4 团队协作

**评审流程**：
1. 开发提供技术方案文档
2. 测试使用系统生成初版用例
3. 测试负责人评审并补充
4. 开发确认接口定义准确性
5. 定稿后进入测试执行阶段

**版本管理**：
- `output/test-cases/` 始终指向最新版本
- `output/versions/` 保留历史版本
- `output/version-report.md` 记录版本差异

---

## 附录

### A. 命令速查表

```bash
# PRD文档提取
python scripts/extractors/docx.py <input.docx> <output_dir>

# 飞书文档提取
python scripts/extractors/feishu.py <feishu_url> <output_dir>

# 飞书文档提取（V2增强版）
python scripts/extract_feishu_doc_v2.py <feishu_url> <output_dir>

# 技术方案增强提取（API/SQL识别）
python scripts/extractors/tech_design.py <input.docx> <output_dir> [--ai-enhance] [--platform upseller]

# XMind文件生成
python scripts/output/xmind.py <input.md> <output.xmind> --title "标题"

# 知识蒸馏
python scripts/knowledge/distill.py --all --report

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
{"orderNo": "xxx"}

## 数据库设计
CREATE TABLE t_order (...)
```

### C. 相关文档索引

#### 核心文档
| 文档 | 路径 | 说明 |
|------|------|------|
| SKILL.md | test-case-writer-skill/SKILL.md | AI执行入口 |
| 执行引擎 | test-case-writer-skill/references/system/execution-engine.md | 15步流程 |
| Pattern注册中心 | test-case-writer-skill/references/system/pattern-registry.md | Pattern路由 |
| 风险模式 | test-case-writer-skill/references/patterns/risk-patterns.md | 19种风险模式 |
| API模式 | test-case-writer-skill/references/patterns/api-test-patterns.md | 8种API模式 |
| 业务模式 | test-case-writer-skill/references/patterns/business-test-patterns.md | 7种业务模式 |
| 质量校验 | test-case-writer-skill/references/quality/quality-checks.md | 5项校验 |

#### 平台特定规则
| 文档 | 路径 | 说明 |
|------|------|------|
| UpSeller平台规则 | test-case-writer-skill/references/platforms/upseller/platform-rules.md | 业务规则与不变性 |
| UpSeller业务场景 | test-case-writer-skill/references/platforms/upseller/business-scenarios.md | 业务场景库 |
| VIP套餐测试 | test-case-writer-skill/references/platforms/upseller/vip-subscription.md | VIP订阅测试指南 |
| 采购单测试 | test-case-writer-skill/references/platforms/upseller/procurement.md | 采购单测试指南 |
| 税务合规 | test-case-writer-skill/references/platforms/upseller/tax-compliance.md | NF-e/CFDI税务测试 |

#### 模板资源
| 文档 | 路径 | 说明 |
|------|------|------|
| 测试计划模板 | assets/templates/test-plan-template.md | 标准测试计划格式 |
| 测试报告模板 | assets/templates/test-report-template.md | 测试报告格式 |
| 订单同步用例 | assets/templates/order-sync-test-cases.md | 订单同步用例模板 |
| 库存同步用例 | assets/templates/inventory-sync-test-cases.md | 库存同步用例模板 |
| VIP套餐用例 | assets/templates/upseller-vip-subscription-test-cases.md | VIP套餐用例模板 |
| 采购单用例 | assets/templates/upseller-procurement-test-cases.md | 采购单用例模板 |
| 税务合规用例 | assets/templates/upseller-tax-compliance-test-cases.md | 税务合规用例模板 |

---

**文档版本**: v2.4  
**最后更新**: 2026-05-08  
**适用系统版本**: test-case-writer-plus v2.4+
