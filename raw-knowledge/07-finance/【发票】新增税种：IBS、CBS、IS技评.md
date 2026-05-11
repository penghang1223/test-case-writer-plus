### 一、需求

### 二、改造

#### sdk

1. xsd（定义文档 xml 结构，验证 xml）更新，只更新税局官网2025年的公告，需要确认下这几个xsd用在哪里；
1. 开票 xml 对象添加新节点；
1. Webmania API，新增字段；
#### 发票服务

cst信息采用枚举或者配置形式，不新建表

![I9w1dOd1ooXT.png](images/I9w1dOd1ooXT.png)

cClassTrib信息新建表，服务缓存表数据，定时刷新（目的是更改配置项，实时生效）

开票：仅仅normal生效；开关本期不用；

![XBmxd39AgoZI.png](images/XBmxd39AgoZI.png)

开退票：统一过滤IBS/CBS信息；

重开：不管原发票有没有IBS/CBS，都用新税种设置开票（即原发票没有IBS/CBS，重开后可能有IBS/CBS）；

采购退票：按税种设置来；

#### App

1. Normal 税种创建和更新支持IBS/CBS，前端传List不传json，方便校验等等；
1. 同步到webmania；
1. 操作日志；
### 三、风险

1. webmania同步的测试（用20用户测试）；
