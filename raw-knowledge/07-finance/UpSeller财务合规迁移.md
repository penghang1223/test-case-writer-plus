# 1.IP白名单梳理

公网出口IP

43.157.156.87、43.157.150.165、43.157.159.186、43.157.153.124、43.157.150.120

| 第三方平台 | 是否已配置 | dlocal | 是 | shopee | 是 | shein | 是 | webmania(开票) | 已通知修改 |
第三方平台

是否已配置

dlocal

是

shopee

是

shein

是

webmania(开票)

已通知修改

1、temu aws中间代理 https://b-global.upseller.com/openapi/router

2、ai消除笔服务请求，目前和bigseller共用一台服务，需要确认是否需要加白 https://xmmt-us.bigseller.com/inpaint

3、ML利润报表账单请求代理： global.rotating.proxyrack.net

4、获取巴西邮编代理： https://proxy.meiyunji.net/api/getProxy/gw/proxies?key=a5747a2338735f4f6d94b427c769a7c6ea7c48d0

5、采集代理： https://proxy.meiyunji.net/api/getProxy/gw/proxies?key=a5747a2338735f4f6d94b427c769a7c6ea7c48d0&type=us

6、邮件服务是否需要加白？

7、open AI的代理需要确认？代理地址：https://ds.upseller.com/compatible-mode/v1/chat/completions @雍钊

8、gpt  豆包模型是否需要加白需要确认 

豆包：https://ark.upseller.com/api/v3/chat/completions

gpt:https://upseller1126-sub-brs.openai.azure.com/openai/deployments/gpt-4o/chat/completions?api-version=2025-01-01-preview

## 1.1 IP白名单测试验证场景

公共组

1 dlocal支付

2 shopee同步订单

3 shein同步订单

4 美客多同步账单

5 同步美客多问答

6注册、登录、子账号

订单+发票组



产品组：

1、Temu平台接口请求（产品同步）

2、AI消除笔功能，AI更换背景

3、产品采集

4、AI推荐分类

5、Shein产品同步

6、Shopee产品同步

# 2 服务调用链

## 2.1 链路图

[画板/思维导图]

## 2.2 内部服务调用地址

| 服务调用者 | 服务提供者 | 调用地址 | Upseller-cronupseller-appupseller-cpa | upseller-ionvice | http://us-invoice.us-prod-1.svc.cluster.local:8001 | upseller-mgmt | upseller-app | http://10.1.10.40:10001 (旧alpha1的地址)http://10.28.10.102:10001(新alpha1的地址) |
服务调用者

服务提供者

调用地址

Upseller-cron

upseller-app

upseller-cpa

upseller-ionvice

http://us-invoice.us-prod-1.svc.cluster.local:8001

upseller-mgmt

upseller-app

http://10.1.10.40:10001 (旧alpha1的地址)

http://10.28.10.102:10001(新alpha1的地址)

## 2.3 业务服务部署顺序

基础服务(upseller-sentinel、upseller-sts、upseller-log、us-arthas-tunnel、upseller-monitor-grafana、upseller-nodejs、us-typesense)  -> upseller-webhook-server -> upseller-invoice -> upseller-cpa -> upseller-app -> 面单服务 -> upseller-mgmt -> upseller-invoce-cron -> upseller-cron -> 前端服务

# 3 数据库&中间价访问地址

## 3.1 mysql 

