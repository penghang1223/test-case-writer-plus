# 销售属性名/ID不能为空

The sale attribute name or attribute ID should not be empty.

优化过，还是报错，技术需要调研下

# 已输入的标识码（Gtin），不能重复输入相同的代码

Identifier code already entered, cannot enter the same code twice

Identifier code 是否在当前店铺唯一，技术需要调研下 是否校验？

![M1tOd7HeuoGl.png](images/M1tOd7HeuoGl.png)

# 尺码表图片必填

The size chart image is required.

需要技术调研一下 是不是传的尺码表图片 无效 导致的，还是因为尺码表模版 和 图片 都未上传导致的报错。

原因：

- Get Category Rules：/product/202309/categories/{category_id}/rules
该接口只说明 不同分类 尺码表是否支持，以及是否支持必填。未要求 上传形式必须是尺码表模版还是图片。

![YKxAdUmwBoq4.png](images/YKxAdUmwBoq4.png)

- Create Product ：/product/202309/products 发布接口
该接口说明 若尺码支持的话，尺码表模版 和 图片都上传，会先取尺码表模版，暂时不清楚如果都不上传，会报什么错误

![Wst4dfRkDoN2.png](images/Wst4dfRkDoN2.png)

参考API URL：https://partner.tiktokshop.com/docv2/page/create-product-202309#%E5%9B%9E%E5%88%B0%E9%A1%B6%E9%83%A8

# 卖家已停用

seller is inactived

解决方案：调用/seller/202309/shops接口  ，返回响应不太确定，如果message：成功 ，shops 未返回任何id ，说明 店铺处于非活跃状态？

需要找TK确认，技术可以看下是否可以解决

![D84YdAkOxoLf.png](images/D84YdAkOxoLf.png)

[附件: TK（4.1-4.7）.xlsx]

