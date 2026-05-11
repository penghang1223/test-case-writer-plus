### 一、问题

线上偶现 App 请求发票服务超时；

### 二、代码现状

1、App请求发票服务使用OkHttp，连接超时60s，读取超时60s，未设置写超时（默认10s），未设置请求整体超时（callTimeout，默认不限制）；

2、每次请求都新建一个OkHttpClient，并且设置最低200线程，过于浪费资源；

![Wi1kdHgWVo3U.png](images/Wi1kdHgWVo3U.png)

3、InvoiceApi、OkHttpFinal 获取单例是同步的，性能受影响；

![CD12ds73NoCc.png](images/CD12ds73NoCc.png)

![LRoWdviFOoxB.png](images/LRoWdviFOoxB.png)

4、Get请求有连接泄露风险；

![UgBYdrLwuohA.png](images/UgBYdrLwuohA.png)

5、封装的网络请求会抛出异常，可能导致进度条中断等问题；

![KZQ8dqlrzo6V.png](images/KZQ8dqlrzo6V.png)

6、InvoiceApi 有大量模板代码，如下图，考虑抽取公共方法（泛型）；

![Yr9vde3vjoFS.png](images/Yr9vde3vjoFS.png)

### 三、方案

1. 升级 OkHttp 小版本，3.10(2018年版本) -> 3.14(2020年版本)，为了支持完整请求链路超时配置；
1. OkHttp调整超时设置，预计连接超时30s，读/写超时都设置为30s，整体请求超时60s（完整请求，包含可能的重试在内的所有时间）；
1. OkHttpClient 使用单例，设置线程数，假设 App 服务器16核，预计16*4=64，设置最低64空闲线程（确认下连接数上限）；原有用于爬产品的接口，也统一客户端（和谱华核对过了，可以更改）；
1. 优化InvoiceApi、OkHttpFinal 获取单例方法；
1. 修复 Get 请求连接泄露问题；
1. 抽取InvoiceApi公共方法；
![HFIVd76yVoy1.png](images/HFIVd76yVoy1.png)

1. 请求报错，封装为Resutl对象返回，需要排查影响范围（各个平台SDK做法是，IO异常返回null，其他异常不处理，即直接抛出异常）；
| 当前返回类型 | 处理方式 | 直接返回对象，没有用Result包装 | 特殊处理 | 返回Result对象 | 失败统一封装 | 返回Result.data对象 | 失败统一封装 |
当前返回类型

处理方式

直接返回对象，没有用Result包装

特殊处理

返回Result对象

失败统一封装

返回Result.data对象

失败统一封装

1. 添加耗时监控和预警（60s）；
1. 请求添加日志拦截器，替代手动添加的日志；
1. 考虑配置项放到nacos；
1. 添加整体开关；
1. 开票  订单移到开票失败（后面单独处理）；
1. 更换为 Apache HttpClient；
### 四、压测

1. 目前所有节点请求发票服务峰值约3000/s；
1. 修改前后分别用JMeter压测查询接口（5K/1W）；
### 五、测试范围

1. App请求发票服务（发票相关，查询发票、开票/重开/开退票等等）；
1. 爬取产品（产品模块）；
