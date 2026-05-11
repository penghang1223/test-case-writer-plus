# 一、需求背景

平台Shopee 正在推动 Open API 发货效率提升：

1. 提升 Open API 接入率：完成发货相关核心接口对接，以服务各类发货场景。
1. 优化 Ship Order API 调用成功率：针对高频报错优化调用逻辑，提升发货成功率。
[附件: 【UpSeller ERP】Open API 发货效率提升合作方案(1).docx]

![USYndGehNofi.png](images/USYndGehNofi.png)

原因1：批量安排发货逻辑：按店铺维度取第一个订单的揽收方式，揽收地址，揽收时间传承；

但实际情况同个店铺不同订单的 揽收方式也是存在不同的，导致以上揽收方式不对，揽收地址不对，揽件时间不对等问题；

![SJfRdsZOJowP.png](images/SJfRdsZOJowP.png)

原因2：自动安排，先取100单，再按平台+店铺分组后，shoppe 安排逻辑同上，导致对应报错如上

![Qj3Wd7HAwotg.png](images/Qj3Wd7HAwotg.png)

# 二、功能概述

1、Shopee 订单单个/批量安排发货弹窗时，支持按订单维度获取揽收方式/地址/时间 v2.logistics.get_mass_shipping_parameter ；

2、安排发货接口变更为 POST/api/v2/logistics/mass_ship_order

3、自动安排逻辑变更，与手动安排一致

接口地址：

https://open.shopee.com/documents/v2/v2.logistics.mass_ship_order?module=95&type=1

Shopee 按 logistics_channel_id（渠道id） + product_location_id （仓库id） 维度里合并包裹，批量安排发货

order：package number = 1: 多 ； order： product_location_id = 1：1 （平台保障）

![Lm88da6s6oAl.png](images/Lm88da6s6oAl.png)

已验证 不同店铺的仓库id  可能相同的；不同店铺相同物流的logistics_channel_id 是相同的

# 三、需求描述

### 同步订单

2、同步订单，存储字段【product_location_id】，【logistics_channel_id 】

3、同步订单，获取一次揽收方式，切换接口为 v2.logistics.get_mass_shipping_parameter（可改为异步处理）

![I1x8dT3i6op2.png](images/I1x8dT3i6op2.png)

### 【待安排】【安排失败】单个/批量安排发货统一逻辑（含交互）

揽收方式分3种：

#### 1、info_need只返回dropoff, 则只支持【网点揽件】

![PUoldevixo4O.png](images/PUoldevixo4O.png)

#### 2、info_need返回dropoff，pickup, 则支持【网点揽件，上门揽件】，以用户订单侧所选的揽收方式为准

![Eg22dBm6moOf.png](images/Eg22dBm6moOf.png)

#### 3、info_need返回pickup, 则只支持【上门揽件】，则上门揽件必传参数取决于返回数据

![Hnwdd0VReoXX.png](images/Hnwdd0VReoXX.png)

1. 返回address_id，则前端只回显揽件地址；
![MDmMdKGT7oz4.png](images/MDmMdKGT7oz4.png)

![HIemd7i1Koks.png](images/HIemd7i1Koks.png)

1. 返回address_id 和 pickup_time_id , 则前端回显揽件地址和日期
1. 
![X9XGdWfPRoIC.png](images/X9XGdWfPRoIC.png)

1. 揽件时间：若只返回1个时间，直接默认回显；若返回多个时间，则默认回显取time_slot_list 中 flags = recommend 的值，下拉支持选择其它时间，平台推荐的带上【Recommended】标签；否则回显“please select”, 手动选择时间；
![F2owdCCtHoCi.png](images/F2owdCCtHoCi.png)

![MrICdIvezo9I.png](images/MrICdIvezo9I.png)

### 获取揽收方式报错情况：

1. 未返回揽收方式，则直接报错“The platform has not returned the pickup method, please try it later again”
1. 若返回pickup，必传参数未返回：(现有逻辑）
1. 如果必填地址和揽收时间，未返回揽收时间的，报错key: invaild_collection_days_returned_by_api  （平台未返回揽收时间，请稍后重试）
1. 如果必填地址，未返回地址的，报错key:  invaild_collection_address_returned_by_api  （平台未返回揽收地址，请稍后重试）
1. 如果必填地址和揽收时间，都没有返回数据，报错 key: invaild_collection_address_and_days_returned_by_api  （平台未返回揽收地址和时间，请稍后重试）
![QKBJdL0SboB9.png](images/QKBJdL0SboB9.png)

![Jjq8dVtLvo8H.png](images/Jjq8dVtLvo8H.png)

1. 若一组包裹号，部分成功，部分失败，弹窗内正常回显，失败部分过滤安排，不回显报错；
1. 若一组包裹号，全部失败，只回显第一个包裹号对应的报错；若勾选订单全部失败，则弹窗只能关闭，无法安排；关闭弹窗，订单列表不回显报错；
![VMZEdQZAIo9C.png](images/VMZEdQZAIo9C.png)

![TrU3dI7GCoOH.png](images/TrU3dI7GCoOH.png)

### 批量发货接口

1. 确认安排发货，移入【安排中】，调用接口v2.logistics.mass_ship_order，成功后移入【单号申请中】，若失败移入【安排失败】列表，回显对应报错error: [Shopee] + 报错原因
### 自动安排 —— 全部更改，按本次现有手动安排逻辑处理

【【订单】Shopee 自动安排失败未获取到揽收方式优化】

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001046515

1、自动安排时，若未获取到揽收方式，将不执行；

2、若返回揽收方式是dropoff，则直接执行；

3、若返回揽收方式是pickup，获取最新揽收地址id 和 用户设置地址id 匹配得上，则直接执行；

只有揽件地址最新返回1个地址+1个时间，不需要走规则；

如果返回多个地址 或 多个揽件时间，走匹配规则；

若匹配不上时，按最新揽收地址id （default_address）安排 (当前逻辑）

4、安排逻辑与手动安排一致；

### 其他

上线前，先加包裹号

# 四、参考资料

暂无

# 五、非功能需求

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 | 记录用户xx操作 | 统计需求 | 否 | 是否有埋点的需求以及后端的统计标识 | 导入/导出字段变化 | 否 | 增加xxx字段，减少xxx字段 | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 | 每天定时同步一次 | VIP功能限制 | 否 | VIP2及以上用户可用 | 权限变更 | 否 | 增加xx权限设置 | 店铺授权范围变更 | 否 | 需要xxx权限，用户需要重新授权 | 撰写帮助文档 | 否 | 若是，备注是新增/更新，并@【赵朴】 | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 | 无 | 运营推广 | 否 |  | 灰度测试 | 否 | 随机抽取10%用户 |
需求项

是/否

具体说明

系统日志

否

记录用户xx操作

统计需求

否

是否有埋点的需求以及后端的统计标识

导入/导出字段变化

否

增加xxx字段，减少xxx字段

重跑数据/追溯数据

否

定时任务

否

每天定时同步一次

VIP功能限制

否

VIP2及以上用户可用

权限变更

否

增加xx权限设置

店铺授权范围变更

否

需要xxx权限，用户需要重新授权

撰写帮助文档

否

若是，备注是新增/更新，并@【赵朴】

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

无

运营推广

否

灰度测试

否

随机抽取10%用户

