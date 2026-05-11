1.需求链接：

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001054526

2.功能：

1.shopee-sdk新增接口

2.授权FBS打标：shopee店铺新增/刷新授权，调用v2.shop.get_shop_info判断店铺是否平台仓店铺，平台仓店铺：PFF - FBS Shop，并记录FBS标识

3.定时任务-增量/全量店铺FBS打标：每日对增量店铺进行平台仓店铺判断，并记录标识

4.库存清单同步：针对FBS店铺，进行库存清单信息同步

5.库龄同步：针对FBS店铺，进行库存清单信息同步

6.库存清单页面查询

7.库存清单页面汇总信息查询

8.库存清单导出

9.库龄页面查询

10.库龄页面汇总信息查询

11.库年龄页面导出

3.方案设计

3.1.FBS打标

![IwQRdbZUFoBe.png](images/IwQRdbZUFoBe.png)

3.2.同步

![T63mdl4qWoCY.png](images/T63mdl4qWoCY.png)

注意点：

1.手动同步针对puid+shopId加锁，防止并发同步

2.分页调用sdk，按批次同步，减少内存占用，平台上限分页大小100

3.数据唯一标识：mtsku_id+whs_id、shop_item_id+shop_model_id+whs_id，根据需求中查询情况进行唯一索引设计shop_item_id+shop_model_id+whs_id

4.单品和变种的响应结构

店铺信息

单品

多变种

4.数据库表结构设计

1.shopeeFbs库存清单表-分库不表

1.shopeeFbs库龄表-分库分表

3.店铺表新增fbs店铺标记

4.新表序列

5.索引

5.1.店铺表-主库

5.2.库存清单和库龄-分库分表

