# 1 背景

upseller目前使用的mysql数据库基本上一个实例上存在两个schema，每个实例磁盘总容量6T，当前部分实例磁盘总容量已超过上限的80%，

DB: us-shard5 当前配置：8C16G 磁盘：6000G 利用率：83.782%

DB: us-shard6 当前配置：8C16G 磁盘：6000G 利用率：84.209%

DB: us-shard3 当前配置：8C16G 磁盘：6000G 利用率：86.575%

DB: us-shard2 当前配置：8C16G 磁盘：6000G 利用率：84.855%

因此为了为了满足数据库的读写性能及磁盘的自动扩容需求，需要将数据库实例进行拆分

# 2 目标

将数据库的实例由8个实例拆分成16个实例，原先1个实例2个schema拆分后1个实例1个schema

停机时间期望在5个小时（实操4小时内+1小时buffer）

开始-结束: 2026-01-20 10:00到2026-01-20 15:00

# 3 新数据库域名替换

需要替换的服务（upseller-app、upseller-cron、upseller-mgmt、1、upseller-invoince-cron、upseller-cpa、面单服务）

修改分支：feature/wip-spilt-database

| 分库 | 域名 | IP地址 | 负责人 | upseller_10 | sp-prod-us-shard-09.mysql.com | 10.28.1.11 | 徐洋洋 | upseller_90 | sp-prod-us-shard-10.mysql.com | 10.28.1.12 | 徐洋洋 | upseller_50 | sp-prod-us-shard-11.mysql.com | 10.28.1.13 | 徐洋洋 | upseller_d0 | sp-prod-us-shard-12.mysql.com | 10.28.1.14 | 徐洋洋 | upseller_30 | sp-prod-us-shard-13.mysql.com | 10.28.1.15 | 徐洋洋 | upseller_b0 | sp-prod-us-shard-14.mysql.com | 10.28.1.16 | 徐洋洋 | upseller_70 | sp-prod-us-shard-15.mysql.com | 10.28.1.17 | 徐洋洋 | upseller_f0 | sp-prod-us-shard-16.mysql.com | 10.28.1.18 | 徐洋洋 |
分库

域名

IP地址

负责人

upseller_10

sp-prod-us-shard-09.mysql.com

10.28.1.11

徐洋洋

upseller_90

sp-prod-us-shard-10.mysql.com

10.28.1.12

徐洋洋

upseller_50

sp-prod-us-shard-11.mysql.com

10.28.1.13

徐洋洋

upseller_d0

sp-prod-us-shard-12.mysql.com

10.28.1.14

徐洋洋

upseller_30

sp-prod-us-shard-13.mysql.com

10.28.1.15

徐洋洋

upseller_b0

sp-prod-us-shard-14.mysql.com

10.28.1.16

徐洋洋

upseller_70

sp-prod-us-shard-15.mysql.com

10.28.1.17

徐洋洋

upseller_f0

sp-prod-us-shard-16.mysql.com

10.28.1.18

徐洋洋

[画板/思维导图]

# 4 当天仅运行一次的定时任务

## 4.1 app定时

[附件: app所有定时任务当天执行一次.xlsx]

## 4.2 后台定时

[附件: 后台所有定时任务当天执行一次.xlsx]

## 4.3 发票定时

[附件: 发票所有定时任务当天执行一次.xlsx]

# 5 操作步骤

## 5.1 前置操作

此操作不停机

