## 一、需求描述

问题1：【已打包】同步动作，未加上；

![M4r3dDBp1ofz.png](images/M4r3dDBp1ofz.png)

问题2：任务从已打包移入已发货条件有漏洞

比如 puid 14  任务号 PT260107255， 有3个待揽收且已取消，该任务已结束。

优化点：① 任务中所有订单是【已发货】状态  或 不管状态，带有【已取消/已退款】标识；

![VmG8doz0voHJ.png](images/VmG8doz0voHJ.png)

![NYwddv53Io07.png](images/NYwddv53Io07.png)

问题3：文案问题：搜索/排序中【处理时间】改为 【拣货时间】

![N2lUdKqYroG4.png](images/N2lUdKqYroG4.png)

---

需求1：详情页新增订单状态筛选，快速定位哪些单未发货

默认全部，Unshipped: 状态 ≠ 已发货的所有订单

Shipped: 状态 = 已发货的订单

![TakSdhCoNoAj.png](images/TakSdhCoNoAj.png)

需求2：【已打包】列表新增单个/批量操作 [移入【已发货】]

![LxJEd9CfkoDA.png](images/LxJEd9CfkoDA.png)

![FuPsdAusuoNO.png](images/FuPsdAusuoNO.png)

https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH8ROZzSRGkSye48Rr2oo?scode=ABMAQQcHAAY4tABNZOAAMA9AbzAH8&version=5.0.3.6005&platform=win&tab=g2564g

需求3：放大一次性处理的订单量5k （看性能，决策本次提升单量上限）

![JeUjd23akoyG.png](images/JeUjd23akoyG.png)

