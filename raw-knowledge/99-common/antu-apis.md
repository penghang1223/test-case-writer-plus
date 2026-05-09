---
entity_type: API模式
platform: UpSeller
provider: 安兔海外仓
auth_type: OAuth2.0 + HMAC-SHA256
domain: https://antuapi.siyuxq.com
source: REQ-007
---

# 安兔海外仓 API 模式

## 认证方式

### OAuth2.0 Token获取
- 接口: POST /openapi/oauth/token
- 签名算法: HMAC-SHA256
- 签名参数: `appKey={appKey}&nonce={nonce}&timestamp={timestamp}`
- 请求头: X-App-Key, X-Timestamp, X-Nonce, X-Sign, X-Sign-Type
- Token传递: Authorization: Bearer {access_token}

### 签名规则
1. nonce: 32位以内随机字符串，不可重复
2. timestamp: 毫秒时间戳，需在有效时间内
3. sign: HMAC-SHA256(appSecret, signParams)

## 核心接口

### 产品管理
- POST /openapi/product/create - 创建产品
- GET /openapi/product/list - 查询产品列表
- POST /openapi/product/update - 更新产品

### 入库单管理
- POST /openapi/inbound/create - 创建入库单
- GET /openapi/inbound/list - 查询入库单列表

### 库存管理
- GET /openapi/inventory/list - 查询库存列表

### 订单管理
- POST /openapi/order/create - 创建订单

### 辅助接口
- GET /openapi/warehouse/list - 查询仓库列表
- GET /openapi/logistics-product/list - 查询物流产品列表

## 状态码

| 状态码 | 含义 |
|--------|------|
| 200 | 成功 |
| 401 | 认证失败 |
| 其他 | 业务错误 |



## 关联引用

暂无关联引用
