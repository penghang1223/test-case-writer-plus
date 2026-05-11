1.产品信息接口调研：

bg.local.goods.list.query 产品list接口 获取店铺goodsList

bg.local.goods.sku.list.query 产品skuList接口 获取每个goods状态等信息

bg.local.goods.detail.query 单个产品接口 获取每个goods的详情，描述，等信息

说明： 状态

list.query : goodsShowSubStatus字段，表示goods产品的状态

sku.list.query ：skuShowSubStatus4VO表示 变种的状态

detail.query ：

"status4VO": 2,"subStatus4VO": 8, 这两个字段 不启用

产品需求状态对应：

![V5fQdLj8oo07.png](images/V5fQdLj8oo07.png)

说明2：多变种的变种值取值

list.query接口返回sku:

{

"specList": [

{

"specId": 72260002,

"parentSpecId": 1001

},

{

"specId": 80594866,

"parentSpecId": 3001

}

],

"skuId": 35306778721791,

"skuSn": ""

}

parentSpecId： 规格id，

specId ： 规格值，可以是分类属性value中自带了，也可以自动生成的，自定义值时：如果没有对应规格值，需要到：specName 属性中获取，如果没有可以到 sku.list.query中再找，最后到：goods.detail中找，

说明3：发布产品时，这个specId自定义时是通过接口bg.local.goods.spec.id.get返回的，只作用到该产品中

2.分类属性，尺码表，品牌，合规，证书，运费模板

1.分类 bg.local.goods.cats.get

2.分类属性：bg.local.goods.template.get

属性大概分两类： 服装类，非服装类

分类属性前端回显方案： 直接把数据丢给前端，有前端进行解析展示

自定义规格：（userInputParentSpecList）

创建规格值：bg.local.goods.spec.id.get

返回自定义值的id，发布时传递

3.尺码表：bg.local.goods.size.element.get

尺码表也是关联到分类上，直接存库，根据分类查询到前端

4.品牌：bg.local.goods.brand.trademark.get

这个是归属在叶子分类上，同步后，返回给前端即可。

5.证书：bg.local.goods.compliance.rules.get ， 合规：bg.local.goods.compliance.extra.template.get，库不做保存，编辑页选择分类后，直接调用接口返回，不过在填写完分类属性后需要再次调用一次，这两个接口需要提供分类id，属性id参数情况。

6.运费模板 bg.freight.template.list.query

3.上传图片，视频

上传产品图片使用新接口：bg.local.goods.image.upload

视频，大文件 使用目前已有接口

4.发布更新：

bg.local.goods.add， 组装参数，发送接口同步返回goodsId，直接进入在线状态的审核中，后续手动同步单个产品返回产品状态

bg.local.goods.update

[附件: 产品接口调研.txt]

[附件: 分类大概.txt]

[附件: Dress Shirts_attr.txt]

[附件: Electric Slicers_attr.txt]