| 实例 | 实例名 | 库名 | 旧访问地址 | 新访问地址 | 已完成修改的服务（新分支） | us-prod-1 | 主库 | upseller | 10.1.1.2:3306 | sp-prod-us-center-01.mysql.com:3306 | upseller-webhookupseller-appupseller-cronupseller-mgmtupseller-invoiceupseller-invoice-cronupseller-cpa | us-shard1 | 分库 | upseller_00upseller_10 | 10.1.1.210:3306 | sp-prod-us-shard-01.mysql.com:3306 |  | us-shard2 | 分库 | upseller_80upseller_90 | 10.1.1.38:3306 | sp-prod-us-shard-02.mysql.com:3306 |  | us-shard3 | 分库 | upseller_40upseller_50 | 10.1.1.169:3306 | sp-prod-us-shard-03.mysql.com:3306 |  | us-shard4 | 分库 | upseller_c0upseller_d0 | 10.1.1.28:3306 | sp-prod-us-shard-04.mysql.com:3306 |  | us-shard5 | 分库 | upseller_20upseller_30 | 10.1.1.136:3306 | sp-prod-us-shard-05.mysql.com:3306 |  | us-shard6 | 分库 | upseller_a0upseller_b0 | 10.1.1.64:3306 | sp-prod-us-shard-06.mysql.com:3306 |  | us-shard7 | 分库 | upseller_60upseller_70 | 10.1.1.101:3306 | sp-prod-us-shard-07.mysql.com:3306 |  | us-shard8 | 分库 | upseller_e0upseller_f0 | 10.1.1.35:3306 | sp-prod-us-shard-08.mysql.com:3306 |  |
实例

实例名

库名

旧访问地址

新访问地址

已完成修改的服务（新分支）

us-prod-1

主库

upseller

10.1.1.2:3306

sp-prod-us-center-01.mysql.com:3306

upseller-webhook

upseller-app

upseller-cron

upseller-mgmt

upseller-invoice

upseller-invoice-cron

upseller-cpa

us-shard1

分库

upseller_00

upseller_10

10.1.1.210:3306

sp-prod-us-shard-01.mysql.com:3306

us-shard2

分库

upseller_80

upseller_90

10.1.1.38:3306

sp-prod-us-shard-02.mysql.com:3306

us-shard3

分库

upseller_40

upseller_50

10.1.1.169:3306

sp-prod-us-shard-03.mysql.com:3306

us-shard4

分库

upseller_c0

upseller_d0

10.1.1.28:3306

sp-prod-us-shard-04.mysql.com:3306

us-shard5

分库

upseller_20

upseller_30

10.1.1.136:3306

sp-prod-us-shard-05.mysql.com:3306

us-shard6

分库

upseller_a0

upseller_b0

10.1.1.64:3306

sp-prod-us-shard-06.mysql.com:3306

us-shard7

分库

## 3.2 redis

| 实例 | 旧访问地址 | 新访问地址 | 应用修改完成（新分支） | redis | 10.1.1.254:6379 | sp-prod-us-01.redis.com:6379 | 是 |
实例

旧访问地址

新访问地址

应用修改完成（新分支）

redis

10.1.1.254:6379

sp-prod-us-01.redis.com:6379

是

## 3.3 TDSQL-C

| 实例 | 旧访问地址 | 新访问地址 | 应用修改完成（新分支） | tdsql-c-db-01 | 10.1.1.221:3306 | sp-prod-us-shard-01.tdsql-c.com:3306 | 是 |
实例

旧访问地址

新访问地址

应用修改完成（新分支）

tdsql-c-db-01

10.1.1.221:3306

sp-prod-us-shard-01.tdsql-c.com:3306

是

## 3.4 中间件

| 中间件 | 旧访问地址 | 新访问地址 | 应用修改完成（新分支） | xxl-job | http://10.1.10.13:8080/xxl-job-admin | http://sp-prod-us-xxljob-01.infra.com/xxl-job-admin | 是 | kafka | 10.1.255.15:9092 | 10.28.255.9:9092 换域名 | 是 | nacos | 10.1.10.59:8848 | sp-prod-us-nacos-01.infra.com:8848 | 是 | sentinel | 10.1.10.59:8848 | sp-prod-us-nacos-01.infra.com:8848 | 是 |
中间件

旧访问地址

新访问地址

应用修改完成（新分支）

xxl-job

http://10.1.10.13:8080/xxl-job-admin

http://sp-prod-us-xxljob-01.infra.com/xxl-job-admin

是

kafka

