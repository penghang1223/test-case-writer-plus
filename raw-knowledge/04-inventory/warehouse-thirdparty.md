---
entity_type: 业务实体
name: 三方仓/Warehouse
platform: UpSeller
risk_level: P0
status: active
related_entities: [Product, PurchaseOrder, Inventory, Order, Logistics]
source: REQ-007
---

# 三方仓实体

## 字段定义

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| name | String | 是 | 服务商名称 |
| type | String | 是 | 服务商类型 |
| wms_type | Integer | 是 | WMS类型编码，必须在(1-12)白名单内 |
| app_key | String | 是 | 第三方应用标识 |
| app_token | String | 是 | 应用密钥（加密存储） |
| domain | String | 是 | 接口域名 |
| status | Integer | 是 | 0=禁用, 1=启用 |
| webhook_url | String | 否 | 回调地址 |

## 状态机

```
已启用 → 禁用 → 已启用
已启用 → 删除（仅当无授权时）
```

## 业务规则

- 规则1: wms_type 必须在白名单 (1,2,3,4,5,6,7,8,9,10,11,12) 内，否则物流配置不展示
- 规则2: 存在授权的供应商不可直接删除
- 规则3: 禁用供应商后，APP端不再展示



## 关联引用

暂无关联引用
