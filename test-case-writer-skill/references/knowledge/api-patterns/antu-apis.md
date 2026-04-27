# 安兔海外仓 API 模式

## 基础信息

| 项目 | 说明 |
|------|------|
| 正式环境 | https://antuapi.siyuxq.com |
| 认证方式 | OAuth2.0 (client_credentials) + HMAC-SHA256签名 |
| Token传递 | Authorization: Bearer {access_token} |

## 签名认证规则

**仅获取Token接口需要签名，其余接口仅需Authorization。**

### 签名步骤
1. 生成timestamp（当前时间毫秒）
2. 生成nonce（32位以内随机字符串，不可重复）
3. 拼接签名字符串: `appKey={appKey}&nonce={nonce}&timestamp={timestamp}`
4. HMAC-SHA256(appSecret, signString)生成X-Sign

### 请求头
| 请求头 | 是否必传 | 说明 |
|--------|---------|------|
| X-App-Key | 是 | 第三方应用唯一标识 |
| X-Timestamp | 是 | 当前时间戳（毫秒），需在有效时间内 |
| X-Nonce | 是 | 32位以内随机字符串，不可重复 |
| X-Sign | 是 | 签名结果 |
| X-Sign-Type | 否 | HMAC-SHA256 |

## Token生命周期

| Token类型 | 有效期 | 说明 |
|-----------|--------|------|
| access_token | 30分钟 | 业务接口鉴权 |
| refresh_token | 30天 | 刷新token |
| 刷新行为 | - | 旧access_token和refresh_token均被撤销，返回全新token |

## 核心接口

### OAuth
- POST /openapi/oauth/token - 获取Token
- POST /openapi/oauth/refresh - 刷新Token
- POST /openapi/oauth/verify - 验证Token

### 产品
- POST /openapi/product/create - 创建产品
- GET /openapi/product/list - 查询产品列表
- POST /openapi/product/update - 更新产品

### 入库单
- POST /openapi/inbound/create - 创建入库单
- GET /openapi/inbound/list - 查询入库单列表

### 仓库
- GET /openapi/warehouse/list - 查询仓库列表

### 物流产品
- GET /openapi/logistics-product/list - 查询物流产品列表

### 库存
- GET /openapi/inventory/list - 查询库存列表

### 订单
- POST /openapi/order/create - 创建订单
- GET /openapi/order/list - 查询订单列表
- POST /openapi/order/intercept - 拦截订单

## 关键业务规则

1. **SKU前缀**: 安兔会在sku前面加上客户/公司代码，例如A001-sku1
2. **静默更新**: 产品更新时未传值字段保留原有数据，不会清空
3. **入库单状态**: 1=提交(可修改), 2=提交并审核(不可修改)
4. **订单模式**: submit=创建并提交(可修改), approve=创建并审核(不可修改)
5. **仓库过滤**: 仅展示标准仓库，中转仓库不展示给用户
6. **库存公式**: totalStock = availableStock + pendingShelvesStock + pendingOutboundStock
7. **Webhook**: 暂无Webhook回调能力
