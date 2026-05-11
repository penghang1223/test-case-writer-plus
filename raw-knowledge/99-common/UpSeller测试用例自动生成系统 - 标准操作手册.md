---

## 一、项目概述

### 1.1 背景

在跨境ERP系统（UpSeller平台）的测试工作中，测试团队面临以下挑战：

1.1.1 业务复杂度

- 系统涵盖订单、库存、采购、促销、物流等多个核心业务模块
- 业务流程涉及多平台对接（TikTok、Mercado、Shopee等）
1.1.2 传统测试用例编写的问题

- 人工编写效率低：一个中等复杂度的需求需要1-2天编写用例
- 覆盖不全面：容易遗漏边界场景、异常流程、并发场景
- 质量不稳定：依赖个人经验，新人产出质量差异大
1.1.3 技术文档利用率低

- 技术方案中的接口定义、SQL设计、流程图未能充分利用
- 图片中的界面元素、流程步骤需要人工识别
### 1.2 目标

本系统旨在建立一个标准化、自动化的测试用例生成流程，实现：

1.2.1 效率目标

- 将测试用例编写时间从1-2天缩短至30分钟以内
- 实现PRD文档到测试用例的一站式自动生成
- 支持批量处理，一次处理多个需求文档
1.2.2 质量目标

- 确保核心业务场景100%覆盖（P0级别）
- 基于风险模式自动识别异常场景和边界条件
- 通过4项强制质量校验确保用例可执行性
1.2.3 标准化目标

- 建立统一的测试用例格式和规范
- 实现版本管理：PRD更新时自动对比差异
- 支持多格式输出（Markdown/XMind/Excel/JSON）
1.2.4知识积累目标

- 构建业务知识库，从每次需求中提取业务实体和规则
- 形成API模式库，复用接口测试经验
- 持续学习，提升后续生成的准确性和覆盖率
### 1.3 什么是测试用例自动生成系统

这是一个基于AI的测试用例生成引擎，专门用于跨境ERP系统（UpSeller平台）的测试。它能够：

- 自动提取 Word/Excel/PDF中的需求文档和技术方案
- 智能识别 业务对象、API接口、状态机、数据库表结构
- 自动生成 结构化、高覆盖、可执行的测试用例
- 多格式输出 Markdown、XMind Markdown、Excel、JSON、CSV
- 版本管理 PRD更新时自动对比差异、归档历史版本
### 1.4 核心优势

| 特性 | 说明 | 9步执行流程 | 从数据提取到输出生成，标准化流程 | Pattern驱动 | 基于风险模式、API模式、业务模式智能生成 | 图片AI分析 | 自动提取PRD截图中的界面元素和流程 | 强制质量校验 | 4项校验确保用例质量 | 版本隔离 | PRD更新自动生成新版本，保留历史 |
特性

说明

9步执行流程

从数据提取到输出生成，标准化流程

Pattern驱动

基于风险模式、API模式、业务模式智能生成

图片AI分析

自动提取PRD截图中的界面元素和流程

强制质量校验

4项校验确保用例质量

版本隔离

PRD更新自动生成新版本，保留历史

---

## 二、环境准备

### 2.1 系统要求

- 操作系统: Windows 10/11, macOS, Linux
- Python: 3.8+
- Node.js: 16+ (用于DOCX生成)
### 2.2 安装依赖

### 2.3 项目初始化

---

## 三、目录结构

### 3.1 完整目录树

### 3.2 关键文件说明

#### 入口文档

| 文件 | 路径 | 用途 | SKILL.md | ./SKILL.md | AI执行入口，定义完整流程 | QUICKSTART.md | ./QUICKSTART.md | 快速开始指南（5分钟上手） | OPERATIONS.md | ./OPERATIONS.md | 操作指引 | TUTORIAL.md | ./TUTORIAL.md | 详细操作手册 | CLAUDE.md | ./CLAUDE.md | AI操作指南（开发参考） |
文件

路径

用途

SKILL.md

./SKILL.md

AI执行入口，定义完整流程

QUICKSTART.md

./QUICKSTART.md

快速开始指南（5分钟上手）

OPERATIONS.md

./OPERATIONS.md

操作指引

TUTORIAL.md

./TUTORIAL.md

详细操作手册

CLAUDE.md

./CLAUDE.md

AI操作指南（开发参考）

#### 系统核心（P0必须加载）

