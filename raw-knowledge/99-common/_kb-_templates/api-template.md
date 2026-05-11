---
api_module: 模块名
platform: UpSeller
source_req: REQ-XXX
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
risk_level: P1
tags: [api]
version: "1.0"
---

# {ModuleName} API 模式

## 接口列表

| 接口 | 方法 | 路径 | 用途 |
|------|------|------|------|

## 请求参数

| 参数名 | 类型 | 必填 | 说明 | 校验规则 |
|--------|------|------|------|----------|

## 响应格式

### 成功响应

```json
{
  "code": 0,
  "message": "success",
  "data": {}
}
```

### 错误码

| code | 含义 |
|------|------|
| 0 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 无权限 |
| 500 | 服务器错误 |

## 关联实体

[[Entity1]], [[Entity2]]

## 测试关注点

### P0 用例

- 正常路径: ...
- 异常路径: ...

### P1 用例

- 边界值: ...
- 并发场景: ...

## 来源

- REQ-XXX
