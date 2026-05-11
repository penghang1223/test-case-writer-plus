## Mercado属性介绍

##### 相关文档

https://developers.mercadolibre.com.mx/en_us/attributes 

##### 属性类型

![JoUvd3hFBoc2.png](images/JoUvd3hFBoc2.png)

##### 属性特定行为

![VDsSdlJHjoPS.png](images/VDsSdlJHjoPS.png)

##### 特殊属性处理

- upc条码
      1. 条码属性Id为： GTIN，无条码原因属性Id为：EMPTY_GTIN_REASON

      2. GTIN 属性 tags 中有 conditional_required 时，条码必填

      3. 当有 EMPTY_GTIN_REASON 属性时，条码可以设置成非必填

      4. 当 EMPTY_GTIN_REASON 属性tags 中有 conditional_required 时，需要选择无条码原因，否则不需要

- 尺码表
      - 巴西站点固定分类域才有尺码表

      - 有必填属性值，属性 tags 中有 gridTemplateRequired

      - 需要包含的属性id：SIZE_GRID_ROW_ID 或 SIZE_GRID_ID

      - 其他相关属性：Marca（品牌），Género（性别），页面中填写了品牌和性别后，才会展示尺码表模块

- 销售形式 sale format
      sale format 选择pack时， 包裹数量的限制为 >1

##### 指定不适用的属性

如果任何规格不适用于发布的产品，可以标记为 N/A（不适用）。属性值设置如下：

Value_id = “-1” 

Value_name = Null

##### 属性示例数据

