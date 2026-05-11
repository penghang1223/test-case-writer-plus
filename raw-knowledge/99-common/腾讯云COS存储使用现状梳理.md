# 1 背景

为规范upseller多媒体文件存储为后续商业化收费做准备，现阶段需要整理cos现有存储桶以及存储桶的用户文件路径做一个梳理

# 2 现有存储桶

![Z0pHdVo8Zo7N.png](images/Z0pHdVo8Zo7N.png)

有效期配置 us-cache-1304520515

![B0UadSl5Sow5.png](images/B0UadSl5Sow5.png)

# 3 公共组

## 3.1 数据&客服模块

导出类 

存储桶：us-cache-1304520515

美客多评论导出: /mercado_export/{yyyy-MM-dd}/{puid}/Question_Export_{fileName}.xlsx

美客多纠纷导出: /shopee_export/{yyyy-MM-dd}/{puid}/Export_Mercado_Claims_{fileName}.xlsx

客户导出: /mercado_export/{yyyy-MM-dd}/{puid}/Customer_list_{fileName}.xlsx

销售业绩导出: /mercado_export/{yyyy-MM-dd}/{puid}/Sales_Performance_{fileName}.xlsx

产品销量导出: /mercado_export/{yyyy-MM-dd}/{puid}/Sales_by_Product_{fileName}.xlsx

变种销量导出:  /mercado_export/{yyyy-MM-dd}/{puid}/Sales_by_Variant_{fileName}.xlsx

客户分布导出: /mercado_export/{yyyy-MM-dd}/{puid}/Sales_per_States_{fileName}.xlsx

按物流发货统计导出: /mercado_export/{yyyy-MM-dd}/{puid}/Shipping_Method_{fileName}.xlsx

按店铺发货统计导出: /mercado_export/{yyyy-MM-dd}/{puid}/Shipping_Store_{fileName}.xlsx

商品销量-导出: /mercado_export/{yyyy-MM-dd}/{puid}/Sales_by_SKU_Report_{fileName}.xlsx

出入库报表导出: /mercado_export/{yyyy-MM-dd}/{puid}/Inbound_Ourbound_Report_{fileName}.xlsx

shopee分析-店铺表现:  /shopee_export/{yyyy-MM-dd}/{puid}/Shopee_Store_Performance_{fileName}.xlsx

订单利润-导出: /mercado_export/{yyyy-MM-dd}/{puid}/Orders_Profits_{fileName}.xlsx

店铺利润-导出: /amazon_export/{yyyy-MM-dd}/{puid}/Store_Profits_{fileName}.xlsx

后台-crm线索导出: /mgmt_export/{yyyy-MM-dd}/{puid}/线索导出_{fileName}.xlsx

后台-crm用户导出: /mgmt_export/{yyyy-MM-dd}/{puid}/用户导出_{fileName}.xlsx

转换类 与puid无关

后台-帮助中心文档html转md文件上传后传到火山知识库:/document-markdown/{yyyy-MM-dd}/"mgmt-storage";/{md5(时间戳)}.md

后台-获取temu面单url：/pdf-cache/{yyyy-MM-dd}/"mgmt-storage";/{md5(时间戳)}.pdf

下载类

美客多售后附件下载：https://print-label.upseller.cn/message_pic/{yyyy-MM-dd}/{puid}/{fileName}

文件导出类的存储需要单独设立存储桶，根目录按业务模块划分

纠纷管理上传图片

# 4 产品&库存模块

存储桶 : upseller-1304520515

## 通用逻辑：

前端上传逻辑：调用后端接口获取COS签名和文件基本信息（文件名，文件路径）

接口：/api/cos/getSign

图片地址：

视频地址：

发票Logo:

默认：

## 商品

1、后端图片上传的路径：

/product/sku/puid

/product/online-product/puid/yyy

暂定invoice-logo图片放到uscahe桶

2、数据库保存多张图片地址是采用的是 | 连接的形式。例如：
https://image.upseller.com/sku_img/54328/2025-08-12/4217d64233c3415ca8b9ba7e7f80fbfe.jpg|https://image.upseller.com/sku_img/54328/2025-08-12/64b71de3063843b899307c86053471e0.jpg

3、其他模块的图片信息，若包含UP域名，则不会二次上传，也就是说可能不是在【sku_img】目录下

4、商品页面手动上传文件名会变为随机字符串，保存的路径：

## 产品

1、草稿箱产品手动上传图片的文件名会变为随机字符串，例如：

https://image.upseller.com/upload-img/2026-01-28/16038/5dcde6229feb22d0e370fbf66ab81d04.png

保存路径：

2、产品表针对多图的保存也是单个字段，有用 | 连接的，变种表还有JsonList形式的，图片在对应的"imageUrl"字段中

3、页面相关影响点：在线产品-草稿箱-上传图片， 在线产品-裁剪/美图/AI换背景 在线产品-一键白底

4、产品的图片地址并非一定要是我们这边的地址

# 5 订单发票&面单

存储桶：us-cache-1304520515

订单导出 店铺发票统计

