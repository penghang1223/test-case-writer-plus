# 执行引擎（Execution Engine）

---

## 概览

本文档是测试用例生成引擎的**唯一执行入口**，定义 15 步执行流程（Step 1 ~ Step 15）。

**核心定位**：
- 不是"知识库"，是"运行时系统"
- AI 必须严格按本文件流程执行
- 不允许跳过任何步骤

> 详细步骤定义已拆分到子文件。AI 执行时先读取本文件获取路由，再按需加载对应子文件。

---

## 执行流程（路由表）

```
输入 → Step 1:知识上下文 → Step 2:数据提取 → Step 3:需求验证 → Step 4:图片分析闸门
     → Step 5:输入分类 → Step 6:技术方案分析 → Step 7:Pattern路由 → Step 8:风险叠加 → Step 9:扩展生成
     → Step 10:去重规范 → Step 11:优先级判定 → Step 12:覆盖验证 → Step 13:输出格式化
     → Step 14:知识沉淀 → Step 15:自动归档推送 → 输出测试用例集 + 更新知识库
```

| 步骤 | 名称 | 职责 | 关键输出 | 子文件 |
|------|------|------|----------|--------|
| **Step 1** | **知识上下文** | **加载相关Wiki知识** | **knowledge_context, matched_files** | [data-extraction-flow.md](data-extraction-flow.md) |
| Step 2 | 数据提取 | Word→Markdown/JSON/YAML，图片下载 | extracted/prd.json, extracted/images/ | [data-extraction-flow.md](data-extraction-flow.md) |
| **Step 3** | **需求验证** | **确认当前操作需求，防止误操作** | **验证报告** | [data-extraction-flow.md](data-extraction-flow.md) |
| **Step 4** | **图片分析闸门** | **强制AI视觉分析，不分析不继续** | **extracted/images-content.md** | [image-gate-flow.md](image-gate-flow.md) |
| Step 5 | 输入分类 | 识别业务对象、API、状态机 | business_objects, features | [image-gate-flow.md](image-gate-flow.md) |
| **Step 6** | **技术方案分析** | **分析技术方案文档，提取API/SQL** | **api-schema.yaml** | [generation-flow.md](generation-flow.md) |
| Step 7 | Pattern路由 | 通过registry匹配Pattern | matched_patterns | [generation-flow.md](generation-flow.md) |
| Step 8 | 风险叠加 | 应用Risk Pattern生成异常用例 | risk_test_cases + **ambiguities.json** | [generation-flow.md](generation-flow.md) |
| Step 9 | 扩展生成 | 应用API/Business Pattern | expanded_cases | [generation-flow.md](generation-flow.md) |
| Step 10 | 去重规范 | 去重、规范化 | unique_cases | [generation-flow.md](generation-flow.md) |
| Step 11 | 优先级判定 | P0/P1/P2/P3分配 | prioritized_cases | [generation-flow.md](generation-flow.md) |
| Step 12 | 覆盖验证 | 6项强制校验 | coverage_report | [generation-flow.md](generation-flow.md) |
| Step 13 | 输出格式化 | 多格式输出、版本控制、**歧义清单** | final_output, version_report, ambiguities.md | [output-version-flow.md](output-version-flow.md) |
| **Step 14** | **知识沉淀** | **提取业务实体/API/规则到知识库** | **knowledge_report, 更新的实体文件** | [archive-push-flow.md](archive-push-flow.md) |
| **Step 15** | **自动归档推送** | **推送用例到远程仓库** | **git push** | [archive-push-flow.md](archive-push-flow.md) |

> ⚠️ **关键特性**：内置歧义问题清单收集 + 内联输出，cc-connect 飞书机器人触发时同样不遗漏

---

## 强制约束

| 约束 | 规则 | 违规后果 |
|------|------|----------|
| 约束1 | 必须从 pattern-registry.md 获取路由规则 | 执行失败 |
| 约束2 | 不允许跳过步骤 | 执行失败 |
| **约束2.5** | **Step 6 技术方案分析必须执行** | **执行失败** |
| **约束2.6** | **Step 4 图片分析闸门必须通过** | **执行失败** |
| 约束3 | Risk Pattern 必须智能匹配 | 执行失败 |
| 约束4 | 覆盖率验证必须执行 | 执行失败 |
| 约束5 | Pattern 冲突必须通过 registry 解决 | 执行失败 |
| 约束6 | 输出文件必须遵循命名规范 | 执行失败 |
| 约束7 | test-cases/ 目录必须包含 README.md | 警告 |
| **约束8** | **检测到API内容时必须加载 api-test-patterns** | **执行失败** |
| **约束9** | **Step 14 知识沉淀必须执行** | **执行失败** |