| 文件 | 路径 | 用途 | execution-engine.md | references/system/ | 9步执行流程详细定义 | pattern-registry.md | references/system/ | Pattern优先级和冲突解决 |
文件

路径

用途

execution-engine.md

references/system/

9步执行流程详细定义

pattern-registry.md

references/system/

Pattern优先级和冲突解决

#### Pattern定义（按优先级加载）

| 文件 | 路径 | 用途 | risk-patterns.md | references/patterns/ | 19种风险模式（LEVEL 1，强制执行） | api-test-patterns.md | references/patterns/ | 8种API测试模式（LEVEL 2） | business-test-patterns.md | references/patterns/ | 7种业务测试模式（LEVEL 2） | error-patterns.md | references/patterns/ | 10种错误模式（LEVEL 3） | test-patterns.md | references/patterns/ | 基础测试模式 |
文件

路径

用途

risk-patterns.md

references/patterns/

19种风险模式（LEVEL 1，强制执行）

api-test-patterns.md

references/patterns/

8种API测试模式（LEVEL 2）

business-test-patterns.md

references/patterns/

7种业务测试模式（LEVEL 2）

error-patterns.md

references/patterns/

10种错误模式（LEVEL 3）

test-patterns.md

references/patterns/

基础测试模式

#### 规则引擎

| 文件 | 路径 | 用途 | generation-engine.md | references/rules/ | 用例生成规则 | coverage-engine.md | references/rules/ | 覆盖率验证引擎 | priority-engine.md | references/rules/ | 优先级判定引擎 | version-control-engine.md | references/rules/ | 版本控制与差异报告 |
文件

路径

用途

generation-engine.md

references/rules/

用例生成规则

coverage-engine.md

references/rules/

覆盖率验证引擎

priority-engine.md

references/rules/

优先级判定引擎

version-control-engine.md

references/rules/

版本控制与差异报告

#### 质量保障

| 文件 | 路径 | 用途 | quality-checks.md | references/quality/ | 4项强制质量校验 | deduplicate-guide.md | references/quality/ | 用例去重策略 | normalize-guide.md | references/quality/ | 格式规范化 |
文件

路径

用途

quality-checks.md

references/quality/

4项强制质量校验

deduplicate-guide.md

references/quality/

用例去重策略

normalize-guide.md

references/quality/

格式规范化

#### 辅助脚本

| 文件 | 路径 | 用途 | extract_docx.py | scripts/ | Word→Markdown/JSON/YAML/OCR提取 | extract_images.py | scripts/ | 图片提取工具 | tech_design_extractor.py | scripts/ | 技术方案增强提取器（API/SQL识别） | xmind_generator.py | scripts/ | XMind思维导图文件生成器 |
文件

路径

用途

extract_docx.py

scripts/

Word→Markdown/JSON/YAML/OCR提取

extract_images.py

scripts/

图片提取工具

tech_design_extractor.py

scripts/

技术方案增强提取器（API/SQL识别）

xmind_generator.py

scripts/

XMind思维导图文件生成器

#### 平台特定规则（UpSeller）

| 文件 | 路径 | 用途 | platform-rules.md | references/platforms/upseller/ | 平台规则与不变性 | business-scenarios.md | references/platforms/upseller/ | 业务场景库 | vip-subscription.md | references/platforms/upseller/ | VIP套餐测试指南 | procurement.md | references/platforms/upseller/ | 采购单测试指南 | tax-compliance.md | references/platforms/upseller/ | 税务合规测试（NF-e/CFDI） | faq.md | references/platforms/upseller/ | 常见问题 | platform-specific-testing.md | references/platforms/ | 多平台测试通用指南 |
文件

路径

用途

platform-rules.md

references/platforms/upseller/

平台规则与不变性

business-scenarios.md

references/platforms/upseller/

业务场景库

vip-subscription.md

references/platforms/upseller/

VIP套餐测试指南

procurement.md

references/platforms/upseller/

采购单测试指南

tax-compliance.md

references/platforms/upseller/

税务合规测试（NF-e/CFDI）

faq.md

references/platforms/upseller/

常见问题

platform-specific-testing.md

references/platforms/

多平台测试通用指南

#### 知识库