10.1.255.15:9092

10.28.255.9:9092 换域名

是

nacos

10.1.10.59:8848

sp-prod-us-nacos-01.infra.com:8848

是

sentinel

10.1.10.59:8848

sp-prod-us-nacos-01.infra.com:8848

是

## 3.5 内部服务访问地址

| 服务 | 旧访问地址 | 新访问地址 | 应用修改完成 | sts | http://upseller-sts.us-prod-1.svc.cluster.local | http://upseller-sts.us-prod-1.svc.cluster.local | 地址无变更，无需修改 | 财务推送 | https://fin.meiyunji.net/api/ | https://fin.meiyunji.net/api/ | 地址无变更，无需修改 |
服务

旧访问地址

新访问地址

应用修改完成

sts

http://upseller-sts.us-prod-1.svc.cluster.local

http://upseller-sts.us-prod-1.svc.cluster.local

地址无变更，无需修改

财务推送

https://fin.meiyunji.net/api/

https://fin.meiyunji.net/api/

地址无变更，无需修改

# 4 前端项目访问地址

| 项目 | 地址 | 服务 | 旧访问地址 | 新访问地址 | 分支 | 应用修改完成（新分支） | tag正常版本 | 备注 | 帮助文档 | https://upseller.com/help | mysql | 本地：10.200.1.13
线上：10.1.1.2 | sp-prod-us-center-01.mysql.com | feature/wip-service-migrate | 已完成 | 1.0.405 | 成功了 | 帮助文档 |  | Typesense | 本地：10.200.0.13
线上：ts.upseller.com |  |  |  |  | 不需要 | 帮助文档（内部） | https://us-wiki.meiyunji.net/ | mysql | 本地：10.200.1.13
线上：10.1.1.2 | sp-prod-us-center-01.mysql.com | feature/wip-service-migrate | 已完成 | 1.0.17 | 成功了 | 帮助文档 （内部） |  | Typesense | 本地：10.200.0.13
线上：ts.upseller.com |  |  |  |  | 不需要 | blog | https://www.upseller.com/blog | mysql | 本地：10.200.1.13
线上：10.1.1.2 | sp-prod-us-center-01.mysql.com | feature/wip-service-migrate | 已完成 | 1.0.119 |  | blog |  | Typesense | 本地：10.200.0.13
线上：ts.upseller.com |  |  |  |  | 不需要 | node-js |  |  |  |  |  |  | 1.0.39 | 历史版本 | app | https://app.upseller.com |  |  |  |  |  | 1.1.2973 | 历史版本 | cpa | https://cpa.upseller.com |  |  |  |  |  | 1.0.25 | 历史版本 | 官网 | https://www.upseller.com |  |  |  |  |  | 1.0.345 | 历史版本 |
项目

地址

服务

旧访问地址

新访问地址

分支

应用修改完成（新分支）

tag正常版本

备注

帮助文档 

https://upseller.com/help

mysql

本地：10.200.1.13
线上：10.1.1.2

sp-prod-us-center-01.mysql.com

feature/wip-service-migrate

已完成

1.0.405

成功了

帮助文档 

Typesense

本地：10.200.0.13
线上：ts.upseller.com

不需要

帮助文档（内部）

https://us-wiki.meiyunji.net/

mysql

本地：10.200.1.13
线上：10.1.1.2

sp-prod-us-center-01.mysql.com

feature/wip-service-migrate

已完成

1.0.17

成功了

帮助文档 （内部）

Typesense

本地：10.200.0.13
线上：ts.upseller.com

不需要

blog

https://www.upseller.com/blog

mysql

本地：10.200.1.13
线上：10.1.1.2

sp-prod-us-center-01.mysql.com

# 5 kafka迁移

## 5.1 topic梳理

