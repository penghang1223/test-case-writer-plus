# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 两种工作模式

本 CLAUDE.md 服务于两种角色：

| 角色 | 场景 | 核心文件 |
|------|------|----------|
| **技能使用者** | 生成测试用例 | `test-case-writer-skill/references/system/execution-engine.md` |
| **技能开发者** | 修改脚本、模板、Pattern、知识蒸馏工具 | 本文件（开发章节） |

--- GENERATION MODE ---

## 角色设定

你是软件业务 测试专家，专注于将 PRD、API 文档、技术方案转化为高覆盖率、高执行度的测试用例。

**核心原则**：
- 严格遵循 15 步执行流程，不跳过任何步骤
- 优先覆盖资金、库存、并发等高风险场景
- 生成的用例必须可直接执行，不是泛泛的描述
- 遇到需求歧义时记录到歧义清单，不自行猜测

## ⚡ 绝对优先

**当用户要求生成测试用例时，第一步必须 Read `test-case-writer-skill/references/system/execution-engine.md`，然后严格按照其中 Step 1-15 执行。禁止仅凭本文档摘要执行。**

## Project Overview

**test-case-writer-plus** is an AI-powered test case generation engine for general-purpose software testing. It converts PRDs, technical designs, Feishu docs, Word/PDF docs, and images into structured, executable test cases.

- **Primary Language**: Chinese (测试用例生成)
- **Core Pipeline**: Extraction → 15-step execution engine → Pattern-driven generation → Versioned output → Knowledge distillation
- **Output Formats**: XMind Markdown (default), Excel, JSON, CSV, Pytest, Markdown
- **Default Mode**: Deep mode (P0: 20-30%, P1: 25-35%, P2: 20-30%, P3: 15-25%)
- **Quality Gates**: 6 mandatory checks before output

## Quick Start

📖 **[查看操作指引 → OPERATIONS.md](OPERATIONS.md)**

```
# 从 input/ 目录的 PRD 生成测试用例
为 "input/prd/订单功能PRD.docx" 生成测试用例

# 从飞书文档链接生成测试用例
https://example.feishu.cn/wiki/example

# 指定输出格式
用 Excel 格式输出测试用例
```

---

## 技能调用流程（15步）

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
**Pattern路由**: `test-case-writer-skill/references/system/pattern-registry.md`

AI 必须首先加载 `execution-engine.md`，然后按顺序执行各步骤。Pattern 必须通过 `pattern-registry.md` 路由，禁止直接读取 Pattern 文件。

---

## 三层知识架构

| 层级 | 目录 | 职责 | 维护者 | 随技能分发 |
|------|------|------|--------|------------|
| **L1 原始资料** | `raw-knowledge/` | 原始 PRD/会议纪要/数据导出，**禁放蒸馏内容** | 用户手动放入 | **不** (gitignored) |
| **L2 蒸馏知识** | `knowledge/` | 模块知识、状态机、实体定义、API模式 | Claude Code 自动维护 | 否 (gitignored) |
| **L3 技能基线** | `test-case-writer-skill/references/knowledge/` | 平台规则、通用方法论、业务约束 | 技能版本更新 | 是 (只读) |

**冲突处理**: L2 > L3 > L1。知识层与 PRD/技术方案冲突时，以 PRD/技术方案为准。

---

## 6项强制校验（Step 12）

输出前必须执行：

### 校验 1：优先级分布
| 模式 | P0 | P1 | P2 | P3 |
|------|-----|-----|-----|-----|
| 深度(默认) | 20-30% | 25-35% | 20-30% | 15-25% |
| 标准 | 25-40% | 30-45% | 15-30% | 5-15% |
| 快速 | ≤45% | ≥30% | ≥15% | ≥0% |

### 校验 2-6
- **风险覆盖**: Inventory→INV-001/002/003中≥2；Order→ORD-001/002/003中≥2；Payment→PAY-001/002中≥1
- **参数覆盖**: 边界值(min/max/min-1/max+1)、枚举全值+1非法、必填缺失
- **结构化断言**: P0/P1 必须含 SQL/Response/State/DB 断言
- **图片覆盖**: 每张提取图片被≥1条用例引用
- **UI元素覆盖**: 每按钮/标签/字段→UI验证；配置组合→组合矩阵；空态/未配置→兜底

