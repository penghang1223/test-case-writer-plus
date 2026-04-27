# 安兔海外仓测试数据样本

## 认证信息

```
AppKey: ak_test_20240101
AppSecret: sk_test_abcdef1234567890
BaseURL: https://antuapi.siyuxq.com
GrantType: client_credentials
```

## 产品数据

```json
{
  "productSku": "SKU001",
  "productName": "测试产品",
  "productEnName": "Test Product",
  "productWeight": 0.5,
  "productLength": 10.0,
  "productWidth": 5.0,
  "productHeight": 3.0,
  "productUsd": "100"
}
```

## 入库单数据

```json
{
  "destinationWarehouse": "BR01",
  "receivingType": "1",
  "deliveryMethod": "1",
  "logisticsProduct": "1",
  "inboundOrderStatus": "1",
  "items": [
    {
      "sku": "SKU001",
      "productTitle": "测试产品",
      "boxSerialNumber": "1",
      "inboundQuantity": "50",
      "packageType": "1",
      "boxInventoryType": "3"
    }
  ]
}
```

## 订单数据

```json
{
  "mode": "approve",
  "warehouse": 1,
  "recipient": "张三",
  "recipientPhone": "13800138000",
  "address": "Shenzhen Nanshan District",
  "postcode": "1000",
  "recipientCountry": "BR",
  "recipientCity": "New York",
  "recipientProvince": "NY",
  "recipientHouseNumber": "88",
  "recipientIdNumber": "A12345678",
  "transportMethod": 2,
  "items": [
    {
      "productId": 150,
      "quantity": 1
    }
  ]
}
```

## 边界值数据

| 场景 | 值 | 说明 |
|------|----|------|
| productWeight最小值 | 0 | 需确认是否接受 |
| productWeight极大值 | 99999.99 | 超出范围测试 |
| quantity边界 | 0, 1, 极大值 | 0应被拒绝 |
| 空字符串 | "" | 需确认清空或保留 |
| 无效枚举 | 5, 999 | 非法枚举值测试 |
| 超长字符串 | >200字符 | 字段长度边界 |

## 仓库编码示例

| 仓库编码 | 名称 | 类型 |
|----------|------|------|
| BR01 | 巴西仓 | 标准 |
| MX01 | 墨西哥仓 | 标准 |
