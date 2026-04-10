【订单-A】订单支持更改商品的配对信息
一、系统概述
1.1 背景介绍
<阐述技术方案产生的原因，当前遇到的问题和瓶颈。可以链接上需求链接>
2026/03-【订单-A】订单支持更改商品的配对信息
1.2 技术调研
<原则上A、S需求必须有，B+需求看情况，包括但不限于代码逻辑、数据接口、接口调用等等，以及问题分析和抽象>
现状：目前更换配对关系是通过订单详情->仓库sku->配对仓库SKU||订单详情->仓库sku->更换来修改配对关系。
新增：在订单详情->仓库sku->更换按钮左边添加"编辑"按钮
点击"编辑"按钮时增加校验，此订单是否有发票记录（开票成功的发票记录），即
涉及接口：
https://us-test1.meiyunji.net/api/order/detail?id=1168231321656
GET

| SQL{        "code": 0,        "msg": "success",        "data": {                "order": {                        "idStr": "1168231321656",                        "shopId": 111202328,                        "shopName": "123",                        "site": "BR",                        "orderNumber": "UPH099974",                        "orderId": "1718863968882",                        "extendedId": "1718863968882",                        "orderAmount": "55.980000000000004",                        "orderUnit": "BRL",                        "platform": "physical",                        "buyerName": "NF-E EMITIDA EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL",                        "buyerAccount": null,                        "buyerCountry": "BR",                        "buyerSelectProvider": null,                        "platformMultiWarehouse": null,                        "orderCreateTime": "2024-06-20 06:12:42",                        "orderPayTime": "2024-06-20 06:12:42",                        "orderTimeoutTime": 1718874762,                        "orderState": "invoice_pending",                        "pickupStatus": null,                        "forbiddenState": 0,                        "providerName": "",                        "authId": 0,                        "trackingNumber": "",                        "trackStatus": null,                        "hasDelivery": 0,                        "deliveryType": 0,                        "arrangeStatus": null,                        "invoiceStatus": "issued",                        "invoiceTime": "2024-06-20 03:12:49",                        "invoiceOurKey": "35240630832522000110550040000000251505402241",                        "uploadInvoiceTime": null,                        "toShipTime": null,                        "arrangingTime": null,                        "processTime": null,                        "labelStatus": null,                        "labelPrintTime": null,                        "isPrintLabel": 0,                        "isPrintPickList": 0,                        "pickListPrintTime": null,                        "toPickupTime": null,                        "pickupTime": null,                        "shippedTime": null,                        "voidedTime": null,                        "isOurInvoice": 1,                        "issuedTime": "2026-02-04 13:44:03",                        "isCod": 0,                        "commentContent": "",                        "msgContent": null,                        "commentContentTime": null,                        "orderComment": null,                        "orderCommentTime": null,                        "hasCache": 0,                        "preOrder": 0,                        "preDays": null,                        "errorMsg": null,                        "orderItemList": null,                        "ref": null,                        "blacklist": null,                        "isAllocate": 0,                        "warehouseId": 1168231147894,                        "cloudBlacklist": null,                        "isCombine": 0,                        "warningMsg": null,                        "sortingCode": null,                        "speedTime": null,                        "isVoided": 0,                        "isBuffer": 0,                        "bufferTime": null,                        "afterSaleStatus": "20",                        "pushStatus": null,                        "allocateStatus": "in_stock",                        "estimatedGrossIncome": null,                        "packageQuantity": 1,                        "logisticsType": null,                        "fulfillmentStatus": null,                        "fulfillmentCompleteTime": null,                        "fulfillByPlatform": 0,                        "sellerVoucher": null,                        "shopeeVoucher": null,                        "shipmentId": null,                        "inventorySettingStatus": 2,                        "allocateLogistics": 0,                        "isCb": 0,                        "isSplit": 0,                        "orderIndex": 0,                        "shippingType": null,                        "sampleOrderFlag": 0                },                "orderAddress": {                        "createTime": "2024-06-20T14:12:50.289+00:00",                        "updateTime": "2024-06-20T14:12:50.289+00:00",                        "id": 1168231321656,                        "puid": 17,                        "shopId": 111202328,                        "country": "BR",                        "province": "São Paulo",                        "city": "SAO PAULO",                        "district": "TATUAPE",                        "town": null,                        "contactPerson": "NF-E EMITIDA EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL",                        "phoneNumber": "+52 4578925",                        "mobile": "",                        "zipCode": "03081-003",                        "detailAddress": "TUIUTI589",                        "address2": "",                        "taxNumber": "470.255.528-60",                        "apartmentNumber": "",                        "companyName": "",                        "isEdit": 0,                        "ie": "",                        "chileGroupIssue": null,                        "idStr": "1168231321656",                        "cityCode": null                },                "orderInvoice": {                        "invoiceNumber": "000000025",                        "invoiceKey": "35240630832522000110550040000000251505402241",                        "seriesNumber": "004",                        "invoiceStatus": "aprovado",                        "orderInvoiceLogList": [{                                "createTime": "2024-06-20T14:16:10.233+00:00",                                "updateTime": "2024-06-20T14:16:10.233+00:00",                                "id": 1168231109163,                                "idStr": "1168231109163",                                "puid": 17,                                "shopId": 111202328,                                "orderId": 1168231321656,                                "invoiceId": 1168231112554,                                "invoiceKey": "35240630832522000110550040000000251505402241",                                "invoiceNumber": "000000025",                                "taxCode": "5102",                                "invoiceStatus": "aprovado",                                "seriesNumber": "004",                                "operateType": 0,                                "state": 1,                                "operateDate": "2024-06-20 03:15:08",                                "totalValue": 55.98,                                "productTotal": 55.98,                                "invoiceTaxes": 14.25,                                "invoiceType": 1,                                "returnLog": "{\"status\":\"104\",\"msg\":\"Lote processado\",\"retConsReciNFe\":{\"tpAmb\":\"2\",\"verAplic\":\"SP_NFE_PL009_V4\",\"cuf\":\"35\",\"dhRecbto\":\"2024-06-20T03:16:05-03:00\",\"protNFe\":[{\"infProt\":{\"tpAmb\":\"2\",\"verAplic\":\"SP_NFE_PL009_V4\",\"chNFe\":\"35240630832522000110550040000000251505402241\",\"dhRecbto\":\"2024-06-20T03:15:08-03:00\",\"digVal\":\"A2rWWTp1i6+sHgCSqLIW0qtsQhw=\",\"id\":null,\"nprot\":\"135240003144850\",\"cstat\":\"100\",\"xmotivo\":\"Autorizado o uso da NF-e\",\"cmsg\":null,\"xmsg\":null},\"signature\":null,\"versao\":\"4.00\"},{\"infProt\":{\"tpAmb\":\"2\",\"verAplic\":\"SP_NFE_PL009_V4\",\"chNFe\":\"35240630832522000110550040000000261597270921\",\"dhRecbto\":\"2024-06-20T03:15:08-03:00\",\"digVal\":\"qqhHsgTjT/mRYcn/NrqRreTxWSE=\",\"id\":null,\"nprot\":\"135240003144851\",\"cstat\":\"100\",\"xmotivo\":\"Autorizado o uso da NF-e\",\"cmsg\":null,\"xmsg\":null},\"signature\":null,\"versao\":\"4.00\"},{\"infProt\":{\"tpAmb\":\"2\",\"verAplic\":\"SP_NFE_PL009_V4\",\"chNFe\":\"35240630832522000110550040000000271262177609\",\"dhRecbto\":\"2024-06-20T03:15:08-03:00\",\"digVal\":\"ApogiNdHxziSrZZ8TFNret9Svfw=\",\"id\":null,\"nprot\":\"135240003144852\",\"cstat\":\"100\",\"xmotivo\":\"Autorizado o uso da NF-e\",\"cmsg\":null,\"xmsg\":null},\"signature\":null,\"versao\":\"4.00\"},{\"infProt\":{\"tpAmb\":\"2\",\"verAplic\":\"SP_NFE_PL009_V4\",\"chNFe\":\"35240630832522000110550040000000281697889561\",\"dhRecbto\":\"2024-06-20T03:15:08-03:00\",\"digVal\":\"exfAaT5UCkrwkOS+lk5KfjPatVo=\",\"id\":null,\"nprot\":\"135240003144853\",\"cstat\":\"100\",\"xmotivo\":\"Autorizado o uso da NF-e\",\"cmsg\":null,\"xmsg\":null},\"signature\":null,\"versao\":\"4.00\"}],\"versao\":\"4.00\",\"cstat\":\"104\",\"xmotivo\":\"Lote processado\",\"nrec\":\"351000186425965\",\"cmsg\":null,\"xmsg\":null}}",                                "paramLog": "\"351000186425965\""                        }],                        "invoiceComment": null                },                "orderGroupVoList": [{                        "forbiddenState": 0,                        "orderId": "1718863968882",                        "orderItemList": [{                                        "id": 1168231335714,                                        "idStr": "1168231335714",                                        "puid": 17,                                        "shopId": 111202328,                                        "orderId": 1168231321656,                                        "lineItemId": "63325fca55ad1ffb46e744ae_DLT001",                                        "productId": "63325fca55ad1ffb46e744ae",                                        "productName": "Mochila de Lona a Prova D'água",                                        "productSku": "DLT001",                                        "productImg": "https://api-product.magalu.com/api/v1/media/6332606ff308b2f4279e1987",                                        "variationId": "DLT001",                                        "variationSku": "DLT001",                                        "price": "10.0",                                        "priceUsd": 2.01,                                        "currency": "BRL",                                        "productCount": 3,                                        "productWeight": 0.0,                                        "productAttr": "Vermelhi",                                        "productUrl": null,                                        "isCancel": 0,                                        "isChange": 0,                                        "createTime": "2024-06-20T14:12:49.867+00:00"                                },                                {                                        "id": 1168231335715,                                        "idStr": "1168231335715",                                        "puid": 17,                                        "shopId": 111202328,                                        "orderId": 1168231321656,                                        "lineItemId": "63325fca55ad1ffb46e744ae_DLT002",                                        "productId": "63325fca55ad1ffb46e744ae",                                        "productName": "Mochila de Lona a Prova D'água",                                        "productSku": "DLT002",                                        "productImg": "https://api-product.magalu.com/api/v1/media/6332606ff308b2f4279e1987",                                        "variationId": "DLT002",                                        "variationSku": "DLT002",                                        "price": "12.99",                                        "priceUsd": 2.61,                                        "currency": "BRL",                                        "productCount": 2,                                        "productWeight": 0.0,                                        "productAttr": "red",                                        "productUrl": null,                                        "isCancel": 0,                                        "isChange": 0,                                        "createTime": "2024-06-20T14:12:50.075+00:00"                                }                        ]                }],                "orderComment": null,                "paymentMethod": null,                "estimatedShippingFee": null,                "buyerUserId": null,                "buyerCpfId": "470.255.528-60",                "nickName": null,                "registerDate": null,                "taxType": null,                "date": null,                "timeText": null,                "productTotalPrice": "0",                "saleFeeTotalPrice": "0",                "receiverCost": "0.0",                "senderCost": "0.0",                "orderInventory": 2,                "orderRelationSku": 0,                "childId": null,                "productWeight": null,                "productNetWeight": null,                "productHeight": null,                "productLength": null,                "productWidth": null,                "shippingCostMethod": null,                "packageSpecies": null,                "packageNumber": null,                "needIssue": 0,                "needLogisticsDetails": 0,                "carrierName": null,                "carrierTaxNumber": null,                "carrierIe": null,                "carrierAddress": "",                "carrierCity": "",                "carrierProvince": "",                "logisticType": null,                "orderDiscount": "0.0",                "discountSeller": 0.0,                "discountPlatform": 0.0,                "totalDiscount": null,                "isSampleOrder": 0,                "basePriceTotal": 0.0,                "taxTotal": 0.0,                "estimatedRevenueDeduction": 0.0,                "productTotalPriceDou": 0.0,                "saleFeeTotalPriceDou": 0.0,                "receiverCostDou": 0.0,                "senderCostDou": 0.0,                "orderDiscountDou": 0.0        },        "version": "222.6.4",        "extraInfo": null} |
|---|

