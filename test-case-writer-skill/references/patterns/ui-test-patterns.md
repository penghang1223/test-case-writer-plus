# UI 验证测试模式（UI Test Patterns）

---

## ⚠️ Pattern 访问控制声明

```yaml
PATTERN_ACCESS_CONTROL:
  warning: |
    🔥 DO NOT USE THIS FILE DIRECTLY
    - This file is a DATA SOURCE only
    - AI MUST access patterns ONLY through pattern-registry.md
  file_type: "DATA_SOURCE (not executable)"
  access_method: "VIA pattern-registry.md ONLY"
```

---

## 概览

本文档定义 **UI 验证测试模式**，覆盖界面展示、组件交互、组合矩阵三大维度。
解决"用例只有功能逻辑，缺少UI层验证"的系统性缺陷。

**核心目标**：
- 确保每个 UI 组件（按钮、标签、图标、表单、下拉框）都有验证用例
- 确保组合配置（固定值/备货天数的各种排列组合）全覆盖
- 确保交互流程（展开/收起、缓存保留、确认弹窗）有独立用例

---

## 一、Pattern 选择决策树

```yaml
ui_pattern_selector:
  # 规则1: 有UI界面的业务功能
  ui_component_patterns:
    condition: "PRD/技术方案描述了页面、列表、表单、弹窗"
    patterns:
      - name: "UIComponentVerification"
        priority: "P2"
        coverage: ["字段展示", "按钮文案", "标签/图标", "hover效果", "空态/兜底态"]

  # 规则2: 有多选项/参数组合的配置功能
  combination_matrix_patterns:
    condition: "功能包含多个选项（下拉、开关、单选），选项间有联动"
    patterns:
      - name: "CombinationMatrix"
        priority: "P1"
        coverage: ["所有排列组合", "联动禁用/启用", "保存时清空逻辑"]

  # 规则3: 有交互状态变化的页面
  interaction_flow_patterns:
    condition: "页面包含展开/收起、Tab切换、步骤向导、弹窗确认"
    patterns:
      - name: "InteractionFlow"
        priority: "P1"
        coverage: ["展开收起", "Tab切换", "弹窗确认", "按钮状态变化", "缓存保留"]
```

---

## 二、Pattern 详细规范

### 2.1 UIComponentVerification（UI 组件验证模式）

**触发条件**：PRD/技术方案描述了页面、列表、表单、弹窗

```yaml
pattern_spec:
  name: UIComponentVerification
  priority: P2
  min_cases: 3

  test_dimensions:
    field_display:
      condition: "页面有字段展示"
      action: "验证每个字段的展示逻辑"
      must_cover:
        - "字段名与PRD一致"
        - "字段值正常展示"
        - "字段为空时的兜底展示（如'-'、'无'、隐藏）"
        - "字段值过长时的省略号处理"
        - "数据来源正确（如默认供应商、最新采购价）"
      min_cases: 1

    button_and_label:
      condition: "页面有操作按钮或标签"
      action: "验证按钮文案、标签展示"
      must_cover:
        - "按钮文案与PRD一致（如'补货策略设置'而非'低库存设置'）"
        - "标签颜色/样式正确（如New标签、VIP标签）"
        - "按钮在不同状态下的展示（可用/禁用/Loading）"
      min_cases: 1

    icon_and_tooltip:
      condition: "页面有图标或气泡提示"
      action: "验证图标和hover提示"
      must_cover:
        - "hover icon展示正确文案"
        - "气泡提示内容与PRD一致"
        - "下拉icon展开正确内容"
      min_cases: 1

    empty_state:
      condition: "页面可能无数据"
      action: "验证空态展示"
      must_cover:
        - "列表无数据时的空态页面"
        - "搜索无结果时的提示"
        - "未配置时的默认展示（如'-'）"
      min_cases: 1

    third_party_badge:
      condition: "涉及多类型同列展示"
      action: "验证特殊标识"
      must_cover:
        - "三方仓3PL标识"
        - "默认供应商标识"
        - "不同状态的颜色区分"
      min_cases: 0

  generation_rules:
    - "PRD/图片中出现的每个按钮、标签、icon → 至少1条UI验证用例"
    - "PRD/图片中出现的每个表单字段 → 至少验证正常值+空值"
    - "列表页 → 必须覆盖正常展示+空态+超长字段"
    - "有特殊标识（3PL、默认、New） → 必须有独立验证用例"
```

