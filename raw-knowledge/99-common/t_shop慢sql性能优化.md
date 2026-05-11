# 1 背景

线上mysql主库存在慢sql

select distinct(puid) from t_shop

上述慢sql每次需要扫描全表且在mysql内存使用临时表做数据去重逻辑，触发的频率是每五分钟执行一次

![YiGod0kl4ogl.png](images/YiGod0kl4ogl.png)

# 2 使用场景

数据统计（销售业绩、产品销量）全平台全用户统计数据，由定时任务每5分钟执行一次，每5分钟就会触发一次

上述慢sql，业务高峰期例如大促期间可能会阻塞mysql主库的cpu有严重性能隐患

| 任务名 | jobhandler | 执行频率 | 描述 | 影响功能模块 | 工具接口 | 首页订单数据统计 | syncOrderStatJob | 每天一次 | 全平台全用户统计 |  | /api/crontab/sync-order-statistics?puid=132633&platform=tiktok&beginTime=2025-11-17&endTime=2025-11-18&poolSize=1 | 订单销量五分钟统计 | syncOrderStatCloneJob | 每5分钟执行一次 | 全平台全用户统计 | 1移动app端2 销售报表-业绩概览3 销售报表-销售业绩 | /api/crontab/sync-order-statistics?puid=132633&platform=tiktok&beginTime=2025-11-17&endTime=2025-11-18&poolSize=1 | 同步订单小时销售额 | syncOrderStatPerHourJob | 每小时一次 | 全平台全用户统计 | 移动端 | /api/crontab/sync-order-sale-per-hour?puid=132633&platform=tiktok&beginTime= 2025-11-18&endTime= 2025-11-18&poolSize=1 | 产品销量统计 | syncProductSaleStatJob | 每天一次 | 全平台全用户统计 | 销售报表销量统计 | /api/crontab/sync-prod-sale-statistics?poolSize=6&beginTime=2025-07-23&endTime=2025-07-24&platform=tiktok&puid=132633 | 产品销售额五分钟统计 | syncProductSaleStatCloneJob | 每5分钟执行一次 | 全平台全用户统计 |  | /api/crontab/sync-prod-sale-statistics?poolSize=6&beginTime=2025-07-23&endTime=2025-07-24&platform=tiktok&puid=132633 | 变种销量统计 | syncVariationSaleStatJob | 每天一次 | 全平台全用户统计 | 产品销量-按变种 | /api/crontab/sync-variation-sale-statistics?poolSize=6&beginTime=2025-01-01&endTime=2025-02-01&platform=mercado | 变种销售额五分钟统计 | syncProductSkuSaleStatCloneJob | 每5分钟执行一次 | 全平台全用户统计 |  |  | 客户分布统计 | orderCustomerStatisticsJob | 每天执行一次 | 全平台全用户统计 | 销售报表-客户分布 | /api/crontab/sync-order-customer-distribution?puid=132738&platform=tiktok&beginTime=2025-10-10&endTime=2025-10-11 | 发货统计每日任务 | dailyDeliverStatJob | 每天执行一次 | 全平台全用户统计 | 经营报表-发货统计 |  | 发货统计5分钟定时任务 | deliverStatJob | 每5分钟执行一次 | 全平台全用户统计 | 经营报表-发货统计 |  | 定期删除用户操作日志任务 | userOperateLogDeleteJob | 每天执行一次 | 全平台全用户 | 每天执行一次删除6个月前的操作日志 |  |
任务名

jobhandler

执行频率

描述

影响功能模块

工具接口

首页订单数据统计

syncOrderStatJob

每天一次

全平台全用户统计

![O0Kedb9FroLu.png](images/O0Kedb9FroLu.png)

/api/crontab/sync-order-statistics?puid=132633&platform=tiktok&beginTime=2025-11-17&endTime=2025-11-18&poolSize=1

订单销量五分钟统计

syncOrderStatCloneJob

每5分钟执行一次

全平台全用户统计

1移动app端

2 销售报表-业绩概览

3 销售报表-销售业绩

/api/crontab/sync-order-statistics?puid=132633&platform=tiktok&beginTime=2025-11-17&endTime=2025-11-18&poolSize=1

同步订单小时销售额

syncOrderStatPerHourJob

每小时一次

全平台全用户统计

移动端

/api/crontab/sync-order-sale-per-hour?puid=132633&platform=tiktok&beginTime= 2025-11-18&endTime= 2025-11-18&poolSize=1

