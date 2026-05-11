| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 何雨龙 |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2026-3-5 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

何雨龙

默认版本1.0，评审或开发过程中有修改，增加修改记录

2026-3-5

# 一、项目背景

## 背景介绍

Walmart作为MX市场目前仍未对接的几家平台中，流量和呼声最高的平台，UpSellerQ1计划对接

由于MX和CL接口逻辑一致，本期同时对接两个站点

## 平台调研

-

# 二、项目概述

## 功能概述

1、本期完成Walmart MX、CL站点授权功能（前后端）

2、不直接开放授权入口，设置网址拼后缀形式的隐藏授权方式

# 三、需求说明

### 授权方式

本期UpSeller优先对接的授权方式是Delegated Access，有关Delegated Access的更多内容查看最后参考资料

授权流程如下：

第一步：卖家登录 Walmart Developer Portal：

网址：https://developer.walmart.com

![DNTIdYshwo3r.png](images/DNTIdYshwo3r.png)

第二步：复制 Solution Provider Key：

复制ClientID和ClientSecret：

![XrqudCo0Ro1O.png](images/XrqudCo0Ro1O.png)

第三步：生成凭证：

将Walmart上生成的凭证“ Client ID、Client Secret” 在UpSeller上复制并进行授权

前端添加授权入口：

![TaFsdNcK4ofn.png](images/TaFsdNcK4ofn.png)

1、在授权页新增walmart授权入口，位置位于左侧导航栏的Temu和Falabella之间

2、顶部添加Walmart LOGO展示

![UsOPdxfjjoFO.png](images/UsOPdxfjjoFO.png)

3、点击授权店铺按钮，弹出授权店铺弹窗：

1）首行站点默认展示墨西哥，下拉选项支持智利
2）Client ID和Client Secret必填
3）底部新增跳转栏，点击跳转帮助文档提示用户Client ID及Client Secret获取方式
4）点击授权请求后端接口

重新授权：

![EdgXdalUeopI.png](images/EdgXdalUeopI.png)

1）重新授权支持重新输入【店铺名称】【ClientID】【Client Secret】

2）重新授权站点不支持重新选择

3）顶部展示banner： 请确保重新授权时填写的 Client ID 和 Client Secret 属于当前店铺，否则可能导致店铺数据展示异常

设置：

![IZRDdVnlbo8u.png](images/IZRDdVnlbo8u.png)

设置弹窗支持重新输入店铺名称

删除店铺：

删除店铺跳出二次确认弹窗

![DG8jdXYN4oLt.png](images/DG8jdXYN4oLt.png)

### 授权页列表展示

![GkONdW1TioSq.png](images/GkONdW1TioSq.png)

1）过期时间列隐藏

2）仍展示过期筛选

3）后端根据是否可以调通token获取接口判断店铺是否过期

### 授权接口

| API | 接口名称 | 备注 | 网址 | https://marketplace.walmartapis.com/v3/token | 获取Token | 使用本接口首次授权获取token或后续刷新token | https://developer.walmart.com/global-marketplace/reference/tokenapi | https://marketplace.walmartapis.com/v3/token/detail | 验证Token | 验证token权限是否充足，获取token过期时间等信息 | https://developer.walmart.com/global-marketplace/reference/gettokendetail |
API

接口名称

备注

网址

https://marketplace.walmartapis.com/v3/token

获取Token

使用本接口首次授权获取token或后续刷新token

https://developer.walmart.com/global-marketplace/reference/tokenapi

https://marketplace.walmartapis.com/v3/token/detail

验证Token

验证token权限是否充足，获取token过期时间等信息

https://developer.walmart.com/global-marketplace/reference/gettokendetail

获取Token API传值：

| https://marketplace.walmartapis.com/v3/token |
https://marketplace.walmartapis.com/v3/token

