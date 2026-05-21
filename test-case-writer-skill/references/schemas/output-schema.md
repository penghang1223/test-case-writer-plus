# 测试用例输出格式规范

## 目录
- [概览](#概览)
- [用户模板路由](#用户模板路由)
- [格式总览](#格式总览)
- [Markdown 格式](#markdown-格式)
- [Excel 格式](#excel-格式)
- [JSON 格式](#json-格式)
- [CSV 格式](#csv-格式)
- [XMind 思维导图格式](#xmind-思维导图格式)
- [断言结构化规范](#断言结构化规范)
- [用例优先级定义](#用例优先级定义)

---

## 概览

本文档定义测试用例的标准输出格式，支持 5 种格式：
- **Markdown**：文档化展示、版本控制
- **Excel**：测试管理工具导入、手工执行
- **JSON**：自动化测试框架、CI/CD 集成
- **CSV**：数据导入、统计分析
- **XMind Markdown**：思维导图展示、可视化沟通

## 用户模板路由

### 模板搜索路径

生成用例时，按以下优先级查找模板：

```
1. 用户指定模板: assets/templates/user/{用户名}-{格式}.md
2. 默认模板:     assets/templates/user/default-{格式}.md
3. 系统模板:     assets/templates/{格式}-template.md
```

### 触发规则

| 用户指令 | 匹配模板 | 说明 |
|----------|---------|------|
| "用张三的格式" / "按张三的模板" | `user/张三-xmind.md` | 优先匹配用户名 + 默认格式(xmind) |
| "用张三的Excel格式" | `user/张三-excel.md` | 匹配用户名 + 指定格式 |
| "用默认模板" | `user/default-xmind.md` | 使用用户默认模板 |
| 未指定任何模板 | `assets/templates/xmind-template.md` | 回退到系统默认 |

### 匹配算法

1. **提取用户名**：从指令中识别"张三的"/"李四的"等模式
2. **确定格式**：未指定格式时默认 `xmind`，否则按用户说的格式匹配
3. **查找文件**：
   - 先查 `user/{用户名}-{格式}.md`，找到则使用
   - 再查 `user/default-{格式}.md`，找到则使用
   - 最后回退到系统模板 `{格式}-template.md`
4. **未找到时**：使用系统默认模板，不报错

### 可定制项

用户在个人模板中可定制：
- 用例编号规则（TC-XXX、HD-001、CASE-001 等）
- 字段顺序和名称（前置条件/测试步骤/预期结果的排列）
- 是否显示优先级标签
- 模块标题格式（带/不带 [P0] 标签）
- 用例分隔方式（空行/分隔线）
- 统计表格样式

---

## 格式总览

| 格式 | 适用场景 | 特点 |
|------|---------|------|
| XMind Markdown | 思维导图展示、评审 | 默认格式，支持直接导入 XMind Zen |
| Markdown | 文档化、代码仓库管理 | 便于 Git 管理 |
| Excel | 测试管理工具导入、手工执行 | 双 Sheet 结构（用例列表 + 统计） |
| JSON | 自动化测试、CI/CD 集成 | 结构化数据，便于程序解析 |
| CSV | 数据导入、统计分析 | 通用表格格式 |

---

## Markdown 格式

```markdown
## TC-[编号]: [用例名称]

**优先级**: P0/P1/P2/P3
**测试方法**: 等价类/边界值/状态迁移/场景法/...
**关联业务**: Order/Payment/Inventory/...

### 前置条件
- 条件1: 描述
- 条件2: 描述
- 数据准备: 具体数据

### 测试步骤
1. 操作步骤1
2. 操作步骤2
3. 操作步骤3

### 测试数据
| 参数名 | 参数值 | 说明 |
|-------|-------|------|
| sku_id | SKU-0001-0001 | 正常商品 |
| quantity | 10 | 正常数量 |

### 预期结果
- HTTP状态码: 200
- 业务状态: 成功
- 数据校验: 订单创建成功

### 断言详情（结构化）
| 类型 | 查询/字段 | 期望值 | 说明 |
|-----|----------|-------|------|
| Response | status | 200 | HTTP状态 |
| Response | data.order_id | 存在 | 订单ID |
| DB | order.status | PENDING_PAYMENT | 订单状态 |
| DB | inventory.quantity | 原值-10 | 库存扣减 |

### 备注
- 风险点: 并发场景需验证幂等性
- 依赖: 库存服务、支付服务
```

**优先级说明**：
- **P0**：核心功能、高风险场景（必须执行）
- **P1**：重要功能、边界场景（应该执行）
- **P2**：次要功能、异常场景（建议执行）
- **P3**：边缘场景、优化建议（可选执行）

---

## Excel 格式

Excel 格式采用双 Sheet 结构，便于测试管理工具导入和手工执行。

### Sheet 1：用例列表（TestCases）

| 列名 | 说明 | 示例 |
|------|------|------|
| ID | 用例编号 | TC-ORDER-001 |
| Module | 模块名称 | 订单管理 |
| Name | 用例名称 | 正常创建订单 |
| Priority | 优先级 | P0/P1/P2/P3 |
| TestMethod | 测试方法 | 等价类/边界值/状态迁移 |
| Precondition | 前置条件 | 用户已登录，库存充足 |
| TestSteps | 测试步骤 | 1. 调用 POST /api/orders |
| TestData | 测试数据 | sku_id=SKU-0001; quantity=10 |
| ExpectedResult | 预期结果 | HTTP 200，订单创建成功 |
| RelatedBug | 关联缺陷 | BUG-1234 |
| Remarks | 备注 | 并发测试需单独执行 |

### Sheet 2：统计汇总（Summary）

| 统计项 | 数值 | 说明 |
|--------|------|------|
| 总用例数 | 35 | - |
| P0 用例数 | 12 | 占比 34.3% |
| P1 用例数 | 15 | 占比 42.9% |
| P2 用例数 | 6 | 占比 17.1% |
| P3 用例数 | 2 | 占比 5.7% |
| 等价类用例 | 10 | - |
| 边界值用例 | 8 | - |
| 状态迁移用例 | 7 | - |
| 场景法用例 | 6 | - |
| 其他用例 | 4 | - |

### 完整示例

**Sheet 1：用例列表**
```excel
ID           | Module  | Name              | Priority | TestMethod | Precondition    | TestSteps                         | TestData                | ExpectedResult
TC-ORDER-001 | 订单管理 | 正常创建订单      | P0       | 等价类     | 用户已登录      | 1. POST /api/orders               | sku_id=SKU-0001, qty=10 | HTTP 200
TC-ORDER-002 | 订单管理 | 库存不足          | P0       | 边界值     | 库存=5         | 1. POST /api/orders, qty=10      | sku_id=SKU-0001, qty=10 | HTTP 400
TC-ORDER-003 | 订单管理 | 参数格式错误      | P1       | 等价类     | 用户已登录      | 1. POST /api/orders, sku_id=null | sku_id=null            | HTTP 400
```

**Sheet 2：统计汇总**
```excel
统计项     | 数值 | 说明
总用例数   | 3    | -
P0 用例数  | 2    | 占比 66.7%
P1 用例数  | 1    | 占比 33.3%
```

### 导出说明

1. 使用 Excel/WPS 打开生成的 CSV 文件
2. 将 CSV 内容复制到 Excel 的不同 Sheet
3. 或使用 Python pandas 导出为 `.xlsx` 格式

---

## JSON 格式

JSON 格式适用于自动化测试框架和 CI/CD 集成。

### 数据结构

```json
{
  "testSuite": {
    "name": "订单模块测试用例集",
    "version": "1.0.0",
    "generatedAt": "2024-01-01T00:00:00Z",
    "module": "Order",
    "summary": {
      "total": 35,
      "p0": 12,
      "p1": 15,
      "p2": 6,
      "p3": 2
    }
  },
  "testCases": [
    {
      "id": "TC-ORDER-001",
      "name": "正常创建订单",
      "module": "订单管理",
      "priority": "P0",
      "testMethod": "等价类",
      "preconditions": [
        "用户已登录",
        "商品 SKU-0001-0001 库存充足"
      ],
      "testSteps": [
        {
          "step": 1,
          "action": "调用 POST /api/orders",
          "data": {
            "sku_id": "SKU-0001-0001",
            "quantity": 10
          }
        },
        {
          "step": 2,
          "action": "验证响应"
        }
      ],
      "testData": {
        "sku_id": "SKU-0001-0001",
        "quantity": 10
      },
      "expectedResults": [
        "HTTP 状态码 = 200",
        "订单创建成功",
        "库存正确扣减"
      ],
      "assertions": [
        {
          "type": "Response",
          "query": "status",
          "expected": 200,
          "operator": "eq"
        },
        {
          "type": "Response",
          "query": "data.order_id",
          "expected": "exists",
          "operator": "exists"
        },
        {
          "type": "DB",
          "query": "order.status",
          "expected": "PENDING_PAYMENT",
          "operator": "eq"
        }
      ],
      "relatedBugs": [],
      "remarks": "并发场景需单独测试幂等性"
    },
    {
      "id": "TC-ORDER-002",
      "name": "库存不足",
      "module": "订单管理",
      "priority": "P0",
      "testMethod": "边界值",
      "preconditions": [
        "用户已登录",
        "商品 SKU-0001-0001 库存为 5"
      ],
      "testSteps": [
        {
          "step": 1,
          "action": "调用 POST /api/orders",
          "data": {
            "sku_id": "SKU-0001-0001",
            "quantity": 10
          }
        }
      ],
      "expectedResults": [
        "HTTP 状态码 = 400",
        "错误提示：库存不足"
      ],
      "assertions": [
        {
          "type": "Response",
          "query": "status",
          "expected": 400,
          "operator": "eq"
        }
      ]
    }
  ]
}
```

### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| testSuite | object | 是 | 用例集信息 |
| testSuite.name | string | 是 | 用例集名称 |
| testSuite.summary | object | 是 | 统计汇总 |
| testCases | array | 是 | 用例列表 |
| testCases[].id | string | 是 | 用例编号 |
| testCases[].priority | string | 是 | P0/P1/P2/P3 |
| testCases[].testSteps | array | 是 | 测试步骤 |
| testCases[].assertions | array | 否 | 断言列表 |

### CI/CD 集成示例

```bash
# 读取 JSON 格式测试用例
pytest --tc-file=test-cases.json --tc-format=json

# 或使用自定义脚本解析
python generate_tests.py --input=test-cases.json --output=test_suite.py
```

---

## CSV 格式

CSV 格式适用于数据导入和统计分析。

### 字段定义

| 列名 | 说明 | 示例 |
|------|------|------|
| ID | 用例编号 | TC-ORDER-001 |
| Module | 模块名称 | 订单管理 |
| Name | 用例名称 | 正常创建订单 |
| Priority | 优先级 | P0/P1/P2/P3 |
| TestMethod | 测试方法 | 等价类/边界值/状态迁移 |
| Precondition | 前置条件 | 用户已登录 |
| TestSteps | 测试步骤 | 1. POST /api/orders |
| TestData | 测试数据 | sku_id=SKU-0001;quantity=10 |
| ExpectedResult | 预期结果 | HTTP 200 |
| RelatedBug | 关联缺陷 | BUG-1234 |
| Remarks | 备注 | 并发测试 |

### 编码要求

- 文件编码：`UTF-8`
- 分隔符：逗号 `,`
- 文本引用符：双引号 `"`
- 换行符：LF (`\n`)

### 完整示例

```csv
ID,Module,Name,Priority,TestMethod,Precondition,TestSteps,TestData,ExpectedResult,RelatedBug,Remarks
TC-ORDER-001,订单管理,正常创建订单,P0,等价类,用户已登录;库存充足,"1. POST /api/orders; 2. 验证响应","sku_id=SKU-0001-0001;quantity=10",HTTP 200,,并发场景需单独测试
TC-ORDER-002,订单管理,库存不足,P0,边界值,库存=5,1. POST /api/orders; 2. 验证响应,"sku_id=SKU-0001-0001;quantity=10",HTTP 400;库存不足,,-
TC-ORDER-003,订单管理,参数格式错误,P1,等价类,用户已登录,1. POST /api/orders; 2. 验证响应,sku_id=null,HTTP 400,,-
TC-ORDER-004,订单管理,支付成功,P1,场景法,存在待支付订单,1. POST /api/payment,order_id=ORD-001;method=ALIPAY,HTTP 200;订单已支付,BUG-1234,-
TC-ORDER-005,订单管理,支付失败,P1,场景法,支付渠道异常,1. POST /api/payment,order_id=ORD-001;method=ALIPAY,HTTP 500;支付失败,,-
```

### 统计分析

使用 Python pandas 快速统计：

```python
import pandas as pd

df = pd.read_csv('test-cases.csv')

# 按优先级统计
print(df['Priority'].value_counts())

# 按模块统计
print(df.groupby('Module').size())

# 按测试方法统计
print(df['TestMethod'].value_counts())

# 导出 Excel（双 Sheet）
with pd.ExcelWriter('test-cases.xlsx') as writer:
    df.to_excel(writer, sheet_name='TestCases', index=False)
    summary = df['Priority'].value_counts().reset_index()
    summary.columns = ['Priority', 'Count']
    summary.to_excel(writer, sheet_name='Summary', index=False)
```

---

## XMind 思维导图格式

### 断言类型

| 类型 | 说明 | 示例 |
|-----|------|-----|
| **Response** | HTTP 响应校验 | status, data.field |
| **DB** | 数据库校验 | table.field |
| **State** | 状态校验 | order.status |
| **External** | 外部系统校验 | 调用第三方服务 |

### 断言格式

```yaml
assertion:
  type: Response | DB | State | External
  query: "查询语句或字段路径"
  expected: "期望值"
  operator: "eq | ne | gt | lt | gte | lte | contains | exists"
```

### 断言示例

**Response 断言**：
```yaml
- type: Response
  query: "status"
  expected: 200
  operator: eq

- type: Response
  query: "data.order_id"
  expected: "存在"
  operator: exists
```

**DB 断言**：
```yaml
- type: DB
  query: "SELECT status FROM orders WHERE order_id = ?"
  expected: "PENDING_PAYMENT"
  operator: eq

- type: DB
  query: "SELECT quantity FROM inventory WHERE sku_id = ?"
  expected: "原值 - 下单数量"
  operator: eq
```

**State 断言**：
```yaml
- type: State
  query: "order.status"
  expected: "PAID"
  operator: eq

- type: State
  query: "order.previous_status"
  expected: "PENDING_PAYMENT"
  operator: eq
```

---

## 用例优先级定义

### P0（必须执行）

- 核心功能的主流程
- 高风险场景（并发、幂等、一致性）
- 边界值（min/max）
- 必填参数缺失
- **不变量验证**（唯一性、状态合法性、关联完整性）
- **领域事件主流程**

**占比要求**：≥ 30%

### P1（应该执行）

- 重要功能的分支流程
- 业务规则校验
- 权限控制
- 格式校验
- **领域事件失败路径**
- **值对象校验**（格式、范围、枚举、必填）

**占比要求**：30-40%

### P2（建议执行）

- 次要功能
- 异常场景
- 数据质量
- **领域事件下游影响验证**
- **跨服务边界测试**（降级处理、超时重试）

**占比要求**：20-30%

### P3（可选执行）

- 边缘场景
- 性能测试
- 兼容性测试

**占比要求**：0-10%

---

## 测试方法分类

### 基础测试方法

#### 场景法（主流程）
- **适用场景**：测试用户实际使用场景，覆盖主流程和常见分支
- **特点**：从用户视角出发，模拟真实业务流程
- **示例**：正常创建订单 → 支付 → 发货 → 完成

#### 边界值分析
- **适用场景**：测试数值、长度、时间等边界条件
- **特点**：聚焦边界点（min、max、min-1、max+1）
- **示例**：库存数量 0、1、最大值、超最大值

#### 错误推测
- **适用场景**：基于经验推测可能的错误和异常情况
- **特点**：依赖测试人员经验和历史缺陷
- **示例**：网络异常、数据库连接失败、第三方服务超时

### 高级测试方法（借鉴 DDD 建模）

#### 不变量验证
- **适用场景**：验证数据一致性约束，防止脏数据
- **特点**：确保核心业务规则不被破坏
- **类型**：
  - 唯一性约束：`{实体}-{条件组合}重复时保存拦截`
  - 状态合法性：`{实体}-{非法状态}时操作被拦截`
  - 关联完整性：`{实体}-关联{对象}不存在时的处理`
  - 并发安全：`并发{操作}同一{实体}-数据唯一性保障`
  - 跨账号隔离：`跨账号访问{实体}被拦截`
  - 幂等性：`{操作}后重复{操作}-幂等处理`
- **示例**：
  - 同一账号下规则名称不能重复
  - 库存不能为负数
  - 并发创建订单时库存不会超卖

#### 状态机验证
- **适用场景**：验证状态流转的合法性和完整性
- **特点**：覆盖所有状态转换路径，包括非法状态转换
- **示例**：订单状态流转：已创建 → 已支付 → 已发货 → 已完成
  - 测试所有合法转换
  - 测试非法转换（如：未支付 → 已发货）

#### 幂等性测试
- **适用场景**：验证重复请求不会产生副作用
- **特点**：确保分布式系统的一致性
- **示例**：
  - 重复创建订单（相同参数）→ 只创建一个订单
  - 重复支付回调（相同订单）→ 只支付一次

#### 并发安全测试
- **适用场景**：验证多线程/多进程并发操作的正确性
- **特点**：模拟高并发场景，检查数据一致性
- **示例**：
  - 多个订单同时扣减同一 SKU 库存
  - 多个用户同时修改同一规则配置

#### 跨服务边界测试
- **适用场景**：验证微服务/外部依赖的异常处理
- **特点**：测试服务间调用的失败、降级、重试机制
- **类型**：
  - 外部服务调用失败：`{功能}-{外部服务}接口异常时的降级处理`
  - 外部服务返回空：`{功能}-{外部服务}返回空时的兜底展示`
  - 跨上下文状态同步：`{操作A}后-{上下文B}中的数据同步验证`
- **示例**：
  - 支付服务超时时的订单状态处理
  - 物流服务返回空数据时的展示策略

### 测试方法选择指南

| 测试目标 | 推荐方法 | 优先级 |
|---------|---------|-------|
| 主流程功能 | 场景法 + 不变量验证 | P0 |
| 数值/长度边界 | 边界值分析 | P0/P1 |
| 异常和错误处理 | 错误推测 | P1/P2 |
| 数据一致性约束 | 不变量验证 | P0 |
| 状态流转逻辑 | 状态机验证 | P1 |
| 分布式场景 | 幂等性测试 + 并发安全测试 | P0 |
| 微服务集成 | 跨服务边界测试 | P1/P2 |

---

## 用例命名规范

### 命名格式

```
TC-[模块]-[场景]-[编号]
```

### 示例

```
TC-ORDER-CREATE-001: 创建订单 - 正常流程
TC-ORDER-CREATE-002: 创建订单 - 库存不足
TC-ORDER-CREATE-003: 创建订单 - 并发创建
TC-PAYMENT-CALLBACK-001: 支付回调 - 正常
TC-PAYMENT-CALLBACK-002: 支付回调 - 重复回调
```

---

## XMind 思维导图格式

XMind 支持通过 Markdown 导入生成思维导图，采用简洁的层级结构。

### 格式规则

| 层级 | 语法 | 对应 XMind 节点 |
|------|------|----------------|
| 一级 | `#` | 思维导图中心节点 |
| 二级 | `##` | 模块/功能分类（带优先级标签 `[P0]`） |
| 三级 | `###` | 子模块/分组（如 `1.1 子模块名`） |
| 四级 | `- TC-XXX：` | 具体测试用例（列表形式） |
| 五级 | `  - **标签**：` | 用例属性（优先级、测试方法等） |
| 六级 | `    - 内容` | 详情内容（步骤、条件等） |

### 核心格式（必须使用列表形式）

**正确格式（列表形式）**：

```markdown
# 测试用例集名称

## 一、[P0] 模块名

### 1.1 子模块名

- TC-XXX-001：用例名称
  - **优先级**: P0
  - **测试方法**: 场景法
  - **前置条件**
    - 条件1
    - 条件2
  - **测试步骤**
    1. 步骤1
    2. 步骤2
  - **测试数据**
    - 参数1: 值1
    - 参数2: 值2
  - **预期结果**
    - 结果1
    - 结果2
```

**错误格式（不要使用标题形式）**：

```markdown
❌ 不要这样写：
### TC-XXX-P0: 用例名称
- **前置条件**: ...
- **测试步骤**: ...
```

### 完整示例（列表形式）

```markdown
# 订单模块测试用例集

## 一、[P0] 创建订单

### 1.1 正常流程

- TC-ORDER-001：正常创建订单
  - **优先级**: P0
  - **测试方法**: 场景法
  - **前置条件**
    - 用户已登录
    - 商品 SKU-0001-0001 库存充足（库存 = 100）
  - **测试步骤**
    1. 调用 POST /api/orders
    2. 传入参数：sku_id=SKU-0001-0001, quantity=10
  - **测试数据**
    - sku_id: SKU-0001-0001
    - quantity: 10
  - **预期结果**
    - HTTP 状态码返回 200
    - 订单创建成功
    - 库存正确扣减（剩余 90）

- TC-ORDER-002：库存不足
  - **优先级**: P0
  - **测试方法**: 场景法
  - **前置条件**
    - 用户已登录
    - 商品 SKU-0001-0001 库存为 5
  - **测试步骤**
    1. 调用 POST /api/orders
    2. 传入参数：sku_id=SKU-0001-0001, quantity=10
  - **预期结果**
    - HTTP 状态码返回 400
    - 提示"库存不足"

### 1.2 参数校验

- TC-ORDER-003：必填参数缺失
  - **优先级**: P1
  - **测试方法**: 错误推测
  - **前置条件**
    - 用户已登录
  - **测试步骤**
    1. 调用 POST /api/orders
    2. 不传 sku_id 参数
  - **预期结果**
    - HTTP 状态码返回 400
    - 提示"sku_id 为必填参数"

- TC-ORDER-004：参数类型错误
  - **优先级**: P1
  - **测试方法**: 错误推测
  - **前置条件**
    - 用户已登录
  - **测试步骤**
    1. 调用 POST /api/orders
    2. 传入 quantity="abc"（字符串类型）
  - **预期结果**
    - HTTP 状态码返回 400
    - 提示"quantity 必须为整数"

## 二、[P1] 订单支付

### 2.1 支付流程

- TC-PAYMENT-001：支付成功
  - **优先级**: P1
  - **测试方法**: 场景法
  - **前置条件**
    - 存在待支付订单（order_id=ORD-001）
    - 支付账户余额充足
  - **测试步骤**
    1. 调用 POST /api/payment
    2. 传入 order_id=ORD-001, payment_method=ALIPAY
  - **预期结果**
    - HTTP 状态码返回 200
    - 订单状态变更为"已支付"

- TC-PAYMENT-002：支付失败-余额不足
  - **优先级**: P1
  - **测试方法**: 场景法
  - **前置条件**
    - 存在待支付订单
    - 支付账户余额不足
  - **测试步骤**
    1. 调用 POST /api/payment
    2. 传入 order_id=ORD-001, payment_method=ALIPAY
  - **预期结果**
    - HTTP 状态码返回 400
    - 提示"余额不足"

## 三、[P2] 订单取消

### 3.1 取消流程

- TC-CANCEL-001：正常取消
  - **优先级**: P2
  - **测试方法**: 场景法
  - **前置条件**
    - 存在待支付订单
  - **测试步骤**
    1. 调用 POST /api/orders/cancel
    2. 传入 order_id=ORD-001
  - **预期结果**
    - 订单状态变更为"已取消"
    - 库存回滚

---

## 测试用例统计

- 总用例数：7个
- P0用例数：3个（约43%）
- P1用例数：2个（约29%）
- P2用例数：2个（约29%）

### 按功能模块统计：
- 创建订单：4个用例
- 订单支付：2个用例
- 订单取消：1个用例

### 测试方法覆盖：
- 等价类划分：参数校验用例
- 边界值分析：库存边界用例
- 场景法：完整业务流程用例
```

### 导入说明

1. 将 Markdown 内容保存为 `.md` 文件
2. 在 XMind Zen 中选择 `文件` → `从 Markdown 导入`
3. 选择保存的 `.md` 文件即可生成思维导图

### 格式要点（必须遵守）

1. **用例必须使用列表形式**：`- TC-XXX：` 而不是 `### TC-XXX-P0:`
2. **优先级放在用例属性中**：`  - **优先级**: P0`
3. **模块带优先级标签**：`## 一、[P0] 模块名`
4. **用例编号格式**：`TC-{模块}-{序号}`，如 `TC-ORDER-001`
5. **标签统一**：统一使用 `**前置条件**`、`**测试步骤**`、`**测试数据**`、`**预期结果**`
6. **步骤编号**：测试步骤使用数字编号 `1.` `2.`
7. **缩进规范**：2空格缩进，保持层级清晰
8. **统计汇总**：在文件末尾添加统计信息

### 参考模板

详细格式参考：`[assets/xmind-template.md](assets/xmind-template.md)`

---

## 文件命名规范（基于日期的新方案）

### 核心原则

- **清晰**：一眼能看出时间顺序
- **唯一**：避免同名文件造成混淆
- **可追溯**：版本号基于日期，自然排序
- **简洁**：current/ 目录中的文件不含版本号，方便使用

### 版本号格式

```
{YYYY-MM-DD-N}

示例：
2025-04-10-1    # 2025年4月10日第1次生成
2025-04-10-2    # 2025年4月10日第2次生成
2025-04-13-1    # 2025年4月13日第1次生成
```

### 目录结构规范

```
requirements/REQ-001-订单支持更改商品配对信息/
└── output/
    ├── current/                       # 【当前版本】固定目录名
    │   ├── test-cases/               # 测试用例（文件名不含版本号）
    │   │   ├── 订单支持更改商品配对信息-xmind.md      # 简洁文件名
    │   │   ├── 订单支持更改商品配对信息-excel.xlsx
    │   │   └── README.md             # 当前版本说明
    │   └── images/                   # 图片符号链接
    │
    ├── version-history.md            # 【版本历史总览】
    ├── version-latest.md             # 【最新对比】上次 vs 本次
    │
    └── versions/                     # 【历史版本归档】
        ├── 2025-04-10-1/             # 第1个版本（4月10日）
        │   ├── test-cases/
        │   ├── extracted/            # 该版本的源数据快照
        │   └── version-meta.yaml
        ├── 2025-04-10-2/             # 第2个版本（同日下午）
        └── 2025-04-13-1/             # 第3个版本（4月13日）
```

### 命名格式

**current/ 目录中的文件（最新版本，不含版本号）**：
```
{需求名}-{格式标识}.{扩展名}

示例：
订单支持更改商品配对信息-xmind.md      # 简洁，方便使用
订单支持更改商品配对信息-excel.xlsx
订单支持更改商品配对信息-json.json
```

**versions/ 目录中的文件（历史版本）**：
```
versions/2025-04-10-1/test-cases/订单支持更改商品配对信息-xmind.md
versions/2025-04-10-2/test-cases/订单支持更改商品配对信息-xmind.md
```

### 命名元素定义

| 元素 | 格式 | 示例 | 说明 |
|------|------|------|------|
| 需求名 | 中文需求名 | `订单支持更改商品配对信息` | 使用REQ目录中的中文名 |
| 格式标识 | xmind / excel / json / csv / markdown | `xmind` | 标识输出格式 |
| 扩展名 | .md / .xlsx / .json / .csv / .xmind | `.md` | 标准文件扩展名 |

### 关键规则

1. **current/ 始终指向最新版本**
   - `current/test-cases/` 中的文件**不含版本号**
   - 旧版本自动移入 `versions/{YYYY-MM-DD-N}/`

2. **版本目录命名**
   - 格式：`{YYYY-MM-DD-N}`
   - 示例：`2025-04-10-1`, `2025-04-10-2`

3. **禁止以下命名方式**
   ```
   ❌ 订单支持更改商品配对信息-v3.1-xmind.md     (current/ 中不需要版本号)
   ❌ 订单支持更改商品配对信息-XMind格式.md       (无需求名)
   ❌ 订单支持更改商品配对信息-完整版-xmind.md    (主观描述)
   ❌ 补充测试用例-API数据库库存.md              (无法关联需求)
   ❌ test-cases-final.md                        (无需求名，无版本号)
   ❌ 测试用例(1).md                              (无意义编号)
   ```

4. **README.md 内容规范（current/ 目录）**

   ```markdown
   # 订单支持更改商品配对信息 - 测试用例

   ## 当前版本 (2025-04-13-1)

   - **生成时间**: 2025-04-13 14:30
   - **执行引擎**: 15步流程
   - **执行模式**: 深度模式
   - **总用例数**: 45个

   ### 输出文件

   - **XMind格式**: [订单支持更改商品配对信息-xmind.md](订单支持更改商品配对信息-xmind.md)
   - **Excel格式**: [订单支持更改商品配对信息-excel.xlsx](订单支持更改商品配对信息-excel.xlsx)

   ---

   ## 快速导航

   - [版本历史总览](../version-history.md)
   - [最新版本对比](../version-latest.md)
   - [历史版本归档](../versions/)
   ```

### 版本升级流程

```
1. 检测到PRD变更或重新生成需求
   ↓
2. 生成新版本号（自动：YYYY-MM-DD-N）
   ↓
3. 将 current/ 移入 versions/{旧版本号}/
   ↓
4. 创建新的 current/ 目录
   ↓
5. 生成测试用例到 current/test-cases/
   ↓
6. 复制 current/ 到 versions/{新版本号}/
   ↓
7. 更新 version-history.md
   ↓
8. 生成 version-latest.md（本次 vs 上次对比）
```

---

## 注意事项

1. **可执行性**：测试步骤要具体，不要模糊描述
2. **可验证性**：断言要明确，避免"验证成功"等模糊表述
3. **独立性**：用例之间尽量独立，避免强依赖
4. **可重复性**：用例可重复执行，结果一致