| 文件 | 路径 | 用途 | README.md | references/knowledge/ | 知识库说明 | defect-root-causes.md | references/knowledge/ | 缺陷根因分析 | order.md | references/knowledge/business-entities/ | 订单实体定义 | inventory.md | references/knowledge/business-entities/ | 库存实体定义 | promotion.md | references/knowledge/business-entities/ | 促销实体定义 | upseller-apis.md | references/knowledge/api-patterns/ | UpSeller接口模式库 | sku-formats.md | references/knowledge/data-samples/ | SKU编码格式样本 |
文件

路径

用途

README.md

references/knowledge/

知识库说明

defect-root-causes.md

references/knowledge/

缺陷根因分析

order.md

references/knowledge/business-entities/

订单实体定义

inventory.md

references/knowledge/business-entities/

库存实体定义

promotion.md

references/knowledge/business-entities/

促销实体定义

upseller-apis.md

references/knowledge/api-patterns/

UpSeller接口模式库

sku-formats.md

references/knowledge/data-samples/

SKU编码格式样本

#### 专业领域测试（按需加载）

| 文件 | 路径 | 用途 | automation-testing-guide.md | references/automation/ | 自动化测试指南 | performance-testing.md | references/performance/ | 性能测试指南 | security-testing.md | references/security/ | 安全测试指南 | compatibility-testing.md | references/compatibility/ | 兼容性测试指南 | reconciliation-testing.md | references/finance/ | 财务对账测试 | product-sync-testing.md | references/products/ | 商品同步测试 | regression-testing-guide.md | references/regression/ | 回归测试指南 | defect-management-guide.md | references/defect-management/ | 缺陷管理指南 | data-generation-guide.md | references/data-generation/ | 测试数据生成指南 |
文件

路径

用途

automation-testing-guide.md

references/automation/

自动化测试指南

performance-testing.md

references/performance/

性能测试指南

security-testing.md

references/security/

安全测试指南

compatibility-testing.md

references/compatibility/

兼容性测试指南

reconciliation-testing.md

references/finance/

财务对账测试

product-sync-testing.md

references/products/

商品同步测试

regression-testing-guide.md

references/regression/

回归测试指南

defect-management-guide.md

references/defect-management/

缺陷管理指南

data-generation-guide.md

references/data-generation/

测试数据生成指南

#### 模板资源

| 文件 | 路径 | 用途 | template.xmind | assets/ | XMind空白模板文件 | test-plan-template.md | assets/templates/ | 测试计划模板 | test-report-template.md | assets/templates/ | 测试报告模板 | order-sync-test-cases.md | assets/templates/ | 订单同步用例模板 | inventory-sync-test-cases.md | assets/templates/ | 库存同步用例模板 | upseller-vip-subscription-test-cases.md | assets/templates/ | VIP套餐用例模板 | upseller-procurement-test-cases.md | assets/templates/ | 采购单用例模板 | upseller-tax-compliance-test-cases.md | assets/templates/ | 税务合规用例模板 | multi-platform-scenarios.md | assets/templates/ | 多平台测试场景 |
文件

路径

用途

template.xmind

assets/

XMind空白模板文件

test-plan-template.md

assets/templates/

测试计划模板

test-report-template.md

assets/templates/

测试报告模板

order-sync-test-cases.md

assets/templates/

订单同步用例模板

inventory-sync-test-cases.md

assets/templates/

库存同步用例模板

upseller-vip-subscription-test-cases.md

assets/templates/

VIP套餐用例模板

upseller-procurement-test-cases.md

assets/templates/

采购单用例模板

upseller-tax-compliance-test-cases.md

assets/templates/

税务合规用例模板

multi-platform-scenarios.md

assets/templates/

多平台测试场景

---

## 四、核心概念

### 4.1 9步执行流程

| 步骤 | 名称 | 关键动作 | 输出 | Step 0 | 数据提取 | Word→Markdown/JSON，图片OCR | extracted/prd.json | Step 1 | 输入分类 | 识别业务对象、API、状态机 | classification=Hybrid | Step 2 | Pattern路由 | 匹配Risk/API/Business Pattern | matched_patterns | Step 3 | 风险叠加 | 应用风险模式生成异常用例 | risk_test_cases | Step 4 | 扩展生成 | 应用API/Business模式 | expanded_cases | Step 5 | 去重规范 | 去重、格式化 | unique_cases | Step 6 | 优先级判定 | 分配P0/P1/P2/P3 | prioritized_cases | Step 7 | 覆盖验证 | 4项强制校验 | coverage_report | Step 8 | 输出格式化 | 多格式输出、版本控制 | final_output | Step 9 | 知识提取 | 提取业务实体、API模式、更新知识库 | knowledge_update |
步骤