| Walmart字段 | 是否传值 | 备注 | grant_type | 是 | 本期固定传client_credentials | code | 否 |  | redirect_uri | 否 |  | refresh_token | 否 |  | WM_PARTNER.ID | 否 |  | WM_MARKET | 是 | 固定传mx或cl，取决于用户填写的站点（测试是否报错） | Authorization | 是 | 传用户输入的Client ID、Client Secret Base64后传值 | Content-Type | 是 | application/x-www-form-urlencoded | WM_CONSUMER.CHANNEL.TYPE | 否 | 本期不传（参考4Seller方案） | WM_QOS.CORRELATION_ID | 是 | 使用随机码用来定位每次的传输 | WM_SVC.NAM | 是 | 传Walmart Marketplace | accept | 否 | application/json |
Walmart字段

是否传值

备注

grant_type

是

本期固定传client_credentials

code

否

redirect_uri

否

refresh_token

否

WM_PARTNER.ID

否

WM_MARKET

是

固定传mx或cl，取决于用户填写的站点（测试是否报错）

Authorization

是

传用户输入的Client ID、Client Secret Base64后传值

Content-Type

是

application/x-www-form-urlencoded

WM_CONSUMER.CHANNEL.TYPE

否

本期不传（参考4Seller方案）

WM_QOS.CORRELATION_ID

是

使用随机码用来定位每次的传输

WM_SVC.NAM

是

传Walmart Marketplace

accept

否

application/json

Reponse：

| Walmart字段 | 是否返回 | 备注 | access_token | 是 | 用来请求后续接口的token | token_type | 是 |  | expires_in | 是 | access_token过期时间 | refresh_token | 否 | 本期使用Delegated Access模式不会返回refresh token |
Walmart字段

是否返回

备注

access_token

是

用来请求后续接口的token

token_type

是

expires_in

是

access_token过期时间

refresh_token

否

本期使用Delegated Access模式不会返回refresh token

验证Token API传值：

| https://marketplace.walmartapis.com/v3/token/detail |
https://marketplace.walmartapis.com/v3/token/detail

| Walmart字段 | 是否传值 | 备注 | WM_SEC.ACCESS_TOKEN | 是 | 传获取接口拿到的Token | Content-Type | 是 | application/x-www-form-urlencoded | WM_QOS.CORRELATION_ID | 是 | 随机码 | WM_SVC.NAME | 是 | Walmart Marketplace |
Walmart字段

是否传值

备注

WM_SEC.ACCESS_TOKEN

是

传获取接口拿到的Token

Content-Type

是

application/x-www-form-urlencoded

WM_QOS.CORRELATION_ID

是

随机码

WM_SVC.NAME

是

Walmart Marketplace

Reponse：

| Walmart字段 | 是否返回 | 备注 | scopes | 是 | 该Token权限 | expire_at | 是 | 过期时间 | issued_at | 是 | 发放token时间 | is_valid | 是 | token是否可用 | is_channel_match | 是 | 返回密钥是否正确关联 |
Walmart字段

是否返回

备注

scopes

是

该Token权限

expire_at

是

过期时间

issued_at

是

发放token时间

is_valid

是

token是否可用

is_channel_match

是

返回密钥是否正确关联

### 首页&新用户授权指导

![NyEadKmncoYH.png](images/NyEadKmncoYH.png)

首页授权店铺指引新增Walmart，位置置于TEMU后

![I5u5d0uHzo8Z.png](images/I5u5d0uHzo8Z.png)

新手指引同样加上Walmart，位于Temu之后

### 前端隐藏

本期功能隐藏上线，参考过去新平台授权功能上线时前端隐藏逻辑，需提供拼后缀的可授权链接，以供后续联系用户授权测试使用。

首页指引和新手指引均需隐藏。

# 四、参考资料

什么是Delegated Access？：

https://developer.walmart.com/global-marketplace/docs/delegated-access-auth

# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

否

统计需求

否

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限变更

否

店铺授权范围变更

否

撰写帮助文档

否

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