---

## 执行日志输出规范

### 目的
确保用户能实时验证每一步是否真正执行，防止"虚报"。

### 日志格式

```yaml
execution_log:
  format: |
    === Step {编号}: {名称} ===
    [时间] {YYYY-MM-DD HH:MM:SS}
    [状态] {进行中/已完成/失败/跳过}
    [输入] {本步骤的输入数据摘要}
    [动作] {具体执行的操作}
    [输出] {本步骤产出的文件/数据}
    [校验] {是否通过强制检查}
    [耗时] {秒数}
    ---

  example: |
    === Step 2: 数据提取 ===
    [时间] 2026-04-21 14:32:15
    [状态] 已完成
    [输入] 飞书wiki链接: https://example.feishu.cn/wiki/example
    [动作]
      1. 解析URL → wiki类型, token=xxx
      2. 获取tenant_access_token ✓
      3. 查询文档元数据 → 标题="库存同步诊断", 字数=3520
      4. 获取所有blocks → 共87个block
      5. 渲染Markdown → 3520字符 ✓
      6. 提取图片 → 发现7张图片
      7. 下载图片 → 7/7 成功
    [输出]
      - extracted/prd.md (3520字符)
      - extracted/prd.json (87个block)
      - extracted/images/prd/ (7张图片)
      - extracted/extraction-report.md
    [校验]
      ✓ Block数量校验: 87/87 通过
      ✓ 内容长度校验: 3520/3800 通过(92.6%)
      ✓ 图片数量校验: 7/7 通过
    [耗时] 12.3秒
    ---
```

### 每步必须打印的信息

| 步骤 | 必须打印 |
|------|----------|
| **Step 2 前置** | **去重检查结果（是否已有相同文档）、当前最大 REQ 编号、新分配的编号** |
| Step 2 | 文档标题、字数、block数、图片数、提取校验结果 |
| Step 3 | 需求名称、来源、向你确认的对话 |
| Step 4 | 图片总数、分析完成数、images-content.md路径、闸门状态 |
| Step 5 | 识别的业务对象列表、输入分类结果 |
| Step 6 | 检测到的API数、SQL表数、分类修正结果 |
| Step 7 | 加载的Pattern文件列表、匹配到的Pattern |
| Step 8 | 触发的Risk Pattern、生成的风险用例数、发现的歧义数量、blocking 项数 |
| Step 9 | 扩展生成的用例数、预算检查状态、UI断言来源 |
| Step 10 | 去重前/后数量、规范化完成状态 |
| Step 11 | P0/P1/P2/P3分布、是否达标 |
| Step 12 | 6项校验结果（通过/失败项列表，含图片覆盖） |
| Step 13 | 版本号、输出文件路径、README.md路径、歧义清单是否生成 |
| **Step 14** | **提取的实体清单、新增/变更字段、更新的知识库文件** |

### 用户可见的输出

每完成一步，向用户输出：
1. **步骤名称和状态**（绿勾/红叉）
2. **关键数据摘要**（数量、文件路径）
3. **校验结果**（通过/失败的检查项）
4. **下一步预告**

---

## 执行检查清单

### Step 2 数据提取（关键检查点）
- [ ] **【强制】去重检查：requirements/ 下是否已有相同飞书文档的提取结果？如有则复用**
- [ ] **【强制】序号唯一：使用 shell 扫描 requirements/ 取最大 REQ 编号 +1，禁止凭记忆**
- [ ] **【强制】Word/PDF文档已提取为Markdown**
- [ ] **【强制】JSON结构化数据已生成**
- [ ] **【强制】检测源文档是否包含图片 → 如有则继续以下检查**
- [ ] **【强制】图片已提取到 extracted/images/ 目录**
- [ ] **【强制】图片已复制/链接到 output/images/ 目录**

### Step 4 图片分析闸门（强制阻断）
- [ ] **【强制】AI视觉分析已完成，结果保存到 extracted/images-content.md**
- [ ] **【强制】界面截图识别出字段、按钮、表单**
- [ ] **【强制】流程图识别出步骤、分支、异常路径**
- [ ] **【强制】图片分析数量 >= 实际图片数量**
- [ ] **【强制】图片分析结果已整合到prd.md或单独可用**
- [ ] **【闸门】images-content.md 不存在或为空 → 禁止进入 Step 5**