---

### 2.2 CombinationMatrix（组合矩阵模式）

**触发条件**：功能包含多个选项（下拉、开关、单选），选项间有联动

```yaml
pattern_spec:
  name: CombinationMatrix
  priority: P1
  min_cases: 3

  test_dimensions:
    all_combinations:
      condition: "功能有N个选项，每个选项有M种取值"
      action: "生成所有排列组合的用例"
      method: |
        1. 列出所有选项及取值
        2. 生成笛卡尔积（或正交表降维）
        3. 每种组合至少1条用例
      example:
        scenario: "库存下限类型 × 库存上限类型"
        options:
          - "库存下限: [固定值, 按备货天数]"
          - "库存上限: [固定值, 按备货天数]"
        combinations:
          - "固定值 × 固定值 → 建议采购数隐藏"
          - "固定值 × 备货天数 → 建议采购数展开，采购间隔天数可填"
          - "备货天数 × 固定值 → 建议采购数展开，采购间隔天数禁用"
          - "备货天数 × 备货天数 → 建议采购数展开，全部参数可填"
      min_cases: "组合数"

    linkage_disabled:
      condition: "某些组合导致其他字段禁用/隐藏"
      action: "验证联动禁用逻辑"
      must_cover:
        - "选A时B字段置灰"
        - "选A时B字段隐藏"
        - "选A时B字段清空"
      min_cases: 1

    save_time_cleanup:
      condition: "某些组合在保存时需要清空/忽略其他字段"
      action: "验证保存时的字段清理逻辑"
      must_cover:
        - "禁用字段的值不入库"
        - "隐藏区域的字段值被清空"
        - "数据库字段为Null而非残留值"
      min_cases: 1

    dimension_combination:
      condition: "功能有多个配置维度（仓库维度 × SKU维度）"
      action: "验证维度间的优先级和继承关系"
      must_cover:
        - "仅仓库维度设置"
        - "仅SKU维度设置"
        - "两者都设置（SKU优先）"
        - "两者都未设置（兜底）"
        - "SKU只设置部分字段（部分继承仓库维度）"
      min_cases: 3

  generation_rules:
    - "选项间有联动 → 必须覆盖所有组合（不是只测正向）"
    - "有禁用/隐藏逻辑 → 每种禁用场景至少1条用例"
    - "保存时有字段清理 → 必须验证数据库实际存储值"
    - "多维度配置 → 必须覆盖优先级和继承场景"
```

---

### 2.3 InteractionFlow（交互流程模式）

**触发条件**：页面包含展开/收起、Tab切换、步骤向导、弹窗确认、按钮状态变化

```yaml
pattern_spec:
  name: InteractionFlow
  priority: P1
  min_cases: 3

  test_dimensions:
    expand_collapse:
      condition: "页面有可展开/收起的区域"
      action: "验证展开收起逻辑"
      must_cover:
        - "初始状态（默认展开或收起）"
        - "点击展开后内容正确展示"
        - "点击收起后内容正确隐藏"
        - "展开/收起不影响其他区域"
        - "条件触发展开/收起（如选了备货天数才展开参数区）"
      min_cases: 1

    button_state_transition:
      condition: "按钮有多个状态（正常/禁用/Loading/完成）"
      action: "验证按钮状态变化流程"
      must_cover:
        - "初始状态正确"
        - "点击后变为Loading，不可重复点击"
        - "任务完成后恢复可点击"
        - "异常时按钮状态恢复"
      min_cases: 1

    confirm_dialog:
      condition: "操作有二次确认弹窗"
      action: "验证确认弹窗流程"
      must_cover:
        - "点击操作 → 弹出确认弹窗"
        - "弹窗取消 → 操作不执行"
        - "弹窗确认 → 操作执行"
        - "弹窗文案与操作一致"
      min_cases: 1

    cache_retention:
      condition: "用户填写的表单在切换/收起后需要保留"
      action: "验证缓存保留逻辑"
      must_cover:
        - "切换选项后已填值保留"
        - "收起再展开后已填值保留"
        - "保存时根据条件决定是否清空缓存值"
        - "页面刷新后缓存清空"
      min_cases: 1

    multi_step_flow:
      condition: "功能有多个步骤（创建向导、审批流程）"
      action: "验证步骤流转"
      must_cover:
        - "正常完成全流程"
        - "中途取消/返回"
        - "步骤间数据传递正确"
        - "跳过非必填步骤"
      min_cases: 1

  generation_rules:
    - "有展开/收起 → 至少验证初始态+展开+收起+条件触发展开"
    - "有按钮状态变化 → 至少验证正常→Loading→完成→异常恢复"
    - "有确认弹窗 → 至少验证取消+确认两种路径"
    - "有表单缓存 → 至少验证保留+清空两种场景"
    - "有步骤流程 → 至少验证正常走完+中途退出"
```