| topic | 消费组 | 是否已全部消费 | 生产者 | 消费者 | 确认人 | mercado.product.msg | mercado-push-group | 是 | upseller-webhook | upseller-cron | 胡文斌 | falabella.msg | falabella-push-group | 是 |  |  |  | smt.msg | smt-push-group | 是 |  |  |  | webmania.msg | webmania-push-group | 是 |  |  |  | mercado.question.msg | mercado-question-group | 是 |  |  |  | mercado.after.sales.msg | mercado-after-sale-group | 是 |  |  |  | mercado.claims.msg | mercado-claims-group | 是 |  |  |  | jf.push.msg | jf-push-group | 是 |  |  |  | dc.order.msg | dc-push-group | 是 |  |  |  | dc.stock_order.msg | dc-push-group | 是 |  |  |  | dc.stock.msg | dc-push-group | 是 |  |  |  | yc.order.msg | yc-push-group | 是 |  |  |  | yc.inbound.order.msg | yc-inbound-push-group | 是 |  |  |  | yicang.msg | yicang-push-group | 是 |  |  |  | borurio.msg | borurio-push-group | 是 |  |  | 袁敏 | melhor.envio.msg | melhor-envio-push-group | 是 |  |  |  | shopee.push.msg | shopee-push-group | 否 |  |  |  | temu.push.msg | temu-push-group | 是 |  |  |  | nuvemshop.push.msg | nuvemshop-push-group | 是 |  |  |  | track.push.msg | track-push-group | 是 |  |  |  | inventory.shopee.push.msg | inventory-shopee-push-group | 是 | upseller-appupseller-cron 生产者(inventoryRetrySendMessageJob) | upseller-cron |  | inventory.mercado.push.msg | inventory-mercado-push-group | 是 |  |  |  | inventory.shein.push.msg | inventory-shein-push-group | 是 |  |  |  | inventory.falabella.push.msg | inventory-falabella-push-group | 是 |  |  |  | inventory.skyhub.push.msg | inventory-skyhub-push-group | 是 |  |  |  | inventory.amazon.push.msg | inventory-amazon-push-group | 是 |  |  |  | inventory.kwai.push.msg | inventory-kwai-push-group | 是 |  |  |  | inventory.magalu.push.msg | inventory-magalu-push-group | 是 |  |  |  | inventory.aliexpress.push.msg | inventory-aliexpress-push-group | 是 |  |  | 徐洋洋 | inventory.tiktok.push.msg | inventory-tiktok-push-group | 是 |  |  |  | inventory.shopify.push.msg | inventory-shopify-push-group | 是 |  |  |  | inventory.temu.push.msg | inventory-temu-push-group | 是 |  |  |  | inventory.nuvemshop.push.msg | inventory-nuvemshop-push-group | 是 |  |  |  | app.notice.push.msg | app-notice-push-group | 是 | upseller-app | upseller-cron |  | order.item.relation.msg | order-item-relation-group | 是 | upseller-appupseller-cron |  |  | order.status.msg | order-status-group | 是 |  |  |  | order.track.msg | order-track-group | 是 |  |  |  | replay.task.msg | replay-task-group | 是 |  |  |  | invoice.submit.invoice.msg | submit-invoice-group | 是 | upseller-invoce、upseller-invoce-cron生产者（checkWebmaniaIssuingJob、checkInvoiceReceipt、checkInvoiceKey） | upseller-cron |  | user.benefit.change.msg | package-level-update-groupuser-benefit-change-group | 是 | upseller-appupseller-cron | upseller-cron |  | charge.deduct.msg | charge-deduct-group | 是 |  |  |  | package.expire.msg | package-expire-group | 是 |  |  |  |
topic

消费组

是否已全部消费

生产者

消费者

确认人

mercado.product.msg

mercado-push-group

是

upseller-webhook

upseller-cron

胡文斌

falabella.msg

falabella-push-group

是

smt.msg

smt-push-group

是

webmania.msg

webmania-push-group

是

mercado.question.msg

mercado-question-group

是

mercado.after.sales.msg

mercado-after-sale-group

是

mercado.claims.msg

mercado-claims-group

