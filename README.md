# test-case-writer-plus

> 基于 AI 的通用软件测试用例生成引擎

---

## 简介

**test-case-writer-plus** 从 PRD、技术方案、接口定义和界面原型中提取测试依据，结合风险、API 和业务规则生成可执行、可追溯的测试用例。

核心目标：将测试用例编写时间从 **1-2 天** 缩短至 **30 分钟以内**。

---

## 核心能力

| 能力 | 说明 |
|------|------|
| **智能文档提取** | 支持 Word / 飞书文档（docx/wiki）/ PDF 自动提取为 Markdown + JSON |
| **图片 AI 分析** | 自动识别 PRD 截图中的界面元素、流程图、表格（强制闸门，不分析不继续） |
| **Pattern 驱动生成** | 风险、API、业务、错误和 UI 模式 |
| **条件化模块生成** | 接口/性能/安全模块仅在 PRD 提及时生成，未提及不生成 |
| **6 项强制质量校验** | 优先级分布 / 风险覆盖 / 参数覆盖 / 结构化断言 / 图片分析覆盖 / UI元素覆盖 |
| **多格式输出** | 默认 XMind Markdown（可导入 XMind Zen），支持 Excel / JSON / CSV |
| **版本隔离** | PRD 更新时自动生成新版本，保留历史差异报告 |
| **歧义清单** | 自动生成歧义/不理解/需确认问题清单，内联到用例文件末尾 |
| **知识库沉淀** | 每次生成后自动蒸馏业务实体/API/规则到知识库，持续提升后续生成质量 |
| **飞书机器人集成** | 通过 cc-connect 直接在飞书中触发用例生成 |
| **深度模式默认** | 用例不设上限，正向+异常+边界+状态流转+平台差异全场景覆盖 |

---

## 快速开始

### 方式一：通过 Claude Code 本地生成

#### 1. 环境准备

```bash
# Python 依赖
pip install python-docx pyyaml pillow requests pandas openpyxl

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

用例生成按 [S0–S13 工作流](test-case-writer-skill/references/system/stage-workflow.md) 推进。历史执行引擎的能力索引：
1. 知识上下文加载
2. 数据提取（Word → Markdown + JSON）
3. 需求验证（防止误操作）
4. 图片分析闸门（AI 视觉识别，强制通过）
5. 输入分类（业务对象 / API / 混合）
6. 技术方案分析
7. Pattern 路由
8. 风险叠加 + 歧义收集
9. 扩展生成
10. 去重与规范化
11. 优先级判定（P0-P3）
12. 6 项强制覆盖校验
13. 多格式输出 + 版本控制
14. **知识沉淀（强制）**：蒸馏实体/API/规则到知识库
15. 自动归档推送到远程仓库

### 方式二：通过飞书机器人

直接发送飞书文档链接到 cc-connect 飞书机器人即可触发完整的用例生成流程：

- **飞书文档链接**：`https://xxx.feishu.cn/docx/xxx`
- **飞书Wiki链接**：`https://xxx.feishu.cn/wiki/xxx`

AI 会自动通过飞书开放平台 API 拉取文档内容并生成测试用例。

---

## 条件化模块生成

系统不会默认生成所有专项测试模块。**只有 PRD/需求明确提及对应关键词时才生成**：

| 模块 | 触发关键词示例 | 未提及是否生成 |
|------|---------------|--------------|
| 性能测试 | 性能测试、压力测试、负载测试、并发测试、TPS、QPS | ❌ 不生成 |
| 安全测试 | 安全测试、SQL注入、XSS攻击、渗透测试、越权测试 | ❌ 不生成 |
| 接口测试 | 自动检测：技术方案含 API 定义时触发 | ❌ 不生成 |

基础功能测试（正向/异常/边界/状态流转/风险场景）始终生成。

---

## 目录结构

