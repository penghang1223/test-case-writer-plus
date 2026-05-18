# 通用风险模式引擎（Risk Pattern Engine）

---

## 访问控制声明

```yaml
PATTERN_ACCESS_CONTROL:
  warning: |
    DO NOT USE THIS FILE DIRECTLY
    - This file is a DATA SOURCE only
    - AI MUST access patterns ONLY through pattern-registry.md
    - Direct access will cause EXECUTION FAILURE

  correct_flow:
    step_1: "execution-engine.md → pattern-registry.md"
    step_2: "pattern-registry.md → priority loading"
    step_3: "pattern-registry.md → this file (risk-patterns.md)"

  file_type: "DATA_SOURCE (not executable)"
  access_method: "VIA pattern-registry.md ONLY"
```

---

## 概览

本文档定义通用的**缺陷驱动测试决策引擎**，适用于任何软件系统。模式基于真实线上缺陷根因抽象，不绑定任何具体业务领域。

**核心目标**：
- 回答"如何从缺陷模式 → 生成测试用例"
- 模式对实体类型、业务语义完全解耦
- 通过触发条件自动匹配输入 PRD 中的风险点

---

## 真实缺陷根因映射

```yaml
defect_root_cause_source:
  file: "knowledge/common.md"
  description: "线上缺陷根因分析库"

  mapping:
    RC-001: "边界值未覆盖 → BoundaryValue Pattern"
    RC-002: "上游异常未处理 → NullSafety, ErrorHandling Pattern"
    RC-003: "第三方依赖异常 → ExternalDependency Pattern"
    RC-004: "并发竞争条件 → Concurrency Pattern"
    RC-005: "状态机非法流转 → StateTransition Pattern"
    RC-006: "重复请求导致数据异常 → Idempotency Pattern"
    RC-007: "多表/多服务写入不一致 → DataConsistency Pattern"
    RC-008: "资源未及时释放 → ResourceLeak Pattern"
    RC-009: "权限校验缺失/绕过 → Authorization Pattern"
```

---

## 风险模式分类

风险模式按**行为特征**分类，而非按业务对象分类。

| 分类 | 模式数 | 适用场景 |
|------|--------|----------|
| 状态类 | 3 | 实体有生命周期、状态流转 |
| 并发类 | 3 | 多用户/多进程/多线程操作同一资源 |
| 数据类 | 3 | 跨表/跨服务/跨系统写入 |
| 边界类 | 2 | 数值/字符串/集合/枚举参数 |
| 可靠性类 | 3 | 网络/超时/重试/幂等 |
| 安全类 | 2 | 权限/越权/数据隔离 |

---

## 状态类模式（STATE-*）

### STATE-001：非法状态流转

```yaml
pattern_id: "STATE-001"
name: "非法状态流转"
category: "state"
risk_level: "P0"

trigger_keywords:
  - "状态"
  - "status"
  - "stage"
  - "phase"
  - "流转"
  - "审批"
  - "审核"
  - "生效"
  - "失效"
  - "激活"
  - "冻结"
  - "启用"
  - "停用"

test_generation_rule: |
  当 PRD/技术方案中提到状态/阶段/生命周期时：
  1. 识别所有合法状态
  2. 构建状态转换图
  3. 生成"合法流转"用例
  4. 生成"非法跳转"用例（跳过中间状态）
  5. 生成"状态回退"用例

min_cases: 3
example_scenarios:
  - "终态 → 发起操作（应被拦截）"
  - "跳过前置状态 → 直接到达目标状态（应被拦截）"
  - "状态回退后重新流转（应可处理或拦截）"
```

### STATE-002：状态丢失（异步更新未持久化）

```yaml
pattern_id: "STATE-002"
name: "状态更新丢失"
category: "state"
risk_level: "P0"

trigger_keywords:
  - "异步"
  - "回调"
  - "webhook"
  - "事件"
  - "消息"
  - "通知"
  - "监听"
  - "publish"
  - "subscribe"

test_generation_rule: |
  当系统使用异步/消息/事件更新状态时：
  1. 生成"正常异步更新"用例
  2. 生成"消息丢失"用例（异步更新未到达）
  3. 生成"消息重复"用例（重复消费）
  4. 生成"消息乱序"用例（后发先至）

min_cases: 2
```

