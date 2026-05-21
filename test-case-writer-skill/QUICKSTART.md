# 快速开始指南

## 目录结构

```
test-case-writer-skill/
├── input/                    # 原始文档（您拖放文件的地方）
│   ├── prd/                  # PRD文档
│   ├── tech-design/          # 技术设计文档
│   └── images/               # 相关图片
├── requirements/             # 需求工作区（自动生成）
│   └── REQ-{编号}-{名称}/
│       ├── input/            # 复制的原始文档
│       ├── extracted/        # 提取的结构化数据
│       └── output/           # 生成的测试用例
│           ├── current/      # 当前版本
│           │   └── test-cases/  # 测试用例（不含版本号）
│           └── versions/     # 版本历史
└── references/               # 参考文档
```

---

## 5 分钟生成测试用例

### 方式 1：从 input/ 目录生成（推荐）

**步骤 1：放入原始文档**

把文档放入 `input/` 目录：
```bash
# 放入 PRD 文档
cp "订单功能PRD.docx" test-case-writer-skill/input/prd/

# 放入技术设计文档
cp "订单接口设计.docx" test-case-writer-skill/input/tech-design/
```

**步骤 2：调用 AI 生成**

告诉 AI 文档路径：
```
为 "input/prd/订单功能PRD.docx" 生成测试用例
```

AI 自动完成：
1. 创建需求目录 `requirements/REQ-003-订单功能/`
2. 复制文档到需求目录 `input/`
3. 数据提取（Word → Markdown/JSON/YAML）到 `extracted/`
4. 执行 15 步测试用例生成流程
5. 输出到 `output/current/test-cases/`

**输出位置**：
- 测试用例：`requirements/REQ-003-订单功能/output/current/test-cases/`
- 结构化数据：`requirements/REQ-003-订单功能/extracted/`

---

### 方式 2：直接指定需求目录

如果需求目录已存在，直接使用：

```
为 "requirements/REQ-001-库存同步功能" 生成测试用例
```

AI 自动执行：
1. 检查 `extracted/prd.json` 是否存在
2. 如不存在 → 先执行数据提取
3. 执行测试用例生成流程
4. 输出到 `output/current/test-cases/`

---

### 方式 3：批量处理

**批量生成所有 PRD**：
```
把 input/prd/ 目录下的所有 PRD 文档生成测试用例
```

AI 自动：
1. 扫描 `input/prd/` 目录
2. 为每个文档创建需求目录
3. 依次执行数据提取和用例生成

---

### 方式 4：PRD 更新后重新生成（版本控制）

当 PRD 已更新，需要重新生成：

```
为 "input/prd/库存同步功能PRD.docx" 重新生成测试用例（已更新）
```

AI 自动执行：
1. 检测历史版本（如发现 `2026-05-13-1`）
2. 对比差异，生成新版本号（如 `2026-05-14-1`）
3. 重新提取数据到 `extracted/`
4. 生成新测试用例
5. 归档旧版本到 `output/versions/{旧版本号}/`
6. 新版本输出到 `output/current/test-cases/`
7. 生成 `version-report.md` 差异报告

**版本报告包含**：
- 新增/修改/删除内容摘要
- 受影响的测试用例列表
- 版本间统计对比
- 建议操作

---

## 15 步执行流程

完整的测试用例生成流程：

| 步骤 | 名称 | 说明 |
|------|------|------|
| Step 1 | 知识上下文 | 加载相关知识模块 |
| Step 2 | 数据提取 | Word → Markdown/JSON/YAML |
| Step 3 | 需求验证 | 确认需求身份，防止操作错误目录 |
| Step 4 | 图片分析闸门 | AI视觉分析图片内容 |
| Step 5 | 输入分类 | 识别业务对象、API、规则 |
| Step 6 | 技术方案分析 | 分析技术文档，提取API/SQL |
| Step 7 | Pattern路由 | 匹配测试模式 |
| Step 8 | 风险叠加 | 应用Risk Pattern生成异常用例 |
| Step 9 | 扩展生成 | 应用API/Business Pattern |
| Step 10 | 去重规范 | 去重、规范化 |
| Step 11 | 优先级判定 | P0/P1/P2/P3分配 |
| Step 12 | 覆盖验证 | 5项强制校验 |
| Step 13 | 输出格式化 | 多格式输出、版本控制 |
| Step 14 | 知识沉淀 | 提取业务实体到知识库 |
| Step 15 | 自动归档推送 | 推送到远程仓库 |

---

## 平台类型识别

系统会自动识别平台类型：

| 关键词 | 平台类型 | 特性 |
|-------|---------|------|
| "UpSeller"、"VIP套餐"、"采购单"、"NF-e" | UpSeller | 拉美市场、税务合规、采购管理 |
| "Amazon"、"eBay"、"Shopify" | 通用平台 | 多平台同步、商品管理 |
| 无明确平台标识 | 通用模式 | 基础测试方法论 |

**示例**：
```
输入："测试 UpSeller VIP 套餐升级功能"
→ 识别为 UpSeller 平台
→ 自动加载 UpSeller 特性文档
```

### 选择输出格式

| 格式 | 适用场景 | 特点 |
|------|---------|------|
| XMind Markdown | 思维导图展示、评审 | 默认格式，可直接导入 XMind Zen |
| Markdown | 文档化、版本控制 | 便于 Git 管理 |
| Excel | 测试管理工具导入、手工执行 | 双 Sheet 结构（用例列表 + 统计） |
| JSON | 自动化测试、CI/CD 集成 | 结构化数据，便于程序解析 |
| CSV | 数据导入、统计分析 | 通用表格格式 |

### 输出结果

示例输出（XMind Markdown 格式）：

