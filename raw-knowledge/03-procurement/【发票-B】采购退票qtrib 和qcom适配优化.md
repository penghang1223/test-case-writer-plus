# 一、需求背景

总结：

俩个问题：
1、商品数量 展示取值问题：

现状： 

qcom代表 发票上展示的数量（用于交易流通）

qtrib代表 根据产品的 NCM 代码 规定的法定单位换算后的数量。

问题：

当qcom 和 qtrib不同时， 我们在列表展示了 qtrib因此导致用户质疑

2、采购退票， 无法全部退掉

当qcom， qtrib相同时， 用户填写 退500个单位的qcom时， 系统会同时退500个qtrib。 

当qcom≠qtrib时， 如total qcom=1000 ,  total qtrib =500. 由于用户退500个 qtrib时， 系统会自动退 500个 qcom. 因此导致剩余500个qcom无法再退。 因此需要按比例退。

# 二、功能概述

1、采购发票列表 展示qCOM, 

2、采购退票编辑 展示qCOM,

3、退票时， qcom的退票量， 与qtrib的退票量按比例退

# 三、需求描述

## 3.1 列表展示

![YQhEdKykDout.png](images/YQhEdKykDout.png)

列表产品总数取qcom, 涉及范围（一道日， 退货发票全状态）

## 3.2 采购退票编辑页

![GC0udO7IkoCT.png](images/GC0udO7IkoCT.png)

1、可退数量/总数。 取qcom值。

2、开具采购退票时， qcom与 qtrib关联。 

当qcom全额退时， qtrib取全额

当qcom部分退时， qtrib按qcom退的比例，计算qtrib退额， 保留俩位小数

当二次退qcom，一旦全部退完时，qtrib也全部退完。

