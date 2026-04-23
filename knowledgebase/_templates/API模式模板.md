---
api_type: API模式
platform: <% tp.system.prompt("平台", "UpSeller") %>
source_req: <% tp.system.prompt("来源需求编号", "REQ-XXX") %>
module: <% tp.system.prompt("所属模块", "订单") %>
extracted_at: <% tp.date.now("YYYY-MM-DD") %>
status: active
tags: [api, <% tp.frontmatter.platform %>]
---

# <% tp.file.title %>

## 接口定义

| 属性 | 值 |
|------|-----|
| 方法 | POST/GET/PUT/DELETE |
| 路径 | `/api/xxx/xxx` |
| 模块 | <% tp.frontmatter.module %> |
| 来源需求 | <% tp.frontmatter.source_req %> |

## 请求参数

### Path 参数

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|

### Query 参数

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|

### Body 参数

| 参数名 | 类型 | 必填 | 说明 | 约束 |
|--------|------|------|------|------|

## 响应格式

### 成功响应 (200)

```json
{
  "code": 200,
  "data": {}
}
```

### 错误码

| 错误码 | 说明 | 触发条件 |
|--------|------|----------|

## 业务规则

- 规则1
- 规则2

## 关联实体

- [[相关实体名]]

## 测试要点

1. 参数边界值
2. 必填校验
3. 权限校验
4. 幂等性

---

**提取来源**: <% tp.frontmatter.source_req %>
**提取时间**: <% tp.frontmatter.extracted_at %>
