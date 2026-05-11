⽂档作者：胡海金

评审时间：2023-09-19

参与评审：胡海金

1. 需求概述
1.1 背景
Mercado可刊登预售产品，产生预售订单，目前进入【风控中】状态；影响：
①用户在Upseller正常订单处理流程里，无法看到该订单，容易造成漏单情况；
②用户在upseller 无法区分哪些单是预售单
③预售单无法提前在upseller处理；（目前没发现接口确认到货）
![TFhPd6PuWoee.png](images/TFhPd6PuWoee.png)

后台流程：①提前确认有货 — 正常打单 ； ② 直到预售期到期，mercado自动扭转订单状态，“I already have the product”变更为“Print Label”

1.2 需求⽂档
https://www.tapd.cn/66310825/prong/stories/view/1166310825001038522?from=wxnotification&corpid=ww1bee0785b3ed1719&agentid=1000004&jump_count=1&qy_private_corpid=

1.3 TAPD链接
https://www.tapd.cn/66310825/prong/stories/view/1166310825001038522?from=wxnotification&corpid=ww1bee0785b3ed1719&agentid=1000004&jump_count=1&qy_private_corpid=

1.4 影响范围

影响到同步订单，上传发票，安排发货

1. 技术⽅案
2.1 涉及技术和服务
技术：Java、MySQL
服务：app、定时
第三⽅：mercado
2.2 架构图/流程图/思维导图等

无

2.3 数据库ER图

无

2.4 数据库表设计

不涉及到改动

2.5 性能评估

预估对线上负载和性能的影响?

无大影响

2.6 灰度⽅案

无

1. 接⼝设计
3.1 主项⽬接⼝
无参数变动
3.2 内部服务接⼝

无

3.3 第三⽅接⼝

orders/search?seller=

1. 数据处理
4.1 初始化数据
无
4.2 历史数据

只针对新订单

4.3 定时任务

无

1. 开发周期
5.1 ⼈⼒和排期
[嵌入表格]

1. 上线⽅案
注：可在开发完成后补充！
6.1 新增/修改数据库表

⽆

6.2 权限配置

⽆

6.3 上线服务和顺序

⽆

6.4 定时任务

⽆

6.5 执⾏脚本

⽆

1. 待办清单
可⽤于记录开发过程中遇到的问题和待办事项，防⽌遗忘，并标记待处理⼈和处理状态。
2023-09-19：
(1) 列表展示预售标识---已完成 胡海金
(2) 同步接口改造---已完成 胡海金
(3) 上传发票和安排发货---已完成 胡海金
