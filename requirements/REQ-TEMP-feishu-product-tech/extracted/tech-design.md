## 数据库

### 相关库表

#### 1、活动表

t_shopee_promotion，分库不分表

#### 2、活动产品表

t_shopee_promotion_product，分库不分表

#### 3、闪购活动发布失败产品表

t_shopee_promotion_fail_product 主库

### 库表改动

#### 1、自动延续任务表

![feishu_FYnNdEmjsoK7.png](images/feishu/feishu_FYnNdEmjsoK7.png)

#### 2、自动延续任务发号器表

![feishu_L2aPd2LkSo8u.png](images/feishu/feishu_L2aPd2LkSo8u.png)

#### 3、自动延续记录表

![feishu_TEfddCSxmo3L.png](images/feishu/feishu_TEfddCSxmo3L.png)

#### 4、自动延续记录发号器表

![feishu_EGq7dwS5kogA.png](images/feishu/feishu_EGq7dwS5kogA.png)

#### 5、活动表改动

![feishu_F7redygCZodA.png](images/feishu/feishu_F7redygCZodA.png)

![feishu_T90pdo1MYo2x.png](images/feishu/feishu_T90pdo1MYo2x.png)

#### 6、活动发布失败产品表

![feishu_MP6iducUwoP2.png](images/feishu/feishu_MP6iducUwoP2.png)

#### 7、活动发布失败产品发号器表

![feishu_L3PrdcsP2oEZ.png](images/feishu/feishu_L3PrdcsP2oEZ.png)

![feishu_Z5hAduMxBoVR.png](images/feishu/feishu_Z5hAduMxBoVR.png)

#### 8、套餐和权益相关SQL

![feishu_L2Yddkssxodu.png](images/feishu/feishu_L2Yddkssxodu.png)

## MQ

新增以下配置

## 落地实现

2026-01-01 00:00:00 创建活动A，活动持续时间30天，延续截至时间2026-03-15 00:00:00

最终会延续，一共创建三个活动

A --> A1 --> A2

活动A开始时间：2026-01-01 00:00:00 结束时间：2026-01-31 00:00:00

活动A1以活动A进行延续，开始时间：2026-01-31 00:00:01，结束时间：2026-03-01 00:00:00

活动A2以活动A1进行延续，开始时间：2026-03-01 00:00:01，结束时间：2026-03-15 00:00:00

### 一、自动延续使用情况

1、根据puid、status = 0，统计进行中的任务数

  select count(*) from t_promotion_renew_task where puid = xxx and status = 0;

2、获取套餐可用额度

    String fixedBenefitKeyValue = chargeUserService.getFixedBenefitKeyValue(puid, StandardBenefitKeyEnum.SHOPEE_DISCOUNT_AUTO_RENEW.getCode());

### 二、创建活动并自动延续

1、校验

1.1 校验用户自动延续权益

（1）套餐是否过期，过期直接报错

（2）获取自动延续使用情况，进行中的任务数 > 套餐可用额度，直接报错提示

1.2 校验时间

要求延续截至时间 > 活动结束时间

2、创建活动

（1）设置auto_renew_enabled为1，表示活动开启自动延续

（2）设置is_auto_generated为0，表示活动不是自动生成的

（3）设置用于生成延续活动的名称renew_display_name为活动名称

3、添加活动产品

4、校验有效的产品数量

获取活动的产品数量 ，产品数量 < 0，说明开启失败。

开启失败：

（1）记录延续的错误信息到进度条（待产品给key）

（2）更新活动为关闭自动延续

5、创建活动自动延续任务

（1）设置source_promotion_id为创建的活动id，记录自动延续源活动ID（最初活动）

（2）设置now_promotion_id为创建的活动id，记录当前upseller活动ID（系统内）

（3）设置now_platform_promotion_id为创建活动的平台活动id，记录当前平台活动ID

（4）设置now_start_time为创建活动的开始时间，now_end_time为创建活动的结束时间

（5）设置自动延续截至时间renew_end_time

（6）设置已延续次数为0

（7）计算并设置下一次延续触发时间next_trigger_time

比如创建活动的开始是2026-01-04 14:15:00 , 结束时间是2026-01-05 14:15:00，延续截至时间是2026-01-08 00:00:00

next_trigger_time= 2026-01-05 14:15:00 - 1个小时 - 10分钟 = 2026-01-05 13:05:00