```
test-case-writer-plus/
├── input/                               # 原始文档（PRD、技术方案、图片）[gitignore]
├── requirements/                        # 需求工作区 [gitignore]
│   └── REQ-XXX-需求名称/
│       ├── input/                       # 复制的原始文档
│       ├── extracted/                   # 提取的结构化数据
│       │   ├── prd.md / prd.json
│       │   ├── images/                  # 提取的图片
│       │   └── images-content.md        # AI 图片分析结果
│       └── output/
│           ├── current/test-cases/      # 最新版本用例
│           ├── current/images/
│           └── versions/                # 历史版本
├── knowledge/                           # 蒸馏知识库（L2）[gitignore]
│   ├── business-entities/               # 业务实体定义（Order/Inventory/...）
│   ├── api-patterns/                    # API 接口模式库
│   ├── state-machines/                  # 状态机定义
│   ├── common.md                        # 通用知识（缺陷根因、API规范）
│   └── _indexes/                        # 自动生成的索引
├── raw-knowledge/                       # 原始资料层（L1）[gitignore]
│   ├── 01-product/ ~ 07-finance/        # 按模块组织的原始PRD/技术方案
│   └── 99-common/                       # 通用资料
├── scripts/                             # 项目辅助脚本
│   ├── extractors/
│   │   ├── docx.py                      # Word 文档提取
│   │   ├── feishu.py                    # 飞书文档提取
│   │   ├── tech_design.py               # 技术方案增强提取
│   │   └── _image_gate.py               # 图片分析完整性检查
│   ├── knowledge/
│   │   ├── distill.py                   # 知识蒸馏（原始资料 → 结构化知识）
│   │   ├── index.py                     # 索引生成
│   │   └── core.py                      # 知识库精华更新
│   ├── output/
│   │   └── xmind.py                     # XMind 文件生成
│   └── auto_push.py                     # 用例生成后自动推送
├── CLAUDE.md                            # AI 开发指南
├── README.md                            # 本文件
│
└── test-case-writer-skill/              # Skill 核心目录
    ├── SKILL.md                         # AI 执行入口
    ├── QUICKSTART.md                    # 快速开始指南
    ├── OPERATIONS.md                    # 操作指引
    ├── assets/                          # 模板资源
    │   └── templates/
    │       ├── xmind-template.md        # XMind 格式模板
    │       └── user/                    # 用户自定义模板
    └── references/                      # 技能参考文档
        ├── system/                      # 执行引擎、Pattern 路由
        │   ├── stage-workflow.md        # S0–S13 用例流程
        │   ├── pattern-registry.md      # Pattern 注册中心
        │   ├── generation-flow.md       # 用例生成流程（Step 6-12）
        │   ├── output-version-flow.md   # 输出版本流程（Step 13）
        │   └── archive-push-flow.md     # 知识沉淀与推送（Step 14-15）
        ├── patterns/                    # 测试模式
        │   ├── risk-patterns.md         # 19种风险模式（Level 1，强制）
        │   ├── api-test-patterns.md     # API 模式（Level 2）
        │   ├── business-test-patterns.md # 业务模式（Level 2）
        │   ├── ui-test-patterns.md      # UI 验证模式（Level 2.5）
        │   └── error-patterns.md        # 异常模式（Level 3）
        ├── rules/                       # 生成/覆盖/优先级引擎
        ├── schemas/                     # 格式规范 + 模式配置
        ├── quality/                     # 6 项强制校验
        ├── guides/                      # 操作指南
        └── knowledge/                   # 技能基线知识（L3，静态只读）
```

---

## 文档索引

| 文档 | 说明 |
|------|------|
| [CLAUDE.md](CLAUDE.md) | 项目和开发约定 |
| [安装与渠道配置](docs/setup-guide.md) | 依赖、本地与远程文档渠道 |
| [格式 A/B](docs/testcase_format.md) | 完整用例与测试点表示 |
| [SKILL.md](test-case-writer-skill/SKILL.md) | AI 执行入口 |
| [QUICKSTART.md](test-case-writer-skill/QUICKSTART.md) | 快速开始指南 |
| [OPERATIONS.md](OPERATIONS.md) | 操作指引 |

---

## 三层知识体系

| 层级 | 目录 | 职责 | 维护方式 |
|------|------|------|----------|
| **L1 原始资料** | `raw-knowledge/` | 原始 PRD/技术方案/会议纪要 | 手动放入 |
| **L2 蒸馏知识** | `knowledge/` | 结构化实体/API/规则/状态机 | distill.py 自动蒸馏 |
| **L3 技能基线** | `references/knowledge/` | 平台通用规则、测试方法论 | 随版本更新 |

冲突处理：L2 > L3 > L1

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
- **.xmind 文件**：可直接用 XMind Zen / XMind 2020+ 打开

---

## 工作模式

系统支持三种工作模式，**默认使用深度模式**：

| 模式 | 用例数量 | 覆盖范围 | 适用场景 |
|------|----------|----------|----------|
| 快速模式 | ≤ 30 条 | 核心功能 + 关键异常 | 紧急上线、冒烟测试 |
| 标准模式 | 30-80 条 | 全部功能 + 主要异常 | 版本迭代、回归测试 |
| **深度模式（默认）** | 不设上限 | 正向+异常+边界+状态流转+平台差异全场景覆盖 | 重大发布、新功能全面测试 |

---

## 维护信息

- **主要维护者**: 彭航
- **适用范围**：软件功能、接口、交互和回归测试
- **最后更新**: 2026-05-22
