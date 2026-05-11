# 需求背景

1.场景：Shopee平台退货退款包裹，一般送达快递点就会显示签收，系统会随之给买家退款，但存在情况：买家退回的东西有问题，卖家需要进行发起纠纷。

   所以系统能够及时提醒卖家处理Shopee退货退款包裹很重要，便于卖家发现收到的退货 货不对板时 发起申诉，保障权益。

2.Shopee卖家后台会展示纠纷处理的到期时间，提醒卖家在时间段内发起纠纷，支持筛选出待处理的订单

![EEAbdhpIYosC.png](images/EEAbdhpIYosC.png)

3.mercado“审核退货”操作入口不明显，需要放出

![D4uGdQKysoXz.png](images/D4uGdQKysoXz.png)

# 需求概述 

订单——退货管理：

1.mercado操作“审核退货”入口放出

2.发起纠纷，入口放出、显示退货订单 剩余处理时间、支持筛选还能处理的退货订单。

# 需求说明

一、mercado操作入口调整位置

![GBEId8clYoHA.png](images/GBEId8clYoHA.png)

操作入口：“审核退货”放在主操作，“备注”放在"更多"展开的最后一项

更改状态：Mercado 的所有状态都需要修改。

二、shopee退货 发起纠纷、加剩余时间、支持筛选

仅“退货退款”类型，且状态为“待签收及以后的状态”的订单有如下变化：

![PwlDdOkbnosC.png](images/PwlDdOkbnosC.png)

1.操作入口：增加“发起纠纷”操作，放在主操作，“备注”放在"更多"展开的最后一项

发起纠纷跳转：

![V6iadKEY9oeg.png](images/V6iadKEY9oeg.png)

当卖家发现退货的货物货不对板或有缺损，可点击“发起纠纷”，跳转到处理页面及发起纠纷弹窗（与客服—shopee退货退款，处理——发起纠纷一样的弹窗）

关闭弹窗，回到订单的退货列表页

2.展示[处理退货]剩余时间:

![PQqHd2EZPoxR.png](images/PQqHd2EZPoxR.png)

展示位置：与其他时间区分开，展示在[状态]栏下

文案：中文(退货待处理），英文（Process Return in）

hover：买家已退货，若需要发起纠纷，请在剩余时间内处理。

时间：[退货待处理] 的显示时间为剩余时间：只要还在截止时间内，就显示。

时间计算方式：用返回的时间戳return_seller_due_date减去当前时间，即为剩余时间。时间戳>当前时间则显示剩余时间，用红字展示。时间戳≤当前时间则显示剩余时间，不显示。

字段取值来源：return_seller_due_date（买家退回后，卖家的处理截止时间）两个接口都会返回该字段：

现在客服处使用的list接口就可以返回：https://open.shopee.com/documents/v2/v2.returns.get_return_list?module=102&type=1

（测试时，用退货单号单个查询可用接口：https://open.shopee.com/documents/v2/v2.returns.get_return_detail?module=102&type=1)

![H7XZdHjpXoWU.png](images/H7XZdHjpXoWU.png)

3.筛选 退货待处理 的订单

![BC3vdqLKSolb.png](images/BC3vdqLKSolb.png)

![V3z9dkcSbonJ.png](images/V3z9dkcSbonJ.png)

筛选项：放在高级筛选中。默认选择全部

高级筛选：Shopee — 退货待处理

选项：全部、仅展示 退货待处理 订单、不展示 退货待处理 订单

筛选判断依据：判断返回的return_seller_due_date时间戳>当前时间，为 退货待处理 订单。

接口调用示例：https://open.shopee.com/documents/v2/v2.returns.get_return_detail?module=102&type=1

传参：退货单号

订单1：仅退款订单

![HbFYd0i3NoAI.png](images/HbFYd0i3NoAI.png)

![EdsldMJjxosN.png](images/EdsldMJjxosN.png)

订单2：退货退款订单，逆向物流(退货)还未签收

![EL8jdfYslow5.png](images/EL8jdfYslow5.png)

![TUTsdFx2noxW.png](images/TUTsdFx2noxW.png)

![TYO8dMXlXoYo.png](images/TYO8dMXlXoYo.png)

订单3：退货退款订单，但还未签收

![CjygdXybQoV3.png](images/CjygdXybQoV3.png)

![FW1rdm6wioII.png](images/FW1rdm6wioII.png)

![Tz94dLmDjokA.png](images/Tz94dLmDjokA.png)

送达截至时间：2025-09-07 11:30:12（巴西时间： 2025-09-07 00:30:12）

退货处理截止时间：2025-09-13 20:32:32（巴西时间： 2025-09-13 09:32:32）

订单4：退货异常。派送失败

![TCBRdvnR0oAb.png](images/TCBRdvnR0oAb.png)

![JPAZdy8FyosO.png](images/JPAZdy8FyosO.png)

![TgvedDzTDodO.png](images/TgvedDzTDodO.png)

返回值：只要返回值，并且还没超过期限，就显示（一般来说，只有退货退款类型(return_solution=0），且逆向物流=（LogisticsStatus=LOGISTICS_DELIVERY_DONE 或LOGISTICS_DELIVERY_FAILED）的订单才会返回return_seller_due_date。其他退货类型或物流状态返回都是0）

# 参考

暂无

【企微文档】文案翻译（订单：多表）Order  590—595行

https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH8ROZzSRGkSye48Rr2oo?scode=ABMAQQcHAAYvpsFSYQAXEAXwabADU&tab=no0ld5

# 非功能需求

[嵌入表格]

- 编辑
- 
#### 测试重点

