# antu接口文档

antu开放平台 
# 一、基础信息
项目
说明
https的正式环境地址
https://antuapi.siyuxq.com
完整接口URL
根地址 + 接口前缀 + 接口路径示例：https://antuapi.siyuxq.com/openapi/oauth/token
认证方式
OAuth2.0（client_credentials）
Token传递
请求头 Authorization: Bearer {access_token}
# 二、前置条件
# 三、公共请求头（签名认证）
请求头Key
类型
是否必传
说明
X-App-Key
String
是
第三方应用唯一标识，平台申请获取
X-Timestamp
Long
是
当前时间戳（毫秒），需在有效时间内
X-Nonce
String
是
32位以内随机字符串，不可重复（防重放）
X-Sign
String
是
签名结果
X-Sign-Type
String
否
HMAC-SHA256
# 四、核心接口说明
## （一）OAuth相关接口
### 1. 获取Token
接口地址：POST /openapi/oauth/token
请求方式：POST
请求头：公共签名请求头（获取Token需通过签名检验，验证身份合法性），Content-Type: application/json
请求体（JSON）
json
{
  "grantType": "client_credentials",
  "scope": "read,write"
}
请求参数说明
参数名
类型
是否必传
说明
grantType
String
是
固定值：client_credentials
scope
String
否
权限范围，默认read,write
成功响应
json
{
  "code": 200,
  "msg": "获取Token成功",
  "data": {
    "access_token": "at_xxx",
    "refresh_token": "rt_xxx",
    "token_type": "Bearer",
    "expires_in": 1800,
    "scope": "read,write"
  }
}
[TABLE]
## （二）产品相关接口
说明：所有产品接口均需在请求头携带 Authorization: Bearer {access_token}，否则无法访问。
### 1. 创建产品
接口地址：POST /openapi/product/create
请求头：Content-Type: application/json
请求体（JSON）
json
{
  "productSku": "SKU001", // 必传，产品唯一标识
  "productName": "测试产品", // 必传，产品中文名称
  "customCode": "自定义编号", // 自定义编号
  "productEnName": "Test Product", // 产品英文名称
  "productUsd": "100", // 产品USD申报价值
  "productUsdName": "美元名称", // 产品USD中文名称
  "productUsdEnName": "USD Name", //产品USD英文名称
  "productWeight": 0.5, // 重量（kg）
  "productLength": 10.0, //长度（cm）
  "productWidth": 5.0, // 宽度（cm）
  "productHeight": 3.0, // 高度（cm）
  "produceType": "类型1", // 产品类型
  "productImageUrl": "https://xxx.jpg", // 产品图片URL
  "productImageName": "图片名称.jpg", //产品图片名称
  "extField1": "扩展字段1", // 扩展字段1
  "extField2": "扩展字段2" // 扩展字段2
}
成功响应
json
{
  "code": 200,
  "msg": "创建成功",
  "data": {
    "productId": 123,
    "productSku": "SKU001"
  }
}
### 2. 查询产品列表
接口地址：GET /openapi/product/list
请求方式：GET
请求参数（URL Query）
参数名
类型
是否必传
匹配方式
extField1
String
否
精确查询
extField2
String
否
精确查询
请求示例：https://antuapi.siyuxq.com/openapi/product/list?extField1=SKU
成功响应
json
{
  "code": 200,
  "msg": "查询成功",
  "data": [
    {
      "productId": 123,
      "productSku": "SKU001",
      "customCode": "自定义编号",
      "productName": "测试产品",
      "productEnName": "Test Product",
      "productUsd": "100",
      "productUsdName": "美元名称",
      "productUsdEnName": "USD Name",
      "productWeight": 0.5,
      "productLength": 10.0,
      "productWidth": 5.0,
      "productHeight": 3.0,
      "produceType": "类型1",
      "productImageUrl": "https://xxx.jpg",
      "productImageName": "图片名称.jpg",
      "extField1": "扩展字段1",
      "extField2": "扩展字段2"
    }
  ]
}
### 3. 更新产品
接口地址：POST /openapi/product/update
请求头：Content-Type: application/json
请求体（JSON）
json
{
  "productId": 123, // 必传，产品ID
  "productName": "更新后的产品名称", // 可选，仅更新传入字段
  "productEnName": "Updated Product", // 可选
  "customCode": "更新后的自定义编号", // 可选
  "productUsd": "150", // 可选
  "productUsdName": "更新后的USD中文名称", // 可选
  "productUsdEnName": "Updated USD Name", // 可选
  "productWeight": 0.8, // 可选
  "productLength": 12.0, // 可选
  "productWidth": 6.0, // 可选
  "productHeight": 4.0, // 可选
  "produceType": "类型2", // 可选
  "productImageUrl": "https://newxxx.jpg", // 可选
  "productImageName": "新图片名称.jpg", // 可选
  "extField1": "更新后的扩展字段1", // 可选
  "extField2": "更新后的扩展字段2" // 可选
}
成功响应
json
{
  "code": 200,
  "msg": "更新成功",
  "data": {
    "productId": 123,
    "productSku": "SKU001"
  }
}
[TABLE]
## （三）入库单相关接口
说明：所有入库单接口均需在请求头携带 Authorization: Bearer {access_token}，否则无法访问。
### 1. 创建入库单
接口地址：POST /openapi/inbound/create
请求头：Content-Type: application/json
请求体（JSON）
json
{
  "referenceNo": "REF2024001", // 可选，客户参考号
  "destinationWarehouse": "BR01", // 必传，目的仓库编码  "receivingType": "1", // 必传，入库类型（1=中转代发，2=自发头程）
  "transferWarehouse": "1", // 可选，中转仓库编码
  "deliveryMethod": "1", // 必传，交货方式（1=自送，2=揽收）
  "logisticsProduct": "1", // 必传，物流产品编码
  "insuranceService": "0", // 可选，保险服务（0=否，1=是）
  "expectedPickupTime": "2026-04-10 10:00:00", // 可选，预计揽收时间
  "contactPerson": "张三", // 可选，联系人姓名
  "contactPhone": "13800138000", // 可选，联系电话
  "taxType": "1", // 可选，关税类型（1=实报实销，2=包税）
  "customsType": "1", // 可选，报关类型（1=单独退税，2=无退税）
  "trackingNumber": "TRK2024001", // 可选，跟踪号  "expectedArrivalTime": "2026-04-15 10:00:00", // 可选，预计到达时间
  "remark": "测试入库单", // 可选，备注信息
  "extField1": "扩展字段1", // 可选，预留扩展字段1
  "extField2": "扩展字段2", // 可选，预留扩展字段2
  "pickupAddress": "广东省深圳市龙岗区", // 可选，揽收地址
  "totalSkuTypes": "2", // SKU总类数量
  "totalQuantity": "100", // 总入库数量
  "inboundOrderStatus": "1", // 状态：1=提交，2=提交并审核
  "items": [ // 必传，入库单明细列表，至少包含一条
    {
      "sku": "SKU001", // 必传，商品SKU
      "productId": 12345, // 可选，关联产品ID
      "productTitle": "测试产品1", // 必传，商品标题
      "boxSerialNumber": "2", // 必传，箱序号
      "inboundQuantity": "50", // 必传，入库数量
      "packageType": "1", // 必传，包装类型（1=自带包装，2=非自带包装）
      "boxInventoryType": "3", // 必传，箱库存类型（1=以箱为准，2=以仓库为准，3=标准区，4=暂缓区）
    },
    {
      "sku": "SKU002",
      "productId": 12346,
      "productTitle": "测试产品2",
      "boxSerialNumber": "1",
      "inboundQuantity": "50",
      "packageType": "1",
      "boxInventoryType": "3"
    }
  ]
}
成功响应
json
{
  "code": 200,
  "msg": "创建成功",
  "data": {
    "orderNo": "IB20240408001",
    "id": 12345
  }
}
### 2. 查询入库单列表
接口地址：GET /openapi/inbound/list
请求方式：GET
请求参数（URL Query）
参数名
类型
是否必传
匹配方式
extField1
String
否
精确查询
extField2
String
否
精确查询
请求示例：/openapi/inbound/list?extField1=IB
成功响应
json
{
    "code": 200,
    "msg": "查询成功",
    "data": {
        "total": 1,
        //符合条件的总记录数"records": [
            {
                "orderNo": "IB20240408001",
                "referenceNo": "REF2024001",
                "destinationWarehouse": "1",
                "transferWarehouse": "1",
                "receivingType": "1",
                "deliveryMethod": "1",
                "logisticsProduct": "1",
                "inboundOrderStatus": "1", // 入库单状态：1=新建 2=头程在途 3=头程收货 4=头程收货完成 5=转运中 6=尾程收货 7=收货完成 8=完成上架 9=废弃 10=异常
                "totalSkuTypes": "2",
                "totalQuantity": "100",
                "trackingNumber": "TRK2024001",
                "remark": "测试入库单",
                "extField1": "扩展字段1",
                "extField2": "扩展字段2",
                "createdTime": "2026-04-08 15:30:00",
                "items": [
                    {
                        "sku": "SKU001",
                        "productTitle": "测试产品1",
                        "boxSerialNumber": "BOX001",
                        "inboundQuantity": "50",
                        "packageType": "1",
                        "boxInventoryType": "3"
                    }
                ]
            }
        ]
    }
}
### 3. 查询仓库列表
接口地址：GET /openapi/warehouse/list
请求方式：GET
请求参数（URL Query）
参数名
类型
是否必传
说明
type
String
否
仓库类型，可选参数，按s_type（中转，标准）字段过滤查询
成功响应
{
    "msg": "success",
    "code": 200,
    "data": [
        {
            "id": 1,
            "code": "45",
            "name": "巴西仓",
            "type": "标准",
            "country": null,
            "address": null
        },
        {
            "id": 2,
            "code": "46",
            "name": "墨西哥仓",
            "type": "标准",
            "country": null,
            "address": "12"
        }
    ]
}
### 4. 查询物流产品列表
接口地址：GET /openapi/logistics-product/list
请求参数（URL Query）
参数名
类型
是否必传
说明
warehouseId
String
是
仓库ID，按绑定仓库过滤查询
成功响应
{
    "msg": "success",
    "code": 200,
    "data": [
        {
            "id": 1,
            "productNameCn": "极兔速递",
            "productNameEn": "JT-EXPRESS"
        },
        {
            "id": 2,
            "productNameCn": "极兔速递2",
            "productNameEn": "JTSDER"
        },
        {
            "id": 3,
            "productNameCn": "test",
            "productNameEn": "test"
        }
    ]
}
### 5. 查询库存列表
接口地址：GET /openapi/inventory/list
请求参数（URL Query）
参数名
类型
是否必传
说明
warehouseId
Integer
否
仓库ID，可选参数，按仓库过滤查询
productSku
String
否
产品SKU，可选参数，按产品SKU过滤查询
productName
String
否
产品名称，可选参数，按产品名称过滤查询
成功响应
{
    "msg": "success", 
    "code": 200,       
    "data": {          
        "total": 1,    
        "records": [   
            {
                "productSku": "lws",              // 产品SKU
                "customCode": "2345",            // 客户自定义编码
                "productEnName": "lws",          // 产品英文名称
                "productName": "lws",            // 产品名称
                "productUsd": "123",             // 产品单价（美元）
                "productWeight": 12.0,           // 产品重量
                "productImageUrl": "",           // 产品图片URL
                "productImageName": "",          // 产品图片名称
                "warehouseId": 1,                // 仓库ID
                "availableStock": 192,           // 可售库存
                "pendingShelvesStock": 0,       // 待上架库存
                "pendingOutboundStock": 8,      // 待出库库存
                "outboundStock": 0,             // 已出库库存
                "inTransitStock": 14,           // 在途库存
                "totalStock": 200               // 总库存
            }
        ]
    }
}
## （四）订单相关接口
说明：所有订单接口均需在请求头携带 Authorization: Bearer {access_token}，否则无法访问。
### 1.创建订单
接口地址：POST /openapi/order/create
请求头：Content-Type: application/json
接口说明：创建订单，支持两种下单模式；mode=submit（创建并提交），mode=approve（创建并审核）
请求体（JSON）
{
  "mode": "approve",            // 下单模式：submit-创建并提交、approve-创建并审核
  "warehouse": 1,               // 仓库ID（必填）
  "recipient": "张三",          // 收件人姓名（必填）
  "recipientPhone": "13800138000", // 收件人电话（必填）
  "address": "Shenzhen Nanshan District", // 收件详细地址（必填）
  "postcode": "1000",           // 邮编（必填）
  "platform": 1,                // 平台编号
  "transportMethod": 2,         // 运输方式ID（必填）
  "remark": "第三方接口下单4",  // 订单备注
  "recipientCountry": "BR",      // 收件国家编码（必填，如BR巴西）
  "recipientCity": "New York",  // 收件城市（必填）
  "recipientProvince": "NY",    // 收件省/州（必填）
  "recipientHouseNumber": "88", // 门牌号（必填）
  "recipientIdNumber": "A12345678", // 收件人证件号（必填）
  "attachmentUrl": "https://example.com/a.pdf", // 附件URL，多文件逗号分隔
  "referenceNo": "test1234",    // 客户参考号
  "extField1": "l12",           // 预留扩展字段1
  "extField2": "l23",           // 预留扩展字段2
  "items": [                    // 商品列表（必填，至少1条）
    {
      "productId": 150,         // 产品ID（必填）
      "quantity": 1             // 购买数量（必填，>0）
    }
  ]
}
成功响应
{
  "msg": "创建成功",
  "code": 200,
  "data": {
    "orderNo": "OD20260408001",  // 订单编号
    "id": 113455,                       // 订单ID
    "state": 3,                     // 订单状态：1=待审核,2=计费中,3=待发货
    "totalCost": 18.69000           // 订单总费用
  }
}
### 2. 查询订单列表（全部）
接口地址：GET /openapi/order/list
请求参数（URL Query）
参数名
类型
是否必传
匹配方式
说明
extField1
String
否
精确查询
扩展字段1
extField2
String
否
精确查询
扩展字段2
成功响应
{
    "msg": "success",
    "code": 200,
    "data": {
        "total": 1,
        "records": [
            {
                "orderNo": "A007-260408-0001",
                "referenceNo": "test1234",
                "state": 3,
                "warehouse": 1,
                "transportMethod": 2,
                "platform": 1,
                "recipient": "张三",
                "recipientPhone": "13800138000",
                "recipientCountry": "BR",
                "recipientProvince": "NY",
                "recipientCity": "New York",
                "address": "Shenzhen Nanshan District",
                "recipientHouseNumber": "88",
                "postcode": "1000",
                "recipientIdNumber": "A12345678",
                "attachmentUrl": "https://example.com/a.pdf",
                "remark": "第三方接口下单4",
                "totalCost": 18.69000,
                "extField1": "l12",
                "extField2": "l23",
                "createTime": "2026-04-08T19:32:20",
                "items": [
                    {
                        "productId": 150,
                        "productSku": "lws",
                        "productName": "lws",
                        "quantity": 1
                    }
                ]
            }
        ]
    }
}
### 3.拦截订单（取消订单）
接口地址：POST /openapi/order/intercept
请求头：Content-Type: application/x-www-form-urlencoded
接口说明：用于拦截（取消）订单，订单状态 （待审核/计费中/待发货）：直接废弃订单，订单状态 （已下架）：需要WMS处理，订单状态 （已发货等）：无法拦截 
请求参数（Form表单）
参数名
类型
是否必传
说明
orderNo
String
是
订单号，不可为空，需传入有效订单编号
reason
String
否
拦截原因，可选参数
成功响应
{
    "msg": "拦截请求已提交",
    "code": 200,
    "data": {
        "interceptId": 5,
        "orderNo": "A007-260408-0001",
        "interceptStatus": 4 // 1拦截中,2拦截成功 ,3拦截失败,4已直接废弃
    }
}
# 五、公共响应参数
名称
类型
说明
code
int
响应码，200为成功
msg
String
响应信息
data
Object/Array
响应数据
# 六、调用规范
1.access_token有效期30分钟，建议过期前60秒刷新（刷新Token仍需通过签名检验）
2.仅获取Token接口需通过签名检验，所有接口仅需携带Authorization请求头（Token验证）
3.签名认证（仅获取Token时）X-Nonce不可重复，时间戳需有效
4.所有接口必须携带Authorization请求头