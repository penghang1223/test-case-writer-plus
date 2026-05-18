# test-case-writer-plus

> 基于 AI 的测试用例自动生成引擎

---

## 简介

**test-case-writer-plus** 是一个测试用例自动生成系统。它能够从 PRD 需求文档、技术方案中自动提取结构化数据，并基于风险模式、API 模式、业务模式智能生成高质量、可执行的测试用例。

核心目标：将测试用例编写时间从 **1-2 天** 缩短至 **30 分钟以内**。

---

## 核心能力

| 能力 | 说明 |
|------|------|
| **智能文档提取** | 支持 Word/飞书文档/PDF/图片自动提取为 Markdown/JSON |
| **图片 AI 分析** | 自动识别 PRD 截图中的界面元素、流程图、表格 |
| **Pattern 驱动生成** | 基于 19 种风险模式 + API/业务模式智能生成用例 |
| **强制质量校验** | 5 项自动校验（优先级/风险覆盖/参数/断言/图片覆盖） |
| **多格式输出** | Markdown、XMind、Excel、JSON、CSV |
| **版本隔离** | PRD 更新时自动生成新版本，保留历史差异报告 |
| **飞书机器人集成** | 通过 cc-connect 直接在飞书中触发用例生成 |
| **深度模式默认** | 用例不设上限，正向+异常+边界+状态流转+平台差异全场景覆盖 |

---

## 快速开始

### 方式一：通过 Claude Code 本地生成

#### 1. 环境准备

```bash
# Python 依赖
pip install python-docx pyyaml pytesseract pillow

# 可选：pandoc（文档转换）
```

#### 2. 放入 PRD 文档

```bash
cp "你的需求文档.docx" input/prd/
```

#### 3. 生成测试用例

在 Claude Code 中执行：

```
为 "input/prd/你的需求文档.docx" 生成测试用例
```
<img width="2970" height="1557" alt="image" src="https://github.com/user-attachments/assets/6b2b1463-bc6b-47f4-98ce-bfd0fee3e14c" />

AI 将自动完成：
1. 数据提取（Word → Markdown + JSON）
2. 图片分析（AI 视觉识别界面元素、流程步骤）
3. 用例生成（11 步执行流程）
4. 质量校验（5 项强制检查）
5. 多格式输出（默认 XMind Markdown）

### 方式二：通过飞书机器人

直接发送以下链接到 cc-connect 飞书机器人即可触发完整的用例生成流程：

- **飞书文档链接**：`https://xxx.feishu.cn/docx/xxx`
- **飞书Wiki链接**：`https://xxx.feishu.cn/wiki/xxx`
<img width="1729" height="1570" alt="image" src="https://github.com/user-attachments/assets/03617135-fbf4-40f2-a397-f85c80a1a35d" />

AI 会自动通过飞书开放平台 API 拉取文档内容并生成测试用例。

---

## 目录结构

```
test-case-writer-plus/
├── input/                               # 原始文档（PRD、技术方案、图片）（仅保留目录结构，不纳入版本控制）
│   ├── prd/
│   ├── tech-design/
│   └── images/
├── requirements/                        # 需求工作区（仅保留目录结构，不纳入版本控制）
├── knowledge/                           # 知识库（仅保留目录结构，不纳入版本控制）
├── raw-knowledge/                       # 原始知识库（仅保留目录结构，不纳入版本控制）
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
│   ├── extractors/
│   │   ├── docx.py
│   │   ├── feishu.py
│   │   ├── tech_design.py
│   │   └── _image_gate.py
│   ├── output/
│   │   └── xmind.py
│   └── auto_push.py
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
        ├── quality/                     # 5 项强制校验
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

默认输出 **XMind Markdown** 格式，可指定其他格式：

```
生成测试用例，输出 Markdown 格式
生成测试用例，输出 Excel 格式
生成测试用例，输出 JSON 格式
```

### XMind 格式

- **Markdown 格式**：可直接导入 XMind，包含模块 → 子分组 → 用例 → 详细信息的层级结构
- **.xmind 文件**：可直接用 XMind Zen / XMind 2020+ 打开，所有用例节点默认折叠，便于浏览

---

## 工作模式

系统支持三种工作模式，**默认使用深度模式**：

| 模式 | 用例数量 | 覆盖范围 | 适用场景 |
|------|----------|----------|----------|
| 快速模式 | ≤ 30 条 | 核心功能 + 关键异常 | 紧急上线、冒烟测试 |
| 标准模式 | 30-80 条 | 全部功能 + 主要异常 | 版本迭代、回归测试 |
| **深度模式（默认）** | 不设上限 | 正向+异常+边界+状态流转+平台差异全场景覆盖 | 重大发布、新功能全面测试 |

---

## 通过 cc-connect 飞书机器人触发

直接发送以下格式到飞书 cc-connect 机器人：

```
为以下飞书文档生成测试用例：[飞书文档链接]

【执行要求】
1. 先读取 test-case-writer-skill/references/system/execution-engine.md，严格按 15 步流程执行
2. 输出格式为 XMind Markdown
3. 用例数量不设上限，宁多勿少，全场景覆盖
4. 用例中不显示优先级标签（P0/P1/P2/P3 不在用例中出现）
5. 需求目录名必须严格从飞书文档 metadata.title 提取
6. 生成完成后执行 auto_push.py 推送到远程仓库
```

详细说明参见 [cc-connect-prompt.md](cc-connect-prompt.md)

---

## 维护信息

- **主要维护者**: 彭航
- **最后更新**: 2026-05-18
