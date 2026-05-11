## 一、海外仓对接内容：

UpSeller对接海外仓主要包括以下内容：

授权部分：
1、授权海外仓OMS账号到UpSeller
库存部分：
1、在UpSeller同步、创建3PL仓库
2、推送商品到海外仓系统，并支持后续更新商品信息（不支持拉取海外仓现有商品）
3、同步海外仓库存数量
4、海外仓入库单创建、推送、取消（需接口支持）
订单部分
1、海外仓出库单推送（包括线上物流面单）
2、海外仓出库单撤回
3、同步订单出库状态
4、巴西订单开票并传值海外仓（需接口支持）

5、回传平台订单状态到海外仓

正式开始对接时需与海外仓沟通以下内容：

- 请按照以下内容发送对接信息
1. 官网链接：
1. logo（196*80px，png格式）：
1. API文档地址：
1. 测试账号：
1. 测试地址：
1. 仓库所在国家：
1. 物流配置表：1. 平台物流和海外仓物流映射关系表 2. 是否支持线下发货物流
- UpSeller海外仓对接功能标准：
1. 商品系统：仅支持在UpSeller创建、更新商品信息至海外仓，不支持同步海外仓现有商品
1. 库存系统：同步海外仓库存数量
1. 入库单系统：支持创建、推送入库单，支持取消已推送的入库单；同步海外仓入库单状态
1. 出库单系统：支持推送订单并附带面单、巴西发票；撤回已推送订单；同步海外仓订单状态；回传平台订单状态到海外仓
## 二、调研阶段

### 确认WMS类型

1. 易仓、极风：仅需后台配置即可上线；
1. 其他：需要进行开发；
### WMS系统调研

1. 明确业务范围：支持站点、平台、物流方式、是否支持api创建入库
1. 获取开发者文档
1. 梳理文档相关问题（传值、业务流程），是否存在UpSeller不兼容的接口
1. 获取测试账号
1. 与对接方沟通测试事宜
附：三方仓接口文档地址

| 三方仓名称 | 接口文档链接 | 极风 | https://app.apifox.com/project/3972134 | 易仓 | https://qdzj.yunwms.com/api-doc/index.php | 纬狮 | https://s.apifox.cn/37812ad8-cfb5-4454-ac73-3dbc3e1efcb0/api-164988044 | 谷仓 | https://open.elogistic.com/docs_api/auth/get-access-token | 橙运 |  | 易境通 |  | Borurio | open.borurio.com | 福仓 | https://apifox.com/apidoc/shared/6f3c33ef-27fd-4745-8a1e-a4c93acda163/api-154991842 | 安骏 |  | 斗仓 | https://apifox.com/apidoc/shared/422721aa-3e4e-48b3-89dd-eae8192f22ac/doc-4253934 | 雅仓 | https://open.seaya.cn/#/wiki/login | 迈睿达（即将上线） |  | 安兔 |  |
三方仓名称

接口文档链接

极风

https://app.apifox.com/project/3972134

易仓

https://qdzj.yunwms.com/api-doc/index.php

纬狮

https://s.apifox.cn/37812ad8-cfb5-4454-ac73-3dbc3e1efcb0/api-164988044

谷仓

https://open.elogistic.com/docs_api/auth/get-access-token

橙运

[附件: 橙运-CY1.1-API对接文档(1).docx]

易境通

Borurio

open.borurio.com

福仓

https://apifox.com/apidoc/shared/6f3c33ef-27fd-4745-8a1e-a4c93acda163/api-154991842

安骏

[附件: OMS 开放API接口文档.docx]

斗仓

https://apifox.com/apidoc/shared/422721aa-3e4e-48b3-89dd-eae8192f22ac/doc-4253934

雅仓

https://open.seaya.cn/#/wiki/login

迈睿达（即将上线）

[附件: 电商项目ERP与WMS接口(upseller).docx]

安兔

[附件: antu接口文档.docx]

## 三、开发测试阶段

开发测试阶段与海外仓方获取测试账号，需与海外仓联系配合添加商品库存以进行测试

## 四、上线阶段

上线后与海外仓沟通验收，是否需要录制帮助视频，并配合用户完成测试

## 商务沟通说明

海外仓对接 UpSeller 须知：

- 如果您是卖家，可以将联系方式转达给海外仓服务商，让服务商联系UpSeller 对接（卖家勿联系）
- 如果您是服务商，可以直接联系 UpSeller，咨询对接事宜
- 联系方式：马先生 13810405863 （加微请备注海外仓对接）