### Step 5-8 分析与路由
- [ ] Step 5: 输入分类完成？业务对象识别完成？
- [ ] **Step 6: 技术方案分析完成？【强制】**
  - [ ] 技术方案文档已提取？
  - [ ] API定义已识别？（api_definitions）
  - [ ] SQL定义已识别？（sql_definitions）
  - [ ] 分类已修正为Hybrid（如检测到API）？
- [ ] Step 7: 从 pattern-registry.md 获取路由规则？
  - [ ] 如为Hybrid类型，同时加载 api-test-patterns + business-test-patterns？
- [ ] Step 8: Risk Pattern 智能匹配完成？

### Step 9-11 生成与优化
- [ ] Step 9: 扩展引擎执行完成？预算检查通过？**【必须参考images-content.md生成UI断言用例】**
  - [ ] 界面截图中的每个字段/按钮是否生成对应测试用例？
  - [ ] 颜色/状态标识（绿/黄/红）是否有对应验证用例？
  - [ ] 收起/展开交互是否有测试覆盖？
  - [ ] 诊断建议/提示文案是否作为预期结果验证？
- [ ] **Step 8-9: 歧义问题是否已收集到 extracted/ambiguities.json？**
- [ ] Step 10: 去重与规范化完成？
- [ ] Step 11: 优先级判定完成？分布达标？

### Step 12-13 验证与输出
- [ ] Step 12: 6项覆盖率验证完成？达标？
- [ ] Step 13: 版本控制完成？
  - [ ] 版本号生成正确（YYYY-MM-DD-N 格式）？
  - [ ] 旧版本已移入 versions/{日期}/？
  - [ ] current/ 目录创建成功？
  - [ ] current/test-cases/ 文件名**不含版本号**？
  - [ ] version-history.md 已更新？
- [ ] Step 13: 输出文件命名符合规范？
- [ ] Step 13: current/README.md 已创建？

### Step 14 知识沉淀（强制 + 自动化）
- [ ] Step 14: 识别新的业务实体？
- [ ] Step 14: 识别新的 API 模式？
- [ ] Step 14: 提取测试数据样本？
- [ ] Step 14: 更新知识库文件？
- [ ] Step 14: 生成知识提取报告？
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/distill.py --all --report`
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/index.py --inject`
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/core.py`

### Step 14 输出校验
```yaml
step_14_validation:
  checks:
    - "knowledge-core.md 已更新"
    - "_indexes/ 下的索引文件已重建"
    - "涉及的实体文件已更新（updated_at 字段变化）"
    - "skill 知识副本已同步"
```

### Step 14 执行阻断机制（强制）

```yaml
step_14_blocking:
  rule: "Step 14 必须在 Step 13 之后、Step 15 之前执行，禁止跳过"
  enforcement:
    - "完成 Step 13 后，必须立即执行以下三条命令，缺一不可"
    - "命令1: python scripts/knowledge/distill.py --all --report"
    - "命令2: python scripts/knowledge/index.py --inject"
    - "命令3: python scripts/knowledge/core.py"
    - "三条命令全部执行成功后，方可进入 Step 15"
  on_skip: "视为执行失败，必须回退补执行"
  verify_output:
    - "distill.py 输出包含 '蒸馏完成' 字样"
    - "index.py 输出包含 '索引生成完成' 字样"
    - "core.py 输出包含 '知识库精华已更新' 字样"