通过orderInvoice.orderInvoiceLogList字段来判断是否需要打开弹窗。
如果有的话"确认编辑配对"弹窗的展示，点击确定后，展示下方的"编辑配对商品"弹窗
如果没有开票记录的话，直接展示"添加商品"弹窗
弹窗内展示内容
1）弹窗内上方展示商品配对产品的名称，SKU以及数量（查询订单详情接口可以获取所有数据）
2）下方为仓库SKU信息：默认展示当前订单此产品配对的商品名称/SKU，商品数量，以及移除操作。（商品列表信息需要增加商品数量逻辑）
注意：其中商品数量默认展示新增的"商品数量"字段的值；商品数量=产品数量*商品sku配对的数量
商品数量字段右侧增加悬浮提示："商品数量=订单产品数量*商品配对数量；订单中此商品总计发货数量"
查询订单详情接口：（包含产品列表信息），搜接口下面有详细参数
https://us-test1.meiyunji.net/api/order/detail?id=1168231690624（需修改，后续有具体修改方案）
GET
id=1168231690624
查询仓库SKU中的商品列表信息（订单配对详情），搜接口下面有详细参数
https://us-test1.meiyunji.net/api/sku-order/detail（需修改，后续有具体修改方案）
POST

| SQL{        "orderId": "1168231286151",        "platform": "aliexpress"} |
|---|