| 序号 | 执行事项 | 备注 | 执行人 | 确认人 | 执行完成 | 1 | 数据库存量同步 | DTS存量同步 | 周少洪 | 谢良有 |  | 2 | 数据库增量同步 | DTS增量同步，确保新实例数据已追平 | 周少洪 | 谢良有 |  | 3 | 开发修改代码mysql的连接配置 | 新实例的域名提前替换，以第三点域名为准需要修改的服务有(upseller-app、upseller-mgmt、upseller-print、upseller-cpa、upseller-invoice-cron、upseller-cron) | 徐洋洋 | 周少洪 |  | 4 | 定时服务的cpu、内存资源扩容 | 当天拆库需要停止定时任务，拆完后当天的定时任务重跑比较集中，拆库前可先临时对定时服务的cpu、内存升级包括jvm内存升级 | 周少洪 | 谢良有 |  | 5 | 发票域名反向代理关闭 | 发布通告 发票openapi服务在2025-01-20 10:00  到 2025-01-20 15:00不可用 | 徐洋洋 | 徐洋洋 |  |
序号

执行事项

备注

执行人

确认人

执行完成

1

数据库存量同步

DTS存量同步

周少洪

谢良有

2

数据库增量同步

DTS增量同步，确保新实例数据已追平

周少洪

谢良有

3

开发修改代码mysql的连接配置

新实例的域名提前替换，以第三点域名为准

需要修改的服务有

(upseller-app、upseller-mgmt、upseller-print、upseller-cpa、upseller-invoice-cron、upseller-cron)

徐洋洋

周少洪

4

定时服务的cpu、内存资源扩容

当天拆库需要停止定时任务，拆完后当天的定时任务重跑比较集中，拆库前可先临时对定时服务的cpu、内存升级包括jvm内存升级

周少洪

谢良有

5

发票域名反向代理关闭

发布通告 发票openapi服务在2025-01-20 10:00  到 2025-01-20 15:00不可用

徐洋洋

徐洋洋

## 5.2 开发测操作