### STATE-003：状态与数据不一致

```yaml
pattern_id: "STATE-003"
name: "状态与关联数据不一致"
category: "state"
risk_level: "P0"

trigger_keywords:
  - "关联"
  - "绑定"
  - "解绑"
  - "映射"
  - "配对"
  - "关联关系"

test_generation_rule: |
  当实体与其他实体存在关联/绑定关系时：
  1. 生成"关联完整"用例
  2. 生成"关联缺失"用例（主数据存在，关联数据丢失）
  3. 生成"关联错误"用例（关联到错误对象）
  4. 生成"关联变更"用例（关联关系中途变更）

min_cases: 2
```

---

## 并发类模式（CONCUR-*）

### CONCUR-001：并发写入导致数据覆盖

```yaml
pattern_id: "CONCUR-001"
name: "并发写入数据覆盖"
category: "concurrency"
risk_level: "P0"

trigger_keywords:
  - "编辑"
  - "修改"
  - "更新"
  - "覆盖"
  - "save"
  - "update"
  - "同时"
  - "多人"

test_generation_rule: |
  当实体支持编辑/修改操作时：
  1. 生成"并发编辑同一字段"用例（后写覆盖前写）
  2. 生成"并发编辑不同字段"用例（是否合并成功）
  3. 生成"编辑 + 删除并发"用例

min_cases: 2
```

### CONCUR-002：并发读-改-写导致超发/重复

```yaml
pattern_id: "CONCUR-002"
name: "读-改-写并发竞争"
category: "concurrency"
risk_level: "P0"

trigger_keywords:
  - "扣减"
  - "增加"
  - "减少"
  - "余额"
  - "配额"
  - "余量"
  - "计数器"
  - "limit"
  - "quota"
  - "余额"
  - "[占位]"
  - "次数"
  - "名额"

test_generation_rule: |
  当实体存在数值型字段（余额/配额/计数器）且支持增减操作时：
  1. 生成"并发扣减"用例（n 个请求同时扣减，结果是否正确）
  2. 生成"并发增加"用例
  3. 生成"超限额并发"用例（并发请求总额 > 上限，是否超限）
  4. 生成"并发读-改-写 + 超时"用例

min_cases: 2
```

### CONCUR-003：并发创建导致重复实体

```yaml
pattern_id: "CONCUR-003"
name: "并发创建重复实体"
category: "concurrency"
risk_level: "P0"

trigger_keywords:
  - "创建"
  - "新建"
  - "提交"
  - "生成"
  - "分配"
  - "create"
  - "submit"
  - "分配"
  - "唯一"
  - "不重复"

test_generation_rule: |
  当实体要求唯一性约束（唯一编号/唯一关联关系）时：
  1. 生成"并发创建"用例（同时提交相同请求）
  2. 生成"快速双击"用例（前端防抖/后端幂等）
  3. 生成"网络超时重试"用例（客户端重试导致重复创建）

min_cases: 2
```

---

## 数据类模式（DATA-*）

### DATA-001：跨表/跨服务写入不一致

```yaml
pattern_id: "DATA-001"
name: "分布式写入不一致"
category: "data"
risk_level: "P0"

trigger_keywords:
  - "同步"
  - "推送"
  - "下发"
  - "拉取"
  - "多端"
  - "多平台"
  - "多系统"
  - "sync"
  - "push"
  - "replicate"
  - "事务"
  - "分布式"

test_generation_rule: |
  当操作涉及跨表/跨服务/跨系统写入时：
  1. 生成"全部写入成功"用例
  2. 生成"部分写入失败"用例（A成功B失败）
  3. 生成"写入超时"用例（A成功B超时）
  4. 生成"写入成功但回调失败"用例
  5. 生成"补偿/回滚"用例

min_cases: 2
```

### DATA-002：数据精度/格式丢失