点击"添加商品"按钮之后展示添加商品弹窗（与现有创建手工单中添加商品弹窗逻辑一致，取商品列表数据）
涉及到的接口：
https://us-test1.meiyunji.net/api/sku/search-sku
POST

| JSON{        "pageNum": 1,        "pageSize": 50,        "searchType": "1",        "searchValue": "",        "saleStatus": 0,        "targetCurrency": "CLP"} |
|---|

注意：如果选择的是组合商品，则按照商品sku的维度添加展示在修改配对弹窗列表中，例如选择的组合商品中包含2个商品sku，则选择此组合商品后，修改配对商品弹窗列表中新增2个商品sku（2条数据）
如搜索组合商品时返回结果为groupVOS中的数据，且两条数据应平铺

| JSON{        "code": 0,        "msg": "success",        "data": {                "total": 1,                "list": [{                        "id": 1168231456812,                        "idStr": "1168231456812",                        "puid": 17,                        "sku": "sky test product",                        "spuId": null,                        "catalogId": 0,                        "catalogName": null,                        "catalogParentId": null,                        "catalogParentName": null,                        "spu": null,                        "title": "sky product",                        "titleAlias": "",                        "brand": null,                        "description": null,                        "gtinCode": "SH40827",                        "barcode": null,                        "imgUrl": "https://image.upseller.com/sku_img/17/2025-12-05/f834a798768d4d799a3cbc03b44e40e3.jpg",                        "supplierLink": null,                        "videoUrl": null,                        "mappingStatus": true,                        "currency": "BRL",                        "isVariation": false,                        "variantsAttr": null,                        "referencePrice": null,                        "costPrice": 9020.0,                        "priceUnit": null,                        "targetReferencePrice": null,                        "targetCurrency": null,                        "commodityWeight": 46.0,                        "commodityLength": null,                        "commodityWidth": null,                        "commodityHeight": null,                        "taxNcm": null,                        "taxUnit": null,                        "taxOrigin": null,                        "taxClass": null,                        "taxCest": null,                        "taxGroupId": null,                        "salesmanId": null,                        "createId": 17,                        "releaseDate": "2025-12-04",                        "saleStatus": 0,                        "createTime": "2025-12-05T15:27:20.070+00:00",                        "updateTime": "2026-02-25T15:27:27.648+00:00",                        "relationVos": null,                        "warehouseVOS": null,                        "available": null,                        "onhand": null,                        "allocated": null,                        "printNum": null,                        "relationCount": null,                        "isGroup": 1,                        "isInvoice": 0,                        "groupVOS": [{                                        "id": 1168231456813,                                        "skuId": 1168231456812,                                        "sku": "sky test product",                                        "varSkuId": 1168231201965,                                        "varSku": "!@#$%^&*()_",                                        "varSkuSaleStatus": 0,                                        "num": 2,                                        "costPrice": null,                                        "idStr": "1168231456813",                                        "imgUrl": null,                                        "title": null,                                        "deleteFlag": null                                },                                {                                        "id": 1168231456814,                                        "skuId": 1168231456812,                                        "sku": "sky test product",                                        "varSkuId": 1168231215779,                                        "varSku": "- Azul-turquesa - 2XL",                                        "varSkuSaleStatus": 0,                                        "num": 3,                                        "costPrice": null,                                        "idStr": "1168231456814",                                        "imgUrl": null,                                        "title": null,                                        "deleteFlag": null                                }                        ],                        "shelfNumber": null,                        "skuNo": null,                        "skuAliasList": null,                        "avgCostPrice": null                }],                "pageNum": 1,                "pageSize": 50,                "size": 0,                "startRow": 0,                "endRow": 0,                "pages": 0,                "prePage": 0,                "nextPage": 0,                "isFirstPage": false,                "isLastPage": false,                "hasPreviousPage": false,                "hasNextPage": false,                "navigatePages": 0,                "navigatepageNums": null,                "navigateFirstPage": 0,                "navigateLastPage": 0        },        "version": "222.6.4",        "extraInfo": null} |
|---|

此接口需要改动，返回组合sku（groupVOS）时也需要返回imgUrl
新增接口保存当前"编辑配对商品"弹窗数据
https://us-test1.meiyunji.net/api/sku-order/edit-relation
POST

| JSON{        "orderItemId": "1168231351369",        "warehouseId": 1168231147879,        "orderId": "1168231335606",        "platform": "shopee",        "skuInfoList": [                {                        "skuId": "1168231201965",                        "count": "3"                },                {                        "skuId": "1168231201965",                        "count": "3"                }        ]} |
|---|


| JSON{        "code": 0,        "msg": null,        "data": null,        "version": "222.6.4",        "extraInfo": null} |
|---|

count如何解析为quantity和num

| SQL'quantity' int DEFAULT NULL COMMENT '数量 根据sku_type取值 ','num' int DEFAULT NULL COMMENT '组合/随机对应子sku数量快照  单品sku为1 ', |
|---|