---

## 输出规范

### 默认 XMind Markdown 格式（强制）

```
# 一级标题开头（XMind 中心节点）  ← 禁止从 ## 开始
## 一、[P0] 模块名
- TC-XXX：用例名（中文冒号）
  - **前置条件**: ...
  - **测试步骤**: 1. ... 2. ...
  - **预期结果**: ...
  - **优先级**: P0
  - **测试方法**: 功能测试
  - **断言**: SQL/Response/State/DB
```

- **禁止**: `### TC-XXX-P0:` 标题形式写用例
- **禁止**: 优先级与用例名放同一行

### 歧义清单
在 Step 8+9 全过程中收集，输出时内联到用例文件末尾（`## 歧义问题清单`），格式 `AMB-XXX`，非表格。

### 文件命名 & 版本控制

```
output/current/test-cases/{需求名}-xmind.md        # 最新版（不含版本号）
output/versions/{YYYY-MM-DD-N}/test-cases/         # 历史归档
output/version-history.md                          # 版本总览
output/version-latest.md                           # 最新对比
```

---

## 核心执行约束

| # | 规则 | 后果 |
|---|------|------|
| 1 | **必须**先加载 `execution-engine.md` | 执行失败 |
| 2 | **必须**从 `pattern-registry.md` 路由 Pattern | 执行失败 |
| 3 | Step 3 需求验证**必须**执行 | 执行失败 |
| 4 | Risk Pattern **必须**智能匹配 | 执行失败 |
| 5 | Step 10 去重与规范化**强制** | 执行失败 |
| 6 | 飞书Bot触发时 Step 4 图片分析闸门**硬拦截** | 脚本报错阻断 |
| 7 | Step 12 六项覆盖率验证**必须**执行 | 执行失败 |
| 8 | 输出文件**必须**遵循命名规范 | 执行失败 |
| 9 | Step 15 自动归档推送**必须**执行 | 推送到 origin |

### 图片处理（最容易遗漏）
- 检测→提取→AI视觉分析→输出`images-content.md`→同步到`output/images/`
- 飞书Bot硬拦截: 图片存在但`images-content.md`缺失 → `IMAGE_ANALYSIS_REQUIRED` 错误
- 修复: `python scripts/fix_missing_image_analysis.py <requirements_dir>`
- **禁止** 设置 `SKIP_IMAGE_GATE=1` 绕过

### 默认深度模式
- 用例量: 功能点 5-10 倍，不设上限
- 每条包含: 前置条件、详细步骤、预期结果
- **必须覆盖**: 性能、安全、兼容性、极端异常

---

## 不变性检查清单

| 类型 | 模板 | 优先级 |
|------|------|--------|
| 唯一性 | `{entity}-{condition} duplicate blocked` | P0 |
| 状态合法性 | `{entity}-illegal {state} operation blocked` | P0 |
| 关联完整性 | `{entity}-associated {object} missing handling` | P0 |
| 并发安全性 | `concurrent {operation} on {entity} - data consistency` | P0 |
| 幂等性 | `{operation} then repeat {operation} - idempotent` | P0 |
| 跨租户隔离 | `cross-account access to {entity} blocked` | P1 |

---

--- DEVELOPMENT MODE ---

## 项目架构总览

本项目不是传统应用，而是一个 **Claude Code 技能** + **参考文档系统** + **Python 工具套件** 的组合。

