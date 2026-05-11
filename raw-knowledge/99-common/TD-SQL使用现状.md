# 1 问题场景

## 1.1 大数据下的模糊查询

当前系统针对数据量大的表，目前采用的是mysql有限的索引+页面功能的限制，例如左模糊/右模糊/全模糊

tdsql-c是否适合解决这一类的查询场景，还是说使用elasticsearch是长期解决方案？

## 1.2 数据点查

对于数据量大但边缘化的业务同时又很高频的查询，目前是将表同步至TDSQL-C只读分析引擎，业务查询根据业务ID定向查询，对于这一块的业务采用TD-SQL是否是一个最优解呢？采用td-sql-c 只读实例

注：标红的是四个独立的产品

云数据库 mysql（物理服务器）

mysql只读实例（就是加了一个从库）

 只读分析（就是加了一个列式存储的实例）

TdSql-c mysql （云原生存算分离，网络存储）

    只读实例

    只读分析引擎

## 1.3 T+1 报表统计分析

当前系统的报表采用的是T+1模式的离线统计形成数据报表（内存+mysql计算），外加页面实时查询

数据报表迁移至TD-SQL后（全量用户），在数据量大的情况下，实测页面响应提升5倍左右

1. 报表明细查询(常用查询+自定义查询)
1. top N的数据查询统计
1. 数据趋势计算场景
这个场景使用tdsql-c是否最优？是否需要进入数仓方案（WeData+Doris）？

# 2 报表统计分析架构

[画板/思维导图]

# 3 TD-SQL客户端连接数现状

| 服务 | 节点数 | 连接数/每台 | 总连接数 | upseller-app | 14 | 15*16 | 3360 | upseller-cron | 10 | 5*16 | 800 | upseller-mgmt | 1 | 5*16 | 80 | upseller-file-ops | 4 | 5*16 | 320 | upseller-alpha | 8 | 5*16 | 640 |
服务

节点数

连接数/每台

总连接数

upseller-app

14

15*16

3360

upseller-cron

10

5*16

800

upseller-mgmt

1

5*16

80

upseller-file-ops

4

5*16

320

upseller-alpha

8

5*16

640

连接TD-SQL的所有服务的客户端总连接数一共: 5200

从当前的架构上来看目前非必要连接td-sql的服务是 upseller-cron,upseller-mgmt,upseller-file-ops

可减少连接数1200

# 4 当前架构存在的问题

1. td-sql连接不是很稳定，上线后会出现sql运行超时问题
1. 不是很清楚td-sql的连接限制是什么，例如上限达到多少会影响客户端的查询
1. mysql做了分库分表后通过sharding-jdbc做了查询路由，tdsql也做了分库分表，采用sharding-jdbc后，客户端连接数会翻倍，最大连接数15 * 16(分库数) = 240（单节点）集群多节点部署会耗费更多的资源
1. 目前是采用只读分析引擎，同样的数据mysql和tdsql各存储一份，采用了tdsql后mysql的磁盘压力并不会缓解
1. 报表类的统计分析有以下场景固定查询一周、一个月、三个月的销量报表，不太清楚td-sql能否提供像apache doris或clickhouse那样的预聚合视图或物化视图进一步提高OLAP场景的分析能力
![P2WtdSwveoSl.png](images/P2WtdSwveoSl.png)

1. 能否给一份TD-SQL版本的OLAP应用的最佳实践？
