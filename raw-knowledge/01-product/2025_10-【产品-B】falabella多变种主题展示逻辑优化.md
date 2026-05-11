| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 | 康谱华、陈育东、陈东鹏 |  |  |  |  |  |  |  |  |  |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武

康谱华、陈育东、陈东鹏

# 一、项目背景

## 背景介绍

puid=9095 反馈刊登报错，产品缺少必填的"TamanoCamaVariant"、"ColorVariantMuebles"等等变种主题属性，导致发布报错，因此需进行优化处理；

目前Falabella平台的多变种，前端目前是限制了['Color', 'ColorBasico', 'Talla']这三种才能作为变种主题。其他的一概会过滤掉。

![MVpddBE7Korh.png](images/MVpddBE7Korh.png)

![L6bodLZ2noeU.png](images/L6bodLZ2noeU.png)

![KKvSdsueMowm.png](images/KKvSdsueMowm.png)

## 竞品调研/平台调研

平台目前会根据不同的分类返回对应要求填写的变种主题了。不再只固定支持 ['Color', 'ColorBasico', 'Talla'] 这三个变种主题了。

例如创建产品分类ID“141”，支持的变种主题为 "ColorBasicoVariant" 和 "ColorVariantMuebles";


![LN7ndRQV1oQR.png](images/LN7ndRQV1oQR.png)

创建产品分类ID“1272”，支持的变种主题为 "Colorvariant" 和 "Color básico variant"、"Tamaño cama variant";

![FrrldkWpGoZT.png](images/FrrldkWpGoZT.png)

在线产品返回的多变种，变种值是"..."

数据来源：PUID=9095，SKU=BYA3040，店铺=J&F

![EZCNd7r6WoqF.png](images/EZCNd7r6WoqF.png)

# 二、需求说明

1、分类属性，根据接口返回的

FeedName 不等于 "Variation"、

- IsGlobalAttribute = 0
- GroupName = "Variation"
时，要展示对应的 "变种主题"出来。如果 "isMandatory" 为"1", 则需要校验 "必填"

![VYY9d00uAodK.png](images/VYY9d00uAodK.png)

2、在线产品展示处理【要兼容历史数据】

按产品信息返回的 多变种主题，正常回显成多变种数据（包括变种信息和变种图片）。

# 三、涉及敏感数据处理

需求如涉及到产品的价格、库存的处理。需要详细说明是否存在特殊逻辑。例如价格需要进行"百分比"的处理，"库存"是可用库存还是全部库存等等。

暂无

# 四、参考资料

提供给开发和测试人员参考的信息

平台API地址：https://developers.falabella.com/v600.0.0/reference/productcreate

![Tpjfd3rwTouC.png](images/Tpjfd3rwTouC.png)

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

否

统计需求

否

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限变更

否

店铺授权范围变更

否

撰写帮助文档

否

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