String fileName = "";
if (orderExportInfo != null && Objects.equals(OrderExportSourceTypeEnum.MERCADO_FULFILLMENT_ORDER.getType(), orderExportInfo.getSourceType())) {
    fileName = "Export_Mercado_Full_Order" + DateUtil.dateToStrWithFormat(TimeZoneUtil.getGMTTime(new Date(), user.getTimeZone()), "yyyyMMddHHmmss");
} else {
    fileName = "Export_Order" + DateUtil.dateToStrWithFormat(TimeZoneUtil.getGMTTime(new Date(), user.getTimeZone()), "yyyyMMddHHmmss");
}


return "/" + SHOPEE_EXPORT + "/" + DateUtil.dateToStrNoTime(new Date()) + "/"
        + puid + "/"+ fileName + ".xlsx";

订单运费导出

public static String getMercadoExportUrl(Integer puid, String fileName) {
    return "/" + MERCADO_EXPORT + "/" + DateUtil.dateToStrNoTime(new Date()) + "/"
            + puid + "/" + fileName + ".xlsx";
}

订单退货导出

public static String getShippingFeeUrl(Integer puid,String fileName){
    return "/" + SHIPPING_FEE_CACHE + "/" + DateUtil.dateToStrNoTime(new Date()) + "/"
            + puid + "/"+ fileName + ".xls";
}

采购发票导出
// zip文件名
String fileName = StringUtil.addTimeSuffix("xml_nfe_");
if (CollectionUtils.isEmpty(dto.getProcureInvoiceIds())) {
    StringBuilder builder = new StringBuilder("xml_nfe");
    builder.append("_").append("All");
    builder.append("_").append(dto.getStartTime().substring(0, 10).replace("-", "")).append("_ate_")
            .append(dto.getEndTime().substring(0, 10).replace("-", "")).append("_").append(StringUtil.getTimeSuffix());
    fileName = builder.toString();
}
发票导出
public static String getCosZipUrl(Integer puid,String fileName){
    return "/" + INVOICE_CACHE + "/" + DateUtil.dateToStrNoTime(new Date()) + "/"
            + puid + "/"+ fileName + ".zip";
}
CPA导出 

## 5.1 上传发票PDF文件

## 5.2 invoice-api 发票缓存的COS 发票

NF-e 和 采购NF-e 需要存储5年

## 5.3 临时上传的发票文件

## 5.4 发票logo文件上传 

存储桶: upseller-1304520515

## 5.5 上传发票A1证书

临时证书:

## 5.6 发票文件临时导出

## 5.7面单打印

面单缓存 目前保存14天

打印pdf 面单

打印ZPL 面单

pdf-cache 平台面单上传COS 目前保存180 天

ZPL面单上传COS

订单存在问题
1、文件名未规范
2、本地/alpha/后台打印、导出会使用与线上用户一致的路径
3、打印面单有多个路径名，未规范哪种情况使用哪种方式
4、订单导出使用的路径名与其他模块混用

发票除与订单共性外存在问题
1、不同服务间的调用生成会不一致  举例：cpa的代码未更新  app更新后 会存在的生成路径不一致问题
2、发票存储的桶有多次迁移，内容数据存储在多个文件夹下

# 6 cos文件存储桶域名访问

上传文件使用域名

 https://upseller-1304520515.cos.sa-saopaulo.myqcloud.com

 https://us-cache-1304520515.cos.sa-saopaulo.myqcloud.com

文件访问域名

https://image.upseller.com (产品图片访问的cdn域名)

https://print-label-cdn.upseller.com (发票&各类导出excel的文件访问)

# 7 文件上传流程

## 7.1 后端文件上传

[画板/思维导图]

## 7.2 前端文件上传

[画板/思维导图]

# 8 当前所面临的问题

1 产品模块的图片存储有用到多个一级目录（sku_img、product-img、upload-img），管理比较混乱，是否可定义以及根目录和二级子类型

2 基本上所有的文件存储puid所处的路径都是在时间目录之后，对于需要统计puid某个类型的文件的容量存在很大挑战

3 发票模块的cos存储目录较为规范化，但是存储桶没有统一，可以讨论一下问题不大

4 cos文件上传目前仅使用了sdk内置的简单文件上传，腾讯云有提供更高级的sdk示例，例如文件分块上传、异步上传、断点续传、获取文件的上传进度等，对于文件上传的高可用场景，建议采用高级sdk

5 图片上传后将CDN访问域名+文件路径形成文件访问URL记录到了数据库，对于数据迁移和路径规范化处理后，存量数据迁移存在极大难度

6 文件上传后暂时没有记录文件的大小，腾讯云sdk有提供getTotalBytesToTransfer获取上传文件的总大小，对于商业化可能需要

7 当前所有文件上传未做加密处理，是否有必要可以讨论

8 前端上传文件无法掌握上传进度和文件大小、同步上传且文件名需要唯一无法使用自定义文件名

9 excel导出类的文件上传占用很高的存储空间，这部分文件理解是临时性的存储，未单独设立存储桶和业务必须使用的永久空间共存成本开销也比较大

# 9 COS文件存储核心交互类