为什么减去1个小时？shopee创建折扣活动，要求活动开始时间 大于当前时间1个小时，所以我们要提前1个小时创建

为什么减去10分钟？程序执行也需要时间，预留10分钟缓冲（这里待确认是否预留多点时间）

（9）计算并设置每次创建活动的持续时长（毫秒）

每次创建活动的持续时长 = 活动结束时间时间搓 - 活动开始时间时间搓

（10）设置活动自动延续任务状态status为进行中

（11）设置当前活动的renew_display_name为source_renew_display_name_prefix，也就是用于生成延续活动的名称

（12）设置任务的执行状态exec_state为0

6、更新当前活动

（1）更新自动延续任务ID到当前创建的活动

（2）当前活动的延续状态设置为生效中

7、记录用户操作日志

待产品确认日志格式和内容

### 三、生成创建活动消息

定时任务每5分钟查询任务表，暂定5分钟。只处理套餐未过期的用户

查询任务进行中，而且是未执行，下一次触发时间 大于 当前时间的前2天（减少扫描范围），下一次触发时间 小于 当前时间的的任务

    SELECT *

    FROM t_promotion_renew_task

    WHERE puid = xxx

      AND status = 进行中

      AND exec_state = 空闲

      AND next_trigger_time >= NOW() - 2天

      AND next_trigger_time <= NOW()

根据任务生成消息，发送MQ。消息的内容：puid + taskId + shopId + now_platform_promotion_id

### 四、消费者创建活动

MQ消费者获取到消息，把消息丢给线程池处理

1、重复性消费和幂等性处理

    UPDATE t_promotion_renew_task

    SET exec_state = 1, exec_start_time = NOW()

    WHERE

      AND puid = xxx

      AND id = taskId

      AND now_platform_promotion_id = xxx

      AND next_trigger_time < NOW()

      AND status = 0

      AND exec_state = 0;

更新任务为执行中，执行时间为当前时间。

如果成功更新为执行中后，即使消费者没有执行完成，生成者的定时任务发现状态是执行中，就不会再次发送。

- 返回行数 = 1 → 执行延续
- 返回行数 = 0 → 已被其他消费者执行 / 自动延续变更→ ACK
2、校验

2.1 校验套餐

套餐过期，不进行延续，执行以下逻辑：

（1）更新任务为失败结束，执行状态为执行失败

（2）生成失败的延续记录

（3）更新当前活动为延续失败

2.2 校验任务

校验状态status是否为进行中，和next_trigger_time时间是否小于当前时间

校验不通过，执行以下逻辑：

（1）更新任务为失败结束，执行状态为执行失败

（2）生成失败的延续记录

（3）更新当前活动为延续失败

2.3 校验活动

- 校验活动是否存在
活动不存在，执行以下逻辑：

（1）更新任务为失败结束，执行状态为执行失败

（2）生成失败的延续记录

- 校验活动是否开启自动延续
未开启自动延续，执行以下逻辑：

（1）更新任务为失败结束，执行状态为执行失败

（2）生成失败的延续记录

（3）更新当前活动为延续失败

3、同步活动

从任务中获取当前活动id，同步活动和活动产品

4、校验有效的产品数量

获取活动的产品数量 ，产品数量 < 0，执行以下逻辑：

（1）更新任务为失败结束，执行状态为执行失败

（2）生成失败的延续记录

（3）更新当前活动为延续失败

5、创建活动

根据任务表的当前活动id，获取当前活动，根据当前活动生成延续活动

（1）活动的开始时间：任务表的活动结束时间

（2）活动的结束时间：任务表的活动结束时间 + 持续时间 > 延续截至时间，是的话，则取延续截至时间，否则设置为任务表的活动结束时间 + 持续时间

（3）活动名称 = 任务的“用于生成延续活动的名称source_renew_display_name_prefix” + （已延续次数 + 1）

（4）用于生成延续活动的名称renew_display_name = 活动名称

（5）设置auto_renew_enabled为1，表示活动开启自动延续

（6）设置is_auto_generated为1，表示活动是自动生成的

（7）设置任务id

（8）设置状态为待开始

（9）设置当前活动的延续状态为生效中

【注意】失败进行重试

6、添加活动产品

获取任务的当前活动的产品，添加到创建的延续活动

【注意】

（1）所有产品都添加失败，进行重试两次

（2）部分产品添加失败，部分产品添加成功。记录错误的产品信息到“延续的错误信息” （错误提示内容待产品确认）

