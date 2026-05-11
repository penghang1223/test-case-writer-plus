### 目的

1. 防止数据越权；
1. 防止执行的SQL缺少分库分表key，导致在所有表上执行。
保证人工确认SQL不需要分表key，可以加上自定义注解放行。

### 功能：

环境：开发环境，即激活dev配置文件时。

服务启动时，会扫描Mybatis所有xml文件中的SQL（耗时约1.5s），校验SQL是否包含Puid筛选（分表Key），如果有非法SQL，打印所有非法SQL路径和方法名，并阻止服务启动，如下图

![NOjDdjdD2oL4.png](images/NOjDdjdD2oL4.png)

如果SQL确实不需要筛选Puid（分表Key），可以在Dao层类/方法上加注解@SkipPuidCheck，即可放行SQL

![TxKfd45cior9.png](images/TxKfd45cior9.png)

### 流程图

功能实现类：

1. SqlPuidRule；
1. MyBatisXmlParser
![SHUodEHpgoGZ.png](images/SHUodEHpgoGZ.png)