```yaml
pattern_id: "DATA-002"
name: "数据精度/格式丢失"
category: "data"
risk_level: "P1"

trigger_keywords:
  - "精度"
  - "小数"
  - "decimal"
  - "精度计算"
  - "汇率"
  - "换算"
  - "格式化"
  - "编码"
  - "格式"
  - "编号"

test_generation_rule: |
  当系统处理数值型数据（金额/比例/汇率/精度）或格式化字符串时：
  1. 生成"精度计算"用例（多次计算后精度是否丢失）
  2. 生成"边界精度"用例（最大小数位数）
  3. 生成"格式转换"用例（不同系统间格式映射）
  4. 生成"舍入规则"用例（四舍五入/向上取整/截断）

min_cases: 1
```

### DATA-003：历史数据兼容性

```yaml
pattern_id: "DATA-003"
name: "历史数据兼容性"
category: "data"
risk_level: "P1"

trigger_keywords:
  - "升级"
  - "迁移"
  - "兼容"
  - "历史数据"
  - "旧版"
  - "版本"
  - "schema"
  - "字段变更"

test_generation_rule: |
  当系统存在数据模型变更/版本升级时：
  1. 生成"旧数据在新版本中展示"用例
  2. 生成"新增字段在旧数据中为 null"用例
  3. 生成"字段类型变更"用例
  4. 生成"枚举值新增/废弃"用例

min_cases: 1
```

---

## 边界类模式（BOUNDARY-*）

### BOUNDARY-001：数值/长度边界

```yaml
pattern_id: "BOUNDARY-001"
name: "数值/长度边界"
category: "boundary"
risk_level: "P0"

trigger_keywords:
  - "最大"
  - "最小"
  - "上限"
  - "下限"
  - "长度限制"
  - "范围"
  - "不超过"
  - "不低于"
  - "max"
  - "min"
  - "limit"
  - "阈值"

test_generation_rule: |
  对每个有数值/长度约束的参数：
  1. 生成 min 用例
  2. 生成 max 用例
  3. 生成 min-1 用例（越界）
  4. 生成 max+1 用例（越界）
  5. 生成 0 / 负数 用例
  6. 生成 空字符串/null 用例

min_cases: 3
```

### BOUNDARY-002：枚举值/集合边界

```yaml
pattern_id: "BOUNDARY-002"
name: "枚举值/集合边界"
category: "boundary"
risk_level: "P1"

trigger_keywords:
  - "类型"
  - "分类"
  - "模式"
  - "枚举"
  - "enum"
  - "类型选择"
  - "多选"
  - "全选"

test_generation_rule: |
  对每个枚举型参数或选择类字段：
  1. 生成每个合法值的用例
  2. 生成非法值的用例
  3. 生成空值的用例（如果允许为空）
  4. 集合类：生成空集合、单元素、满集合、超上限集合

min_cases: 2
```

---

## 可靠性类模式（RELIABILITY-*）

### REL-001：幂等性缺失

```yaml
pattern_id: "REL-001"
name: "操作幂等性缺失"
category: "reliability"
risk_level: "P0"

trigger_keywords:
  - "重试"
  - "重复"
  - "超时"
  - "超时重试"
  - "网络抖动"
  - "回调"
  - "补偿"
  - "回调通知"
  - "webhook"

test_generation_rule: |
  对每个写操作（创建/修改/删除/扣减）：
  1. 生成"正常执行一次"用例
  2. 生成"同一请求重复提交"用例（结果应一致）
  3. 生成"操作完成后再次重试"用例（应返回成功或忽略）
  4. 生成"部分执行后重试"用例（应补全而非重复）

min_cases: 2
```

### REL-002：外部依赖异常处理

```yaml
pattern_id: "REL-002"
name: "外部依赖异常"
category: "reliability"
risk_level: "P0"

trigger_keywords:
  - "第三方"
  - "外部"
  - "调用"
  - "接口"
  - "API"
  - "集成"
  - "对接"
  - "外部系统"
  - "外部服务"
  - "第三方"

test_generation_rule: |
  当系统依赖外部服务/API/第三方系统时：
  1. 生成"外部服务超时"用例
  2. 生成"外部服务返回错误"用例
  3. 生成"外部服务返回异常格式"用例
  4. 生成"外部服务限流"用例
  5. 生成"外部服务宕机恢复后"用例

min_cases: 2
```

