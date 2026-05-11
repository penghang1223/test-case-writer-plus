### 普通（订单 批量 - 申请单号）

视图

![SZ9SdB7KsoqC.png](images/SZ9SdB7KsoqC.png)

数据

![TX2YdkJnwowo.png](images/TX2YdkJnwowo.png)

### 有翻译 （Shopee 批量 - 改价格）

![FCPPdRqAKoA2.png](images/FCPPdRqAKoA2.png)

![V2l6dYjvAogp.png](images/V2l6dYjvAogp.png)

### 店铺维度（采集 批量 - 认领到店铺）

视图

![ZxM6dWwZzoL7.png](images/ZxM6dWwZzoL7.png)

数据

![JZH6dzMsgog9.png](images/JZH6dzMsgog9.png)

### Shopee 批量发布失败产品重复？

视图

![LMfwdtwRvoCY.png](images/LMfwdtwRvoCY.png)

数据

![Nj7zd9sMzocV.png](images/Nj7zd9sMzocV.png)

### 进度条类型

1. 没信息，单统计，只输出统计数值
1. 有信息（成功，重复，失败）
1. 信息（UpSeller（根据key翻译），平台）
1. 有跳转（店铺，产品）
1. 有data翻译（xxxLangKey）
1. 统计店铺信息
1. 2
1. 
### 使用注意

1. data
1. 字段名称尽量对应原数据
1. 数值字段输出字符串
1. 翻译字段：xxxLangKey，errLangKey
1. 店铺字段：id > shopId | shopId（店铺id）, shopName（店铺名称）
1. 产品字段：
1. 订单字段：orderId（平台）, orderNumber（UpSeller）
1. 平台字段：platform
1. 其它字段：num (计算进度)，name，helpUrl
1. msg
1. 翻译key
1. 平台报错信息
1. 使用msg判断处理逻辑（显示跳转链接：店铺，产品 ...）
1. code
 1. 

1. 
### 前端注意

