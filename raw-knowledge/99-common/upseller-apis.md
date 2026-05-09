---
api_type: API模式
platform: UpSeller
source_req: REQ-001, REQ-002, REQ-005
extracted_at: 2025-04-14
status: active
module_count: 6
tags: [api, upseller]
---

# UpSeller API 接口模式库

## 接口命名规范

### URL 结构模式

```
/api/{模块}/{操作}
/api/{模块}/{资源}/{操作}
```

### 模块命名对照

| 模块 | 英文名 | 示例路径 |
|------|--------|----------|
| 订单 | order | /api/order/detail |
| 库存 | inventory | /api/inventory/query |
| 商品 | product/sku | /api/sku/list |
| 采购 | procure | /api/procure/create |
| 促销 | promotion | /api/promotion/create |
| 仓库 | warehouse | /api/warehouse/list |

### 操作命名对照

| 操作 | 英文名 | HTTP方法 | 示例 |
|------|--------|----------|------|
| 查询 | query/detail/list | GET | /api/order/detail |
| 创建 | create | POST | /api/order/create |
| 更新 | update/edit | POST/PUT | /api/order/update |
| 删除 | delete/remove | POST/DELETE | /api/order/delete |
| 保存 | save | POST | /api/sku-order/save |

## 通用接口模式

### 列表查询接口模式

```yaml
path_pattern: /api/{module}/list
method: GET/POST

request_parameters:
  分页参数:
    page: integer    # 页码，从1开始
    size: integer    # 每页数量，默认20，最大100

  排序参数:
    sort: string     # 排序字段
    order: string    # 排序方向：asc/desc

  筛选参数:
    模块特定筛选条件...

response_structure:
  code: integer           # 状态码，0表示成功
  message: string         # 提示信息
  data:
    total: integer        # 总记录数
    pages: integer        # 总页数
    current: integer      # 当前页
    size: integer         # 每页数量
    records: array        # 数据列表
```

### 详情查询接口模式

```yaml
path_pattern: /api/{module}/detail
method: GET

request_parameters:
  id: string            # 资源ID，必填
  或
  {module}Id: string   # 模块特定ID命名

response_structure:
  code: integer
  message: string
  data: object          # 完整资源对象
```

### 创建/更新接口模式

```yaml
path_pattern: /api/{module}/create
path_pattern: /api/{module}/update
method: POST

request_body:
  资源字段...          # 资源完整字段或变更字段

response_structure:
  code: integer
  message: string
  data:
    id: string         # 创建/更新后的资源ID
    其他返回字段...
```

### 删除接口模式

```yaml
path_pattern: /api/{module}/delete
path_pattern: /api/{module}/remove
method: POST

request_parameters:
  id: string           # 要删除的资源ID
  或
  ids: array           # 批量删除的ID列表

response_structure:
  code: integer
  message: string
  data:
    success: boolean   # 是否删除成功
    affected: integer  # 影响记录数
```

## UpSeller 特有接口

### 订单模块

| 接口 | 路径 | 方法 | 关键参数 |
|------|------|------|----------|
| 订单详情 | /api/order/detail | GET | id |
| 编辑配对 | /api/sku-order/edit-relation | POST | orderId, items[] |
| 追加赠品 | /api/order/add-giveaway | POST | orderId, giveawayItems[] |
| 删除赠品 | /api/order/remove-giveaway | POST | orderId, itemIds[] |

### 库存模块

| 接口 | 路径 | 方法 | 关键参数 |
|------|------|------|----------|
| 库存查询 | /api/inventory/query | GET | skuId, warehouseId |
| 库存流水 | /api/inventory/flow | GET | skuId, page, size |
| 同步三方仓 | /api/inventory/sync | POST | warehouseId, skuIds[] |

### 采购模块

| 接口 | 路径 | 方法 | 关键参数 |
|------|------|------|----------|
| 创建采购单 | /api/procure/create | POST | erpNo, skuList[], boxList[] |
| 确认采购 | /api/procure/confirm | POST | procureId |
| 推送三方仓 | /api/procure/push | POST | procureId, warehouseCode |

### TikTok 促销模块

| 接口 | 路径 | 方法 | 关键参数 |
|------|------|------|----------|
| 创建活动 | /api/tiktok/promotion/create | POST | shop_id, activity_title, products[] |
| 编辑活动 | /api/tiktok/promotion/update | POST | activity_id, update_fields |
| 结束活动 | /api/tiktok/promotion/stop | POST | activity_id |

## 通用请求参数

### 分页参数

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| page | integer | N | 1 | 页码，从1开始 |
| size | integer | N | 20 | 每页数量，最大100 |
| sort | string | N | createTime | 排序字段 |
| order | string | N | desc | 排序方向：asc/desc |

### 通用响应格式

```json
{
  "code": 0,
  "message": "success",
  "data": {
    // 具体业务数据
  }
}
```

### 响应状态码

| code | 含义 | 处理建议 |
|------|------|----------|
| 0 | 成功 | 正常处理 |
| 400 | 请求参数错误 | 检查参数合法性 |
| 401 | 未授权 | 检查登录状态 |
| 403 | 无权限 | 检查用户权限 |
| 404 | 资源不存在 | 检查ID是否正确 |
| 500 | 服务器错误 | 重试或联系开发 |
| 503 | 服务暂不可用 | 稍后重试 |

## 字段命名规范

### 请求字段

| 业务含义 | 字段名 | 类型 | 示例 |
|----------|--------|------|------|
| 订单ID | orderId | string | "ORD20241201001" |
| 商品SKU | skuId | string | "SKU-0001-0001" |
| 产品ID | itemId | string | "ITEM123456" |
| 仓库ID | warehouseId | string | "WH001" |
| 数量 | quantity | integer | 10 |
| 价格 | price/amount | decimal | 99.99 |
| 状态 | status/state | integer/enum | 1 |

### 时间字段

| 业务含义 | 字段名 | 格式 |
|----------|--------|------|
| 创建时间 | createTime | "2025-04-10 14:30:00" |
| 更新时间 | updateTime | "2025-04-10 14:30:00" |
| 开始时间 | beginTime/startTime | "2025-04-10 14:30:00" |
| 结束时间 | endTime | "2025-04-10 14:30:00" |

## 测试关注点

### 通用测试场景

```yaml
分页测试:
  - page=0（边界）
  - page=1（正常）
  - page=最大值
  - size=0（边界）
  - size=100（最大）
  - size=101（超限）

排序测试:
  - sort=不存在的字段
  - order=非法值（非asc/desc）
  - 多个排序字段

筛选测试:
  - 无筛选条件
  - 单个条件
  - 多个条件组合
  - 条件值为空/null
```

## 关联实体

- [[Order]] - 订单相关接口
- [[Inventory]] - 库存相关接口
- [[Promotion]] - 促销相关接口

---

**提取来源**: REQ-001, REQ-002, REQ-005
**提取时间**: 2025-04-14
**版本**: v1.0



## 关联引用

### 引用了

- Inventory
- Order
- Promotion
