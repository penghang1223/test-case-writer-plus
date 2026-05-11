1、需求链接：https://www.tapd.cn/66310825/prong/stories/view/1166310825001047478

2、流程图

![CPwKd4B0ioCn.png](images/CPwKd4B0ioCn.png)

3、影响范围

（1）APP移动端数据看板的折线图数据

（2）APP移动端按店铺和产品订单量、销售额展示

（3）展示的总订单额、总订单量和增长率

4、技术方案
（新增接口）
api/mobile/products/statistics-summary
入参：Integer puid， List<Long> shopIdList，Date currentTime;
返回值：
orderPerHourStatisticsDTO{
perHourVo: {perHourSaleAmount0 , perHourSaleAmount1, perHourSaleAmount2...}; // 至今每小时销售额
yesPerHourVo: {perHourSaleAmount0 , perHourSaleAmount1, perHourSaleAmount2...}; // 昨日每小时销售额
yesterdayOrderNum , // 昨日订单数量
yesterdaySaleAmount , // 昨日销售数额
todayOrderNum , // 至今订单数量
todaySaleAmount ,// 至今销售数量
}
（现有接口）
店铺销量汇总：api/statistics/sale-data/list-shop
(t_order_statistics_summary)
入参：

![ICHddF6MFouJ.png](images/ICHddF6MFouJ.png)

产品销量汇总：api/statistics/product-sale-all-list (t_product_statistics_summary)
入参：

![XJWPdSM0voRu.png](images/XJWPdSM0voRu.png)

（定时任务现有一个：syncOrderStatJob 【一天执行一次】）

进行更新现有的t_order_statistics_summary表

（新增定时任务：syncOrderPerHourJob【暂定：一小时执行一次】）

方案：

1、需要新建一个表，每一个小时去将t_order表中的数据进行按小时分组，按以下表结构储存在t_order_data_dashboard_summary中，只存储七天的数据在新表中，经营看板的数据查询使用新的表

新表：t_order_data_dashboard_summary

2、使用现有的订单表t_order来进行数据统计，需要定时一小时去更新新创建的t_order_data_dashboard_summaryy表

3、短期方案：经营看板的的店铺销量统计、产品销量统计、变种产品销量统计先用目前现有的三个统计表进行数据展示：t_order_statistics_summary、t_product_statistics_summary、t_produuct_variation_statistics_summary，把现有的三个相关定时任务再创建一个定时任务副本进行跑数据，频率五分钟一次，原有的同步任务不改动，一起并存。

问题1：有哪些订单状态是不需要进行统计的，bigseller对于订单状态为cancel的不进行统计

问题2：现有的按店铺维度销售统计、按产品维度销售统计现有的是一天更新一次，产品需要看板的店铺和产品销量图都显示今天，要更改原有的更新频率