名称

关键动作

输出

Step 0

数据提取

Word→Markdown/JSON，图片OCR

extracted/prd.json

Step 1

输入分类

识别业务对象、API、状态机

classification=Hybrid

Step 2

Pattern路由

匹配Risk/API/Business Pattern

matched_patterns

Step 3

风险叠加

应用风险模式生成异常用例

risk_test_cases

Step 4

扩展生成

应用API/Business模式

expanded_cases

Step 5

去重规范

去重、格式化

unique_cases

Step 6

优先级判定

分配P0/P1/P2/P3

prioritized_cases

Step 7

覆盖验证

4项强制校验

coverage_report

Step 8

输出格式化

多格式输出、版本控制

final_output

Step 9

知识提取

提取业务实体、API模式、更新知识库

knowledge_update

### 4.2 Pattern优先级

### 4.3 输入分类

| 分类 | 触发条件 | 加载的Pattern | Business | PRD纯业务描述 | risk + business + error | API | 包含接口定义 | risk + api + error | Hybrid | PRD+技术方案 | risk + api + business + error | Risk | 缺陷驱动输入 | risk优先 |
分类

触发条件

加载的Pattern

Business

PRD纯业务描述

risk + business + error

API

包含接口定义

risk + api + error

Hybrid

PRD+技术方案

risk + api + business + error

Risk

缺陷驱动输入

risk优先

---

## 五、完整工作流程

### 5.1 准备输入文档

#### 5.1.1 PRD文档要求

- 格式: Word (.docx)
- 内容: 功能需求、业务规则、界面原型
- 图片: 界面截图、流程图（会被自动提取分析）
#### 5.1.2 技术方案文档要求（强烈推荐）

- 格式: Word (.docx)
- 内容:
- 接口列表表格（包含接口名称、功能描述）
- JSON请求/响应示例
- SQL表结构（CREATE TABLE语句）
- 业务流程图
示例：技术方案中的接口表格

### 5.2 Step 0: 数据提取

#### 5.2.1 自动提取（推荐）

只需把文档放入input/目录，AI会自动执行提取：

AI自动执行：

1. 读取 input/prd/采购单功能PRD.docx
1. 生成目录名：requirements/REQ-XXX-采购单功能/
1. 复制文档到 requirements/REQ-XXX/input/prd/
1. 执行提取生成 extracted/prd.md 和 extracted/prd.json
#### 5.2.2 手动提取（增强版脚本）

增强版脚本功能：

| 功能 | 说明 | 输出 | API自动提取 | 从文本中识别API路径和HTTP方法 | prd.json 中的 apis 字段 | 业务对象检测 | 自动识别订单/SKU/库存等业务实体 | prd.json 中的 business_objects | OCR图片识别 | 提取Word中的图片并识别文字 | images-content.md | YAML输出 | 生成OpenAPI 3.0格式API规范 | api-schema.yaml |
功能

说明

输出

API自动提取

从文本中识别API路径和HTTP方法

prd.json 中的 apis 字段

业务对象检测

自动识别订单/SKU/库存等业务实体

prd.json 中的 business_objects

OCR图片识别

提取Word中的图片并识别文字

images-content.md

YAML输出

生成OpenAPI 3.0格式API规范

api-schema.yaml

提取输出示例：

#### 5.2.3 提取输出检查

提取完成后，检查以下文件：

检查结构化数据（prd.json）：

预期输出：

检查OpenAPI规范（api-schema.yaml）：

#### 5.2.4 图片处理

如果PRD包含界面截图，需要额外执行图片分析：

图片分析结果会写入 extracted/images-content.md，包含：

- 界面元素识别（按钮、输入框、表格）
- 流程图步骤提取
- 测试场景建议
### 5.3 Step 1-8: 生成测试用例

数据提取完成后，执行测试用例生成：

AI自动执行：

1. 加载 execution-engine.md 获取9步流程
1. 加载 pattern-registry.md 获取Pattern路由规则
1. 读取 extracted/prd.json 和 tech-design.json
1. 识别业务对象（Order/Inventory/Payment等）
1. 检测技术方案中的API定义
1. 分类为 Hybrid（PRD+技术方案）
1. 匹配并应用所有Pattern
1. 生成测试用例
1. 执行4项质量校验
1. 输出多格式文件
### 5.4 指定输出格式

