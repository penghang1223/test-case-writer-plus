# 背景

大量的慢sql

select distinct(puid) from t_shop

![DhTAd1aPAoHK.png](images/DhTAd1aPAoHK.png)

# 慢sql现状

## 1 使用场景

1.1 数据统计（销售业绩、产品销量）全平台全用户统计数据

![TVHcdrujeo6u.png](images/TVHcdrujeo6u.png)

## 2 慢sql分析

该查询的sql从用户店铺表查询数据且不带条件，查询扫描的行数是非常大的，另外还有puid的去重

## 3 优化分析

这段sql的真实用途是在数据模块全平台全用户统计用户的销售数据和产品销量，且业务上又是定时任务每5分钟查询这个sql，查询频率高，优化建议是利用缓存做查询优化，配合业务代码改造

![DnoddMAQYoE0.png](images/DnoddMAQYoE0.png)

# 优化

## 1 缓存优化

建立用户puid缓存，初始化时将45天登陆过的用户且有店铺puid缓存，不需要缓存全部puid

在店铺授权成功时记录用户puid缓存

![FQqpdsyMSonb.png](images/FQqpdsyMSonb.png)

原puid从t_shop表查出来的puid数量为12w+

![RUBKdAd3jouB.png](images/RUBKdAd3jouB.png)

redis存储合理有效的数据能过滤掉将近2/3的无效数据

## 2 缓存结构设计

为防止缓存的value过大造成redis大key，可将用户pudi按平台分组，每个平台一个key

例如: 

puid:cache:upseller_00-> 1,2,3

puid:cache:upseller_10-> 4,5,6

建立16块

2.1 查询所有平台用户，同时遍历shopee和mercado的puid，兼容场景

![UltIdNz3aorG.png](images/UltIdNz3aorG.png)

2.2 支持按平台查询用户puid

![U01AdIycVomE.png](images/U01AdIycVomE.png)

推荐使用redis的zset数据结构，单纯的使用set或list，一次性取出所有用户puid的时间复杂度时o(N),zset结构可以利用zrangebyScore做分页查询，防止redis出现阻塞

ZSET

Key: puid:cache:shopee

value：{

Puid -> score

}

## 3 缓存新增入口

3.1 用户店铺授权时新增缓存数据

3.2 用户添加手工店铺的时候新增缓存数据

3.3 用户登录时有条件新增,登录后判断用户puid是否在缓存中，无则新增有则忽略，同时异步去做数据统计统计的时间范围为上一次的登录时间和当前登录时间之间的数据

## 3 缓存定期更新

每周一次的更新将30天内登录过的用户缓存，定期刷新缓存避免缓存不需要的puid

## 4 增加工具接口手动刷新缓存

为防止数据异常增加手动刷新缓存的方法将数据从mysql恢复到缓存

## 5 查询优化

数据库的puid查询

List<Integer> userList = shopDao.getPuidByPlatform(null);改为查询redis

建议封装usercacheservice，提供两个方法查询所有平台用户及查询特定平台的用户puid，方法内部操作缓存对上层业务无感知

## 6 Mysql主键深度分页查询t_user

# 消息轮询接口查询性能优化

# 背景

nginx大量499报错

![FYJqdreKKoOO.png](images/FYJqdreKKoOO.png)

# 现状

接口已经优化过一次，详情看

![BQRmdswCuodv.png](images/BQRmdswCuodv.png)

![AQBxdYhGeo5w.png](images/AQBxdYhGeo5w.png)

目前数据库CPU利用率较高，而连接利用率偏低。对于DB层来说，总体性能瓶颈不在于并发连接的数量，而在于每个连接正在执行的SQL查询本身。增加APP工程的druid连接池连接数，可能会增大CPU压力，存在一定风险。

![OT1wd5J1Vo0x.png](images/OT1wd5J1Vo0x.png)

查询druid相关日志，没有配置打印连接数相关日志，只看到有连接超时断开报错，没用证据说明是连接数导致的慢接口，也可能是其他慢查询影响，导致无法获得足够的CPU时间片和磁盘响应导致的。

# 优化

1、对消息表t_message_notification和t_message_sub_notification的insert与update操作加一个redis标识key=upseller:notificatication:{uid} value:1（0-数据未变更，1-数据发生变更）

2、对于第一次进入upseller页面的用户：

前端带上参数 forceFlag（0-非强制，1-强制查询），后端查询数据库，将redis标识置为0

3、对于非第一次进入upseller页面的用户：

前端轮询时，后端先查询redis， value判断等于1再去查询数据库，然后将value置为0。

若value等于0则直接返回前端，让前端继续使用本地缓存的数据，不去查询数据库

