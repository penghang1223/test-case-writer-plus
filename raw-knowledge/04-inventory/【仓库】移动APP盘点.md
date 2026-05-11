1.需求链接:https://www.tapd.cn/66310825/prong/stories/view/1166310825001048493

2.流程图（新增接口）

![C7VEdCRwWonP.png](images/C7VEdCRwWonP.png)

3.App新增接口

A.扫描货架位沿用用 库存清单列表查询接口，需要增加 sku/barcode/gtin等字段。

B.原有扫描sku的接口，需要新增onhand数量, sku/barcode/gtin, 等字段。

C.新增APP盘点保存接口。

4.web端涉及影响点(需要前端同步开发web端):

A.web端，列表页需要展示来源和操作人名称

B.web端 导出增加来源和操作人名称

5.表结构：

![Olmqdi0rBogI.png](images/Olmqdi0rBogI.png)

![Xm7FdJBoQog3.png](images/Xm7FdJBoQog3.png)

6.历史问题遗留

A.库存盘点表 和 库存盘点详情表，数据库是分库不分表，但是没有在配置文件配置分库规则，导致目前线上所有用户的数据都在00库，需要修复这个问题。

问题修复：配置文件配置 两个表的 分库规则。

数据修复:上线后，写个脚本，先从00库拉取所有数据，然后按puid重新插入两张表数据，对于00数据重复的不插入。

跟这个一起上,目前使用量不大，而且数据不大。

B.库存盘点 保存接口 原有逻辑是进度条，但是是同步的，也就是说，处理完之后，才会返回进度条的uuid，没有中间那个等待过程，要进行修复。

