# 一、需求背景

Tiktok 支持本土自发货，已影响MX 2个用户  BR 200个用户，1800+订单；同时自10月22号商家，样品单和福袋订单默认3pl发货，需提高优先级

# 二、需求概述

1、本土/跨境店铺同步订单支持区分TK发货，卖家自发货模式

2、三方物流&三方仓物流 与 平台物流映射；

3、支持自发货模式订单处理

4、跑数据存储一份Tiktok 3PL 物流方式id

# 三、需求描述

### 3.1 平台3pl业务流程（Seller Shipping）

![Fsk6dvcD0ovM.png](images/Fsk6dvcD0ovM.png)

![AaTbdkGxzo80.png](images/AaTbdkGxzo80.png)

![SDZUdh4PQoLY.png](images/SDZUdh4PQoLY.png)

![H7BCdDtQbo0C.png](images/H7BCdDtQbo0C.png)

3pl : 指由卖家自发货，tk只能选择tk支持物流方式，且由平台获取到物流轨迹，才将订单状态变更为【In Transit】

与当前自发货逻辑保持一致

https://partner.tiktokshop.com/docv2/page/fulfillment-api-overview

### 3.2  订单同步

1、新订单同步，判断shipping_type = SELLER 即3PL模式，logistics_type = 0, auth_id = 0; 物流名称= other logistics;  判断 shipping_type ≠ SELLER 即4PL模式（平台线上物流）；

3.3 3PL 订单上传发票跳过（原因平台不支持上传的，会上传失败）

### 3.3  第三方物流/三方仓物流映射

TK平台物流，BR/MX 各站点按历史订单维度跑数据，下拉时根据三方物流&三方仓站点显示对应的TK平台物流

注意：需提前验证物流方式id 不同 用户是否共用；

![P3IZdck9GoNo.png](images/P3IZdck9GoNo.png)

![Zke0dbXfkoKr.png](images/Zke0dbXfkoKr.png)

### 3.3  安排发货（三方物流/三方仓物流-不区分物流）- 与当前交互一致

单个安排：

![P6v5dEXAjo8O.png](images/P6v5dEXAjo8O.png)

批量安排：

![OGL2dxUDcoU6.png](images/OGL2dxUDcoU6.png)

### 3.3  安排发货（上传单号）- 与当前交互一致

1、单个安排必填项：物流方式，下拉按店铺站点取对应平台物流表；点击【同步】icon，按订单维度调用接口/logistics/202309/delivery_options/{delivery_option_id}/shipping_providers；有新增物流需插入平台公共物流表（平台维度获取待确认）

![Dp2ldm4nxoIW.png](images/Dp2ldm4nxoIW.png)

2、批量安排：确认【安排发货】，移入【安排中】，验证必填参数物流方式 和 运单号，若不通过则报错“Missing required field: {fieldNameLangKey}”

![VxFxd64X1oNx.png](images/VxFxd64X1oNx.png)

### 3.4  上传单号中（三方物流/三方仓物流） - 发货

1、自营仓/三方仓发货

- 订单移入【上传单号中】，判断三方物流/三方仓物流是否有映射平台物流，若没有，则报错Error: {[orderNumber]} Set logistics mapping for Tiktok Shop Seller shipping
- 若有映射关系，请求接口Ship Package 接口，若成功移入【待揽收】；若失败，订单移入【上传失败】，报错Error: [Tiktok] + 接口报错；

3.5 跑数据

# 四、参考资料

| 接口 | 说明 | /logistics/202309/delivery_options/{delivery_option_id}/shipping_providershttps://open.shopee.com/documents/v2/v2.order.search_package_list?module=94&type=1 | 获取物流方式 | /fulfillment/202309/packages/shiphttps://partner.tiktokshop.com/docv2/page/batch-ship-packages-202309 | Ship Package 批量发货接口 |
接口

说明

/logistics/202309/delivery_options/{delivery_option_id}/shipping_providers

https://open.shopee.com/documents/v2/v2.order.search_package_list?module=94&type=1

获取物流方式

/fulfillment/202309/packages/ship

https://partner.tiktokshop.com/docv2/page/batch-ship-packages-202309

Ship Package 批量发货接口

