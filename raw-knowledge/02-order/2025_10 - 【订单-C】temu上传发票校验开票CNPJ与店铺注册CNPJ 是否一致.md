# 一、需求背景

1、反馈人：曹成龙 墨墨

2、用户账号：27575

3、站点：BR

4、平台：

5、店铺/公司：

6、单据号：UPTXP477404

7、问题描述：安排发货的时候报错 cnpj不一致，现在不能修改发票重开，麻烦看下：: Temul:The CNPJ on the invoice does not match the current entity's CNPJ

![WfbDdBPsaoRK.png](images/WfbDdBPsaoRK.png)

原因：temu 先上传发票再安排发货，因平台校验发票CNPJ 是否与 平台店铺注册CNPJ 一致在安排发货流程，导致订单卡在待安排无法处理；需要技术手动打回待开票；

# 二、需求描述

方案一：针对Temu 平台，待安排新增【更多操作 > 打回待开票】

1、【待安排，安排失败】批量操作 新增【打回待开票】，操作顺序如下

![XzTWdanW0o93.png](images/XzTWdanW0o93.png)

2、单个操作，新增【打回待开票】，操作顺序如下

![ZxwldpQLEo0T.png](images/ZxwldpQLEo0T.png)

3、打回后操作，判断订单 = temu 且 在【待安排】子状态，可支持打回，其余情况toast 报错‘In [To Arrange] status, only support Temu orders move back to [Pending Invoice] status ’

【【订单】支持打回待开票】

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001050006

![GMG7dawNQoa7.png](images/GMG7dawNQoa7.png)

![VbnLdBZqYorI.png](images/VbnLdBZqYorI.png)

文案翻译：https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH85KKm62G1SwyH6gDgxi?scode=ABMAQQcHAAYnaZNQsyAAMA9AbzAH8&version=5.0.0.8611&platform=win&tab=BB08J2