默认输出Markdown格式，可指定其他格式：

支持的格式：

- Markdown - 标准文档（默认）
- XMind (.xmind) - 思维导图文件（直接用XMind打开）
- XMind Markdown (.md) - 思维导图导入格式
- Excel - 测试管理工具格式
- JSON - CI/CD集成格式
- CSV - 数据分析格式
直接生成 .xmind 文件：

生成的 .xmind 文件直接用 XMind 8/Zen 打开，包含：

- 优先级标记（P0红色、P1橙色、P2黄色、P3绿色）
- 测试方法图标
- 层次结构：模块 → 子分组 → 用例 → 详细信息
- 统计汇总节点
### 5.5 Step 9: 知识提取（可选）

Step 9 是测试用例生成完成后的可选但建议执行的步骤，用于从本次需求中提取业务知识，持续改进知识库。

目的：

- 从PRD中提取新的业务实体和字段
- 识别新的API接口模式
- 积累测试数据样本
- 提升后续生成的准确性和覆盖率
执行时机：

- 新需求首次生成完成后
- 发现新的业务实体时
- 发现新的API模式时
知识提取内容：

| 类型 | 提取内容 | 存储位置 | 业务实体 | 新识别的实体、字段、状态机 | references/knowledge/business-entities/ | API模式 | 新接口路径、参数模式、响应格式 | references/knowledge/api-patterns/ | 数据样本 | SKU格式、订单号格式、枚举值 | references/knowledge/data-samples/ |
类型

提取内容

存储位置

业务实体

新识别的实体、字段、状态机

references/knowledge/business-entities/

API模式

新接口路径、参数模式、响应格式

references/knowledge/api-patterns/

数据样本

SKU格式、订单号格式、枚举值

references/knowledge/data-samples/

知识提取报告示例：

使用建议：

- 首次处理某类业务时务必执行（如首次处理采购单相关需求）
- 知识库积累到一定程度后，后续生成会自动应用已提取的模式
- 定期 review 知识库，合并重复定义
---

## 六、使用场景示例

### 场景1：全新需求（从input开始）

步骤：

1. 放置文档
1. 执行生成
1. 查看输出
### 场景2：已有需求目录（直接生成）

AI检查 extracted/prd.json：

- 存在 → 直接生成
- 不存在 → 先执行Step 0提取 → 再生成
### 场景3：PRD更新（版本管理）

AI执行：

1. 检测历史版本
1. 提取新版本PRD数据
1. 生成新用例
1. 对比差异
1. 创建版本报告
版本目录结构：

版本号格式：YYYY-MM-DD-N（基于日期）

| 版本 | 含义 | 示例 | 2025-04-10-1 | 4月10日第1次生成 | 首次生成 | 2025-04-10-2 | 4月10日第2次生成 | 同日修改后重新生成 | 2025-04-13-1 | 4月13日生成 | 跨天生成 |
版本

含义

示例

2025-04-10-1

4月10日第1次生成

首次生成

2025-04-10-2

4月10日第2次生成

同日修改后重新生成

2025-04-13-1

4月13日生成

跨天生成

与语义化版本的区别：

- 基于日期而非功能变更（Major/Minor）
- 自然排序，最新版本始终在最后
- 避免主观判断（什么是"重大变更"）
### 场景4：批量处理

AI自动：

1. 扫描 input/prd/ 目录
1. 为每个文档创建需求目录
1. 依次执行提取和生成
### 场景5：指定工作模式

工作模式：

- 快速模式（功能点≤3）: 用例精简，适合简单功能，用例≤30条
- 标准模式（功能点4-8）: 平衡覆盖和效率，用例30-80条
- 深度模式（功能点>8或支付/库存核心）: 全面覆盖，含并发/安全测试，用例80-150条
---

## 七、高级功能

### 7.1 图片AI分析

当PRD包含界面截图时，启用图片分析：

分析内容：

- 界面截图 → 提取字段、按钮、表单
- 流程图 → 提取步骤、分支条件
- 数据报表 → 提取关键指标
### 7.2 技术方案增强提取

技术方案文档可以使用两个工具提取：

方式1：使用 extract_docx.py（基础提取）

方式2：使用 tech_design_extractor.py（增强提取，推荐）

tech_design_extractor.py 优势：

