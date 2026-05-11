# 需求链接

https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001008253

# 三方物流 涉及流程

![B8cNdUfm6oWO.png](images/B8cNdUfm6oWO.png)

# 功能点，流程实现接口ITPLOfflineLogisticsService

![BjcWdwi10okn.png](images/BjcWdwi10okn.png)

- sdk编写
- 三方物流授权: 
安骏:授权成功后，需要调个接口物流单接口，验证token有效性

imile:授权成功即可。【维护logisticsProductCode ，后续推送订单需要，token有效期两小时，需要刷新token, 定时 + 接口即实刷新】

- 物流方式: 无接口，写死
安骏:  特快:Anjun Express，普快: Anjun Standard【写死】 -默认开票

 imile:默认写死，只有一个物流Imile Express

- 申请单号
- 获取面单
# 表结构变更

无，但是imile需要存logisticsProductCode,存到t_logistics_provider_auth表postage字段

![BtSBdqwujoRy.png](images/BtSBdqwujoRy.png)

## 影响范围

1. 第三方物流授权页：巴西增加 安骏 物流， 墨西哥新增 imile物流
1. 第三方物流详情页：增加 安骏 BR ，imile MX物流
1. 物流下拉列表增加安骏，imile物流，范围：
     1. 分配规则线下物流列表

     2. 物流筛选列表

     3. 待分配物流列表

     4. 三方仓切换后，可选择物流列表

     5. 安排发货，物流列表

1. 待审核物流判断：未命中物流，有授权第三方物流（增加 安骏，imile），则订单 进 待分配物流
1. 打印面单-增加面单类型
6.订单选中安骏，imile走订单流程