7、更新活动的产品数量

8、更新上一个活动的延续状态为延续成功

9、生成自动延续记录

（1）记录活动id、平台活动id、设置生成活动名称为创建的活动名称

（2）设置父活动系统ID（上一代）、父活动平台ID、父活动名称（数据来源于任务表）

父活动名称 = 任务的“用于生成延续活动的名称source_renew_display_name_prefix” + 已延续次数

（3）设置延续链最初的活动ID、延续链最初的平台活动ID

（4）设置关联自动延续的任务id

（5）设置延续的状态为成功

（6）设置活动的开始时间，活动的结束时间

（7）设置延续的执行时间为当前时间

（8）设置is_auto_generated是否自动生成

**【注意】首次延续生成两条延续记录，后续生成一条

10、更新自动延续任务

（1）设置now_promotion_id为创建的活动id，记录当前upseller活动ID（系统内）

（2）设置now_platform_promotion_id为创建活动的平台活动id，记录当前平台活动ID

（3）设置now_start_time为创建活动的开始时间，now_end_time为创建活动的结束时间

（4）设置已延续次数加一

（5）计算并设置下一次延续触发时间next_trigger_time

比如创建活动的开始是2026-01-04 14:15:00 , 结束时间是2026-01-05 14:15:00，延续截至时间是2026-01-08 00:00:00

next_trigger_time= 2026-01-05 14:15:00 - 1个小时 - 10分钟 = 2026-01-05 13:05:00

为什么减去1个小时？shopee创建折扣活动，要求活动开始时间 大于当前时间1个小时，所以我们要提前1个小时创建

为什么减去10分钟？程序执行也需要时间，预留10分钟缓冲（这里待确认是否预留多点时间）

（6）更新活动自动延续任务状态

任务状态怎么样才认为是正常结束呢？？？当前活动的结束时间 >= 延续结束时间

（7）设置任务的执行状态exec_state为0。（exec_start_time待定）

（8）设置任务最新一次延续执行完成时间为当前时间

- 失败的延续记录
（1）记录活动id、平台活动id、设置生成活动名称为空

（2）设置父活动系统ID（上一代）、父活动平台ID、父活动名称。从任务表获取

父活动名称 = 任务的“用于生成延续活动的名称source_renew_display_name_prefix” + （延续次数 + 1）

（3）设置延续链最初的活动ID、延续链最初的平台活动ID。从任务表获取

（4）设置关联自动延续的任务id。从任务表获取

（5）设置延续的状态为失败、失败的错误信息

（6）设置活动的开始时间，活动的结束时间

活动的开始时间：任务表的活动结束时间

活动的结束时间：任务表的活动结束时间 + 持续时间 > 延续截至时间，是的话，则延续截至时间，否则设置为 任务表的活动结束时间 + 持续时间

（7）设置延续的执行时间为当前时间

### 五、编辑

#### 5.1 开启自动延续

1、校验

1.1 校验用户自动延续权益

（1）套餐是否过期，过期直接报错

（2）获取自动延续使用情况，进行中的任务数 > 套餐可用额度，直接报错提示

1.2 校验时间

活动结束时间 - 1个小时 - 10分钟 < 当前时间 ，不允许开启（暂定）。shopee接口限制

1.3 校验有效的产品数量

获取活动的产品数量 ，产品数量 < 0，说明开启失败

2、修改活动和活动产品

3、再次校验有效的活动产品数量

获取活动的产品数量 ，产品数量 < 0，说明开启失败

4、更新活动

（1）当前活动的延续状态设置为生效中

（2）设置auto_renew_enabled=1，表示开启自动延续

5、当前活动是否存在任务id

5.1 创建活动自动延续任务（不存在任务id）

（1）设置source_promotion_id为创建的活动id，记录自动延续源活动ID（最初活动）

（2）设置now_promotion_id为创建的活动id，记录当前upseller活动ID（系统内）

（3）设置now_platform_promotion_id为创建活动的平台活动id，记录当前平台活动ID

（4）设置now_start_time为创建活动的开始时间，now_end_time为创建活动的结束时间

（5）设置自动延续截至时间renew_end_time

（6）设置已延续次数为0

（7）计算并设置下一次延续触发时间next_trigger_time

比如创建活动的开始是2026-01-04 14:15:00 , 结束时间是2026-01-05 14:15:00，延续截至时间是2026-01-08 00:00:00