以前的商品数量实际上是这两个值的乘法（quantity*num），现在只有num等于参数中的count，quantity直接是1。
注：现在可能会出现左侧产品数量是1，右侧商品数量大于1，也就是右侧商品数量大于左侧产品数量的情况。
本质就是将数据存入t_order_item_relation_snapshot。
虽然赠品不推送给平台，但是在同步的时候，赠品数据要过滤，避免同步时将赠品产品数据删除。
赠品需要同步给三方仓，赠品也需要管理库存和占用，所以保存在原表并在同步时进行过滤改动最小。
检查：面单、拣货单、发票打印sku。
安排、申请单号（和平台交互）不能提交平台赠品。****需再看
对于完全配对与否的判断方法，需要修改，不能单纯用size做比较。
发送配对变更信息到 Kafka
更新订单产品状态（对于赠品来说就算多品）
更新发票产品信息
对应方法需要重写
接口需要有以下校验
1、入口校验，
点击图片可查看完整电子表格
2、编辑时数量问题
编辑商品数量：可修改商品配对数量，最高不限制，限制不可低于1否则提示"商品数量不可为0"
3、保存时校验
至少选择1个商品；否则提示"请至少选择1个配对商品"
通过校验后展示订单详情页，并根据编辑配对商品弹窗中所选，按照弹窗中展示的商品sku，以及数量更新此订单中此产品对应商品的关系，按照子sku维度展示对应关系
注：可以理解为通过此种方式构造的数据永远不会为组合商品。
涉及到接口
https://us-test1.meiyunji.net/api/sku-order/detail
POST

| SQL{        "orderId": "1168231335606",        "platform": "shopee"} |
|---|

查询

| SQLSELECT *FROM upseller_80.t_order_item_relation_snapshot_e0_e1WHERE puid = 16038AND order_id = 1102122968691686; |
|---|

改动点：
返回结果中要包含商品数量，需要增加商品数量返回逻辑值（现有功能是否满足）

| SQL(int) Optional.ofNullable(orderItemRelationSnapshot.getNum()).orElse(0) * Optional.ofNullable(orderItemRelationSnapshot.getQuantity()).orElse(0) |
|---|

返回格式保持不变，依旧以orderItemId进行关联左侧产品列表，可能会出现多条orderItemId相同的数据，此时为左侧一个产品对应右侧多个商品。

| JSON原始一对一场景{        "code": 0,        "msg": "success",        "data": [{                        "orderItemId": "1168231351369",                        "idStr": "1168231201965",                        "puid": 17,                        "sku": "!@#$%^&*()_",                        "title": "1111",                        "gtinCode": "SH24723",                        "barcode": null,                        "imgUrl": "https://image.upseller.com/sku_img/17/2025-10-10/9d36893532504430854363883f03318d.jpg",                        "variantsAttr": null,                        "available": 6093,                        "occupyNum": 2,                        "isGroup": 0,                        "deleteFlag": null,                        "groupVOS": null                },                {                        "orderItemId": "1168231351370",                        "idStr": "1168231377112",                        "puid": 17,                        "sku": "20869202871",                        "title": "Quebra Cebe?a Puzzle 1000 pe?as Entardecer Europeu - GROW",                        "gtinCode": "SH37178",                        "barcode": null,                        "imgUrl": "https://image.upseller.com/sku_img/17/2025-08-07/75fdfdc93e114cd9a007991a2ac09463.jpg",                        "variantsAttr": null,                        "available": 12,                        "occupyNum": 3,                        "isGroup": 0,                        "deleteFlag": null,                        "groupVOS": null                }        ],        "version": "222.6.4",        "extraInfo": null}现在一对多场景{    "code": 0,    "msg": "success",    "data": [        {            "orderItemId": "1168231779679",            "idStr": "1168231203544",            "puid": 17,            "sku": "-78",            "title": "-78",            "gtinCode": "SH24770",            "barcode": null,            "imgUrl": "https://image.upseller.com/sku_img/17/2025-06-05/6d08f7b332de4dcc931719dafffe8fe5.jpg",            "variantsAttr": null,            "available": null,            "occupyNum": 0,            "isGroup": 0,            "deleteFlag": null,            "groupVOS": null        },        {            "orderItemId": "1168231779679",            "idStr": "1168231435060",            "puid": 17,            "sku": "-Agua-38-Geometrica-value1",            "title": "Test 3 For Check 38 Geométrica Agua Value1",            "gtinCode": "SH39965",            "barcode": null,            "imgUrl": "https://image.upseller.com/sku_img/17/2025-12-05/e265062339c645ecb86c6669daf31a22.jpg",            "variantsAttr": null,            "available": null,            "occupyNum": 0,            "isGroup": 0,            "deleteFlag": null,            "groupVOS": null        },        {            "orderItemId": "1168231779679",            "idStr": "1168231435085",            "puid": 17,            "sku": "-Agua-38-Lisa-value1",            "title": "Test 3 For Check Lisa Agua 38 Value1",            "gtinCode": "SH39972",            "barcode": null,            "imgUrl": "https://image.upseller.com/sku_img/17/2025-08-25/49f1611113d8419c80ee55efd1b9abee.jpg",            "variantsAttr": null,            "available": null,            "occupyNum": 0,            "isGroup": 0,            "deleteFlag": null,            "groupVOS": null        }    ],    "version": "222.6.4",    "extraInfo": null} |
|---|

在有点击"编辑"按钮展示"编辑配对商品"弹窗的情况下，在订单详情页面增加"追加赠品"按钮
点击后直接弹出添加商品弹窗，内容如下：（与创建手工单中添加商品内容一致），展示所有商品列表的数据，点击添加后，将选择的所有商品sku展示在"确定赠送商品"弹窗的商品列表中
涉及到接口：（上面有过阐述，复用），赠品的组合不拆分。
https://us-test1.meiyunji.net/api/sku/search-sku
POST

| JSON{        "pageNum": 1,        "pageSize": 50,        "searchType": "1",        "searchValue": "",        "saleStatus": 0,        "targetCurrency": "CLP"} |
|---|

确定赠送商品弹窗如下
新增接口保存当前"追加赠送商品"弹窗数据，前端关注数量较多后的滚动条。
https://us-test1.meiyunji.net/api/sku-order/add-giveaway-relation
POST

| JSON[    {            "warehouseId": 1168231147879,            "orderId": "1168231335606",            "platform": "shopee",            "skuInfoList":             [                    {                            "skuId": "1168231201965",                            "count": "3",                            "isInvoice": true                    },                    {                            "skuId": "1168231201965",                            "count": "3",                            "isInvoice": true                    }            ]    }] |
|---|


| JSON{        "code": 0,        "msg": null,        "data": null,        "version": "222.6.4",        "extraInfo": null} |
|---|

