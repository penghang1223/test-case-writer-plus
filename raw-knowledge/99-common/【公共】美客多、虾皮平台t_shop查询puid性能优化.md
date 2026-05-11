## 一、背景

APP定时任务，从店铺表通过平台查询所有绑定店铺的PUID，然后在内存中过滤分片要处理的PUID集合。获取用户PUIID的SQL，扫描行数多，查询慢

![NDk5dAymtoLZ.png](images/NDk5dAymtoLZ.png)

## 二、优化方案

1、通过深分页的方式，分批从店铺表中获取PUID

2、在数据库层面过滤当前分片要处理的PUID

SQL：

platform：要查询的平台

minPuid：当前批次开始PUID

maxPuid：当前批次结束PUID

totalIdx：定时服务总分片数

curIdx：当前节点分片索引

执行计划：

![Et1ndQGLToyQ.png](images/Et1ndQGLToyQ.png)

获取节点要处理的PUID：

节点要处理的PUID数量和耗时情况

![GttIdOsCOo2o.png](images/GttIdOsCOo2o.png)

影响范围：

1、同步Shopee评价 syncShopeeReplyJob、checkShopeeReplyJob ✅️

2、同步Tiktok面单 refreshGetTiktokOrderLabelJob✅️ 

3、同步Shopee店铺热门精选 shopeeTopPicksJob✅️

4、Shopee、Temu自动安排发货 autoOpenArrangeShipmentTemuJob、autoOpenArrangeShipmentShopeeJob✅️

5、Mercado同步店铺商户详情 mercadoShopReputationDetailsJob ✅️

6、Mercado同步店铺荣誉信息 mercadoShopReputationJob ✅️

7、同步Mercado问答 mercadoQuestionJob、mercadoQuestionCompensationJob ✅️

8、同步Mercado问答黑名单 mercadoBlacklistJob、mercadoOrderBlacklistJob ✅️

9、同步Mercado售后消息 mercadoSaleMessageJob ✅️

