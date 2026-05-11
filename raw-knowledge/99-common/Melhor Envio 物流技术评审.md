1. 准备：
开发者账号：配置授权回调地址（测试环境配置alpha，上线后 配置线上地址）

测试token：

mock数据准备：

 参考文档 ：Melhor Envio 接口调研

物流承运商增加类型：

![RvGAdabLCoZH.png](images/RvGAdabLCoZH.png)

表：

物流：

1. 第三方物流授权页：巴西增加 Melhor Envio 物流
1. 第三方物流详情页：增加 Melhor Envio BR 物流
1. 详情页增加修改接口：是否要求开票
1. 分配规则线下物流列表：增加 Melhor Envio物流列表
1. 物流下拉列表增加 Melhor Envio 物流，范围：
1. 分配规则线下物流列表
1. 物流筛选列表
1. 待分配物流列表
1. 三方仓切换后，可选择物流列表
1. 安排发货，物流列表
## 3. 授权

参考附件
授权：物流同步：获取物流列表去除statu: "available"，carrier=Azul Cargo

手动物流同步

![FXfjdRKyXopW.png](images/FXfjdRKyXopW.png)

1. 订单同步
1. 待审核物流判断：未命中物流，有授权第三方物流（增加 Melhor Envio），则订单 进 待分配物流
## 5. 安排发货，待打单

获取面单：

1. 调用购物车接口，返回id（记录在 t_order.forward_order_id）
1. 重量对应kg-----保留4位小数
2. 调用支付接口：入参（forward_order_id）， 返回运单号---- 待定
获取面单：

 1. 调用创建面单：入参（forward_order_id）

 2. 调用获取面单：入参（forward_order_id）， 返回面单

## 问题

问题1：开票设置：carrier=巴邮外，其他设置初始开票

 答：巴邮 Correios

问题2：非商业行为，待讨论？

 答：需要开票：false

 不需要开票：true
问题3：支付后，tracking、self_tracking两个字段，需验证哪个才是运单号？

 测试结果：两个字段值都为空

 答：tracking 对应的运单号， 通过webbook 获取，有时间差情况，1个工作日 ----- 已提工单，待反馈

保险金额：和发票金额一致，如果没有发票传订单金额。

问题4：打印原始面单不是 10x15，需要裁剪？ 裁剪规则？

 答：暂不处理

问题5：单位kg（需要验证），注意要换算，保留四位小数

 答：kg

备注：

 1. 更换物流，清除交易号

 2. 运单号申请失败，更换物流，查询一次支付接口，是否已支付成功，支持成功则不支持更换物流（给报错提示）

附件：

[附件: MelhorEnvio.drawio]

[附件: Melhor Envio 接口调研.md]

