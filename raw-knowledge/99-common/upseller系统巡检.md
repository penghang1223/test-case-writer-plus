# 1 背景

随着系统DAU急速增高，系统稳定性也面临着严峻的挑战，因此现阶段核心开发人员会通过日常巡检，来及时发现

系统中的一些问题，例如SLB 5xx和499状态码的高峰出错评论，app项目和定时服务的pod的cpu和内存资源、以及

系统空指针和sql异常情况、mysql的cpu和连接数使用情况，以及mysql出现的大扫描和大查询等，现状是每天人为的手工巡检太耗时间，因此想要做一个自动化巡检的python脚本

# 2 巡检内容

| 层级 | 监控大盘 | 链接 | 关注指标 | 网络层 | 网络核心指标监控看板（外网）网络CDN监控看板 | https://us-monitor.meiyunji.net/d/9r1nh5hNz/a-wang-luo-ceng-1-wang-luo-he-xin-zhi-biao-gong-wang?orgId=1 | 【总网流量指标】出包量、非活跃连接数【异常流量指标】CLB返回的5xx状态码、CLB返回的499状态码 | 应用层 | K8S核心指标监控看板JVM监控看板 | K8S核心指标监控看板链接https://us-monitor.meiyunji.net/d/kUF5xO2Nz/b-ying-yong-ceng-1-k8s-apphe-xin-zhi-biao?orgId=1jvm看板链接：https://cloud.tencent.com/login/subAccount?s_url=https%3A%2F%2Fconsole.cloud.tencent.com%2Fmonitor%2Fapm%2Fsystem%2Fapplication%3Ftab%3Djvm%26team%3Dapm-rXEyU7LcL%26rid%3D74%26from%3Dnow-15m%26to%3Dnow%26referer%3DH4sIAAAAAAAAA9PPzc%2FLLMkv0k8syNUvriwuSc3Vz8ksLrFPK8rPtc3LL9c1NM1VK8kHMdVKUhNzbYEKdYsiXCtDzX2SfdSKMlNszU0AmL2Eg0YAAAA%26service%3Dupseller-app | 【POD资源指标】CPU使用率（CPU Usage/Limit (%)）、内存使用率（Memory Usage/Limit (%)）、jvm fgc |  | 接口耗时&错误码排行看板服务异常监控看板发票错误码看板服务请求指标EdgeOne  单独账号 | 接口耗时&错误码排行看板https://us-monitor.meiyunji.net/d/YKWKKKgDk/cls?orgId=1服务异常监控看板https://cloud.tencent.com/login/subAccount?s_url=https%3A%2F%2Fconsole.cloud.tencent.com%2Fcls%2Fdashboard%2Fd%3Fid%3Ddashboard-b78e84d2-5196-4be8-8bf5-bc229a2ac8ad%26time%3Dnow-h%2Cnow%26timezone%3Dbrowser | 【服务健康指标】接口耗时、核心异常数量 | 中间件 | Kafka核心指标监控看板 |  | 【消息吞吐指标】分区当前未消费消息数、主题级别未消费消息个数、消费分组未消费消息数； |  | Redis核心指标监控看板 |  | 【POD资源指标】CPU使用率、内存使用率、连接数利用率【缓存健康指标】平均执行时延、读平均时延、慢查询、执行错误 |  | xxl-job核心指标监控 |  | 【任务健康指标】核心job调度结果、执行结果 | 数据层 | MySQL核心指标监控看板大于500万数据量表看板 |  | 【数据资源指标】连接数利用率【数据监控指标】慢查询数、全表扫描数 【数据监控指标】大查询N个（返回结果集10万+、20万+） |
层级

监控大盘

链接

关注指标

网络层

网络核心指标监控看板（外网）

网络CDN监控看板

https://us-monitor.meiyunji.net/d/9r1nh5hNz/a-wang-luo-ceng-1-wang-luo-he-xin-zhi-biao-gong-wang?orgId=1

【总网流量指标】出包量、非活跃连接数

【异常流量指标】CLB返回的5xx状态码、CLB返回的499状态码

应用层

K8S核心指标监控看板

JVM监控看板

K8S核心指标监控看板链接

https://us-monitor.meiyunji.net/d/kUF5xO2Nz/b-ying-yong-ceng-1-k8s-apphe-xin-zhi-biao?orgId=1

jvm看板链接：

https://cloud.tencent.com/login/subAccount?s_url=https%3A%2F%2Fconsole.cloud.tencent.com%2Fmonitor%2Fapm%2Fsystem%2Fapplication%3Ftab%3Djvm%26team%3Dapm-rXEyU7LcL%26rid%3D74%26from%3Dnow-15m%26to%3Dnow%26referer%3DH4sIAAAAAAAAA9PPzc%2FLLMkv0k8syNUvriwuSc3Vz8ksLrFPK8rPtc3LL9c1NM1VK8kHMdVKUhNzbYEKdYsiXCtDzX2SfdSKMlNszU0AmL2Eg0YAAAA%26service%3Dupseller-app

