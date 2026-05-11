---

1.需求链接:https://www.tapd.cn/66310825/prong/stories/view/1166310825001046008

2.流程图（新增接口）

![XsZId8TdVoKI.png](images/XsZId8TdVoKI.png)

3.web端涉及影响点(需要前端同步开发web端):

A.web端 保存入库并确认 新增 origin和 确认入库操作人uid （/api/warehouse-inout-list/add-in）

B.web端，待入库页面 确认入库/批量确认 时，也要新增 origin 和 确认入库操作人uid(/api/warehouse-inout-list/examine-list， /api/warehouse-inout-list/batch-examine-list)

C.web端 已入库列表 需要增加 origin 标识 和 操作人账号(/api/warehouse-inout-list/in-list)

D. 入库清单增加操作人账号(/api/warehouse-inout-list/print-inout)

E. 导出excel增加origin和操作人账号.(/api/warehouse-inout-list/export-inout-list)

G. 退货管理生成入库单并收件(/api/order-return/inbound)

综上  

| 接口名称 | 类型 | 备注 | 1.可用自有仓列表 | 新增接口 |  | 2.分页模糊搜索sku接口 | 新增接口 |  | 3.精确搜索单品sku | 新增接口 |  | 4.保存并入库接口 | 修改接口 |  | 5.web端待入库页面确认入库接口 | 修改接口 | 新增 origin和 确认入库操作人uid | 6.web端待入库页面批量批量确认入库接口 | 修改接口 | 新增 origin和 确认入库操作人uid | 7.web端已入库列表接口 | 修改接口 | 新增 origin和 确认入库操作人 | 8.web端已入库页面入库清单接口 | 修改接口 | 新增入库操作人账号 | 9.web端已入库页面导出接口 | 修改接口 | 新增 origin和 确认入库操作人 | 10.web端退货管理页面生成入库单接口 | 修改接口 | 新增 origin和 确认入库操作人 |
接口名称

类型

备注

1.可用自有仓列表

新增接口

2.分页模糊搜索sku接口

新增接口

3.精确搜索单品sku

新增接口

4.保存并入库接口

修改接口

5.web端待入库页面确认入库接口

修改接口

新增 origin和 确认入库操作人uid

6.web端待入库页面批量批量确认入库接口

修改接口

新增 origin和 确认入库操作人uid

7.web端已入库列表接口

修改接口

新增 origin和 确认入库操作人

8.web端已入库页面入库清单接口

修改接口

新增入库操作人账号

9.web端已入库页面导出接口

修改接口

新增 origin和 确认入库操作人

10.web端退货管理页面生成入库单接口

修改接口

新增 origin和 确认入库操作人

4.表结构变更

![F3A6dlxC7oV5.png](images/F3A6dlxC7oV5.png)

技评后:

![TofUdgZ0moOS.png](images/TofUdgZ0moOS.png)

5.入库原有逻辑

![DfbHdQktSo1D.png](images/DfbHdQktSo1D.png)

A.插入 入库主表

B.循环插入  入库详情表（先插入 入库商品详情，再更新仓库sku，最后生成库存流水）

6.问题：

A. 主表有记录，并且status状态是1（代表已入库），但是可能没有入库详情或者是少了。与目前app设计有冲突:

![QrPmdS1BCoeP.png](images/QrPmdS1BCoeP.png)

原有：假如入库单里面有ABC三个产品，A成功了，B失败了，系统会生成了一个入库单，显示的数量是3个sku，但实际只有A成功了。 而APP设计 是应该一个都不能成功，要不全部成功，要不全部失败。 

 方案: 不能避免，只能降低概率，插入入库主单前，再次校验商品是否存在。

B. 表里的 inout_list_state 在入库操作下，没任何 用，无论什么时候都是1.（历史问题） 不处理

![Yf1ldRwZ7oJw.png](images/Yf1ldRwZ7oJw.png)

![B1XCdnSs6or3.png](images/B1XCdnSs6or3.png)

C. APP 和web 如果接口相同是否复用，在controller上配多路径即可.

![Uf7rd2cGPoK7.png](images/Uf7rd2cGPoK7.png)

否