### REL-003：资源泄漏

```yaml
pattern_id: "REL-003"
name: "资源未及时释放"
category: "reliability"
risk_level: "P1"

trigger_keywords:
  - "预占"
  - "锁定"
  - "占用"
  - "排队"
  - "会话"
  - "连接"
  - "锁"
  - "lease"
  - "lock"
  - "timeout"
  - "过期"

test_generation_rule: |
  当系统存在资源预占/锁定/会话时：
  1. 生成"正常释放"用例
  2. 生成"超时未释放"用例
  3. 生成"异常中断后释放"用例
  4. 生成"并发抢占"用例

min_cases: 1
```

---

## 安全类模式（SECURITY-*）

### SEC-001：越权访问

```yaml
pattern_id: "SEC-001"
name: "越权访问"
category: "security"
risk_level: "P0"

trigger_keywords:
  - "权限"
  - "角色"
  - "租户"
  - "账号"
  - "组织"
  - "部门"
  - "归属"
  - "我的"
  - "授权"
  - "权限控制"
  - "access"
  - "role"
  - "tenant"

test_generation_rule: |
  当系统存在多用户/多租户/多角色时：
  1. 生成"访问自己资源"用例（正常）
  2. 生成"访问他人资源"用例（应被拦截 — 水平越权）
  3. 生成"低权限执行高权限操作"用例（垂直越权）
  4. 生成"跨租户访问"用例（应被拦截）

min_cases: 2
```

### SEC-002：敏感数据泄露

```yaml
pattern_id: "SEC-002"
name: "敏感数据泄露"
category: "security"
risk_level: "P1"

trigger_keywords:
  - "密码"
  - "密钥"
  - "token"
  - "凭证"
  - "手机号"
  - "身份证"
  - "脱敏"
  - "加密"
  - "隐私"
  - "敏感"

test_generation_rule: |
  当系统处理敏感数据时：
  1. 生成"日志中是否包含敏感信息"用例
  2. 生成"API 响应中是否脱敏"用例
  3. 生成"错误信息中是否泄露"用例
  4. 生成"数据库是否加密存储"用例

min_cases: 1
```

---

## 风险模式速查表

```yaml
all_patterns:
  STATE-001: "非法状态流转"
  STATE-002: "状态更新丢失（异步）"
  STATE-003: "状态与关联数据不一致"
  CONCUR-001: "并发写入数据覆盖"
  CONCUR-002: "读-改-写并发竞争"
  CONCUR-003: "并发创建重复实体"
  DATA-001: "分布式写入不一致"
  DATA-002: "数据精度/格式丢失"
  DATA-003: "历史数据兼容性"
  BOUNDARY-001: "数值/长度边界"
  BOUNDARY-002: "枚举值/集合边界"
  REL-001: "操作幂等性缺失"
  REL-002: "外部依赖异常"
  REL-003: "资源未及时释放"
  SEC-001: "越权访问"
  SEC-002: "敏感数据泄露"
```

---

## 按业务对象分类的强制触发规则

```yaml
min_cases_by_entity_type:
  # 有状态流转的实体
  stateful_entity:
    required_patterns: ["STATE-001", "STATE-003"]
    min_cases_each: 2

  # 有数值型字段的实体
  numeric_entity:
    required_patterns: ["BOUNDARY-001", "CONCUR-002"]
    min_cases_each: 2

  # 有唯一性约束的实体
  unique_entity:
    required_patterns: ["CONCUR-003", "REL-001"]
    min_cases_each: 2

  # 涉及外部调用的操作
  external_call_operation:
    required_patterns: ["REL-002", "DATA-001"]
    min_cases_each: 2

  # 多用户/多租户系统
  multi_tenant_system:
    required_patterns: ["SEC-001"]
    min_cases_each: 2
```