此时需要增加快照表对应的赠送商品记录，也需要增加产品表对应的赠送商品记录，对于这种赠送商品而言，左侧和右侧数据一致（数据一致是指，对应的skuId一致，对应的count一致，对于t_order_item，非组合时是保存数量到productCount，对于t_order_item_relation_snapshot，保存数量到num，quantity直接是1。组合时num，quantity重算。）。
注：本质就是将数据存入t_order_item_relation_snapshot，t_order_item，还需要将赠品标记打在t_order表中。
需关注：consumer.topics.t_order_item_relation_topic，更新当前订单的warehouse_sku
按照创建时间排序理论上不影响，赠品创建时间应该在产品后面，需关注是否可能有跟换产品的逻辑。 如要避免意外这里需要过滤赠品标签对应数据。
接口需要有以下校验
1、入口校验，（同"编辑配对商品"） 
点击图片可查看完整电子表格
2、编辑时数量问题
编辑商品数量：可修改商品配对数量，最高不限制，限制不可低于1否则提示"商品数量不可少于1"
3、保存时校验
至少选择1个商品；否则提示"请至少选择1个赠送商品"
搁置时直接保存关系，占用由还原操作来控制。其他情况需要先占用后保存。
通过保存校验后，在订单详情中已有产品的下方增加根据所选赠品商品增加对应数量的产品以及商品：
例如：确定赠送商品弹窗中选择了2个商品sku，则保存成功后，在订单详情中增加2个产品以及配对商品（增加2条数据）；如果选择了一个组合商品，则订单详情中增加1个产品以及对应的组合商品（增加1条数据）
产品内容：产品名称与商品名称一致，产品SKU与商品SKU一致，产品价格，税务信息（与手工订单创建产品逻辑一致）
产品增加"赠品"图标展示：鼠标移入赠品图标，悬浮窗展示赠品，赠品添加时间，需要0元开票/无需开票（只有巴西的展示）
配对商品增加"删除"操作，仅允许删除赠品，删除后同步删除产品与赠品（删除1条数据）；
新增接口删除"订单详情赠品"数据
https://us-test1.meiyunji.net/api/sku-order/delete-giveaway
POST

| SQL{        "orderItemId": "1168231351369"} |
|---|


| JSON{        "code": 0,        "msg": null,        "data": null,        "version": "222.6.4",        "extraInfo": null} |
|---|

注意：只有赠品商品可以删除，同时赠品商品不展示编辑操作
通过orderItemId来删除t_order_item_relation_snapshot，t_order_item中的对应数据。

| SQL对应表t_order_item增加字段is_giveaway    分库：是    分表：是    执行SQL: ALTER TABLE t_order_item ADD COLUMN is_giveaway tinyint(1) default 0 COMMENT '是否赠品 1-是 0-否' after variation_sku;ALTER TABLE t_order_itemADD COLUMN is_invoice tinyint(1) default 0 COMMENT '是否开票 1-是 0-否' after is_giveaway;对应表t_order_item增加字段is_edit    分库：是    分表：是    执行SQL: ALTER TABLE t_order_itemADD COLUMN is_edit tinyint(1) default 0 COMMENT '是否编辑 1-是 0-否' after is_invoice;----------------------------------------------------------------------------------------ALTER TABLE t_order_item DROP COLUMN is_giveaway;ALTER TABLE t_order_item DROP COLUMN is_invoice;ALTER TABLE t_order_item DROP COLUMN is_edit; |
|---|


| SQL对应表t_order_item_relation_snapshot增加字段is_giveaway    分库：是    分表：是    执行SQL: ALTER TABLE t_order_item_relation_snapshotADD COLUMN is_giveaway tinyint(1) default 0 COMMENT '是否赠品 1-是 0-否' after sku_type;对应表t_order_item_relation_snapshot增加字段is_edit_forbidden    分库：是    分表：是    执行SQL: ALTER TABLE t_order_item_relation_snapshotADD COLUMN is_edit_forbidden tinyint(1) default 0 COMMENT '是否编辑禁用 1-是 0-否' after is_giveaway;----------------------------------------------------------------------------------------ALTER TABLE t_order_item_relation_snapshot DROP COLUMN is_giveaway; |
|---|

注：删除时还需要检查当前订单下的所有订单产品全部已经删除，如果全部删除还需要给订单表打上不包含赠品的标识。
赠品后置逻辑：
订单中赠品的产品价格按0处理，不影响订单总金额，也不会同步给平台，部分平台安排发货的时候不同步赠品给平台（如何做到不同步给平台，如何做到按0处理）
赠品开票逻辑
当添加赠品的账号注册地为巴西时：
展示"是否开票"字段——打开开关则为开票；关闭开关则对应的商品不开票（默认关闭开关）；
如果选择开票，则对应商品的开票金额为0
如果选择不开票，则对应的商品不展示发票的商品信息中
提示语：选择赠品商品在此订单中是否开票，选择开票则开票金额为0
打印DANFE的信息也与是否开票选择一致
如果不是巴西或者是巴西但是不开票的数据在配对关系中需要将配对关系移除。
赠品都可以加，不区分站点。
但是只有巴西站点并且勾选开票的才有开票，也就是此时itemList中才能允许被查询出来。
所有赠品在orderItemList中的价格都将被写为0（price、price_usd）。

| SQL  price double DEFAULT '0' COMMENT '产品单价',  price_usd double DEFAULT '0' COMMENT '美金单价', |
|---|

订单列表筛选和导出添加"是否赠品"字段
订单筛选（近期订单，历史订单，订单处理，其他中的所有页面）添加"包含赠品"筛选
单选，枚举值为：全部（默认），是，否
是：订单中包含赠品商品
否：订单中不包含赠品商品
涉及接口：
https://us-test1.meiyunji.net/api/order/index
POST
timeType=0&searchType=0&searchValue=&sortName=1&sortValue=1&orderState=allocate&isVoided=0&bufferingStateList=1&allocateStatus=pending_review&pageNum=1&pageSize=300&isGiveaway=0
勾选全部（默认）isGiveaway不传值
isGiveaway 0 否
isGiveaway 1 是