| 序号 | 执行事项 | 备注 | 预计耗时 | 执行人 | 确认人 | 完成时间 | 1 | 当天封板（紧急问题除外） | 2025-01-20 10:00  到 2025-01-20 15:00 停服停服公共、QA控制发版 | 5分钟 |  |  |  | 2 | nginx 挂停机页面    https://app.upseller.com    https://cpa.upseller.com    https://up-manage.meiyunji.net | 前端与产品沟通停机页面格式 | 10分钟 |  |  | 10:04 | 3 | 切断发票服务openapi反向代理https://openapi.upseller.com/open-api/v2 https://openapi.upseller.com/open-api/v1 | 运维操作 | 5分钟 | 周少洪 | 谢良有 | 9:59 | 4 | 关闭linux crontab任务 | 运维操作，预计耗时5分钟 | 5分钟 | 周少洪 | 谢良有 | 10:00 | 5 | 关闭xxljob任务调度中心 | 运维操作 | 5分钟 | 周少洪 | 谢良有 | 10:02 | 6 | nacos配置将TD-SQL查询开关关闭 | 配置项td-sql.data-model.warehouse-sale.enable=truetd-sql.data-model.customer-sale.enable=truetd-sql.data-model.product-sale.enable=truetd-sql.data-model.product-variation-sale.enable=truetd-sql.data-model.order-track.enable=false | 1分钟 | 徐洋洋 | 徐洋洋 | 10:00 | 7 | 停止以下服务（alpha、prod）环境1 upseller-app2 upseller-mgmt3 upseller-file-ops4 upseller-cpa5 upseller-invoice6 upseller-invoice-cron7 upseller-cron | 1 使用主库的服务不需要停后端:服务有upseller-webhook（主库）前端:帮助文档 、帮助文档 （内部）、blog2 kafka只需要停止消费者，消息先积压在kafka中 | 5分钟 | 周少洪 | 谢良有 | 10:11 | 8 | 确认分库实例是否没有新的数据写入 | 运维验证 | 10分钟 | 周少洪 | 周少洪 | 10:19 | 9 | 验证mysql新旧实例的数据一致性（分库） | 运维脚本验证，预计20分钟 | 20分钟 | 周少洪 | 周少洪 | 10:40t_app_notice_log目标库比源库数据量大，暂不影响迁移 | 10 | 新库t_inventory_message_push创建索引uk_p_s_p_v_s | 运维脚本验证，预计5分钟 | 5分钟 | 周少洪 | 谢良有 | 10:48 | 11 | 停止DTS增量同步mysql任务 | 运维脚本验证，预计5分钟 | 5分钟 | 周少洪 | 谢良有 | 10:51 | 12 | 修改数据库安全配置，开启ssl | 运维脚本验证，预计5分钟 | 5分钟 | 周少洪 | 谢良有 | 10:55主库10:53:43 有连接异常日志，影响16s | 13 | 私有DNS修改新数据库域名指向新的数据库ip。 | 运维脚本验证，预计5分钟 | 5分钟 | 周少洪 | 谢良有 | 11:01 | 14 | alpha环境启动后端服务(upseller-app、upseller-mgmt、upseller-file-ops、upseller-cpa、upseller-invoice、upseller-invoice-cron、upseller-cron) | alpha环境 | 5分钟 | 周少洪 | 周少洪 | 11:05 | 15 | 测试alpha环境各个模块的核心功能是否正常 | 测试验证公共、订单、产品库存、发票等核心模块功能是否正常 | 1小时 |  |  | 11:54 | 16 | prod环境启动后端服务(upseller-app、upseller-mgmt、upseller-file-ops、upseller-cpa、upseller-invoice、upseller-invoice-cron、upseller-cron)服务启动 | 生产环境 | 5分钟 | 周少洪 | 谢良有 | 12:09 | 17 | 启动并检查的xxljob定时任务中心 | 10分钟 | 5分钟 | 周少洪 | 周少洪 | 12:14 | 18 | 开启nginx反向代理去除停机页面（包含小黄条） | 运维操作 | 10分钟 | 邓全华 | 徐洋洋 | 12:15 | 19 | 发票openapi还原反向代理 | 运维操作 | 5分钟 | 周少洪 | 周少洪 | 12:15 | 20 | 当天的定时任务重新执行一遍 | 开发操作 | 10分钟 | 徐洋洋 | 徐洋洋 |  | 21 | 观察数据库的连接情况 | 运维脚本验证，预计5-10分钟 | 5分钟 | 周少洪 | 周少洪 |  | 22 | 修改 linux crontab定时任务（要改数据库指向） |  | 5分钟 | 周少洪 | 谢良有 |  | 23 | 开启 linux crontab定时任务 | 运维操作，预计10分钟 | 5分钟 | 周少洪 | 周少洪 |  | 24 | yearning添加新数据源 | 运维操作 | 10分钟 | 周少洪 | 谢良有 |  |
序号

执行事项

备注

预计耗时

执行人

确认人

完成时间

1

当天封板（紧急问题除外）

2025-01-20 10:00  到 2025-01-20 15:00 停服

停服公共、QA控制发版

5分钟

2

nginx 挂停机页面

    https://app.upseller.com

    https://cpa.upseller.com

    https://up-manage.meiyunji.net

前端与产品沟通停机页面格式

10分钟

10:04

3

切断发票服务openapi反向代理

https://openapi.upseller.com/open-api/v2 https://openapi.upseller.com/open-api/v1

运维操作

5分钟

周少洪

谢良有

9:59

4

关闭linux crontab任务 

运维操作，预计耗时5分钟

5分钟

周少洪

谢良有

10:00

5

关闭xxljob任务调度中心

![VtBEdaoPuob0.png](images/VtBEdaoPuob0.png)

运维操作

5分钟

周少洪

谢良有

10:02

6

nacos配置将TD-SQL查询开关关闭

配置项

td-sql.data-model.warehouse-sale.enable=true

td-sql.data-model.customer-sale.enable=true

td-sql.data-model.product-sale.enable=true

td-sql.data-model.product-variation-sale.enable=true

td-sql.data-model.order-track.enable=false

1分钟

徐洋洋

徐洋洋

10:00

7