```markdown
- TC-ORDER-001：正常创建订单
  - **优先级**: P0
  - **测试方法**: 场景法
  - **前置条件**
    - 用户已登录
    - 库存充足
  - **测试步骤**
    1. POST /api/orders
    2. 验证响应
  - **预期结果**
    - HTTP 状态码: 200
- 订单创建成功
```

---

## 常见场景

### 场景 1：测试 UpSeller VIP 套餐

**输入**：
```
测试 UpSeller VIP 套餐升级功能
从 Free 套餐升级到 Pro 套餐
```

**输出**：
- 自动识别为 UpSeller 平台
- 加载 UpSeller VIP 套餐测试文档
- 生成包含套餐升级、权限控制、并发限制的测试用例

### 场景 2：测试订单同步

**输入**：
```
测试订单同步功能
支持 Amazon、eBay、Shopify 多平台
```

**输出**：
- 使用通用测试方法论
- 生成订单同步的测试用例
- 覆盖正常同步、异常处理、边界条件

### 场景 3：测试库存扣减

**输入**：
```
测试库存扣减功能
需要考虑并发场景
```

**输出**：
- 生成库存扣减的测试用例
- 特别关注并发安全测试
- 使用不变量验证方法

---

## 核心特性

### 1. 智能平台识别
根据输入关键词自动识别平台类型，加载对应的参考文档。

### 2. DDD 建模驱动
支持基于领域驱动设计的测试用例生成，确保测试覆盖的完整性。

### 3. 不变量验证
自动生成不变量验证用例，确保数据一致性和业务规则不被破坏。

### 4. 多格式输出
支持 5 种输出格式，满足不同场景的需求。

### 5. 分层架构
通用基础层 + 平台特性层，支持多平台和特定平台的灵活切换。

---

## 进阶功能

### 不变量检查清单

系统会自动为每个业务模块生成不变量验证用例：

| 类型 | 用例模板 |
|------|---------|
| 唯一性约束 | `{实体}-{条件组合}重复时保存拦截` |
| 状态合法性 | `{实体}-{非法状态}时操作被拦截` |
| 关联完整性 | `{实体}-关联{对象}不存在时的处理` |
| 并发安全 | `并发{操作}同一{实体}-数据唯一性保障` |
| 幂等性 | `{操作}后重复{操作}-幂等处理` |

### 测试方法分类

系统支持多种测试方法：

| 测试方法 | 适用场景 |
|---------|---------|
| 场景法 | 主流程、用户流程 |
| 边界值分析 | 数值、长度边界 |
| 错误推测 | 异常场景 |
| 不变量验证 | 数据一致性约束 |
| 状态机验证 | 状态流转合法性 |
| 幂等性测试 | 分布式场景重复请求 |
| 并发安全测试 | 高并发场景数据一致性 |
| 跨服务边界测试 | 微服务/外部依赖异常处理 |

---

## 参考文档

- **测试方法论**：[test-methods.md](references/base/test-methods.md)
- **业务模型**：[business-models.md](references/base/business-models.md)
- **测试模式**：[test-patterns.md](references/patterns/test-patterns.md)
- **输出规范**：[output-schema.md](references/schemas/output-schema.md)
- **缺陷分析**：[common.md](../knowledge/common.md)（含缺陷根因分析）

---

## 专项测试领域

当输入包含特定关键词时，系统会自动加载对应的专项测试文档：

| 关键词 | 加载文档 | 说明 |
|--------|---------|------|
| 性能、并发、大数据量 | [performance-testing.md](references/performance/performance-testing.md) | 性能测试策略 |
| 安全、SQL注入、XSS、权限 | [security-testing.md](references/security/security-testing.md) | 安全测试指南 |
| 对账、财务、汇率、手续费 | [reconciliation-testing.md](references/finance/reconciliation-testing.md) | 财务对账测试 |
| 商品同步、SKU映射、变种 | [product-sync-testing.md](references/products/product-sync-testing.md) | 商品同步测试 |
| 回归、冒烟测试 | [regression-testing-guide.md](references/regression/regression-testing-guide.md) | 回归测试策略 |
| 自动化、脚本转化 | [automation-testing-guide.md](references/automation/automation-testing-guide.md) | 自动化测试转化 |
| 测试数据、数据生成 | [data-generation-guide.md](references/data-generation/data-generation-guide.md) | 测试数据生成 |
| 缺陷管理、缺陷报告 | [defect-management-guide.md](references/defect-management/defect-management-guide.md) | 缺陷管理规范 |
| 兼容性、浏览器、移动端 | [compatibility-testing.md](references/compatibility/compatibility-testing.md) | 兼容性测试 |

---

## 平台特定支持

### UpSeller 平台

UpSeller 平台规则文件暂未部署到 `references/platforms/upseller/`，相关业务知识已整合到 `knowledge/` 模块文件中（如 product.md、order.md、inventory.md）。模板资源中的 VIP、采购、税务用例模板可直接使用。

### 通用平台

使用通用测试方法论和业务模型生成测试用例。

---

## 常见问题

### Q: 如何指定平台类型？

在输入中包含平台关键词即可：
```
输入："测试 UpSeller VIP 套餐"
→ 识别为 UpSeller 平台
```

### Q: 如何生成更多测试用例？

在输入中明确说明测试需求：
```
输入："测试订单同步功能，需要覆盖并发场景和边界条件"
→ 生成包含并发和边界值的测试用例
```

### Q: 如何选择输出格式？

在输入中指定格式：
```
输入："生成测试用例，输出为 Excel 格式"
→ 生成 Excel 格式的测试用例
```

---

## 下一步

- 阅读完整的 [SKILL.md](SKILL.md) 了解详细功能
- 查看 [测试用例模板](assets/templates/) 获取更多示例
- 参考 [知识层](../knowledge/) 了解业务知识