| JSON{        "code": 0,        "msg": "success",        "data": {                "total": 1,                "list": [{                        "idStr": "1168231690624",                        "shopId": 3388990697,                        "shopName": null,                        "site": null,                        "orderNumber": "UPH217396",                        "orderId": "250903GYM9QDXK",                        "extendedId": null,                        "orderAmount": "203.45",                        "orderUnit": "BRL",                        "platform": "shopee",                        "buyerName": "A******s",                        "buyerAccount": "ana.paula1985",                        "buyerCountry": "BR",                        "buyerSelectProvider": "Shopee Xpress",                        "platformMultiWarehouse": null,                        "orderCreateTime": "2025-09-03 04:28:43",                        "orderPayTime": null,                        "orderTimeoutTime": null,                        "orderTimeoutTimeStr": null,                        "orderState": "allocate",                        "pickupStatus": null,                        "forbiddenState": 0,                        "providerName": "Shopee Xpress",                        "authId": 1168231104551,                        "authIdStr": "1168231104551",                        "trackingNumber": null,                        "hasDelivery": 0,                        "deliveryType": 2,                        "arrangeStatus": null,                        "invoiceStatus": null,                        "invoiceTime": null,                        "invoiceOurKey": null,                        "uploadInvoiceTime": null,                        "toShipTime": null,                        "arrangingTime": null,                        "processTime": null,                        "labelStatus": null,                        "labelPrintTime": null,                        "isPrintLabel": 0,                        "isPrintPickList": 0,                        "pickListPrintTime": null,                        "toPickupTime": null,                        "pickupTime": null,                        "shippedTime": null,                        "voidedTime": null,                        "isVoided": 0,                        "isInvoice": 0,                        "isOurInvoice": 0,                        "issuedTime": null,                        "invoiceIssuingTime": null,                        "isCod": 0,                        "haveChild": 0,                        "commentContent": "",                        "msgContent": "",                        "commentContentTime": null,                        "orderComment": null,                        "invoiceComment": null,                        "orderCommentTime": null,                        "hasCache": 0,                        "preOrder": 0,                        "preDays": null,                        "errorMsg": null,                        "orderItemList": [{                                        "id": 1168231747697,                                        "idStr": "1168231747697",                                        "orderId": 1168231690624,                                        "productId": "19899244628",                                        "productName": "Kit 12 Pares de Meia Lisa Para Bebê (Recém Nascido) - Sortidas - 0 a 10 meses",                                        "productSku": "20026333037",                                        "productImg": "https://cf.shopee.com.br/file/sg-11134201-7rd60-lu8lct9j6a6930_tn",                                        "variationId": "129828225335",                                        "variationSku": "20026333037-Feminino",                                        "price": "46.99",                                        "currency": "BRL",                                        "productCount": 1,                                        "productAttr": "Feminino",                                        "warehouseSku": null,                                        "warehouseVariantsAttr": null,                                        "warehouseSkuImgUrl": null,                                        "productUrl": "https://shopee.com.br/product/1045804093/19899244628/",                                        "isCancel": 0,                                        "cancelReason": null,                                        "isChange": 0,                                        "createTime": "2025-09-03T18:27:38.507+00:00"                                },                                {                                        "id": 1168231747698,                                        "idStr": "1168231747698",                                        "orderId": 1168231690624,                                        "productId": "20799243180",                                        "productName": "Kit higiene do coto UMBILICAL do Bebê",                                        "productSku": "22596696032",                                        "productImg": "https://cf.shopee.com.br/file/sg-11134201-7rd6s-lu0xpl332all46_tn",                                        "variationId": "0",                                        "variationSku": "",                                        "price": "15.99",                                        "currency": "BRL",                                        "productCount": 1,                                        "productAttr": "",                                        "warehouseSku": null,                                        "warehouseVariantsAttr": null,                                        "warehouseSkuImgUrl": null,                                        "productUrl": "https://shopee.com.br/product/1045804093/20799243180/",                                        "isCancel": 0,                                        "cancelReason": null,                                        "isChange": 0,                                        "createTime": "2025-09-03T18:27:38.531+00:00"                                }                        ],                        "ref": 239088,                        "blacklist": null,                        "cloudBlacklist": null,                        "isCombine": 0,                        "warningMsg": null,                        "sortingCode": null,                        "speedTime": null,                        "isBuffer": 0,                        "bufferTime": null,                        "orderStatePlatform": "UNPAID",                        "afterSaleStatus": null,                        "tplPushStatus": 2,                        "tplStatus": null,                        "warehouseType": 1,                        "shipmentId": null,                        "isSplit": 0,                        "sampleOrderFlag": 0,                        "pendingOrder": 0,                        "logisticsType": 0,                        "warehouseIdStr": "1168231350126",                        "fulfillmentStatus": null,                        "fulfillmentCompleteTime": null,                        "fulfillByPlatform": 0,                        "inventorySettingStatus": 2,                        "allocateLogistics": 0,                        "isForbidden": 0,                        "isRisk": 0,                        "isCb": null,                        "sourceName": null,                        "backOrderFlag": 0,                        "backOrderTime": null,                        "urgentType": null,                        "shippingType": null                }],                "pageNum": 1,                "pageSize": 300,                "size": 0,                "startRow": 0,                "endRow": 0,                "pages": 0,                "prePage": 0,                "nextPage": 0,                "isFirstPage": true,                "isLastPage": true,                "hasPreviousPage": false,                "hasNextPage": false,                "navigatePages": 8,                "navigatepageNums": [],                "navigateFirstPage": 0,                "navigateLastPage": 0        },        "version": "222.6.4",        "extraInfo": null} |
|---|

在将赠品数据写入t_order_item_relation_snapshot，t_order_item，还需要将赠品标记打在t_order表中。

| SQL对应表t_order增加字段is_giveaway    分库：是    分表：是    执行SQL: ALTER TABLE t_orderADD COLUMN is_giveaway tinyint(1) default 0 COMMENT '是否赠品 1-是 0-否' after warning_msg;对应表t_order增加字段is_edit    分库：是    分表：是    执行SQL: ALTER TABLE t_orderADD COLUMN is_edit tinyint(1) default 0 COMMENT '是否编辑 1-是 0-否' after is_giveaway; |
|---|

导出计数接口增加筛选是否赠品标识，已全部完成

