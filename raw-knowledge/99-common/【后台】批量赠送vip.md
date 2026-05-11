## 需求

## 一、背景

后台现在只能单个申请赠送福利，无法进行批量申请操作，但是有时候做活动需要赠送些用户福利来增加吸引力。

因此，希望在管理后台增加批量新建申请的功能，申请通过后以邮件的形式给用户发送兑换码，用户可以在注册登录后使用兑换码自行完成兑换。

## 二、流程

[画板/思维导图]

## 三、改动点

### 新增接口

导入用户邮箱接口

### 新增方法

1.批量导入用户邮箱

2.兑换码方法

3.邮件发送给用户（异步发送的方式）

### 完善接口

/api/recharge/gift/save--------提交编辑页到企业审批接口

/api/recharge/gift/callback------------企业审批的回调接口

### 1.导入用户邮箱接口设计(POST)/api/recharge/gift/import-file

| 参数名 | 参数类型 | 备注 | file | MultipartFile | 用户邮箱excel |
参数名

参数类型

备注

file

MultipartFile

用户邮箱excel

返回的值

RechargeEmailVO

| 参数名 | 参数类型 | 备注 | validUserEmailUrl | String | 有效用户邮箱下载url | validEmailCount | Integer | 有效用户邮箱数量 | resultUrl | String | 收集结果下载url |
参数名

参数类型

备注

validUserEmailUrl

String

有效用户邮箱下载url

 validEmailCount

Integer

有效用户邮箱数量

resultUrl

String

收集结果下载url

请求的body

逻辑

1.判断邮箱是否超限

2.如果有重复邮箱进行去重

3.用户邮箱格式是否有问题

4.判断用户邮箱是否是子账号，是子账号，则转换为对应的主账号，再做去重

5.从邮箱所对应用户的状态是否正常

6.没问题放入successList。如果其中有一步出现问题，对应邮箱放入errList

重新整理有效的用户邮箱和失败的用户邮箱到新的excel中

用户不存在？

7.上传文件到腾讯云

### 2.完善提交编辑页到企业审批接口

提交企业审批需要增加判断是否是批量赠送套餐还是单个赠送套餐，来对应修改套餐的提交，还要增加赠送原因放入申请备注

![X9P6d3v0Uomu.png](images/X9P6d3v0Uomu.png)

### 3.兑换码方法（t_charge_exchange_user加一个兑换码唯一键）

兑换码通过IdUtil.simpleUUID生成

兑换码规则根据商品id查询兑换码规则表，有就使用，没有根据商品信息现插入一条规则，再使用

兑换码默认过期时间是180天

整合成一个ChargeExchangeUser实体插入兑换码表中（t_charge_exchange_user）

将用户puid和兑换码整合到一个兑换码map中

### 4.发送兑换码给用户

从url中读取用户邮箱数据

根据用户puid从兑换码map中获取对应的兑换码

给对应用户主账号进行发邮件

如果有邮件发送失败需要进行邮件发送失败的企微提醒

### 需要改动的实体类

### RechargeGift

新增属性值：

applicationType申请类型：14：批量套餐赠送(与userEmail（用户邮箱）联动，当申请类型是批量套餐赠送时，userEmail接受腾讯云上传的用户邮箱excel对应的下载url)

personSum：有效用户邮箱数量

### 新增实体类

### RechargeGiftEmailVO

新增字段：

validUserEmailUrl---有效用户邮箱下载url

validEmailCount---有效用户邮箱数量（用于在企微审批成功后，通过有效用户邮箱数量去生成对应的兑换码数量）

resultUrl---查看用户下载url

### ApproveTemplateControlEnum

增加枚举--------REASON（"赠送原因"，"Text"，"?"）(id应该从哪些获取)

自测接口

## 约束

需要给表upseller.t_charge_exchange_user增加兑换码的唯一约束

