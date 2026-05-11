## 1、bug发现

05-30~06-16。mercado账单同步日志显示，定时任务存在大量因为ip限制产生的报错。

![TkuadF7MuoLp.png](images/TkuadF7MuoLp.png)

定时任务每天早上8:05执行，报错出现在8:40分之后

![N5X6dIzRGoMQ.png](images/N5X6dIzRGoMQ.png)

![G5zzdjwSLofa.png](images/G5zzdjwSLofa.png)

## 2、原因

根据工单回复结果，是因为mercado对账单相关接口存在ip限制策略，且无法提高接口QPS

![GunDdOFUVoX4.png](images/GunDdOFUVoX4.png)

## 3、解决方案

方案1：新增一个线程池 global.rotating.proxyrack.net ，与目前使用的线程池 usa.rotating.proxyrack.net 随机进行切换，达到增大ip数量的效果。

mercado-api-sdk 分支： feature/wip-global-zjl

![Q0UAdMIvTo28.png](images/Q0UAdMIvTo28.png)

![Rql3duMMkooD.png](images/Rql3duMMkooD.png)

会议待确认点：

1、确认好平台QPS，提个工单确认。

2、确认代理的并发和IP更换策略，提供接口和IP池域名

3、重试次数代码删除（针对billClient）

4、看是否可以减少数据量（近30天未登录用户过滤）@郭慧

5、分时间段执行（需要技术调研）

6、根据订单id同步账单，确认是否可以删除@袁敏

7、拆分定时任务（根据puid）