| SQL代码块左侧数量 不涉及改动https://us-test1.meiyunji.net/api/order/all-state-count待打单https://us-test1.meiyunji.net/api/order/process-state-counthttps://us-test1.meiyunji.net/api/order/process-state-countPOST{    "code": 0,    "msg": "success",    "data": {        "creatingLabel": 40,        "labelPrintable": 138,        "labelFailed": 0,        "shipping": 0,        "shipFail": 13,        "pushing": 0,        "pushed": 0,        "pushFail": 0,        "withdrawn": 0,        "withdrawing": 0,        "withdrawnFail": 0    },    "version": "222.6.4",    "extraInfo": null}        待揽收数量https://us-test1.meiyunji.net/api/order/pickup-state-countPOST{    "code": 0,    "msg": "success",    "data": {        "toPickup": 1736,        "pickupFailed": 2,        "pickupException": 22,        "uploading": 1,        "uploadFail": 0    },    "version": "222.6.4",    "extraInfo": null}待发货数量https://us-test1.meiyunji.net/api/order/ship-state-countPOST{    "code": 0,    "msg": "success",    "data": {        "toArrange": 171,        "arranging": 135,        "arrangeFail": 133,        "gettingTrack": 281,        "getTrackFail": 154    },    "version": "222.6.4",    "extraInfo": null}待开票数量https://us-test1.meiyunji.net/api/order/invoice-state-countPOST{    "code": 0,    "msg": "success",    "data": {        "toIssue": 6711,        "issuing": 29,        "issueFailed": 2192,        "uploadFailed": 67,        "issued": 6    },    "version": "222.6.4",    "extraInfo": null}待分配数量https://us-test1.meiyunji.net/api/order/allocate-state-count?timeType=0&searchType=0&sortName=&sortValue=&orderState=allocate&isVoided=0&allocateStatus=pending_review&pageNum=1&pageSize=50GET{    "code": 0,    "msg": "success",    "data": {        "unPair": 130,        "outStock": 1663,        "inStock": 520,        "pendingReview": 0,        "logisticsAllocate": 34    },    "version": "222.6.4",    "extraInfo": null} |
|---|

订单导出在仓库sku模块增加"是否赠品"字段
是：通过追加赠品操作添加的商品
否：其他情况均为否
涉及接口：
信息配置导出：
https://us-test1.meiyunji.net/api/order-export/excel
POST
请求参数中heads中增加"是否赠品"字段（前端控制国际化），默认只要勾选了仓库SKU就勾选"是否赠品"字段。勾选后warehouseSku值为1。

| JSON{    "code": 0,    "msg": "success",    "data": "ORDER_EXPORT:ORDER_EXPORT:1465:17",    "version": "222.6.4",    "extraInfo": null} |
|---|

快照表查询出是否赠品的标识位，并进行赋值，然后导出。（是否赠品标志位本身在导出的时候是导出在仓库sku模块）
https://us-test1.meiyunji.net/api/order-export/dynamic-excel
POST

| JSON{    "templateId": "0",    "heads": [        {            "name": "平台订单号",            "field": "orderId"        },        {            "name": "订单号",            "field": "orderNumber"        },        {            "name": "平台",            "field": "platform"        },        {            "name": "UpSeller 店铺名称",            "field": "shopName"        },        {            "name": "仓库SKU",            "field": "sku"        },        {            "name": "配对数量",            "field": "pairCount"        },        {            "name": "商品数量",            "field": "productCountWarehouse"        },        {            "name": "商品标题",            "field": "title"        },        {            "name": "平均成本",            "field": "averageCost"        },        {            "name": "采购成本",            "field": "purchaseCost"        },        {            "name": "仓库",            "field": "warehouseName"        },        {            "name": "是否赠品",            "field": "isGiveaway"        }    ],    "idList": [],    "language": "zh-CN",    "translationKey": "{\"mercado\":\"Mercado Libre\",\"shopee\":\"Shopee\",\"amazon\":\"Amazon\",\"shein\":\"Shein\",\"tiktok\":\"TikTok Shop\",\"shopify\":\"Shopify\",\"nuvemshop\":\"Nuvemshop\",\"temu\":\"Temu\",\"falabella\":\"Falabella\",\"aliexpress\":\"AliExpress\",\"magalu\":\"Magalu\",\"kwai\":\"Kwai\",\"skyhub\":\"Americanas\",\"physical\":\"手工店铺\"}",    "type": 1,    "sourceType": 1,    "firstPage": 1,    "endPage": 1,    "pageSize": 300} |
|---|


| JSON{    "code": 0,    "msg": "success",    "data": "ORDER_EXPORT:ORDER_EXPORT:1465:17",    "version": "222.6.4",    "extraInfo": null} |
|---|

涉及接口：轮询结果，不涉及修改
https://us-test1.meiyunji.net/api/check-process?uuid=ORDER_EXPORT:ORDER_EXPORT:2651:16038
GET

| JSON{    "code": 0,    "msg": "success",    "data": {        "processMsg": {            "code": 0,            "msg": "Select List Start",            "data": null,            "num": 0,            "successNum": 0,            "totalNum": 1,            "createDate": "2026-03-12T05:48:29.452+00:00"        }    },    "version": "222.6.4",    "extraInfo": null} |
|---|

扫描发货增加赠品标识
涉及接口
https://us-test1.meiyunji.net/api/order/scan
POST