产品销量统计

syncProductSaleStatJob

每天一次

全平台全用户统计

销售报表销量统计

/api/crontab/sync-prod-sale-statistics?poolSize=6&beginTime=2025-07-23&endTime=2025-07-24&platform=tiktok&puid=132633

产品销售额五分钟统计

syncProductSaleStatCloneJob

每5分钟执行一次

全平台全用户统计

![HusxdnVinoAZ.png](images/HusxdnVinoAZ.png)

/api/crontab/sync-prod-sale-statistics?poolSize=6&beginTime=2025-07-23&endTime=2025-07-24&platform=tiktok&puid=132633

变种销量统计

syncVariationSaleStatJob

每天一次

全平台全用户统计

产品销量-按变种

/api/crontab/sync-variation-sale-statistics?poolSize=6&beginTime=2025-01-01&endTime=2025-02-01&platform=mercado

变种销售额五分钟统计

syncProductSkuSaleStatCloneJob

每5分钟执行一次

全平台全用户统计

![MCoNdcm8Von2.png](images/MCoNdcm8Von2.png)

客户分布统计

orderCustomerStatisticsJob

# 3 代码分析

![N9NQdZUevo9T.png](images/N9NQdZUevo9T.png)

## 3.1 代码性能瓶颈分析

1 sql本身存在返回行数过大且mysql使用了临时表做去重，整体sql耗时在3s左右

![J72Zdo3Mno4R.png](images/J72Zdo3Mno4R.png)

2 这段代码是由xxljob分片执行的，目前共有12个分片，代码逻辑是每个分片只处理puid的hash是在当前分片的数据，所以有很多的puid查出来是无用的

3 每5分钟触发一次有性能缺陷的sql无疑是加重了mysql的cpu和内存负担，大促期间可能会阻塞mysql

# 4 优化建议

## 4.1 使用主表t_user的puid范围查询+xxljob分片查询

t_user表目前用户的puid是使用自增主键，当前数据量是201587，结合当前xxljob的12个分片可将数据做分片查询，这样既能利用id范围查询的sql又是同时又能提高查询的吞吐量

举个例子

数据量t_user的puid最大值201587 ,xxljob的分片是12个分片，那么

分片1的查询的id的起始id为1-16798

分片2的查询的id的起始id为16799-33596

分片3的查询的id的起始id为33597-50394

...

倒数第二个分片 167981-184778

最后一个分片处理184779-201587

以此类推

每个分片内部目前又开启了10个线程，可将数据在进行一次细粒度的拆分，例如分片1的查询的id的起始是1到20000

那么分片1的10个线程又可以做如下拆分

线程1查询where id between 1 and 2000

线程2 查询where id between 2001 and 4000

以此类推

此时mysql的sql效率能达到最优解

![DFmBdVJAoof8.png](images/DFmBdVJAoof8.png)

区分度100%，使用索引覆盖，每次查询数据的区间是2000，所以mysql每次只需要扫描2000左右

此方案的优势是将mysql的查询优化到最高效率同时又能提高查询的并发度，10个分片+每个分片10个线程的情况下理论上极端情况下会是100个并发

### 4.1.1均匀分片算法

![PRbYdiLBEoRJ.png](images/PRbYdiLBEoRJ.png)

线程分片算法类似以线程维度10个线程分别处理各自区间的id

### 4.1.2 maxPuid做缓存定期更新缓存

分片调度时每次执行以下代码会有问题，用户最大id是在持续增长的计算出来的shardBatch 不准确，会造成用户id

重复

int maxPuid = userDao.getMaxPuid();

int shardBatch = maxPuid / shardingTotal;

改进逻辑是

maxPuid 从缓存查询，每次更新时由最后一个分片执行mysql和缓存数据的对比更新，伪代码如下

int maxPuid = RedisUtil.getMaxPuid();

![B6g8ddwJ7oMl.png](images/B6g8ddwJ7oMl.png)

## 4.2 单机单线程深度分页查询t_user表

数据量200000每次分页查2000使用id做深度分页

 explain select puid from upseller.t_user where  puid > 0 limit 2000

![Tu17dW3vsowV.png](images/Tu17dW3vsowV.png)

虽然区分度也较高，但是每次扫描的行数也要达到将近10w，单线程查询需要100次io，12个分片查询需要1200次IO，效率较低

单机单线程深度分页能解决的问题是避免单次返回的12万+的数据，但解决不了无用的puid的查询问题

