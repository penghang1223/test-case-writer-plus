### 需求文档

bug地址：

https://dianxiaomi.feishu.cn/record/EeJPrVc4DeUHchcH0jjcm2KPn0a

### 技术方案

改动范围、影响，涉及接口，数据库、表，开发提供

### 测试用例

### 测试环境

http://192.168.43.109/#/home

### 测试数据

#### 测试账号

| 测试账号 | 账号 | 密码 |  | 123@123.com | dxm123456@ |
测试账号

账号

密码

123@123.com

dxm123456@

#### 图片链接

http://http2.mlstatic.com/D_NQ_NP_795886-MLM104629492949_012026-F.jpg

http://http2.mlstatic.com/D_NQ_NP_612542-MLM104634096361_012026-F.jpg

https://image.upseller.cn/sku_img/153/2026-01-14/291fafae6b964e7e8afef3c1d5d889dc.jpg

https://image.upseller.cn/sku_img/153/2026-01-14/ab20edb496814e0bb3df1a65be93432c.jpg

https://cdn.pixabay.com/photo/2026/01/11/21/39/21-39-52-236_1280.jpg

https://cdn.pixabay.com/photo/2026/01/08/16/06/kitten-10058564_640.jpg

https://cdn.pixabay.com/photo/2026/01/11/15/19/nebula-10062679_640.jpg

### 测试记录

#### 功能测试

##### 创建单品

###### 上传多个真实的照片地址

![Y449dFQwmosA.png](images/Y449dFQwmosA.png)

####### 接口入参检查

http://192.168.43.109/#/zh-CN/products/product-edit/1168231481919?productType=single

###### 上传多个不存在的照片地址

####### 上传正常，数据返回正常

http://http2.mlstatic.com/D_NQ_NP_795886-MLM104629492949_012026-F.png

http://http2.mlstatic.com/D_NQ_NP_612542-MLM104634096361_012026-F.png

https://image.upseller.cn/sku_img/153/2026-01-14/291fafae6b964e7e8afef3c1d5d889dc.png

https://image.upseller.cn/sku_img/153/2026-01-14/ab20edb496814e0bb3df1a65be93432c.png

![DBh8d1M35o33.png](images/DBh8d1M35o33.png)

##### 上传网络图片 本地图片 引用产品图片

###### 数据上传成功 展示正常

![RJX8dQL7LonG.png](images/RJX8dQL7LonG.png)

##### 创建多变种--fail--有问题待解决

创建多变种商品时  只有一个sku  添加图片保存后

![PeHDd3U6foNU.png](images/PeHDd3U6foNU.png)

这个图片从单品点击编辑页面  图片没有被带过来

![E6Prd508Vovc.png](images/E6Prd508Vovc.png)

从多变种页面点击编辑是有图片的

![Gc7gdsPtzoHm.png](images/Gc7gdsPtzoHm.png)

##### 创建组合

只能单张图片 不涉及网络图片  创建正常

![XmX9d5CP9oHe.png](images/XmX9d5CP9oHe.png)

##### 编辑

###### 页面展示正常，detail-single接口返回正常

![JfCYdnz3FoyI.png](images/JfCYdnz3FoyI.png)

![BHBVdZLLtoSZ.png](images/BHBVdZLLtoSZ.png)

###### 删除图片

####### 删除后展示正常，数据更新正常

![LtQqd0cb9oKc.png](images/LtQqd0cb9oKc.png)

###### 增加图片

####### 增加新的图片展示正常，数据返回正常

![BR6vdjOYoo3d.png](images/BR6vdjOYoo3d.png)

##### 复制

###### 复制后修改照片提交，数据正常

![PJZZdGmt5oiI.png](images/PJZZdGmt5oiI.png)

#### 接口测试

无

### 需求相关人员 & 上线排期计划

|  | 产品 | 前端 | 后端 | 测试 | 相关人员 |  |  | 张启敏 | 彭航 | 排期 | - | - | 1.18提测 | 1.18完测 |
产品

前端

后端

测试

相关人员

张启敏

彭航

排期

-

-

1.18提测

1.18完测

