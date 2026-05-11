# 1 背景

线上mysql主库统计月活存在慢sql

EXPLAIN select count(distinct (puid)) from upseller.t_user_login_log where puid not in (1,2,3,4,5,6,7,8,10,12,15,19,65) and DATE_FORMAT(create_time,'%Y-%m')= '2025-09'

SQL扫描行数 & 执行耗时统计

![Gi1md3yH0ooV.png](images/Gi1md3yH0ooV.png)

SQL执行计划：

![RoLjdh47ooj2.png](images/RoLjdh47ooj2.png)

统计日/周活SQL：

EXPLAIN select count(distinct (puid)) from upseller.t_user_login_log where puid not in (1,2,3,4,5,6,7,8,10,12,15,19,65) and create_time >= '2025-09-01' and create_time < '2025-09-02'

执行计划：

![Oiurd2wlhouV.png](images/Oiurd2wlhouV.png)

# 2 使用场景

后台管理定时任务统计月活，用于管理后台，数据统计/后台汇总统计 页面展示

| 模块 | 任务名 | jobhandler | 执行频率 | 描述 | 数据统计/后台汇总统计 | 后台汇总统计 | syncSummaryStatJob | 每天一次 | 统计月活 | 数据统计/后台汇总统计 | 后台汇总统计 | userStatJob |  | 日活、周活统计 |
模块

任务名

jobhandler

执行频率

描述

数据统计/后台汇总统计

后台汇总统计

syncSummaryStatJob

每天一次

统计月活

数据统计/后台汇总统计

后台汇总统计

userStatJob

日活、周活统计

# 3 代码分析

统计月活

统计日活 & 周活

![UeQrdfkwUomG.png](images/UeQrdfkwUomG.png)

# 4 优化方案

### 4.1、方案1：给t_user_login_log表添加日期字段（yyyy-MM-dd），添加前缀索引

APP记录日志的地方，设置日期字段

com.meiyunji.upseller.service.account.service.UserLoginLogService#insert

后台管理统计日活、周活、月活SQL

日活：

desc select count(distinct (puid)) from t_user_login_log where puid not in (1,2,3,4,5,6,7,8,10,12,15,19,65) and login_date = '2025-09-01';

执行计划：

![TLz7dn9gIo8M.png](images/TLz7dn9gIo8M.png)

周活：

desc select count(distinct (puid)) from t_user_login_log where puid not in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 19, 65) and login_date in ('2025-09-02','2025-09-03','2025-09-04','2025-09-05','2025-09-06');

执行计划：

![U3CAdMtYZoha.png](images/U3CAdMtYZoha.png)

月活：

desc select count(distinct (puid)) from t_user_login_log where puid not in (1,2,3,4,5,6,7,8,10,12,15,19,65) and login_date like '2025-09%';

执行计划：

![KUkbdzKU3oBR.png](images/KUkbdzKU3oBR.png)

### 4.2、方案2：给t_user_login_log表添加日期字段（yyyy-MM-dd），添加索引

后台管理统计日活、周活、月活SQL

日活：

desc select count(distinct (puid)) from t_user_login_log where puid not in (1,2,3,4,5,6,7,8,10,12,15,19,65) and login_date = '2025-09-01';

执行计划：

![H3qZdiUYLozg.png](images/H3qZdiUYLozg.png)

周活/月活：

desc select count(distinct (puid)) from t_user_login_log where puid not in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 19, 65) and login_date in ('2025-09-02', '2025-09-03', '2025-09-04', '2025-09-05', '2025-09-06', '2025-09-07', '2025-09-08');

执行计划：

![UlgIdDCqToSL.png](images/UlgIdDCqToSL.png)

### 4.3、方案3：只考虑月活统计，日活、周活还是保持不变

月活：

desc select count(distinct (puid)) from t_user_login_log where puid not in (1,2,3,4,5,6,7,8,10,12,15,19,65) and login_date = '2025-09';

执行计划：

![OuCrdccgXo1g.png](images/OuCrdccgXo1g.png)

### 4.4、方案4：登录日志表添加一个创建时间的索引

月活：

desc select count(distinct (puid)) from t_user_login_log where puid not in (1,2,3,4,5,6,7,8,10,12,15,19,65) and create_time >= '2025-09-01 00:00:00' and create_time < '2025-10-01 00:00:00';

执行计划：

![A2YfdVe1TooD.png](images/A2YfdVe1TooD.png)

# 5 影响分析

1、用户登录，添加登录日志失败

-- 测试用户登录后，日志能正常记录

2、数据统计/后台汇总统计 日活、周活、月活统计不正确

-- 相同查询条件，改前、改后SQL查询数据比较