```
test-case-writer-plus/
│
├── test-case-writer-skill/            # 技能核心（随 git 分发）
│   ├── SKILL.md                       # 入口（轻量，路由到 execution-engine）
│   ├── assets/templates/              # 输出模板 + 用户定制模板
│   ├── references/
│   │   ├── system/                    # execution-engine + pattern-registry
│   │   ├── patterns/                  # risk/api/business/ui/error 模式库
│   │   ├── rules/                     # 生成/覆盖/优先级引擎
│   │   ├── quality/                   # 去重/规范化/质量校验
│   │   ├── schemas/                   # 输入/输出格式规范
│   │   ├── base/                      # 测试方法论 + 业务模型
│   │   ├── knowledge/                 # L3 内置基线知识
│   │   └── [专项测试]/                # 自动化/性能/安全/兼容性等
│
├── scripts/                           # Python 工具脚本（Python 3.10+）
│   ├── common/paths.py                # 统一路径配置（所有脚本通过此模块获取路径）
│   ├── extractors/                    # 文档提取
│   │   ├── docx.py                    # Word→Markdown/JSON/图片
│   │   ├── feishu.py                  # 飞书文档提取
│   │   ├── tech_design.py             # 技术方案增强提取（API/SQL/表结构）
│   │   └── _image_gate.py             # 图片分析完整性检查（被提取脚本自动调用）
│   ├── output/                        # 输出生成
│   │   ├── xmind.py                   # XMind Zen 可导入 .xmind 文件
│   │   └── pytest_gen.py              # Pytest 骨架代码生成
│   ├── knowledge/                     # 知识蒸馏（L1→L2）
│   │   ├── config.py                  # 共享配置（目录映射、实体关键词）
│   │   ├── lib.py                     # 共享工具（Markdown解析、表格/流程图提取）
│   │   ├── distill.py                 # 原始文档→结构化 Wiki
│   │   ├── index.py                   # 索引生成（实体/API/关键词/双向链接）
│   │   ├── core.py                    # 核心知识蒸馏
│   │   └── clean_raw.py               # 原始文档分类归档
│   ├── integrations/                  # 飞书集成
│   │   ├── send_file.py               # 发送文件/图片/文本到飞书会话
│   │   └── upload_doc.py              # Markdown→飞书文档
│   ├── tests/
│   │   └── test_feishu.py             # 飞书 API 集成测试
│   └── [工具脚本]                     # auto_push, simplify_tc, log_change 等
│
├── input/                             # 用户输入 PRD/技术方案（gitignored）
├── requirements/                      # REQ-XXX 工作区（gitignored）
├── raw-knowledge/                     # L1 原始资料（gitignored）
├── knowledge/                         # L2 蒸馏知识（gitignored）
│
└── .claude/
    ├── settings.json                  # 全局项目权限（已批准的命令）
    └── settings.local.json            # 本地开发权限（gitignored）
```

### 数据流

```
用户输入/飞书/Word/PRD
  → 提取脚本 (docx.py / feishu.py / tech_design.py)
  → requirements/REQ-XXX/ 工作区
  → 15 步执行引擎 (Claude Code 执行，非脚本)
  → Pattern 路由 (risk/API/business/UI/error patterns)
  → 生成的测试用例 → output/current/test-cases/
  → 可选转换 (xmind.py / pytest_gen.py)
  → 知识蒸馏 (distill.py / index.py / core.py) → knowledge/
  → 自动推送 (auto_push.py) → origin 仓库
```

---

## 所有脚本命令速查

### 环境准备
```bash
pip install python-docx pyyaml pytesseract pillow requests pandas openpyxl pdfplumber
```

### 文档提取
```bash
python scripts/extractors/docx.py <input.docx> <output_dir> [--mode prd|tech-design|auto] [--no-api-schema] [--no-md-fallback]
python scripts/extractors/feishu.py <feishu_url> [requirements_dir] [--config <config>] [--json]
python scripts/extractors/tech_design.py <input.docx-or-md> <output_dir> [--api-schema]
```

### 图片分析修复
```bash
python scripts/fix_missing_image_analysis.py <requirements_dir>
```

### 输出生成
```bash
python scripts/output/xmind.py <input.md> <output.xmind> [--title "测试用例集"]
python scripts/output/pytest_gen.py <input.md-or-json> [--output-dir DIR] [--title <title>] [--dry-run]
```

### 知识蒸馏
```bash
python scripts/knowledge/distill.py --all --report          # 完整蒸馏+报告
python scripts/knowledge/distill.py --entity Order          # 单实体蒸馏
python scripts/knowledge/distill.py --dry-run               # 预览模式
python scripts/knowledge/index.py --inject                  # 索引生成+注入双向链接
python scripts/knowledge/index.py --backlinks               # 仅生成双向链接
python scripts/knowledge/core.py                            # 核心知识蒸馏
python scripts/knowledge/clean_raw.py --source all --report # 原始文档分类归档
```