| 功能 | extract_docx.py | tech_design_extractor.py | API表格识别 | 基础 | 增强（支持合并单元格） | SQL CREATE TABLE提取 | 基础 | 完整（含索引、注释） | JSON结构识别 | 有 | 有（支持嵌套） | HTTP方法推断 | 无 | 有（基于URL和描述） | 平台规则校验 | 无 | 有（检查必填字段） | OpenAPI生成 | 基础 | 完整（含参数约束） |
功能

extract_docx.py

tech_design_extractor.py

API表格识别

基础

增强（支持合并单元格）

SQL CREATE TABLE提取

基础

完整（含索引、注释）

JSON结构识别

有

有（支持嵌套）

HTTP方法推断

无

有（基于URL和描述）

平台规则校验

无

有（检查必填字段）

OpenAPI生成

基础

完整（含参数约束）

提取内容：

- API接口列表（从表格识别）
- JSON请求/响应结构
- SQL表结构（CREATE TABLE）
- OpenAPI 3.0规范生成
JSON文件中的关键字段：

### 7.3 自定义Pattern

如需添加自定义测试模式，编辑：

Pattern格式：

### 7.4 XMind思维导图生成

使用 xmind_generator.py 脚本将测试用例导出为 .xmind 文件，可直接用 XMind 8/Zen 打开。

基本用法：

高级选项：

生成的.xmind文件包含：

- 优先级标记（P0红色、P1橙色、P2黄色、P3绿色）
- 测试方法图标（等价类、边界值、场景法等）
- 层次结构：模块 → 功能点 → 用例 → 详细信息
- 统计汇总节点（各优先级数量）
- 原始标记图标
与Markdown格式对比：

| 特性 | Markdown | XMind | 可读性 | 适合评审 | 适合演示 | 编辑 | 文本编辑器 | XMind软件 | 版本控制 | Git友好 | 二进制，不友好 | 打印 | 支持 | 需导出PDF | 协作 | 支持Diff | 不支持 |
特性

Markdown

XMind

可读性

适合评审

适合演示

编辑

文本编辑器

XMind软件

版本控制

Git友好

二进制，不友好

打印

支持

需导出PDF

协作

支持Diff

不支持

### 7.5 质量校验配置

4项强制校验在 references/quality/quality-checks.md 中定义：

1. 优先级分布检查 - P0/P1/P2/P3占比合规
1. 风险覆盖检查 - 业务对象对应Risk Pattern触发
1. 参数覆盖检查 - 边界值/枚举/必填/精度覆盖
1. 结构化断言检查 - P0/P1用例含SQL/Response断言
### 7.6 业务知识库

系统会自动从每次需求中提取业务数据，积累到知识库中以提升后续生成质量。

知识库结构：

知识库作用：

| 场景 | 使用效果 | 识别到 Order 实体 | 自动触发订单状态机测试、库存扣减验证 | 识别到 Inventory 实体 | 自动触发并发扣减、负库存防护测试 | 识别到 Promotion 实体 | 自动触发时间边界、自动续期测试 | 构造 SKU 测试数据 | 使用标准格式 SKU-0001-0001 等 |
场景

使用效果

识别到 Order 实体

自动触发订单状态机测试、库存扣减验证

识别到 Inventory 实体

自动触发并发扣减、负库存防护测试

识别到 Promotion 实体

自动触发时间边界、自动续期测试

构造 SKU 测试数据

使用标准格式 SKU-0001-0001 等

知识积累流程：

1. Step 1: 识别PRD中的业务对象
1. Step 3: 基于实体匹配知识库中的风险模式
1. Step 4: 使用知识库中的字段定义生成测试数据
1. Step 9: 提取新知识（新字段、新API模式）更新知识库
---

## 八、常见问题排查

### 8.1 提取阶段问题

| 问题 | 原因 | 解决方案 | API定义为空 | Word表格格式不规范 | 检查技术方案中是否有"接口"列的表格 | JSON识别失败 | JSON在表格单元格中 | 使用 --mode=tech-design 启用增强识别 | 图片未提取 | 图片格式不支持 | 确保图片为PNG/JPG格式，内嵌在Word中 | method/path为空 | 技术方案未提供 | 已启用MD fallback，从描述推断 |
问题

原因

解决方案

API定义为空

Word表格格式不规范

检查技术方案中是否有"接口"列的表格

JSON识别失败

JSON在表格单元格中