【POD资源指标】CPU使用率（CPU Usage/Limit (%)）、内存使用率（Memory Usage/Limit (%)）、jvm fgc

接口耗时&错误码排行看板

服务异常监控看板

发票错误码看板

服务请求指标EdgeOne  单独账号

接口耗时&错误码排行看板

https://us-monitor.meiyunji.net/d/YKWKKKgDk/cls?orgId=1

服务异常监控看板

https://cloud.tencent.com/login/subAccount?s_url=https%3A%2F%2Fconsole.cloud.tencent.com%2Fcls%2Fdashboard%2Fd%3Fid%3Ddashboard-b78e84d2-5196-4be8-8bf5-bc229a2ac8ad%26time%3Dnow-h%2Cnow%26timezone%3Dbrowser

【服务健康指标】接口耗时、核心异常数量

中间件

Kafka核心指标监控看板

【消息吞吐指标】分区当前未消费消息数、主题级别未消费消息个数、消费分组未消费消息数；

Redis核心指标监控看板

【POD资源指标】CPU使用率、内存使用率、连接数利用率

【缓存健康指标】平均执行时延、读平均时延、慢查询、执行错误

xxl-job核心指标监控

【任务健康指标】核心job调度结果、执行结果

数据层

MySQL核心指标监控看板

大于500万数据量表看板

【数据资源指标】连接数利用率

【数据监控指标】慢查询数、全表扫描数 

【数据监控指标】大查询N个（返回结果集10万+、20万+）

# 3 巡检报告

在巡检完成后需要形成一份报告作为邮件发送

| 层级 | 指标 | 异常说明 | 网络层 | 【异常流量指标】* CLB返回的5xx状态码：峰值 0 c/m，平均值：0 c/m <指标正常>* CLB返回的499状态码：峰值 0 c/m，平均值：0 c/m <指标正常> | 499错误码异常增多，接口耗时增加，分析中。对业务无影响，目前已恢复 | 应用层 | 【POD资源指标】* CPU使用率（CPU Usage/Limit (%)）：    1）upseller-app：峰值 3%，平均值：1%  <指标正常>    2)  upseller-cron：峰值 65.2%，平均值：40%   <指标正常>* 内存使用率（Memory Usage/Limit (%)）：    1）upseller-app：峰值 88.3%，平均值：85%  <指标正常>    2)  upseller-cron：峰值 93%，平均值：90% <指标正常>* jvm fgc：    1）upseller-app：0次    <指标正常>【服务健康指标】* 接口耗时排行：     1) over 30s top1: 无    2) over 60s top1: 无* 核心异常数量：   1) NullPointerException：0个 <指标正常>   2）ClassCastException：0个 <指标正常>   3）MysqlDataTruncation：0个 <指标正常>   4）TooManyResultsException：0个 <指标正常> | 1) /api/mercado/product/upload-image接口在耗时排行榜top30和top60都出现过，需要排查下具体原因 | 数据层 | 【数据资源指标】* 连接数利用率：峰值 23%，平均值：20%  <指标正常>【数据库监控指标】返回行数大于20万 <指标异常> | select  order_idfrom  t_order_item_relation_snapshot_7e_7fwhere  puid = 58181  and parent_sku_id in (？，？） and create_time > '2025-10-26 10:16:33' |
层级

指标

异常说明

网络层

【异常流量指标】

* CLB返回的5xx状态码：峰值 0 c/m，平均值：0 c/m <指标正常>

* CLB返回的499状态码：峰值 0 c/m，平均值：0 c/m <指标正常>

499错误码异常增多，接口耗时增加，分析中。对业务无影响，目前已恢复

应用层

【POD资源指标】

* CPU使用率（CPU Usage/Limit (%)）：

    1）upseller-app：峰值 3%，平均值：1%  <指标正常>

    2)  upseller-cron：峰值 65.2%，平均值：40%   <指标正常>

* 内存使用率（Memory Usage/Limit (%)）：

    1）upseller-app：峰值 88.3%，平均值：85%  <指标正常>

    2)  upseller-cron：峰值 93%，平均值：90% <指标正常>

* jvm fgc：

    1）upseller-app：0次    <指标正常>

【服务健康指标】

* 接口耗时排行： 

    1) over 30s top1: 无

    2) over 60s top1: 无

* 核心异常数量：

   1) NullPointerException：0个 <指标正常>

   2）ClassCastException：0个 <指标正常>

   3）MysqlDataTruncation：0个 <指标正常>

   4）TooManyResultsException：0个 <指标正常>

1) /api/mercado/product/upload-image接口在耗时排行榜top30和top60都出现过，需要排查下具体原因

数据层

【数据资源指标】

* 连接数利用率：峰值 23%，平均值：20%  <指标正常>

【数据库监控指标】返回行数大于20万 <指标异常>

select

  order_id

from

  t_order_item_relation_snapshot_7e_7f

where

  puid = 58181

  and parent_sku_id in (？，？） and create_time > '2025-10-26 10:16:33'

