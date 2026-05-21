## 文档加载顺序

执行时按以下顺序加载文档：

### 强制加载（必须加载）

1. **execution-engine.md** — 执行入口，读取执行流程
2. **pattern-registry.md** — 获取 Pattern 路由和冲突解决规则
3. **quality-checks.md** — 加载5项强制校验规则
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
      keywords: ["性能", "并发", "大数据量", "响应时间", "压力测试", "负载测试"]
      document: "references/performance/performance-testing.md"
      priority: "P0"
      
    security:
      keywords: ["安全", "SQL注入", "XSS", "权限", "加密", "越权", "认证", "授权"]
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
