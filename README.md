# test-case-writer-plus

> 基于 AI 的跨境 ERP 测试用例自动生成引擎

---

## 简介

**test-case-writer-plus** 是一个专为跨境电商平台（UpSeller）设计的测试用例自动生成系统。它能够从 PRD 需求文档、技术方案中自动提取结构化数据，并基于风险模式、API 模式、业务模式智能生成高质量、可执行的测试用例。

核心目标：将测试用例编写时间从 **1-2 天** 缩短至 **30 分钟以内**。

---

## 核心能力

| 能力 | 说明 |
|------|------|
| **智能文档提取** | 支持 Word/Excel/PDF/图片自动提取为 Markdown/JSON/YAML |
| **图片 AI 分析** | 自动识别 PRD 截图中的界面元素、流程图、表格 |
| **Pattern 驱动生成** | 基于 19 种风险模式 + API/业务模式智能生成用例 |
| **强制质量校验** | 4 项自动校验（优先级/风险覆盖/参数/断言） |
| **多格式输出** | Markdown、XMind、Excel、JSON、CSV |
| **版本隔离** | PRD 更新时自动生成新版本，保留历史差异报告 |

---

## 快速开始

### 1. 环境准备

```bash
# Python 依赖
pip install python-docx pyyaml pytesseract pillow

# 可选：pandoc（文档转换）、docx（生成 Word）
```

### 2. 放入 PRD 文档

```bash
cp "你的需求文档.docx" input/prd/
```

### 3. 生成测试用例

在 Claude Code 中执行：

```
为 "input/prd/你的需求文档.docx" 生成测试用例
```

AI 将自动完成：
1. 数据提取（Word → Markdown + JSON）
2. 图片分析（OCR / AI 视觉识别）
3. 用例生成（9 步执行流程）
4. 质量校验（4 项强制检查）
5. 多格式输出（Markdown / XMind 等）

---

## 目录结构

```
test-case-writer-skill/
├── input/                               # 原始文档（PRD、技术方案、图片）
│   ├── prd/
│   ├── tech-design/
│   └── images/
├── requirements/                        # 需求工作区（AI 自动生成）
│   └── REQ-XXX-需求名称/
│       ├── input/                       # 复制的原始文档
│       ├── extracted/                   # 提取的结构化数据
│       │   ├── prd.md
│       │   ├── prd.json
│       │   ├── images/
│       │   └── images-content.md
│       └── output/                      # 生成的测试用例
│           ├── test-cases/
│           ├── images/
│           ├── version-report.md
│           └── versions/
├── scripts/                             # 项目辅助脚本
│   ├── extract_docx.py
│   ├── tech_design_extractor.py
│   ├── extract_images.py
│   └── xmind_generator.py
├── TUTORIAL.md                          # 标准操作手册
├── OPERATIONS.md                        # 操作指引
├── CLAUDE.md                            # AI 开发指南
├── README.md                            # 项目说明
│
└── test-case-writer-skill/               # Skill 核心目录
    ├── SKILL.md                         # AI 执行入口
    ├── QUICKSTART.md                    # 快速开始指南
    ├── scripts/                         # Skill 内部脚本
    ├── assets/                          # 模板资源
    │   └── templates/
    └── references/                      # 技能参考文档
        ├── system/                      # 执行引擎、Pattern 路由
        ├── patterns/                    # 风险/API/业务模式
        ├── rules/                       # 生成/覆盖/优先级引擎
        ├── schemas/                     # 格式规范
        ├── quality/                     # 4 项强制校验
        ├── guides/                      # 操作指南
        ├── platforms/upseller/          # UpSeller 平台规则
        ├── knowledge/                   # 业务知识库
        └── ...                          # 其他专业领域
```

---

## 文档索引

| 文档 | 说明 |
|------|------|
| [TUTORIAL.md](TUTORIAL.md) | 标准操作手册（推荐先看） |
| [OPERATIONS.md](OPERATIONS.md) | 快速操作指引 |
| [SKILL.md](test-case-writer-skill/SKILL.md) | AI 执行入口 |
| [CLAUDE.md](CLAUDE.md) | AI 开发参考 |

---

## 生成格式说明

默认输出 **Markdown** 格式，可指定其他格式：

```
生成测试用例，输出 XMind 格式
生成测试用例，输出 Excel 格式
```

### XMind 格式

可直接用 XMind Zen / XMind 2020+ 打开，包含：
- 模块 → 子分组 → 用例 → 详细信息的层级结构
- 所有用例节点默认折叠，便于浏览

---

## 维护信息

- **主要维护者**: 彭航
- **目标平台**: UpSeller 跨境电商 ERP
- **最后更新**: 2025-04-14
