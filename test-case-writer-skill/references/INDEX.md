# References 索引（Registry）

> 本文件是 `references/` 目录的统一索引，列出每个文档的触发关键词、加载条件和优先级。
> AI 生成用例时，先加载 [execution-engine.md](system/execution-engine.md) 获取路由，再按需从本索引定位子文档。

---

## 系统核心（P0 — 必须加载）

| 文档 | 职责 | 加载时机 | 触发条件 |
|------|------|----------|----------|
| [execution-engine.md](system/execution-engine.md) | 15步执行流程路由表 | 会话开始时 |  ALWAYS |
| [data-extraction-flow.md](system/data-extraction-flow.md) | Step 1-3：数据准备 | 执行 Step 1-3 时 |  ALWAYS |
| [image-gate-flow.md](system/image-gate-flow.md) | Step 4-5：图片闸门+分类 | 执行 Step 4-5 时 |  ALWAYS |
| [generation-flow.md](system/generation-flow.md) | Step 6-12：用例生成 | 执行 Step 6-12 时 |  ALWAYS |
| [output-version-flow.md](system/output-version-flow.md) | Step 13：输出格式化 | 执行 Step 13 时 |  ALWAYS |
| [archive-push-flow.md](system/archive-push-flow.md) | Step 14-15：归档推送 | 执行 Step 14-15 时 |  ALWAYS |
| [pattern-registry.md](system/pattern-registry.md) | Pattern 注册与冲突解决 | Step 7 之前 |  ALWAYS |

---

## Pattern 层（按输入类型动态加载）

| 文档 | 层级 | 强制/可选 | 触发条件 |
|------|------|-----------|----------|
| [risk-patterns.md](patterns/risk-patterns.md) | LEVEL_1 | **强制** | ALWAYS APPLY |
| [api-test-patterns.md](patterns/api-test-patterns.md) | LEVEL_2 | 按分类 | 输入含 API 定义时 |
| [business-test-patterns.md](patterns/business-test-patterns.md) | LEVEL_2 | 按分类 | 输入含业务流程时 |
| [ui-test-patterns.md](patterns/ui-test-patterns.md) | LEVEL_2.5 | 按分类 | PRD 含 UI 组件时 |
| [error-patterns.md](patterns/error-patterns.md) | LEVEL_3 | 按分类 | 扩展异常场景时 |
| [test-patterns.md](patterns/test-patterns.md) | 基础 | 可选 | 通用测试模式参考 |

---

## 规则引擎（Step 6-12 阶段加载）

| 文档 | 职责 | 加载时机 |
|------|------|----------|
| [generation-engine.md](rules/generation-engine.md) | 用例生成规则 | Step 8-9 |
| [coverage-engine.md](rules/coverage-engine.md) | 覆盖率验证规则 | Step 12 |
| [priority-engine.md](rules/priority-engine.md) | 优先级判定规则 | Step 11 |
| [version-control-engine.md](rules/version-control-engine.md) | 版本控制规则 | Step 13 |

---

## 质量保障（Step 10-12 阶段加载）

| 文档 | 职责 | 加载时机 |
|------|------|----------|
| [quality-checks.md](quality/quality-checks.md) | 6项强制质量校验 | Step 12 |
| [deduplicate-guide.md](quality/deduplicate-guide.md) | 用例去重策略 | Step 10 |
| [normalize-guide.md](quality/normalize-guide.md) | 格式规范化 | Step 10 |

---

## 格式规范（Step 13 阶段加载）

| 文档 | 职责 | 加载时机 |
|------|------|----------|
| [input-schema.md](schemas/input-schema.md) | 输入格式规范 | Step 2 |
| [output-schema.md](schemas/output-schema.md) | 输出格式规范 | Step 13 |
| [modes-config.md](schemas/modes-config.md) | 工作模式配置 | Step 11 |

---

## 专项测试（按需加载 — 关键词触发）

| 文档 | 触发关键词 | 优先级 |
|------|-----------|--------|
| [performance-testing.md](performance/performance-testing.md) | 性能、并发、大数据量、响应时间、压力测试 | P0 |
| [security-testing.md](security/security-testing.md) | 安全、SQL注入、XSS、权限、加密、越权 | P0 |
| [reconciliation-testing.md](finance/reconciliation-testing.md) | 对账、财务、汇率、手续费、结算、佣金 | P0 |
| [product-sync-testing.md](products/product-sync-testing.md) | 商品同步、SKU映射、变种、多平台同步 | P0 |
| [regression-testing-guide.md](regression/regression-testing-guide.md) | 回归、冒烟测试、影响分析、历史缺陷 | P1 |
| [automation-testing-guide.md](automation/automation-testing-guide.md) | 自动化、脚本转化、数据驱动、CI/CD | P1 |
| [data-generation-guide.md](data-generation/data-generation-guide.md) | 测试数据、数据生成、数据脱敏、正交实验 | P1 |
| [defect-management-guide.md](defect-management/defect-management-guide.md) | 缺陷管理、缺陷分级、缺陷跟踪 | P2 |
| [compatibility-testing.md](compatibility/compatibility-testing.md) | 兼容性、浏览器、移动端、分辨率 | P2 |
| [platform-specific-testing.md](platforms/platform-specific-testing.md) | Shopee、Amazon、Lazada、TikTok、Mercado | P1 |

---

## 基础层（按需加载）

| 文档 | 职责 | 加载时机 |
|------|------|----------|
| [test-methods.md](base/test-methods.md) | 测试方法论 | 需要方法论参考时 |
| [business-models.md](base/business-models.md) | 业务模型抽象 | 需要业务模型时 |
| [image-extraction-guide.md](guides/image-extraction-guide.md) | 图片提取与分析指南 | Step 4 |

---

## 模板资源（Step 13 模板路由）

| 模板 | 用途 | 优先级 |
|------|------|--------|
| [xmind-template.md](../assets/templates/xmind-template.md) | XMind Markdown 格式骨架 | 系统默认 |
| [xmind-example-inventory-sync.md](../assets/templates/examples/xmind-example-inventory-sync.md) | XMind 示例：库存同步 | 示例参考 |
| [test-plan-template.md](../assets/templates/test-plan-template.md) | 测试计划模板 | 按需 |
| [test-report-template.md](../assets/templates/test-report-template.md) | 测试报告模板 | 按需 |
| [order-sync-test-cases.md](../assets/templates/order-sync-test-cases.md) | 用例模板：订单同步 | 按需 |
| [inventory-sync-test-cases.md](../assets/templates/inventory-sync-test-cases.md) | 用例模板：库存同步 | 按需 |
| [upseller-vip-subscription-test-cases.md](../assets/templates/upseller-vip-subscription-test-cases.md) | 用例模板：VIP套餐 | 按需 |
| [upseller-procurement-test-cases.md](../assets/templates/upseller-procurement-test-cases.md) | 用例模板：采购单 | 按需 |
| [upseller-tax-compliance-test-cases.md](../assets/templates/upseller-tax-compliance-test-cases.md) | 用例模板：税务合规 | 按需 |

---

## 加载优先级总览

```
P0 (强制):
  system/execution-engine.md → system/pattern-registry.md → patterns/risk-patterns.md
  → quality/quality-checks.md

P1 (按输入类型):
  patterns/api-test-patterns.md | patterns/business-test-patterns.md
  → patterns/error-patterns.md
  → rules/generation-engine.md | rules/coverage-engine.md | rules/priority-engine.md

P2 (按需):
  performance/ | security/ | finance/ | products/ | regression/ | automation/
  → data-generation/ | defect-management/ | compatibility/ | platforms/
```