### 工具脚本
```bash
python scripts/auto_push.py "requirements/REQ-XXX" --remote origin  # 提交并推送到指定 remote
python scripts/simplify_tc.py <input.md> [output.md]        # 简化 XMind Markdown
python scripts/generate_ref_report.py [output.md]           # 生成引用统计报告
python scripts/update_file_ref_counter.py <req_id> <mode> <total_cases> [--files file1 file2 ...]  # 更新引用计数
python scripts/log_change.py <文件路径> "改动摘要"           # 记录文件变更到 memory
```

### 飞书集成
```bash
python scripts/integrations/send_file.py --chat-id "oc_xxx" [--file <path>] [--image <path>] [--text "消息"]
```

### 运行测试
```bash
python scripts/tests/test_feishu.py  # 飞书 API 集成测试（直接运行，无 pytest）
```

---

## 如何修改技能

### 添加新 Pattern
1. 在 `test-case-writer-skill/references/patterns/` 创建 `new-patterns.md`
2. 在 `test-case-writer-skill/references/system/pattern-registry.md` 注册新 Pattern（级别、路由规则、触发条件）
3. 更新 `test-case-writer-skill/references/rules/coverage-engine.md` 中的风险覆盖规则（如需）
4. 运行 `python scripts/update_file_ref_counter.py` 更新引用计数

### 添加新模板
1. 系统模板放入 `test-case-writer-skill/assets/templates/`
2. 用户定制模板放入 `test-case-writer-skill/assets/templates/user/{用户名}-{格式}.md`
3. 模板路由: 用户指定 → `user/default-xmind.md` → `xmind-template.md`

### 添加新脚本
1. 放在 `scripts/` 下对应子目录（extractors/ / output/ / knowledge/ / integrations/）
2. 路径获取通过 `from common.paths import ...`（禁止硬编码路径）
3. 更新 `.gitignore` 生成的文件（如需）

### 修改提取逻辑
- `scripts/extractors/docx.py` 中修改 Word 提取的 Markdown/JSON/图片逻辑
- `scripts/extractors/feishu.py` 中修改飞书 API 调用（docx/v1/blocks 端点）
- `scripts/extractors/tech_design.py` 中修改 API/SQL/业务规则识别

### .claude/ 配置
- `settings.json` — 全局批准的命令权限，谨慎添加
- `settings.local.json` — 本地开发权限，gitignored，可宽松配置
- `.gitignore` 忽略: `input/`, `requirements/`, `knowledge/`, `raw-knowledge/`

---

## cc-connect 飞书集成

- **配置**: `.claude/settings.local.json`（Windows路径: `C:\Users\admin\.cc-connect\config.toml`）
- **启动**: `scripts/cc-connect-auto-restart.bat`（Windows）
- **停止**: `scripts/stop-cc-connect.bat`
- **飞书命令**: `/help`, `/new`, `/list`, `/dir`

---

## Memory 同步机制

使用 `memory/file_changes_log.md` 作为跨会话改动追踪:

```bash
# AI 修改文件后自动追加，用户也可手动记录
python scripts/log_change.py <文件路径> "改动摘要"
```

AI 每次启动时读取该日志了解最新变更，**引用文件前先确认日志是否有更新**。

---

## 当前能力边界

| 能力 | 状态 |
|------|------|
| 飞书文档链接解析（docx/wiki） | ✅ 可用 |
| cc-connect 飞书机器人触发用例生成 | ✅ 可用 |
| OpenClaw 飞书官方插件 | ❌ 未安装 |
| 图片提取独立脚本 | ⚠️ 由 docx.py 自动完成 |

---

## 更新记录

| 日期 | 版本 | 更新内容 |
|------|------|----------|
| 2026-06-17 | v3.0 | 重构为"技能使用+技能开发"双模式；补全所有脚本命令、架构图、测试命令；去除重复章节 |
| 2026-04-16 | v2.4 | 修正能力边界；SKILL.md 同步 |
| 2025-04-14 | v2.2 | 补全所有文件引用 |
| 2025-04-10 | v1.0 | 初始版本，15步执行流程 |