是

jf.push.msg

jf-push-group

## 5.2 生产消费模式

生产消费模式1

[画板/思维导图]

生产消费模式2

[画板/思维导图]

## 5.3 可能存在的问题

订单同步

[画板/思维导图]

安全做法：

下线xxljob执行器：

![LgrndLpwnomk.png](images/LgrndLpwnomk.png)

不会影响已经在执行的job，但是下一次任务继续调度会报错 "找不到执行器"

待所有定时定时任务处理完之后启动新的定时任务

# 6 操作步骤

## 12.24号操作事项

| 序号 | 执行事项 | 备注 | 执行人 | 确认人 | 是否已执行 | 0 | upseller-webhook-server服务准备临时分支修改平台回调逻辑(直接返回平台成功) | 分支名: feature/wip-service-migrate-bypassed |  |  | 已执行执行时间: 12.24 15:52 | 1 | upseller-webhook-server临时分支提前发到生产环境 | 以备webhook流量紧急切换，但不写mysql数据，但是会往新的kafka发送消息 |  |  | 已执行执行时间: 12.24 20:00 | 2 | 新集群的日志服务CLS访问地址: https://console.cloud.tencent.com/cls/search?time=now-15m,now&topicType=log&multiple=false&timeZone=browser&analysis=eyJ0eXBlIjoidGFibGUifQ&region=sa-saopaulo&topic_id=33a98e29-4106-40e5-8fcd-98056eca0a1b&interactiveQueryBase64=eyJmaWx0ZXJzIjpbXSwic3FsIjp7InF1b3RhcyI6W10sImRpbWVuc2lvbnMiOltdLCJzZXF1ZW5jZXMiOltdLCJsaW1pdCI6MTAwMCwic2FtcGxpbmdSYXRlIjoxfSwic3FsU3RyIjoiIn0 | 已开权限：徐洋洋、胡文斌、袁敏、陈乾目前只有alpha1的日志 | 周少洪 | 谢良有 | 已执行执行时间: 12.24 20:00 |
序号

执行事项

备注

执行人

确认人

是否已执行

0

upseller-webhook-server服务准备临时分支修改平台回调逻辑

(直接返回平台成功)

分支名: feature/wip-service-migrate-bypassed  

已执行

执行时间: 12.24 15:52

1

upseller-webhook-server临时分支提前发到生产环境

以备webhook流量紧急切换，但不写mysql数据，但是会往新的kafka发送消息

已执行

执行时间: 12.24 20:00

2

新集群的日志服务CLS访问地址: https://console.cloud.tencent.com/cls/search?time=now-15m,now&topicType=log&multiple=false&timeZone=browser&analysis=eyJ0eXBlIjoidGFibGUifQ&region=sa-saopaulo&topic_id=33a98e29-4106-40e5-8fcd-98056eca0a1b&interactiveQueryBase64=eyJmaWx0ZXJzIjpbXSwic3FsIjp7InF1b3RhcyI6W10sImRpbWVuc2lvbnMiOltdLCJzZXF1ZW5jZXMiOltdLCJsaW1pdCI6MTAwMCwic2FtcGxpbmdSYXRlIjoxfSwic3FsU3RyIjoiIn0

已开权限：徐洋洋、胡文斌、袁敏、陈乾

目前只有alpha1的日志

周少洪

谢良有

已执行

执行时间: 12.24 20:00

## 12.25号事项