| JSON{    "code": 0,    "msg": "success",    "data": {        "idStr": "1168231202328",        "shopId": null,        "shopName": null,        "site": null,        "orderNumber": "UPH063923",        "orderId": "149391V2Y6E59M",        "extendedId": null,        "orderAmount": 60.42,        "orderUnit": null,        "platform": null,        "buyerName": null,        "buyerAccount": null,        "buyerCountry": null,        "buyerSelectProvider": null,        "orderCreateTime": null,        "orderPayTime": null,        "orderTimeoutTime": 0,        "orderTimeoutTimeStr": null,        "orderState": null,        "pickupStatus": null,        "forbiddenState": 0,        "providerName": "Shopee Xpress",        "authId": null,        "authIdStr": null,        "trackingNumber": "BR90236936188224J",        "hasDelivery": 0,        "deliveryType": 0,        "arrangeStatus": null,        "invoiceStatus": null,        "invoiceTime": null,        "invoiceOurKey": null,        "uploadInvoiceTime": null,        "toShipTime": null,        "arrangingTime": null,        "processTime": null,        "labelStatus": null,        "labelPrintTime": null,        "isPrintLabel": 0,        "isPrintPickList": 0,        "pickListPrintTime": null,        "toPickupTime": "2026-03-19 11:37",        "pickupTime": null,        "shippedTime": null,        "voidedTime": null,        "isVoided": 0,        "isInvoice": 0,        "isOurInvoice": 0,        "issuedTime": null,        "invoiceIssuingTime": null,        "isCod": 0,        "haveChild": 0,        "commentContent": "test",        "msgContent": "hello",        "commentContentTime": null,        "orderComment": null,        "invoiceComment": null,        "orderCommentTime": null,        "hasCache": null,        "preOrder": 0,        "preDays": null,        "errorMsg": null,        "orderItemList": [            {                "id": 1168231227416,                "idStr": "1168231227416",                "orderId": 1168231202328,                "productId": "20869202871",                "productName": "Quebra Cebe?a Puzzle 1000 pe?as Entardecer Europeu - GROW",                "productSku": "",                "productImg": "https://cf.shopee.com.br/file/br-11134201-22120-rczs8w1rbalv05_tn",                "variationId": "0",                "variationSku": "",                "price": 60.0,                "currency": "BRL",                "productCount": 1,                "productAttr": "",                "warehouseSku": null,                "warehouseVariantsAttr": null,                "warehouseSkuImgUrl": null,                "productUrl": "https://shopee.cl/product/222402/20869202871/",                "isCancel": 0,                "cancelReason": null,                "isChange": 0,                "createTime": "2023-07-31T14:52:39.977+00:00"            }        ],        "ref": null,        "blacklist": null,        "cloudBlacklist": null,        "isCombine": null,        "warningMsg": null,        "sortingCode": null,        "speedTime": null,        "isBuffer": null,        "bufferTime": null,        "orderStatePlatform": null,        "afterSaleStatus": null,        "tplPushStatus": null,        "tplStatus": null,        "warehouseType": null,        "shipmentId": null,        "isSplit": null,        "sampleOrderFlag": null,        "pendingOrder": null,        "logisticsType": null,        "warehouseIdStr": null,        "fulfillmentStatus": null,        "fulfillmentCompleteTime": null,        "fulfillByPlatform": null,        "inventorySettingStatus": null,        "allocateLogistics": null,        "isForbidden": null,        "isRisk": null,        "isCb": null,        "backOrderFlag": null,        "backOrderTime": null,        "urgentType": null,        "shippingType": null,        "isGiveaway": 0    },    "version": "222.6.4",    "extraInfo": null} |
|---|

返回结果类似订单查询，加上赠品标识。
扫描验货增加赠品标识
涉及接口：
https://us-test1.meiyunji.net/api/order/get-scan-validate-order?code=UPH217218&isPrint=1
GET

| JSON{    "code": 0,    "msg": "success",    "data": {        "idStr": "1168231202331",        "orderNumber": "UPH063925",        "orderId": "153141V2Y6E59M",        "invoiceKey": "22222222222222",        "isPrintLabel": 0,        "providerName": "Shopee Xpress",        "trackingNumber": "BR14905606670294J",        "commentContent": "test",        "msgContent": "hello",        "orderComment": null,        "orderItemList": [            {                "id": 1168231227425,                "idStr": null,                "productName": "Quebra Cebe?a Puzzle 1000 pe?as Entardecer Europeu - GROW",                "productImg": "https://cf.shopee.com.br/file/br-11134201-22120-rczs8w1rbalv05_tn",                "productCount": 1,                "productAttr": "",                "productUrl": "https://shopee.cl/product/222402/20869202871/",                "isCancel": 0,                "isChange": 0,                "sku": "20869202871",                "isWareHouseSku": 0,                "barcode": null,                "gtinCode": null,                "skuAliasList": null            }        ],        "isGiveaway": 0    },    "version": "222.6.4",    "extraInfo": null} |
|---|

返回结果类似订单查询，加上赠品标识。
APP的扫描发货和扫描查单增加赠品标识
涉及接口：
扫描查单
https://us-test1.meiyunji.net/api/mobile/sku-order/detail
POST
返回结果类似订单查询，加上赠品标识。
扫描发货
https://us-test1.meiyunji.net/api/order/scan
POST
返回结果类似订单查询，加上赠品标识。
日志处理：
在接口
https://us-test1.meiyunji.net/api/sku-order/edit-relation
https://us-test1.meiyunji.net/api/sku-order/add-giveaway-relation
https://us-test1.meiyunji.net/api/sku-order/delete-giveaway
中加上日志记录
点击图片可查看完整电子表格
注：需注意批量操作，尽可能降低耗时。当前三个操作中追加订单轨迹。
参考
【数据】产品销量和变种销量统计时，排除赠品产品
select * from t_order_item where is_giveaway = 0
【财务】订单利润商品信息页，需要标识赠品商品
1.3 名词解释
<介绍技术方案中的术语、专业名词、缩略词>
二、设计目标
<阐述技术方案实施的目标、价值、意义，尽量量化>
针对买家下单后的卖家这边由于库存缺货或者活动等其他特殊情况导致的产品对应的配对商品的临时变更，且变更商品并未在商品列表中创建的情况；以及订单维度补充赠送商品的情况；输出以下方案用于满足用户诉求，提升临时变更情况的操作效率，补充订单增加赠品的操作场景。
三、总体设计
3.1 架构设计
<通过架构图描述涉及模块、系统边界、系统分层>
3.2 服务流程交互
<描述业务流程、用户场景（正向场景、逆向场景、异常场景等），包括服务流程图、用例图等等；说明技术方案的依赖和影响，比如前端与服务端、业务上下游等等>
3.3 扩展性设计
<业务流程和业务能力抽象，针对多场景、多渠道等变化的适应性设计，比如设计模式、流程编排、规则引擎/规范配置、松耦合等等>
3.4 接口设计
<http接口定义、入参/出参、错误码、容量qps/预估qps，粘贴Yapi链接>1. XX服务   1.1 功能描述   1.2 接口定义2. XX服务   2.1 功能描述   2.2 接口定义
3.5 Kafka设计
<包括所属服务、topic、group、topic、实体，说明使用原因>
3.6 Mysql设计
<Mysql存储层的设计，包括ER图、表结构，说明原因>
3.7 数据清洗
<历史数据清洗的内容、规则，说明使用原因>
历史数据不涉及赠品，不做清洗。
3.8 Redis设计
<Redis等存储层的设计，包括使用的集群、key定义、数据类型、过期时间，说明使用原因>
四、预期风险
<描述技术方案的风险点及预案，如果没有可以忽略>
五、部署方案
5.1 上线方案
<补充上线方案链接，上线方案>
发版时需要发发票服务
5.2 降级方案
<说明上线后出现问题或者故障的回滚方案，比如回滚代码、关闭开关等等>
5.3 灰度方案
<说明上线的灰度方案，比如平台、用户等等>
PS：适用范围，A、S级需求必须有，B+灵活把控