---

## 三、Pattern 组合规则

### 3.1 与现有模式的强制组合

```yaml
ui_mandatory_combinations:
  # 任何有UI界面的功能必须追加UI验证
  all_ui_features:
    condition: "PRD描述了页面/列表/表单"
    patterns:
      - "UIComponentVerification (本文件)"
    rule: "在功能用例生成后，追加UI组件验证用例"

  # 配置类功能必须追加组合矩阵
  config_features:
    condition: "功能有多个可配置选项且选项间有联动"
    patterns:
      - "CombinationMatrix (本文件)"
      - "InteractionFlow (本文件)"
    rule: "生成所有排列组合 + 交互流程用例"

  # 设置页面必须追加交互流程
  settings_features:
    condition: "功能是设置/配置页面"
    patterns:
      - "InteractionFlow (本文件)"
      - "CombinationMatrix (本文件)"
    rule: "生成展开收起 + 缓存保留 + 组合矩阵用例"
```

---

## 四、业务对象 UI 维度补充映射

```yaml
ui_dimension_mapping:
  # 订单相关页面
  Order:
    ui_components: ["列表筛选器", "状态标签", "操作按钮组", "详情页字段"]
    ui_min_cases: 3

  # 库存相关页面
  Inventory:
    ui_components: ["库存清单列表", "仓库筛选", "上下限配置表单", "3PL标识"]
    ui_min_cases: 4

  # 采购建议相关页面
  PurchaseSuggestion:
    ui_components: ["建议列表", "搜索筛选区", "排序功能", "暂不采购Tab", "生成采购单弹窗"]
    ui_min_cases: 5

  # 补货策略配置
  ReplenishmentPolicy:
    ui_components: ["仓库维度配置", "SKU维度配置", "参数区展开收起", "组合联动", "确认弹窗"]
    ui_min_cases: 6

  # 供货关系管理
  SupplyRelation:
    ui_components: ["供货关系列表", "搜索筛选", "导入导出", "默认供应商标识", "批量操作"]
    ui_min_cases: 4
```

---

## 五、最小用例数量要求

```yaml
ui_min_cases_by_scenario:
  # 简单列表页（只有查询+展示）
  simple_list:
    patterns: [UIComponentVerification]
    min_cases: 2

  # CRUD页面（列表+新增+编辑+删除）
  crud_page:
    patterns: [UIComponentVerification, InteractionFlow]
    min_cases: 4

  # 配置页面（多选项+联动+组合）
  config_page:
    patterns: [UIComponentVerification, CombinationMatrix, InteractionFlow]
    min_cases: 6

  # 复杂设置页面（多维度+多选项+展开收起+缓存）
  complex_settings:
    patterns: [UIComponentVerification, CombinationMatrix, InteractionFlow]
    min_cases: 10
```

---

## 注意事项

- 本文档是 Pattern 选择**决策引擎**的数据源
- UI 验证用例是**附加层**，不替代功能用例
- 组合矩阵模式优先级高于参数边界模式（确保组合覆盖优于单参数覆盖）
- 交互流程用例必须包含**数据库层面的断言**（如保存后字段确实被清空）
- 参照用户实际修改用例校验覆盖度，持续优化 Pattern 定义
