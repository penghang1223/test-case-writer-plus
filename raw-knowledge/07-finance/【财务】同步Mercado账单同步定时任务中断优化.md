背景：

Mercado同步账单的接口对我们有限流控制（30RPM），为了减低接口请求失败率，同步账单时做了流控，控制每分钟调用平台接口的次数，从而保证更多的店铺能够同步到账单

流控之后，接口请求失败率降低了，但是定时任务执行的时间被拉长了，一轮同步需要几个小时，甚至十几个小时，在定时任务执行的过程中，若遇到服务重启（发包重启、OOM重启等），正在执行或处于执行中的任务都会被终止，只能等待下一次定时调度。导致大部分店铺都无法拉取到账单数据，无法生成订单利润

优化建议：

丢失任务是无法避免的，我们要做的就是降低影响范围。比如服务重启只影响正在执行中的任务（线程池中同步账单的任务），处于等待中的任务服务重启后能够恢复执行

1、店铺同步账单时，通过 puid+type+taskId获取记录。若查询记录为空。往t_async_order_task中插入一条数据，开始同步账单数据；不为空查看记录状态，判断是否跳过同步

| 表列名 | 值 | 注释 | id |  |  | business_key | BILL | 业务KEY | lock_version | 1769133228552 | 乐观锁版本号（批次号） | node_id |  | 节点标识 | puid | 19410 | 商户ID | status | PENDING | 1:PENDING,2:PROCESSING,3:SUCCESS,4:FAILED | task_id | 20261123 | 唯一标识（yyyyMMdd） | type | SYNC_MERCADO_BILLING(13) | 任务类型 |
表列名

值

注释

id

business_key

BILL

业务KEY

lock_version

1769133228552

乐观锁版本号（批次号）

node_id

节点标识

puid

19410

商户ID

status

PENDING

1:PENDING,2:PROCESSING,3:SUCCESS,4:FAILED

task_id

20261123

唯一标识（yyyyMMdd）

type

SYNC_MERCADO_BILLING(13)

任务类型

2、BILL类型账单同步完成后，修改记录信息

business_key = CREDIT_NOTE

status = PROCESSING

3、CREDIT_NOTE 类型账单同步完成，修改记录信息为

status = SUCCESS

3、若同步过程中发生了异常，修改记录信息为

business_key = BILL | CREDIT_NOTE

status = FAILED

流程图：

![SSl2doLZGoJ7.png](images/SSl2doLZGoJ7.png)

表索引情况：

![YxiCddqdvo6V.png](images/YxiCddqdvo6V.png)

