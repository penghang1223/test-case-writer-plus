# 一、需求背景

针对近期高频出现webmaniar超限导致， 创建发票账号失败的问题。 本期需求，在创建发票账号时，不走webmaniar逻辑。 

注意： 

1、创建发票账号成功时， 针对simple用户生成 俩个税种

2、切webmaniar开票时， 增加创建、更新 webmaniar

# 二、需求概述

1、Upseller开票逻辑

创建\编辑发票账号，不调用 webmaniar接口

创建\编辑税种， 不调用 webmaniar接口

同步webmaniar公司与 税种信息

2、税种模版初始化逻辑

# 三、需求描述

1、创建\更新公司时， 仅保存本地， 不再调用 webmaniar接口（增加 是否由webmaniar开票）

2、创建\更新税种时， 仅保存本地， 不再调用webmaniar接口

3、禁用所有， 从webmaniar同步信息在upseller的接口。 

4、前端移除同步 webmaniar数据入口

![Hcdidrds1ocR.png](images/Hcdidrds1ocR.png)

5、初始化税种模版逻辑

![IasIdvWyjor2.png](images/IasIdvWyjor2.png)

1、在创建流程时， A1证书上传成功后的 编辑弹窗中， 用户点击save时， 判断 taxation type为 simple或mei时， 生成俩个基础税种模版。 该模版使用 webmaniar给的税种模版。 注意（mei公司， 有额外税种，该税种也要保留。 但不传给webmaniar）

5、MA州， 和PR州特殊用户需要不切。

6、会计师 （同步也需要切割）