```

---

## 文档加载顺序

执行时按以下顺序加载文档：

### 强制加载（必须加载）

1. **execution-engine.md** — 执行入口，读取执行流程
2. **pattern-registry.md** — 获取 Pattern 路由和冲突解决规则
3. **quality-checks.md** — 加载6项强制校验规则
4. **risk-patterns.md** — 加载风险模式（Level 1）
5. **api-test-patterns.md** / **business-test-patterns.md** — 按输入类型加载（Level 2）
6. **error-patterns.md** — 加载错误模式（Level 3）
7. **deduplicate-guide.md** / **normalize-guide.md** — 加载去重和规范化规则

### 知识库上下文注入（Step 6 技术方案分析阶段）【核心增强】

**定位**：知识库不再是"被参考的文档"，而是"注入执行上下文的结构化数据"。AI 在生成用例时直接消费知识库中的字段定义、状态机、业务规则。

```yaml
knowledge_base_context_injection:
  vault_path: "knowledge/"
  trigger: "Step 6 技术方案分析"

  step_1_detect_entities:
    source: "prd.json 的 business_objects"
    action: "识别本次需求涉及的业务实体"
    example: ["Order", "Inventory"]

  step_2_load_entity_files:
    action: "读取知识库中对应实体的 YAML frontmatter + 关键内容"
    path_pattern: "knowledge/{module}.md"
    extract_from_frontmatter:
      - entity_type      # 实体类型
      - platform         # 所属平台
      - risk_level       # 风险等级 (P0/P1/P2)
      - status           # active/deprecated
      - related_entities # 关联实体列表
    extract_from_content:
      - fields           # 字段定义表格
      - state_machine    # 状态机定义
      - rules            # 业务规则 (yaml block)
      - api_list         # API 接口清单
      - defect_patterns  # 历史缺陷模式

  step_3_chain_load:
    action: "加载关联实体（related_entities 链式展开，最多2层）"
    example: "Order.related_entities = [Inventory, Product] → 同时加载 Inventory, Product"
    max_depth: 2
    purpose: "确保跨实体业务规则（如订单-库存联动）被完整覆盖"

  step_4_load_api_patterns:
    action: "读取 API 模式文件"
    path: "knowledge/common.md"
    extract:
      - module_api_list    # 按模块的接口列表
      - common_parameters  # 通用参数模式
      - response_codes     # 响应码定义

  step_5_load_defect_patterns:
    action: "读取缺陷根因库"
    path: "knowledge/common.md"
    extract:
      - root_cause_categories  # RC-001 ~ RC-009
      - applicable_mapping     # 根因与实体的映射关系

  step_6_inject_context:
    action: "将提取的数据注入 execution_context.knowledge"
    output_structure:
      execution_context:
        knowledge:
          entities:
            Order:
              risk_level: "P0"
              fields: [...]           # 字段定义
              state_machine: {...}    # 状态流转
              rules: [...]            # 业务规则
              related: ["Inventory", "Product"]
            Inventory:
              risk_level: "P0"
              fields: [...]
              state_machine: {...}
              rules: [...]
          api_patterns:
            order_module: [...]
          defect_patterns:
            applicable_rc: ["RC-001", "RC-006", "RC-008"]
          loaded_at: "2026-04-23T16:50:00"
```

### 按需加载（根据输入关键词智能匹配）

在 Step 5 输入分类阶段，分析用户输入的关键词，匹配以下专项测试文档：

```yaml
on_demand_loading:
  trigger_keywords:
    performance:
      keywords: ["性能测试", "压力测试", "负载测试", "响应时间要求", "大数据量测试", "TPS", "QPS", "吞吐量", "性能指标", "并发测试", "压测"]
      document: "references/performance/performance-testing.md"
      priority: "P0"

    security:
      keywords: ["安全测试", "SQL注入", "XSS攻击", "加密", "越权测试", "认证测试", "授权测试", "CSRF", "敏感数据保护", "安全漏洞", "渗透测试"]
      document: "references/security/security-testing.md"
      priority: "P0"
      
    reconciliation:
      keywords: ["对账", "财务", "汇率", "手续费", "结算", "佣金", "退款对账"]
      document: "references/finance/reconciliation-testing.md"
      priority: "P0"
      
    product_sync:
      keywords: ["商品同步", "SKU映射", "变种", "多平台同步", "图片上传", "SKU配对"]
      document: "references/products/product-sync-testing.md"
      priority: "P0"
      
    regression:
      keywords: ["回归", "冒烟测试", "影响分析", "历史缺陷", "版本验证"]
      document: "references/regression/regression-testing-guide.md"
      priority: "P1"
      
    automation:
      keywords: ["自动化", "脚本转化", "数据驱动", "页面对象", "CI/CD", "Playwright", "Selenium"]
      document: "references/automation/automation-testing-guide.md"
      priority: "P1"
      
    data_generation:
      keywords: ["测试数据", "数据生成", "数据脱敏", "正交实验", "数据驱动"]
      document: "references/data-generation/data-generation-guide.md"
      priority: "P1"
      
    defect_management:
      keywords: ["缺陷管理", "缺陷报告", "缺陷分级", "缺陷跟踪", "缺陷统计"]
      document: "references/defect-management/defect-management-guide.md"
      priority: "P2"
      
    compatibility:
      keywords: ["兼容性", "浏览器", "移动端", "分辨率", "操作系统", "浏览器兼容"]
      document: "references/compatibility/compatibility-testing.md"
      priority: "P2"
```

---

## 注意事项

- 本文档是**唯一执行入口**，是整个系统的"大脑"
- AI 必须**严格按本文件定义的流程执行**
- 不允许跳过任何步骤，不允许更改执行顺序
- **必须从 pattern-registry.md 获取路由规则**
- **Risk Pattern 必须智能匹配**
- **覆盖率验证必须执行（6项强制校验）**
- **任务完成后必须清理临时数据，不在用户本地保留**
- **Step 14 知识提取可提升后续生成质量，建议执行**