next_trigger_time= 2026-01-05 14:15:00 - 1个小时 - 10分钟 = 2026-01-05 13:05:00

为什么减去1个小时？shopee创建折扣活动，要求活动开始时间 大于当前时间1个小时，所以我们要提前1个小时创建

为什么减去10分钟？程序执行也需要时间，预留10分钟缓冲（这里待确认是否预留多点时间）

（9）计算并设置每次创建活动的持续时长（毫秒）

每次创建活动的持续时长 = 活动结束时间时间搓 - 活动开始时间时间搓

（10）设置活动自动延续任务状态status为进行中

（11）设置当前活动的renew_display_name为source_renew_display_name_prefix，也就是用于生成延续活动的名称

（12）设置任务的执行状态exec_state为0

5.2 设置自动延续任务ID到当前创建的活动

5.3 存在任务id的处理

根据任务id查询，判断当前活动id和活动id是否一样。一样的话，更新任务。不一样，走创建逻辑

6、记录用户操作日志

#### 5.2 取消自动延续

页面：当前活动是否有进行中的自动延续任务存在。有的话，如果操作时间大于触发执行时间，提示文案，不允许操作

1、校验开启自动延续的状态。

不是开启的状态，直接结束

2、更新活动

（1）设置auto_renew_enabled为0，表示关闭自动延续

（2）设置renew_status为空

3、更新任务（如果有必要的话）

如果任务的当前活动id和活动id不一样，直接结束。一样的话，更新为手动结束

#### 5.3 终止(结束)活动

1、调用平台接口结束活动

2、校验

如果活动是开启自动延续，而且延续状态是生效中的（这个条件待定），则获取任务。

- 如果任务不是进行中的，直接结束
- 如果任务的当前活动id和删除活动的id不一样，直接结束
3、校验通过，则更新任务为手动结束

#### 5.4 删除活动

【注意】只有即将开始的活动才能删除。

页面：当前活动是否有进行中的自动延续任务存在。无需校验，正常处理，前端提示删除后果。

1、校验

如果活动是开启自动延续，而且延续状态是生效中的（这个条件待定），则获取任务。

- 如果任务不是进行中的，直接结束
- 如果任务的当前活动id和删除活动的id不一样，直接结束
2、校验通过，则更新任务为手动结束

### 六、邮件提醒

1、每个月给 主邮箱发送 提醒。

例如：本月自动延续已成功延续 4次 ，当前有6个促销活动正由系统自动管理

    -- 统计本月成功延续次数

    SELECT COUNT() FROM t_promotion_renew_recordWHERE puid = xxx  AND is_renew_action = 1  AND status = 0  AND renew_exection_time >= ?  AND renew_exection_time <= ?;

    -- 统计本月仍在进行的任务

    SELECT COUNT()FROM t_promotion_renew_taskWHERE  puid = xxx  AND status = 0  AND last_renew_exection_time >= :month_start;  AND last_renew_exection_time <= :month_end;

### 七、列表

#### 7.1 延续记录列表

根据puid、taskId查询，然后根据创建时间倒序

#### 7.2 折扣活动列表页

（1）支持是否开启自动延续查询

（2）支持当前活动的延续状态查询

【注意】列表的已开启自动延续标识：最新的那个自动延续活动节点

### 八、兜底处理

定时任务查询，处于执行中，执行时间超过30分钟的任务。出现这种情况场景：消费者还在执行消费逻辑，没有处理到任务表，然后服务挂了

    SELECT

      id,

      puid,

      shop_id,

      exec_start_time,

      last_renew_execution_time

    FROM t_promotion_renew_task

    WHERE status = 0

      AND exec_state = 1

      AND exec_start_time <= NOW() - INTERVAL 30 MINUTE; 

- 方式一
重新执行消费者逻辑

- 方式二
直接把任务设置为手动结束

## 执行计划

## 数据治理

## 定时任务

（1） shopee自动延续任务兜底处理：fallbackOvertimeTasksJob，每30分钟执行一次

（2）shopee每日自动延续情况邮件：sendRenewConditionEmailJob，每天早上8点半执行一次

（3）shopee自动延续任务消息生成并推送：produceRenewTaskQueueJob，每20分钟执行一次

## 相关分支

### SDK分支

### APP分支

### 后台管理分支

### webhook分支

## 合并请求

### SDK合并请求

### APP合并请求

### 后台管理合并请求

### webhook合并请求

## 总结

