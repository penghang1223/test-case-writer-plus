# 线上缺陷根因分析库

## 目录
- [文档定位](#文档定位)
- [根因分类索引](#根因分类索引)
- [详细根因分析](#详细根因分析)
  - [RC-001 边界值未覆盖](#rc-001-边界值未覆盖)
  - [RC-002 UP侧异常未覆盖](#rc-002-up侧异常未覆盖)
  - [RC-003 第三方依赖异常未覆盖](#rc-003-第三方依赖异常未覆盖)
  - [RC-004 逆向操作未覆盖](#rc-004-逆向非预期操作未覆盖)
  - [RC-005 数据多样性未覆盖](#rc-005-数据多样性未覆盖)
  - [RC-006 状态流转未覆盖](#rc-006-状态流转未覆盖)
  - [RC-007 数据兼容未覆盖](#rc-007-历史脏新数据兼容未覆盖)
  - [RC-008 并发幂等未覆盖](#rc-008-并发重试幂等未覆盖)
  - [RC-009 回归资产缺失](#rc-009-回归用例沉淀缺失)

---

## 文档定位

### 作用
为 Risk Pattern 提供真实线上缺陷案例支撑，让 AI 理解"为什么这些 Pattern 重要"。

### 触发时机
- **自动触发**：Execution Engine Step 3 (Risk Overlay) 自动加载
- **手动触发**：AI 在生成边界值、异常场景用例时主动参考

### 维护原则
- 每个线上 Bug 必须归档到对应根因类别
- 新增根因类别需同步更新 Pattern Registry
- 真实缺陷映射持续补充

---

## 根因分类索引

| ID | 根因类别 | 关联 Pattern | 高频问题 | 风险等级 |
|----|---------|-------------|---------|---------|
| RC-001 | 边界值未覆盖 | BoundaryTesting | 库存流水导出上限、字段超长 | P0 |
| RC-002 | UP侧异常未覆盖 | NullSafety, ErrorHandling | 空指针、undefined | P0 |
| RC-003 | 第三方依赖异常 | ThirdPartyDependency | 同步失败、API错误 | P1 |
| RC-004 | 逆向操作未覆盖 | ReverseOperation | 重复点击、顺序反转 | P1 |
| RC-005 | 数据多样性未覆盖 | DataDiversity | 多变种重复、跨平台 | P1 |
| RC-006 | 状态流转未覆盖 | StateTransition | 二次编辑、配对变更 | P1 |
| RC-007 | 数据兼容未覆盖 | DataCompatibility | 历史数据+新逻辑 | P1 |
| RC-008 | 并发幂等未覆盖 | ConcurrentOperation | 重复提交、线程池 | P0 |
| RC-009 | 回归资产缺失 | RegressionTesting | 同类问题反复出现 | P2 |

### 风险等级定义
- **P0 (Critical)**：高频出现，直接导致系统崩溃或数据错误，必须强制覆盖
- **P1 (High)**：中等频率，影响业务流程，核心模块强制覆盖
- **P2 (Medium)**：偶发问题，影响范围有限，建议覆盖

---

## 详细根因分析

### RC-001 边界值未覆盖

#### 表现
超长/超大/上限场景直接打到线上，导致数据错误或系统崩溃。

#### 真实缺陷映射
1. **库存流水-导出数量上限值调大为5万**
   - 问题：导出上限直接从后端修改，未测试性能和边界
   - 影响：大批量导出可能导致超时或数据错误

2. **多种群商品保存描述字段长度超长1000个字符校验**
   - 问题：前端未限制输入长度，后端未做边界校验
   - 影响：数据截断或存储错误

3. **导入多种群商品报错描述要在1到1500字符**
   - 问题：导入时长度校验逻辑不一致
   - 影响：用户无法导入合法数据

4. **Falabella搬家到Mercado采集图片设置到sourceUrl，导致字段超长错误**
   - 问题：平台间字段长度限制不同，未做适配
   - 影响：采集数据保存失败

5. **Mercado同步审核信息的违规原因字段超长**
   - 问题：第三方返回的字段长度超出本地限制
   - 影响：同步失败，数据丢失

#### 测试侧根因
1. 用例只验证"能不能成功"，未验证最大值/临界值
2. 字段规则散落在PRD/接口文档中，测试未系统整理
3. 跨平台字段长度差异未提前识别

#### Pattern 对应规则
- **BoundaryTesting Pattern** 强制覆盖：
  - 字段长度：最小值、最大值、刚好越界
  - 数值范围：上限、下限、边界±1
  - 数量限制：单次操作上限、批量操作上限
  - 平台限制：第三方API限制（如字符数、条数）

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 所有数值字段是否验证了 min/max/boundary
□ 所有字符串字段是否验证了长度限制
□ 批量操作是否验证了数量上限
□ 第三方平台字段是否验证了平台限制
□ 是否包含刚好越界的测试用例
```

---

### RC-002 UP侧异常未覆盖

#### 表现
空指针、undefined类问题大量存在，导致页面崩溃或接口报错。

#### 真实缺陷映射
1. **库存清单根据缺货状态查询报错空指针**
   - 问题：未处理查询结果为空的情况
   - 影响：页面无法正常显示

2. **服务治理-生成商品的时候商品编码空指针**
   - 问题：商品编码生成逻辑未考虑编码为空的场景
   - 影响：商品创建失败

3. **在线产品生成商品，库存流水空指针异常**
   - 问题：库存流水数据为空时未做防护
   - 影响：商品生成失败

4. **Cannot read properties of undefined (reading 'getData')**
   - 问题：前端访问未定义对象的属性
   - 影响：页面崩溃

5. **用户无店铺，商品列表报错**
   - 问题：未处理用户无权限数据的场景
   - 影响：核心功能不可用

#### 测试侧根因
1. 测试默认前置条件"是对的"，未主动构造空数据/异常依赖
2. 未测试接口返回异常数据的容灾能力
3. 前端未做空值防护

#### Pattern 对应规则
- **NullSafety Pattern** 强制覆盖：
  - 所有输入字段：null/空字符串/空数组
  - 所有接口响应：缺字段/null值/空对象
  - 前端数据渲染：undefined防护

- **ErrorHandling Pattern** 强制覆盖：
  - 接口异常：500/400/timeout
  - 数据异常：格式错误/类型不匹配
  - 前端容灾：降级显示/错误提示

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 所有接口是否验证了 null/空数组/缺字段
□ 前端是否验证了 undefined/null 数据渲染
□ 是否包含异常数据重放测试
□ 是否包含接口拦截修改响应测试
□ 前置条件为空的场景是否覆盖
```

---

### RC-003 第三方依赖异常未覆盖

#### 表现
网络/第三方异常直接打到线上，导致同步失败或数据丢失。

#### 真实缺陷映射
1. **虾皮库存同步失败，全球产品信息缺失**
   - 问题：Shopee接口返回异常数据未处理
   - 影响：库存数据不一致

2. **Shopee图片API错误，重试也失败**
   - 问题：图片上传失败后重试逻辑有问题
   - 影响：商品图片缺失

3. **第三方仓未找到仓库**
   - 问题：仓库映射关系异常未处理
   - 影响：库存同步失败

#### 测试侧根因
1. 测试假设第三方稳定，未Mock异常返回
2. 未测试网络异常场景
3. 未测试第三方API变更

#### Pattern 对应规则
- **ThirdPartyDependency Pattern** 强制覆盖：
  - 网络异常：超时/断网/弱网
  - 第三方API异常：错误码/空数据/格式变更
  - 重试机制：重试次数/重试间隔/重试失败处理

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 是否验证了第三方接口超时场景
□ 是否验证了第三方接口错误码
□ 是否验证了第三方返回空数据/异常数据
□ 是否验证了网络异常（弱网/断网）
□ 重试机制是否验证（次数/间隔/失败处理）
```

---

### RC-004 逆向/非预期操作未覆盖

#### 表现
操作顺序一变就出问题，导致数据错误或功能异常。

#### 真实缺陷映射
1. **创建入库&调拨单，点击保存后，再执行入库操作仍可成功**
   - 问题：未限制已保存单据的重复操作
   - 影响：数据重复或错误

2. **删除商品报错必须先删除组合商品，但组合商品数量为0**
   - 问题：删除逻辑判断条件有误
   - 影响：商品无法正常删除

#### 测试侧根因
1. 测试路径默认"正常人操作"，没测试"乱点、快点、反着来"
2. 未测试按钮重复点击
3. 未测试操作顺序反转

#### Pattern 对应规则
- **ReverseOperation Pattern** 强制覆盖：
  - 重复操作：重复点击/重复提交
  - 顺序反转：编辑后删除、删除后编辑
  - 并发操作：同时操作同一数据

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 是否验证了重复点击/重复提交
□ 是否验证了操作顺序反转
□ 是否验证了异常操作组合
□ 是否验证了并发操作同一数据
□ 前端是否有防重复提交机制
```

---

### RC-005 数据多样性未覆盖

#### 表现
单一数据OK，多组合数据出问题。

#### 真实缺陷映射
1. **Amazon产品和变种SKU重复库存同步问题**
   - 问题：变种数据重复未处理
   - 影响：库存同步错误

2. **TK在线产品存在一个产品下有两个相同变种**
   - 问题：变种数据唯一性校验缺失
   - 影响：数据显示混乱

3. **Temu变种数据变种id重复**
   - 问题：变种ID生成逻辑有问题
   - 影响：数据冲突

4. **商品认领到Nuvemshop单品条码只取第一个**
   - 问题：多数据合并逻辑有误
   - 影响：数据丢失

#### 测试侧根因
1. 测试数据模板过于单一，缺乏"复杂真实数据"
2. 未测试跨平台数据差异
3. 未测试重复数据场景

#### Pattern 对应规则
- **DataDiversity Pattern** 强制覆盖：
  - 数据类型：单品/多变种/多仓/跨平台
  - 数据状态：正常/异常/重复/缺失
  - 数据来源：手动创建/导入/同步/复制

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 是否验证了多变种数据
□ 是否验证了跨平台数据差异
□ 是否验证了重复数据场景
□ 是否验证了多仓数据
□ 是否验证了异常数据组合
```

---

### RC-006 状态流转未覆盖

#### 表现
第一次OK，第二次炸。

#### 真实缺陷映射
1. **多种群商品第二次编辑，条码和sku别名校验报错**
   - 问题：编辑时未考虑已存在数据的校验
   - 影响：无法正常编辑

2. **多种群商品SKU显示与编辑页不一致**
   - 问题：显示和编辑的数据来源不一致
   - 影响：数据混乱

3. **商品配对关系变更，未触发库存同步初始化**
   - 问题：状态变更时未触发相关逻辑
   - 影响：数据不一致

#### 测试侧根因
1. 测试只做"单点验证"，没把对象当成有生命周期的实体
2. 未测试二次操作
3. 未测试状态变更触发逻辑

#### Pattern 对应规则
- **StateTransition Pattern** 强制覆盖：
  - 生命周期：创建→查看→编辑→再编辑→删除
  - 状态变更：配对→解除→再配对、上架→下架→上架
  - 二次操作：二次编辑、二次同步、二次提交

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 是否验证了完整的生命周期流程
□ 是否验证了二次编辑/二次操作
□ 是否验证了状态变更触发逻辑
□ 是否验证了状态回退场景
□ 是否验证了跨状态操作
```

---

### RC-007 历史/脏/新数据兼容未覆盖

#### 表现
老数据+新逻辑=error，新数据+历史逻辑=error。

#### 真实缺陷映射
1. **历史库存数据与UP库存数据不一致，导致超卖**
   - 问题：历史数据未迁移或校验
   - 影响：业务损失

2. **UP在线产品数据不全导致复制数据存在问题**
   - 问题：新数据结构未兼容旧逻辑
   - 影响：功能异常

#### 测试侧根因
1. 测试环境数据"过于干净"，未关注老数据在新功能下的表现
2. 新增功能下的新数据，未回归历史功能
3. 涉及新功能有字段改动的需求未强制要求整体回归已有功能

#### Pattern 对应规则
- **DataCompatibility Pattern** 强制覆盖：
  - 历史数据：旧数据+新功能、旧数据+新校验
  - 新数据：新数据+旧功能、新数据+旧接口
  - 数据迁移：字段变更后的数据兼容

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 是否验证了历史数据在新功能下的表现
□ 是否验证了新数据在历史功能下的表现
□ 是否验证了字段变更后的数据兼容
□ 是否验证了跨环境数据迁移
□ 新功能是否强制回归历史功能
```

---

### RC-008 并发/重试/幂等未覆盖

#### 表现
单次没问题，多次出问题。

#### 真实缺陷映射
1. **库存同步重试优化**
   - 问题：重试逻辑有问题，导致数据重复或丢失
   - 影响：库存数据不一致

2. **商品推送三方仓，卡在推送中**
   - 问题：并发处理有问题，状态未更新
   - 影响：业务流程阻塞

3. **线程池优化相关问题**
   - 问题：并发控制有问题
   - 影响：系统性能或稳定性

4. **创建入库单-保存并入库按钮多次点击生成多个入库单**
   - 问题：接口未做幂等处理
   - 影响：数据重复

#### 测试侧根因
1. 并发场景未设计
2. 测试手段偏UI，未测试接口层并发
3. 幂等性未验证

#### Pattern 对应规则
- **ConcurrentOperation Pattern** 强制覆盖：
  - 并发操作：同时请求/并发修改/并发同步
  - 重试机制：重试次数/重试间隔/重试幂等
  - 幂等性：重复请求/重复提交/重复回调

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 是否验证了接口并发请求
□ 是否验证了重试机制幂等性
□ 是否验证了重复请求幂等性
□ 是否验证了前端按钮防重复点击
□ 是否验证了后端接口频率拦截
```

---

### RC-009 回归用例沉淀缺失

#### 表现
同类问题反复出现。

#### 真实缺陷映射
多次出现：
- 空指针
- 同步失败
- 校验缺失
- 多种群异常

#### 测试侧根因
1. Bug修完即结束，未转化为回归资产
2. 线上问题无效复盘
3. 回归用例集未持续维护

#### Pattern 对应规则
- **RegressionTesting Pattern** 强制覆盖：
  - Bug回归：线上Bug→必须补回归用例
  - 高频问题：形成专项回归集
  - 定期回归：核心功能定期回归

#### 用例检查清单
```yaml
AI 在生成用例时必须逐项验证：
□ 线上Bug是否补充了回归用例
□ 高频问题是否形成专项回归集
□ 核心功能是否定期回归
□ 回归用例是否持续更新
□ 是否有回归用例执行记录
```

---

## 使用指南

### AI 执行时机
1. **Step 3 Risk Overlay 阶段**：自动加载根因分析库
2. **生成边界值用例**：参考 RC-001
3. **生成异常场景用例**：参考 RC-002, RC-003
4. **生成并发用例**：参考 RC-008

### 优先级判断
- **P0 根因**：必须在 Risk Overlay 阶段强制覆盖
- **P1 根因**：核心模块强制覆盖，非核心模块建议覆盖
- **P2 根因**：资源充足时覆盖

### 与 Pattern Registry 的联动
- 根因分析中的 Pattern ID 必须与 Pattern Registry 一致
- 根因分析为 Pattern 提供真实案例支撑
- Pattern Registry 为根因分析提供解决方案

---

## 🔥 Risk Driven Test Engine（风险驱动测试引擎）

### 核心定位

```yaml
ENGINE_STATUS:
  transformation: |
    从：知识库（Knowledge）→ 被"参考"
    到：驱动引擎（Engine）→ 强制"生效"
    
  purpose: |
    ❌ 不是让 AI "理解问题"
    ✅ 而是让 AI "直接生成用例"
```

---

### 一、风险注入引擎（强制生效机制）

```yaml
risk_injection_engine:
  description: "每个接口必须执行的根因注入流程"
  
  for_each_interface:
    step_1: "识别接口类型（read/write/update/delete）"
    step_2: "加载适用的 Root Causes"
    step_3: "根据 risk_weight 计算用例分配"
    step_4: "转换为 Pattern 并生成用例"
    step_5: "强制执行 min_cases 检查"
    
  enforcement:
    RC-001:  # 边界值未覆盖
      min_cases: 3
      must_include:
        - "max boundary"
        - "max+1 overflow"
        - "cross-platform length diff"
        
    RC-002:  # UP侧异常未覆盖
      min_cases: 3
      must_include:
        - "null input"
        - "empty response"
        - "missing field"
        
    RC-003:  # 第三方依赖异常
      min_cases: 3
      must_include:
        - "timeout"
        - "error code"
        - "empty data"
        
    RC-008:  # 并发幂等未覆盖
      min_cases: 4
      must_include:
        - "concurrent requests"
        - "retry duplication"
        - "idempotency key"
        - "repeat button click"
```

---

### 二、RootCause → Test Strategy 映射（直接生成规则）

```yaml
root_cause_to_test_strategy:
  description: "将根因直接转换为用例生成行为"
  
  RC-001:  # 边界值未覆盖
    generate:
      - type: "boundary_numeric"
        values: ["min", "max", "max+1", "min-1"]
        fields: "all_numeric_fields"
        
      - type: "boundary_string"
        values: ["max_length", "max+1", "empty"]
        fields: "all_string_fields"
        
      - type: "boundary_array"
        values: ["empty", "single", "max", "max+1"]
        fields: "all_array_fields"
        
  RC-002:  # UP侧异常未覆盖
    generate:
      - type: "null_injection"
        fields: "all_required_fields"
        action: "set_null"
        
      - type: "response_mutation"
        actions: 
          - "remove_field"
          - "set_null"
          - "empty_array"
          
      - type: "undefined_check"
        actions:
          - "access_undefined_property"
          - "call_undefined_method"
          
  RC-003:  # 第三方依赖异常
    generate:
      - type: "network_failure"
        scenarios: ["timeout", "connection_refused", "slow_network"]
        
      - type: "api_error"
        codes: ["400", "500", "503", "429"]
        
      - type: "data_mutation"
        actions: ["empty_response", "malformed_json", "missing_field"]
        
  RC-004:  # 逆向操作未覆盖
    generate:
      - type: "reverse_operation"
        sequences:
          - "edit_after_delete"
          - "delete_after_create"
          - "create_after_delete"
          
      - type: "repeat_operation"
        actions: ["double_click", "repeat_submit", "concurrent_click"]
        
  RC-005:  # 数据多样性未覆盖
    generate:
      - type: "data_variety"
        scenarios:
          - "single_variant"
          - "multi_variant"
          - "cross_platform"
          - "multi_warehouse"
          
  RC-006:  # 状态流转未覆盖
    generate:
      - type: "state_flow"
        paths:
          - "valid_flow: created → paid → shipped → completed"
          - "invalid_transition: paid → created"
          - "repeat_transition: paid → paid"
          - "reverse_transition: shipped → paid"
          
  RC-007:  # 数据兼容未覆盖
    generate:
      - type: "data_compatibility"
        scenarios:
          - "old_data_new_logic"
          - "new_data_old_logic"
          - "migration_data"
          
  RC-008:  # 并发幂等未覆盖
    generate:
      - type: "concurrency"
        scenarios:
          - "parallel_requests: 10 concurrent"
          - "retry_mechanism: retry 3 times"
          - "idempotency: same request twice"
          
      - type: "button_protection"
        actions:
          - "disable_after_click"
          - "loading_state"
          - "frequency_limit"
```

---

### 三、风险权重系统（差异化分配）

```yaml
risk_weight:
  description: "根据历史缺陷严重性和频率分配权重"
  
  weight_definition:
    RC-008: 10   # 并发幂等（最高，直接导致数据错误）
    RC-006: 9    # 状态流转（高，导致流程异常）
    RC-002: 8    # 空指针（高，导致系统崩溃）
    RC-001: 7    # 边界值（中高，导致数据错误）
    RC-003: 7    # 第三方依赖（中高，导致同步失败）
    RC-007: 6    # 数据兼容（中，导致历史数据问题）
    RC-005: 6    # 数据多样性（中，导致边缘场景问题）
    RC-004: 5    # 逆向操作（中低，导致操作异常）
    RC-009: 4    # 回归资产（低，影响维护效率）
    
  case_allocation:
    formula: "cases_per_rc = base_cases * (risk_weight / sum_of_weights)"
    
    example:
      total_cases: 30
      weights: [10, 9, 8, 7, 7]
      sum: 41
      
      allocation:
        RC-008: 30 * (10/41) ≈ 7 cases
        RC-006: 30 * (9/41) ≈ 7 cases
        RC-002: 30 * (8/41) ≈ 6 cases
        RC-001: 30 * (7/41) ≈ 5 cases
        RC-003: 30 * (7/41) ≈ 5 cases
```

---

### 四、Root Cause 适用范围（接口级匹配）

```yaml
root_cause_applicability:
  description: "根据接口类型自动匹配适用的 Root Cause"
  
  RC-001:  # 边界值
    applicable_to:
      api_types: ["create", "update", "import"]
      business_objects: ["all"]
    not_applicable_to:
      api_types: ["read", "delete"]
      
  RC-002:  # 空指针
    applicable_to:
      api_types: ["all"]
      business_objects: ["all"]
      
  RC-003:  # 第三方依赖
    applicable_to:
      features: ["sync", "integration", "webhook"]
      business_objects: ["Inventory", "Order", "Product"]
    not_applicable_to:
      features: ["local_operation"]
      
  RC-004:  # 逆向操作
    applicable_to:
      api_types: ["create", "update", "delete"]
      business_objects: ["Order", "Product", "Inventory"]
      
  RC-005:  # 数据多样性
    applicable_to:
      features: ["variant", "multi_platform", "multi_warehouse"]
      business_objects: ["Product", "Inventory"]
      
  RC-006:  # 状态流转
    applicable_to:
      business_objects: ["Order", "Payment", "Inventory", "Workflow"]
      features: ["state_machine"]
    not_applicable_to:
      business_objects: ["User", "Config"]
      
  RC-007:  # 数据兼容
    applicable_to:
      features: ["migration", "upgrade", "version_change"]
      
  RC-008:  # 并发幂等
    applicable_to:
      api_types: ["create", "update", "delete"]
      business_objects: ["Order", "Payment", "Inventory"]
      operations: ["write", "deduct", "sync"]
    not_applicable_to:
      api_types: ["read", "query"]
      
  RC-009:  # 回归资产
    applicable_to:
      trigger: "bug_fix"
      scope: "all"
```

---

### 五、完整执行流程（5步闭环）

```yaml
risk_driven_test_engine:
  description: "从根因识别到用例生成的完整闭环"
  
  step_1_identify_applicable_rc:
    action: "根据接口类型和业务对象识别适用的 Root Cause"
    input:
      - "api_type: create/update/read/delete"
      - "business_object: Order/Inventory/Payment"
    output:
      - "applicable_rc_list: [RC-001, RC-002, RC-008]"
      
  step_2_calculate_risk_score:
    action: "根据 risk_weight 计算每个 RC 的用例分配"
    formula: "cases_per_rc = budget * (weight / total_weight)"
    output:
      - "case_allocation: {RC-001: 5, RC-002: 6, RC-008: 7}"
      
  step_3_generate_patterns:
    action: "根据 root_cause_to_test_strategy 生成 Pattern"
    process:
      - "RC-001 → BoundaryTesting Pattern"
      - "RC-002 → NullSafety Pattern"
      - "RC-008 → ConcurrentOperation Pattern"
    output:
      - "patterns_with_cases: [{pattern: BoundaryTesting, cases: 5}]"
      
  step_4_convert_to_test_cases:
    action: "根据 test_strategy 直接生成用例"
    example:
      - "RC-001 → 生成 max boundary, max+1 overflow, cross-platform diff"
      - "RC-002 → 生成 null input, empty response, missing field"
      - "RC-008 → 生成 concurrent, retry, idempotency cases"
    output:
      - "test_cases: [...]"
      
  step_5_enforce_coverage:
    action: "强制检查每个 RC 的 min_cases"
    validation:
      - "RC-001: min_cases=3 ✓ 实际=5"
      - "RC-002: min_cases=3 ✓ 实际=6"
      - "RC-008: min_cases=4 ✓ 实际=7"
    output:
      - "coverage_report: PASS"
```

---

### 六、与 Execution Engine 的集成

```yaml
integration_with_execution_engine:
  trigger_point: "Step 3: Risk Overlay"
  
  execution_flow:
    - "加载 risk-patterns.md（Pattern 定义）"
    - "加载 defect-root-causes.md（本引擎）"
    - "执行 risk_driven_test_engine 5步流程"
    - "输出 refined_patterns + test_cases"
    
  output_to_context:
    - "execution_context.risk_patterns = applicable_rc_list"
    - "execution_context.case_allocation = case_allocation"
    - "execution_context.coverage_report = coverage_report"
```

---

## 核心升级总结

```yaml
transformation:
  from:
    type: "知识库"
    purpose: "被参考"
    ai_action: "理解问题"
    
  to:
    type: "驱动引擎"
    purpose: "强制生效"
    ai_action: "直接生成用例"
    
  key_enablers:
    - "risk_injection_engine: 强制注入流程"
    - "root_cause_to_test_strategy: 直接生成规则"
    - "risk_weight: 差异化用例分配"
    - "root_cause_applicability: 接口级智能匹配"
    - "5_step_flow: 完整执行闭环"
```