| 序号 | 执行事项 | 备注 | 执行人 | 确认人 | 完成时间 | 1 | 当天封板（紧急问题除外） | 12.25 10:00 到 12.25 17:00 停服停服公共、QA控制发版 |  |  | 12.25 10:04 | 2 | 1） nginx 挂停机页面    https://app.upseller.com    https://cpa.upseller.com    https://up-manage.meiyunji.net | 前端与产品沟通停机页面格式，前端发版10分钟 |  |  | 12.25 09:59 | 3 | 切断发票服务openapi反向代理https://openapi.upseller.com/open-api/v2 https://openapi.upseller.com/open-api/v1 | 运维操作，预计耗时5分钟 | 周少洪 | 谢良有 | 12.25 10:04 | 4 | 关闭CDN加速 | 运维操作，预计耗时5分钟 | 周少洪 | 谢良有 | 10:11 | 5 | 关闭zabbix监控 | 运维操作，预计耗时5分钟 | 周少洪 | 谢良有 | 10:08 | 6 | 关闭linux crontab任务 | 运维操作，预计耗时5分钟 | 周少洪 | 谢良有 | 10:11 | 7 | 1）关闭xxljob任务调度中心，2）webhook.upseller.com域名的反向代理指向新的集群3）停止所有应用服务（但不停止upseller-cron）参考服务: https://doc.weixin.qq.com/sheet/e3_AYcADwaAANMCNGJM5loaJSiW78131?scode=ABMAQQcHAAYe41AdPuAb8A2wbiAIQ&tab=502wn2 | 运维操作，预计耗时5分钟 | 周少洪 | 谢良有 | 10:57 | 8 | 监控kafka的所有topic消息消费进度，确认消息消费完成目前消费是自动提交偏移量（如确认消费完成后保险起见最好再等10-20分钟） | 预计两小时 |  |  | 12：32只有消息队列 shopee.push.msg积压300多万条消息，放弃消费消费完要5个小时运维通过工具已将未消费完的数据迁移到了新的kafka集群 | 9 | 停止upseller-cron定时服务 | 线上环境和所有alpha环境的所有应用服务停止运维操作，预计耗时5分钟 | 周少洪 | 周少洪 | 12:39 | 10 | 验证mysql、redis、td-sql新旧库的数据一致性 | 运维脚本验证，预计30分钟 | 周少洪 | 周少洪 | 13:39 | 11 | mysql新库还原索引（普通索引、唯一索引），还原后运维验证t_inventory_message_push uk_p_s_p_v_st_mercado_product_claims uk_p_s_it_shopee_top_picks_products uk_p_s_t_i | 运维脚本验证，预计10分钟 | 周少洪 | 周少洪 | 12:39 | 12 | 观察数据库的连接情况 | 运维脚本验证，预计5-10分钟 | 周少洪 | 周少洪 | 13:43 | 13 | 停止DTS增量同步mysql任务 | 运维脚本验证，预计5分钟 | 周少洪 | 谢良有 | 13:45 | 14 | 修改dns域名指向，包含（mysql、redis、td-sql、nacos、xxljob）网络安全隔离 | 运维脚本验证，预计5分钟 | 周少洪 | 周少洪 | 13:54 | 15 | 验证数据库和中间件域名指向是否指向新集群IP地址参考https://doc.weixin.qq.com/sheet/e3_AYcADwaAANMCNGJM5loaJSiW78131?scode=ABMAQQcHAAYAuEWVBlAb8A2wbiAIQ&tab=36f0lm | 运维脚本验证，预计10分钟 | 周少洪 | 周少洪 | 14:00 | 16 | webhook服务可以将临时代码分支还原上线,使用分支: feature/wip-service-migrate | QA发布上线 |  |  | 已完成：1.0.119（tag号）14:12 | 17 | upseller-sts服务数据库数据修改，修改完后启动upseller-sts服务 | 运维脚本验证，预计10分钟 | 周少洪 | 谢良有 | 12.24 17:17 | 18 | 确认依赖的基础服务(upseller-sentinel、upseller-log、us-arthas-tunnel、upseller-monitor-grafana、upseller-nodejs、us-typesense)是否启动 | 运维确认，基础服务可提前启动 | 周少洪 | 周少洪 | 14:16 | 19 | sentinel-dashboard上添加invoiceOpenApi、invoiceOpenApiV2限流规则 | 开发操作预计5分钟 |  | 徐洋洋 | 18:38 | 20 | 先发新alpha环境，将步骤8的服务发布到新的alpha环境代码分支: 前端: feature/wip-service-migrate后端: feature/wip-service-migrate | QA发布alpha环境前端后端，alpha服务列表https://doc.weixin.qq.com/sheet/e3_AYcADwaAANMCNGJM5loaJSiW78131?scode=ABMAQQcHAAYe41AdPuAb8A2wbiAIQ&tab=502wn2QA验证各自业务模块核心功能，预计2小时 |  |  | upseller-invoice-tag：1.0.186upseller-cpa-tag：0.0.38upseller-tag：0.0.3750面单服务：0.0.3750upseller-mgmt-tag：1.0.489 | 21 | 测试验证新alpha环境的功能 |  |  |  |  | 22 | 启动并检查新的xxljob定时任务中心 | 10分钟 | 周少洪 | 周少洪 | 16:00 | 23 | 发新生产环境，将步骤8的服务发布到新的生产环境前端: feature/wip-service-migrate后端: feature/wip-service-migrate | 1小时 |  |  | 14:57 | 24 | 运维执行一次当天要执行的定时任务，需要运维给一份定时任务的清单 | 开发操作 | 徐洋洋 | 徐洋洋 |  | 25 | 开启nginx反向代理去除停机页面 | 运维操作 | 周少洪 | 谢良有 | 18:08 | 26 | 发票openapi还原反向代理 | 运维操作 | 周少洪 | 周少洪 | 18:15 | 27 | 修改 linux crontab定时任务（要改数据库指向） |  | 周少洪 | 谢良有 |  | 28 | 开启 linux crontab定时任务 | 运维操作，预计10分钟 | 周少洪 | 周少洪 |  | 29 | 运维开启CDN、zabbix监控 | 10分钟 | 周少洪 | 周少洪 |  |
序号

