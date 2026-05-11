# 需求背景

1.用户puid=73541 订单orderid=UP27T5010824详情，展开的“订单金额”显示为该单金额1750，而用户的美客多后台显示订单金额为1720，和后台不一致，用户有疑问。

![SnBudMfS9oOA.png](images/SnBudMfS9oOA.png)

![OnxUdnrWhowt.png](images/OnxUdnrWhowt.png)

2.经排查和给美客多提工单，发现 现有的订单金额没有包含卖家自己的店铺折扣，而美客多显示的订单金额是包含优惠的。美客多获取折扣的接口是：https://developers.mercadolibre.com.ar/en_us/manage-sales#Get-discounts-applied

3.考虑到用户核对数据需要保持一致，需要对详情处订单金额做优化，使其显示与美客多一致。

# 需求概述

功能概述：

1.新增折扣优惠字段。重新计算订单金额，订单金额=产品总金额-折扣优惠

2.影响范围：订单详情：订单金额、预估收入的计算

3.需要重刷数据：①订单详情：订单金额、预估收入；②利润报表：订单金额  ；③销售业绩 客户分布：总销售额、有效销售额、客单价

# 需求说明

1.订单金额字段重新计算（要包含折扣价）：

美客多接口/orders/$id/discounts对应的优惠及折扣

产品总金额：

现有的美客多订单订单金额/产品总金额 逻辑为：获取https://api.mercadolibre.com/orders/2000011562991046，取值公式为：订单同步中通过order接口拿到的 total_amount  产品总金额=订单金额= total_amount。

修改后，查询逻辑变为：获取https://api.mercadolibre.com/orders/2000011562991046，取值公式为：订单同步中通过order接口拿到的 total_amount ，产品总金额=total_amount，同时查找接口tags，若包含

   "order_has_discount",则调折扣优惠接口，计算订单金额，若无则不调用。也就是说，修改后产品总金额=total_amount，但订单金额不一定等于total_amount，如有折扣要减去折扣  。

折扣优惠：

调用订单折扣接口https://api.mercadolibre.com/orders/2000011562991044/discounts，折扣优惠=整个订单所有产品 "type"= "coupon"类型的优惠 总计

（文档：https://developers.mercadolibre.com.ar/en_us/manage-sales#Get-discounts-applied，）

订单金额计算：

若有"order_has_discount"tag，订单金额=产品总金额-折扣优惠。

若无"order_has_discount"tag，订单金额=产品总金额

举例：用户puid=73541 

产品总金额=total_amount=1047.93+702.5=1750.43  有tag  "order_has_discount"

折扣优惠=12.04+17.96=30.00

订单金额=1750.43-30=1720.43

![UI6UdX0GjosC.png](images/UI6UdX0GjosC.png)

![NJW6dLtmvo9T.png](images/NJW6dLtmvo9T.png)

![SuYJdvspwobA.png](images/SuYJdvspwobA.png)

![RdoDd6oFVoiQ.png](images/RdoDd6oFVoiQ.png)

![MYXrdI4f6oA8.png](images/MYXrdI4f6oA8.png)

2.订单详情，页面展示：

(1)订单详情——订单金额：展示计算后的值。

订单金额=产品总金额-折扣优惠。

![I7gtdA7ZioFP.png](images/I7gtdA7ZioFP.png)

(2)订单详情——预估卖家收入：计算时要减去“折扣优惠”

hover气泡：增加“折扣优惠”字段显示，取折扣接口调用总值，展开计算过程：预估卖家收入=产品总金额-折扣优惠-佣金金额+买家运费-总运费

![OxP8dxARIo4o.png](images/OxP8dxARIo4o.png)

补充：

导出字段 选择了“订单信息”时，需要导出“折扣&优惠券”字段

![LOhnd9Qphoum.png](images/LOhnd9Qphoum.png)

![GVRldrgokoFl.png](images/GVRldrgokoFl.png)

发票相关取值：

添加该字段后，巴西开出的NF-e发票需要在折扣处记录该值：

1..店铺开票配置的选项，不调整：

![SFXzdQ84Coh3.png](images/SFXzdQ84Coh3.png)

2.折扣分摊计算方式与现有的magalu的折扣处理，逻辑保持一致：

折扣分摊：产品按金额摊(平台会返回每个item的折扣值)，产品配对的如果是组合商品 按子商品数量摊

折扣显示：订单总折扣值，显示在发票DESCONTO，不在商品单价中体现。

![OnIMdcyn6o05.png](images/OnIMdcyn6o05.png)

可参考【【订单】Magalu订单折扣优化】

https://www.tapd.cn/fastapp/jump.php?target=https%3A%2F%2Fwww.tapd.cn%2Ftapdm%2F66310825%2Fentity%2Fstory%2F1166310825001039079

发票总额计算公式：

只有在计算总额时，减去总折扣值（也就是Mercado在原有基础上减折扣）

有佣金的情况：佣金算在产品价格里面，产品价格-佣金，折扣另计，不影响原有逻辑。

![Tn3gdD4zSo6P.png](images/Tn3gdD4zSo6P.png)

历史数据：为避免已开票和更新的订单金额不一致的情况，上线后暂不跑历史数据，如有需要再进行补跑（这点我随后更新到文档）

3.重跑数据（暂不重跑，上线后观察）

订单金额字段，重跑2025年4.1月以来Mercado的订单金额数据（讨论跑近3月还是全年跑）

(1)订单详情处，重新跑数据，重算 订单金额 和 预估卖家收入（上图新增处）

![XNptd8u3co1H.png](images/XNptd8u3co1H.png)

![PimTdEpP5oGE.png](images/PimTdEpP5oGE.png)

(2)订单利润：订单利润的金额取计算后的值

![WmiSd8xINoRt.png](images/WmiSd8xINoRt.png)

(3)销售业绩：总销售额

![IX8FdqhgBoAx.png](images/IX8FdqhgBoAx.png)

![NilkdHIm4ojm.png](images/NilkdHIm4ojm.png)

由于订单金额变更，Mercado的总销售额、有效销售额、客单价需要用新的金额进行计算。涉及到[销售业绩]与[客户分布]

销售业绩：按日期 按店铺的总销售额、有效销售额、客单价字段重跑计算

客户分布：销售额、客单价字段重跑计算

# 参考

# 非功能需求

[嵌入表格]

