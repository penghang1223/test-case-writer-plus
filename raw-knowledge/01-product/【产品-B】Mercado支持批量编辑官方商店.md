# 需求说明

## 需求文档

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001052820

## 需求要点

在“草稿箱”和“发布失败”的批量编辑页支持编辑官方商店

# 技术分析

## 接口设计

#### 判断编辑的店铺列表里是否包含官方商店标识

https://us-test1.meiyunji.net/api/shop/platform-list
请求方法:
POST

接口不做修改

通过data.mercado[0].tags字段解析是否包含 brand

"tags": "["brand","large_seller","eshop","mshops"]",

#### 获取对应店铺官方商店列表(现有)

https://us-test1.meiyunji.net/api/mercado/product/get-brands
请求方法:
POST

#### 获取对应店铺官方商店列表批量-新增

https://us-test1.meiyunji.net/api/mercado/product/get-brands-batch
请求方法:
POST
入参

出参

#### 获取批量编辑列表接口-修改

https://us-test1.meiyunji.net/api/mercado/product/batch-edit-index
请求方法:
POST

出参增加2个字段
data[0].officialStoreId 品牌店铺id
data[0].brandName 品牌店铺名称

#### 批量编辑接口(现有)-修改

https://us-test1.meiyunji.net/api/mercado/product/save-batch-edit
请求方法:
POST

入参 file文件内容 列表字段传 officialStoreId (get-brands接口返回)字段即可

表单file内容示例

## 存储设计

无

