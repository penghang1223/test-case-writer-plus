# DC-e发票对接一期 PRD

## 一、背景介绍

![背景说明1](../extracted/images/prd/feishu_doxcnCWtzbPP.png)
![背景说明2](../extracted/images/prd/feishu_DrcYdU8J0oB4.png)
![背景说明3](../extracted/images/prd/feishu_ZcqbdgcCFoZf.png)

全国范围强制实施：2026年4月6日。在此日期之后，所有原本需要附带"纸质声明"的包裹，必须改为附带经 SeFAZ（州财政厅）数字授权的 DC-e 电子文档。

目前有部分用户是不使用CNPJ开票，以及巴西Correios不开票，变成巴西邮政不限制NF-e，但是需要开具DC-e，所以需要提供开具DC-e票据的能力，直接对接税局。

专门用于无需开具 NF‑e 的货物运输场景（如个人寄件、非 ICMS 纳税人、免税 / 小额等），作为运输合规凭证。

## 二、项目概述

1. 发票设置中新增巴西DC-e的发票账号设置，添加账号可以选择CPF/CNPJ，不需要设置税种

![发票设置](../extracted/images/prd/feishu_RQk1dzJLFoBV.png)
![设置界面](../extracted/images/prd/feishu_W8XTdGR1EoDO.png)
![设置界面2](../extracted/images/prd/feishu_QmajdoBcTo9P.png)
![设置界面3](../extracted/images/prd/feishu_Vc1Gd9p9BojE.png)
![设置界面4](../extracted/images/prd/feishu_PBSddkPoZovl.png)
![设置界面5](../extracted/images/prd/feishu_LIVlddN8FogL.png)

注意：CNPJ非纳税人没有Ie，所以就不需要设置。

一个店铺可以绑定1个NF-e发票账号+1个DC-e发票账号
1个DC-e发票账号可以绑定多个店铺
注意：CPF和CNPJ的数量要算在现在已有的套餐里面，目前的套餐再添加一个相同的DC-e公司账号数量限制。

2. 只有测试环境手工店铺的订单在待开票添加一个开具DC-E的操作入口，验证DC-E发票开具，上线隐藏此入口

![手工单开票入口](../extracted/images/prd/feishu_Iy3adRpfFoap.png)

3. 增加巴西DC-e菜单：开票中，开票失败（可重开），近期发票（可以取消发票和下载XML）

![发票管理菜单](../extracted/images/prd/feishu_QP3Fd8HQ3ou5.png)
![发票管理界面](../extracted/images/prd/feishu_Q4QDdo2LuoFF.png)
![发票管理界面2](../extracted/images/prd/feishu_F5xudM00JoFl.png)

## 三、需求说明

### 0. 套餐修改

![套餐修改](../extracted/images/prd/feishu_OjTZd0Ot9oXZ.png)
![套餐权益](../extracted/images/prd/feishu_QhrBdnoX8ox2.png)
![订阅信息](../extracted/images/prd/feishu_ZEMUdAY2KoDH.png)

### 1. 发票设置增加巴西DC-e设置

![DC-e菜单](../extracted/images/prd/feishu_QFZcdtTd9of8.png)
![DC-e列表](../extracted/images/prd/feishu_Hk2Kd4qAno3N.png)

#### 筛选项
| 字段 | 类型 | 说明 |
|------|------|------|
| 发票账号 | 输入，模糊搜索 | 输入内容搜索发票账号字段的值 |
| CNPJ | 输入，精准匹配 | 搜索所有账号类型为CNPJ的数据中CNPJ字段的值 |
| CPF | 输入，精准匹配 | 搜索所有账号类型为CPF的数据中CPF字段的值 |
| 店铺名称 | 输入，模糊匹配 | 搜索所有已绑定店铺数据中的店铺名称 |

#### 列表字段
| 字段 | 类型 | 说明 |
|------|------|------|
| 发票账号 | 字母，符号 | CNPJ展示公司名称，CPF展示个人名称 |
| CNPJ/CPF | 数字，字母，符号 | 根据发票类型展示对应字段的值 |
| 已绑定店铺 | 按钮/数量 | 未绑定显示"+绑定店铺"，已绑定显示数量+悬浮 |
| A1证书 | *d*h*m | 展示剩余可用时间，为0时展示"更换"按钮 |
| 状态 | 授权中/已授权/已过期 | |
| 操作 | 设置/更多（删除） | |

#### 添加发票账号
![添加账号](../extracted/images/prd/feishu_ThfGdmNnJoca.png)

| 字段 | 是否必填 | 说明 |
|------|----------|------|
| 账号类型 | 是 | CNPJ/CPF（默认CNPJ） |
| CNPJ | 条件必填 | 14位，格式：00.000.000/0000-00 |
| CPF | 条件必填 | 11位，格式：000.000.000-00 |
| A1证书 | 是 | .pfx或.p12格式 |
| A1密码 | 是 | 最多30位 |

![校验1](../extracted/images/prd/feishu_NCBcdizVRok1.png)
![校验2](../extracted/images/prd/feishu_QJnBdKyLEouH.png)

#### 设置操作
![设置](../extracted/images/prd/feishu_VDzQdXIg6oxt.png)
![设置详情](../extracted/images/prd/feishu_SWyhdoW3FonJ.png)

#### 发货地址信息
![地址信息](../extracted/images/prd/feishu_FxwAdsbarovF.png)

#### A1证书模块
![A1证书](../extracted/images/prd/feishu_H6DVdtAgNoDB.png)

### 2. DC-e订单开票
![开票入口](../extracted/images/prd/feishu_S9padk68eofY.png)

### 3. 发票管理增加巴西DC-e菜单
![导航栏](../extracted/images/prd/feishu_JZrHdTt5foQX.png)
![导航栏2](../extracted/images/prd/feishu_WnGMdlVlFoSk.png)

#### 3.1 开票中
![开票中](../extracted/images/prd/feishu_Yrl8d7IS8ogT.png)

#### 3.2 开票失败
![开票失败](../extracted/images/prd/feishu_Fn4sdW3Quob7.png)

#### 3.3 近期发票
![近期发票](../extracted/images/prd/feishu_TANUdqEzzocV.png)

取消发票弹窗：
![取消弹窗](../extracted/images/prd/feishu_S8gWdjwL3oTP.png)

DACE打印：
![DACE](../extracted/images/prd/feishu_KMxHdgrwaoxh.png)
![DACE详情](../extracted/images/prd/feishu_XE8rdcSroo00.png)

#### 3.4 导出范围
![导出](../extracted/images/prd/feishu_CK6OdNv1hoVK.png)

## 四、名词解释
- DC-e：Documento Auxiliar da Declaração de Conteúdo eletrônica
- DACe：DC-e的纸面展示文档，PDF格式
- DACe有三个作用：随货通行、人工校验、数字索引（44位接入码+二维码）
