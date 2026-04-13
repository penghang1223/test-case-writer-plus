# 测试用例自动生成系统 - 完整使用教程

## 目录

1. [项目概述](#一项目概述)
2. [环境准备](#二环境准备)
3. [目录结构](#三目录结构)
4. [核心概念](#四核心概念)
5. [完整工作流程](#五完整工作流程)
6. [使用场景示例](#六使用场景示例)
7. [高级功能](#七高级功能)
8. [常见问题排查](#八常见问题排查)
9. [最佳实践](#九最佳实践)

---

## 一、项目概述

### 1.1 什么是测试用例自动生成系统

这是一个基于AI的测试用例生成引擎，专门用于跨境ERP系统（UpSeller平台）的测试。它能够：

- **自动提取** Word/Excel/PDF中的需求文档和技术方案
- **智能识别** 业务对象、API接口、状态机、数据库表结构
- **自动生成** 结构化、高覆盖、可执行的测试用例
- **多格式输出** Markdown、XMind(.xmind/.md)、Excel、JSON、CSV
- **版本管理** PRD更新时自动对比差异、归档历史版本

### 1.3 XMind 格式说明

支持两种XMind输出格式：

| 格式 | 文件扩展名 | 使用方式 | 特点 |
|------|-----------|----------|------|
| **XMind 文件** | `.xmind` | 直接用XMind打开 | 完整功能，含图标、样式、标记 |
| **XMind Markdown** | `.md` | 导入XMind软件 | 文本格式，便于版本控制 |

**推荐使用 `.xmind` 格式**，直接生成可打开的思维导图文件。

### 1.2 核心优势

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

# 2. 安装Python依赖
pip install python-docx pyyaml pandoc

# 3. 安装pandoc (文档转换)
# Windows: https://pandoc.org/installing.html
# macOS: brew install pandoc
# Linux: sudo apt-get install pandoc

# 4. 安装Node.js依赖 (可选，用于生成DOCX)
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
test-case-writer-plus/
├── SKILL.md                          # 技能入口（AI读取）
├── QUICKSTART.md                     # 快速开始指南
├── OPERATIONS.md                     # 操作指引
├── TUTORIAL.md                       # 本教程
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
├── scripts/                          # 辅助脚本
│   ├── extract_docx.py              # Word文档提取工具
│   └── extract_images.py            # 图片提取工具
│
└── references/                       # 技能参考文档
    ├── system/                       # 系统核心
    │   ├── execution-engine.md      # 9步执行流程
    │   └── pattern-registry.md      # Pattern路由中心
    ├── patterns/                     # Pattern定义
    │   ├── risk-patterns.md         # 风险模式（LEVEL 1）
    │   ├── api-test-patterns.md     # API模式（LEVEL 2）
    │   ├── business-test-patterns.md# 业务模式（LEVEL 2）
    │   └── error-patterns.md        # 错误模式（LEVEL 3）
    ├── rules/                        # 规则引擎
    ├── schemas/                      # 格式规范
    └── quality/                      # 质量保障
```

### 3.2 关键文件说明

| 文件 | 用途 |
|------|------|
| `SKILL.md` | AI执行入口，定义完整流程 |
| `execution-engine.md` | 9步执行流程详细定义 |
| `pattern-registry.md` | Pattern优先级和冲突解决 |
| `extract_docx.py` | Word→Markdown/JSON提取工具 |

---

## 四、核心概念

### 4.1 9步执行流程

```
输入 → Step0:数据提取 → Step1:输入分类 → Step2:Pattern路由
     → Step3:风险叠加 → Step4:扩展生成 → Step5:去重规范
     → Step6:优先级判定 → Step7:覆盖验证 → Step8:输出格式化 → 输出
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

#### 5.2.2 手动提取

```bash
# PRD文档提取
python scripts/extract_docx.py \
  "requirements/REQ-001-订单功能/input/prd/订单功能PRD.docx" \
  "requirements/REQ-001-订单功能/extracted/" \
  --mode=prd

# 技术方案提取（--mode=tech-design启用API/SQL识别）
python scripts/extract_docx.py \
  "requirements/REQ-001-订单功能/input/tech-design/接口设计.docx" \
  "requirements/REQ-001-订单功能/extracted/tech-design/" \
  --mode=tech-design
```

**提取参数说明**：

| 参数 | 说明 |
|------|------|
| `--mode=prd` | PRD模式，提取业务需求和规则 |
| `--mode=tech-design` | 技术方案模式，识别API/SQL/JSON |
| `--mode=auto` | 自动检测（默认） |
| `--no-api-schema` | 不生成OpenAPI YAML文件 |
| `--no-md-fallback` | 禁用从MD文件补充信息 |

#### 5.2.3 提取输出检查

提取完成后，检查以下文件：

```bash
ls requirements/REQ-XXX-订单功能/extracted/
# 应有：
# - prd.md          PRD文本内容
# - prd.json        结构化数据（业务对象、功能点）
# - images/         提取的图片
# - images-content.md  图片AI分析结果（如适用）

# 技术方案还应有：
# - tech-design.md       技术方案文本
# - tech-design.json     结构化数据（api_definitions, sql_definitions）
# - tech-design-api.yaml OpenAPI规范
```

**检查提取的API定义**：

```bash
cat requirements/REQ-XXX/extracted/tech-design.json | grep -A5 '"api_definitions"'
```

预期输出：
```json
"api_definitions": [
  {
    "name": "创建采购单",
    "method": "POST",
    "path": "/api/procure/create",
    "description": "创建采购单草稿"
  }
]
```

#### 5.2.4 图片处理

如果PRD包含界面截图，需要额外执行图片分析：

```bash
# 提取并分析图片
python scripts/extract_images.py \
  "requirements/REQ-XXX/input/prd/文档.docx" \
  "requirements/REQ-XXX/extracted/images/"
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
python scripts/xmind_generator.py \
  "requirements/REQ-XXX/output/test-cases/用例.md" \
  "requirements/REQ-XXX/output/test-cases/用例.xmind"

# 或从JSON生成
python scripts/xmind_generator.py \
  "requirements/REQ-XXX/output/test-cases/用例.json" \
  "requirements/REQ-XXX/output/test-cases/用例.xmind" \
  --title "采购单测试用例集"
```

生成的 `.xmind` 文件直接用 XMind 8/Zen 打开，包含：
- 优先级标记（P0红色、P1橙色、P2黄色、P3绿色）
- 测试方法图标
- 层次结构：模块 → 子分组 → 用例 → 详细信息
- 统计汇总节点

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
1. 检测历史版本（如 v1.0）
2. 提取新版本PRD数据
3. 生成新用例
4. 对比差异
5. 创建版本报告

**版本目录结构**：
```
output/
├── test-cases/                    # 最新版本（简化文件名）
│   └── 库存同步功能-测试用例.md
├── version-report.md              # 版本差异报告
└── versions/
    ├── v1.0_20240410/            # 历史版本1
    │   └── test-cases/
    └── v1.1_20240415/            # 历史版本2
        └── test-cases/
```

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
python scripts/extract_images.py \
  "input/prd/需求文档.docx" \
  "requirements/REQ-XXX/extracted/images/"
```

**分析内容**：
- 界面截图 → 提取字段、按钮、表单
- 流程图 → 提取步骤、分支条件
- 数据报表 → 提取关键指标

### 7.2 技术方案增强提取

技术方案文档使用 `--mode=tech-design` 启用增强提取：

```bash
python scripts/extract_docx.py \
  "input/tech-design/接口设计.docx" \
  "extracted/tech-design/" \
  --mode=tech-design
```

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
references/patterns/risk-patterns.md

# 添加API测试模式
references/patterns/api-test-patterns.md

# 添加业务模式
references/patterns/business-test-patterns.md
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

### 7.4 质量校验配置

4项强制校验在 `references/quality/quality-checks.md` 中定义：

1. **优先级分布检查** - P0/P1/P2/P3占比合规
2. **风险覆盖检查** - 业务对象对应Risk Pattern触发
3. **参数覆盖检查** - 边界值/枚举/必填/精度覆盖
4. **结构化断言检查** - P0/P1用例含SQL/Response断言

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

### 8.4 调试技巧

**查看执行日志**：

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

**输出文件命名**：
```
{需求名}-v{版本号}-{格式标识}.{扩展名}

示例：
订单支持更改商品配对信息-v2.0-xmind.md
库存同步功能-v1.1-excel.xlsx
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

---

## 附录

### A. 命令速查表

```bash
# 数据提取
python scripts/extract_docx.py <input.docx> <output_dir> --mode=tech-design

# 图片提取
python scripts/extract_images.py <input.docx> <output_dir>

# 生成XMind文件
python scripts/xmind_generator.py <input.md|json> <output.xmind> [--title "标题"]

# 查看帮助
python scripts/extract_docx.py --help
python scripts/xmind_generator.py --help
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

| 文档 | 路径 | 说明 |
|------|------|------|
| SKILL.md | ./SKILL.md | AI执行入口 |
| 执行引擎 | references/system/execution-engine.md | 9步流程 |
| Pattern注册中心 | references/system/pattern-registry.md | Pattern路由 |
| 风险模式 | references/patterns/risk-patterns.md | 19种风险模式 |
| API模式 | references/patterns/api-test-patterns.md | 8种API模式 |
| 业务模式 | references/patterns/business-test-patterns.md | 7种业务模式 |
| 质量校验 | references/quality/quality-checks.md | 4项校验 |

---

**教程版本**: v1.0  
**最后更新**: 2026-04-13  
**适用系统版本**: test-case-writer-plus v2.1+