执行事项

备注

执行人

确认人

完成时间

1

当天封板（紧急问题除外）

12.25 10:00 到 12.25 17:00 停服

停服公共、QA控制发版

12.25 10:04

2

1） nginx 挂停机页面

    https://app.upseller.com

    https://cpa.upseller.com

    https://up-manage.meiyunji.net

前端与产品沟通停机页面格式，前端发版10分钟

12.25 09:59

3

切断发票服务openapi反向代理

https://openapi.upseller.com/open-api/v2 https://openapi.upseller.com/open-api/v1

运维操作，预计耗时5分钟

周少洪

谢良有

12.25 10:04

4

关闭CDN加速

运维操作，预计耗时5分钟

周少洪

谢良有

10:11

5

关闭zabbix监控

运维操作，预计耗时5分钟

周少洪

谢良有

10:08

6

关闭linux crontab任务 

运维操作，预计耗时5分钟

周少洪

谢良有

10:11

7

1）关闭xxljob任务调度中心，

2）webhook.upseller.com域名的反向代理指向新的集群

3）停止所有应用服务（但不停止upseller-cron）

参考服务: 

https://doc.weixin.qq.com/sheet/e3_AYcADwaAANMCNGJM5loaJSiW78131?scode=ABMAQQcHAAYe41AdPuAb8A2wbiAIQ&tab=502wn2

![SJhGd2ZrWol4.png](images/SJhGd2ZrWol4.png)

运维操作，预计耗时5分钟

周少洪

谢良有

10:57

8

监控kafka的所有topic消息消费进度，确认消息消费完成

目前消费是自动提交偏移量（如确认消费完成后保险起见最好再等10-20分钟）

# 8 当天要运行的定时任务

feature/wip-alpha0最后发

# 7 测试问题反馈

产品模块

1、temu平台同步产品功能

https://us-alpha.meiyunji.net/api/temu/product/sync-id

![TpOPduK0ooUs.png](images/TpOPduK0ooUs.png)

2、ai消除笔功能、ai更换背景

![Hm9cdgkQxogr.png](images/Hm9cdgkQxogr.png)

3 temu平台同步订单失败