使用 --mode=tech-design 启用增强识别

图片未提取

图片格式不支持

确保图片为PNG/JPG格式，内嵌在Word中

method/path为空

技术方案未提供

已启用MD fallback，从描述推断

验证提取结果：

### 8.2 生成阶段问题

| 问题 | 原因 | 解决方案 | 缺少API测试用例 | 分类为Business而非Hybrid | 确保技术方案文档存在且包含API定义 | Risk Pattern未触发 | 业务对象识别错误 | 检查prd.json中business_objects字段 | 优先级分布不合理 | P0过多或过少 | 系统会自动调整，或手动指定工作模式 | 用例重复 | 多个Pattern生成相似用例 | Step 5会自动去重 |
问题

原因

解决方案

缺少API测试用例

分类为Business而非Hybrid

确保技术方案文档存在且包含API定义

Risk Pattern未触发

业务对象识别错误

检查prd.json中business_objects字段

优先级分布不合理

P0过多或过少

系统会自动调整，或手动指定工作模式

用例重复

多个Pattern生成相似用例

Step 5会自动去重

检查输入分类：

### 8.3 格式问题

| 问题 | 原因 | 解决方案 | XMind导入失败 | Markdown格式不兼容 | 使用XMind 8 Update 8+版本 | Excel乱码 | 编码问题 | 确保使用UTF-8编码 | 图片引用失效 | 路径错误 | 检查output/images/是否存在 |
问题

原因

解决方案

XMind导入失败

Markdown格式不兼容

使用XMind 8 Update 8+版本

Excel乱码

编码问题

确保使用UTF-8编码

图片引用失效

路径错误

检查output/images/是否存在

### 8.4 临时数据清理

什么是临时数据：

AI在生成测试用例过程中会产生临时文件，这些文件在任务完成后不再需要：

| 类型 | 示例 | 清理时机 | 会话临时目录 | temp_images/, temp_extract/ | 数据提取完成后 | 缓存文件 | *.tmp, *.cache | 任务完成后 | 解压中间文件 | Word/PDF解压的临时XML | 读取完成后 |
类型

示例

清理时机

会话临时目录

temp_images/, temp_extract/

数据提取完成后

缓存文件

*.tmp, *.cache

任务完成后

解压中间文件

Word/PDF解压的临时XML

读取完成后

自动清理：

系统会在任务完成后自动清理临时数据，无需手动操作。

手动清理（如有需要）：

重要提示：

- 不要清理 extracted/, output/ 目录（这些是正式输出）
- 不要清理 input/ 目录（用户原始文档）
- 不要清理 requirements/ 下的工作目录
### 8.5 调试技巧

手动触发Pattern：

---

## 九、最佳实践

### 9.1 文档准备

1. PRD文档
- 明确的功能点列表
- 业务规则用编号列出（如"规则1：..."）
- 包含界面截图（如有UI）
1. 技术方案文档
- 接口列表用表格呈现
- 包含JSON请求/响应示例
- 提供SQL表结构
- 画出流程图
### 9.2 命名规范

需求目录命名：

版本号格式（基于日期）：

test-cases/ 目录中的文件（当前版本，不含版本号）：

versions/ 目录中的文件（历史版本，目录名含版本号）：

禁止的命名（会导致混乱）：

### 9.3 工作流程建议

首次生成：

1. 准备PRD和技术方案文档
1. 放入input/目录
1. 执行生成命令
1. 检查提取结果（prd.json, tech-design.json）
1. 检查生成的用例
1. 如有问题，调整文档后重新生成
迭代优化：

1. 评审生成的测试用例
1. 标记缺失的场景
1. 更新PRD补充场景描述
1. 重新生成（会自动创建新版本）
1. 对比版本差异报告
### 9.4 团队协作

版本控制：

评审流程：

1. 开发提供技术方案文档
1. 测试使用系统生成初版用例
1. 测试负责人评审并补充
1. 开发确认接口定义准确性
1. 定稿后进入测试执行阶段
### 9.5 临时数据管理

系统会自动管理临时数据，用户无需手动干预。

自动化流程：

用户注意事项：

- 无需关心临时文件位置
- 正式输出保存在 extracted/ 和 output/ 目录
- 如需保留中间文件，可要求AI保留特定目录
---

## 附录

### A. 命令速查表

### B. 文件模板

最小PRD结构：

最小技术方案结构：

## 数据库设计

