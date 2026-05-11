# 【仓库】移动APP手动出库

---

1.需求链接:https://www.tapd.cn/66310825/prong/stories/view/1166310825001046439

2.流程图（新增接口）

![JkncdSvLno0f.png](images/JkncdSvLno0f.png)

3.web端涉及影响点(需要前端同步开发web端):

A.web端 创建出库单 保存并出库 新增 origin和 确认出库操作人uid （/api/warehouse-inout-list/add-out）

B.web端，待出库页面 确认出库/批量确认 时，也要新增 origin 和 确认出库操作人uid(/api/warehouse-inout-list/examine-list， /api/warehouse-inout-list/batch-examine-list)

C.web端 已出库列表 需要增加 origin 标识 和 操作人账号(/api/warehouse-inout-list/out-list)

D. 打印出库清单增加操作人账号(/api/warehouse-inout-list/print-inout)

E. 导出excel增加origin和操作人账号.(/api/warehouse-inout-list/export-inout-list)

综上    

| 接口名称 | 类型 | 备注 | 1.可用自有仓列表 | 原有接口 |  | 2.分页模糊搜索sku接口 | 原有接口 |  | 3.精确搜索单品sku | 新增接口 | 要校验可用库存数是否大于0 | 4.保存并出库接口 | 修改接口 | 新增 origin和 确认出库操作人uid | 5.web端待出库页面确认出库接口 | 修改接口 | 新增 origin和 确认出库操作人uid | 6.web端待出库页面批量确认出库接口 | 修改接口 | 新增 origin和 确认出库操作人uid | 7.web端已出库列表接口 | 修改接口 | 新增 origin和 确认出库操作人 | 8.web端已出库页面打印出库清单接口 | 修改接口 | 新增出库操作人账号 | 9.web端已出库页面导出接口 | 修改接口 | 新增 origin和 确认出库操作人 |
接口名称

类型

备注

1.可用自有仓列表

原有接口

2.分页模糊搜索sku接口

原有接口

3.精确搜索单品sku

新增接口

要校验可用库存数是否大于0

4.保存并出库接口

修改接口

新增 origin和 确认出库操作人uid

5.web端待出库页面确认出库接口

修改接口

新增 origin和 确认出库操作人uid

6.web端待出库页面批量确认出库接口

修改接口

新增 origin和 确认出库操作人uid

7.web端已出库列表接口

修改接口

新增 origin和 确认出库操作人

8.web端已出库页面打印出库清单接口

修改接口

新增出库操作人账号

9.web端已出库页面导出接口

修改接口

新增 origin和 确认出库操作人

4.业务表结构

![MkEkdLtdDo2e.png](images/MkEkdLtdDo2e.png)

![YYBBdif5voxO.png](images/YYBBdif5voxO.png)

