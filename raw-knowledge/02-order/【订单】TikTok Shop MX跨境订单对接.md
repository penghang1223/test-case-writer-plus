# 需求链接

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001057090

# 需求范围：

- 授权：- - 主流程不变， 需要区别跨境店和本土店【嘉梁那边开发，新增一个构造函数，增加一个跨境字段，这样之前的产品模块就不用动。产品跨境接口路径都会变，所以先只影响订单】
使用了不同的开发者账号，需要适配。

- 订单同步、处理：- - 正常订单处理逻辑，和本土店无区别
- 增加拆单逻辑:- - 本期需求重点， 对接Tiktok的拆单逻辑， 同时包括 跨境和本土。
              - 在原同步逻辑基础上， 增加适配拆单的逻辑。

              - 增加手动拆单的操作，加状态流转。

              - 安排发货流程走通。

              - 我们系统的拆单操作日志。

拆单逻辑:

  平台订单号 放到 order_id，extend_id 放入拆单的packageId，每个packageId有状态，和主单状态映射到我们upseller保持一致。第一个packageId作为主单.【注意：单个订单不拆包，也会有packageId，也要放入到extend_id 字段去。shein的不拆单两个字段是一样的，tk不是，packageId和订单id不一样。】

![Qy0idoRFzoPP.png](images/Qy0idoRFzoPP.png)

其他注意点:

  原订单产品表里面按1个数量存，订单产品表要组合起来【原有逻辑】

![MA4ZdBW4yo8U.png](images/MA4ZdBW4yo8U.png)

![Eixydz1O3oPU.png](images/Eixydz1O3oPU.png)

  订单首次同步拆单流程

![GJVLdhgwWotF.png](images/GJVLdhgwWotF.png)

  订单更新同步拆单流程

![NVwsdY4SaopA.png](images/NVwsdY4SaopA.png)

## 表结构

执行原因: tk原表订单数据需要加split_or_combine_tag字段，t_order有个is_split（拆了之后要不要标识这个字段？）

分库：是

分表：是

执行SQL:

   ALTER TABLE t_tiktok_order_%s ADD split_or_combine_tag smallint not null DEFAULT '0' AFTER is_sample_order;

本次新增接口 :

1.获取是否可以拆单接口

2.拆单接口

3.安排发货，获取面单

测试范围:

本土，和跨境订单流程测试

开发周期：

周五提测【2025-08-08】

