# 一、需求背景

目前看到的主要问题：①发票账号下面写着“已绑定店铺”，让用户误以为他已绑定好店铺了；②很多用户给店铺命名，会取差不多的名字，只有大小写区分，甚至一模一样，用户自己都分不清，也以为自己绑定好了；

![OkTCdd9cRooM.png](images/OkTCdd9cRooM.png)

③用户进入到店铺绑定页面也不知道去哪里绑定新店铺；④报错文案有问题，文案说用户要先添加开票公司，实际情况他们都已经创建好开票账号了

![T5RPdMeyqoch.png](images/T5RPdMeyqoch.png)

PUID和店铺：

①100787 BITTENCOURTPEÇAS（tk）、

②159730 Shem Importações (tk)（这个用户还有一个同样名字但是大写的店铺SHEM IMPORTAÇÕES，他以为已经绑定发票账号了）、

![QeU8dwd1GoYF.png](images/QeU8dwd1GoYF.png)

![AiFIdVw9tob7.png](images/AiFIdVw9tob7.png)

③122901 Loja Padrão（新授权店铺） 

![Bcnudp3Bpocr.png](images/Bcnudp3Bpocr.png)

![BfPWdqR1roS9.png](images/BfPWdqR1roS9.png)

④迭戈 158945 Sereia Urbana （tikotk）；洛林 174548 Fivello Country 

![Xv4CdNSQZooO.png](images/Xv4CdNSQZooO.png)

![XlZPdqJX1ovn.png](images/XlZPdqJX1ovn.png)

# 二、功能概述

开票时， 店铺未绑定 公司报错时， 弹出弹窗支持绑定公司信息， 设置 开票比例及 运费包含。 无发票账号时， 引导用户进行 创建发票账号 

# 三、需求描述

## 3.1 订单处理

### 交互：

触发：订单处理， 待开票\开票失败。 用户点击开票 或批量开票时， 验证所选订单店铺， 是否绑定发票账号， 当未绑定发票账号时，判断uid为子账号， 还是主账号。 为子账号时， 弹出报错弹窗， 店铺

子账号提示弹窗

![SNTNdORpwo9a.png](images/SNTNdORpwo9a.png)

主账号提示弹窗

![WiutdiuGKoI0.png](images/WiutdiuGKoI0.png)

说明： 

| 弹窗说明 | 列出当前选中订单中，所有为绑定发票账号的店铺。 按店铺维度展示。 |  | 提示条 | 文案： 开票失败，检测到以下店铺未绑定发票账号， 请绑定发票账号后再进行开票跳转链接： 点击invoice account setting跳转到公司管理列表页 |  | 列表 | 按 店铺维度展示数据，数据来源， 订单侧勾选的订单中位绑发票账号的 店铺。 按店铺名进行过滤 |  | store | 展示店铺名称， 及所属平台 |  | Invoice account | 下拉单选框，必填项。 内容来源 发票账号。发票账号仅展示 状态为 active的发票账号 下拉内容：空状态：回显文案： No Invoice Account Available。 点击Add Invoice Account跳转发票账号列表页有值状态：选项内容分为俩级： 每级涵盖俩组信息第一级： 公司名+ CNPJ第二级： 州2字码+公司税务类型 | 空状态：有值状态 | Product Value | 根据平台规则，复用绑定店铺处了逻辑。 保持一致， 未来改动规则要关联改动到。 选择自定义后， 右侧浮现百分比输入框。 |  | Includes Buyer's shipping fee | 根据平台规则，复用绑定店铺处了逻辑。 保持一致， 未来改动规则要关联改动到。 |  |
弹窗说明

列出当前选中订单中，所有为绑定发票账号的店铺。 按店铺维度展示。 

提示条

文案： 开票失败，检测到以下店铺未绑定发票账号， 请绑定发票账号后再进行开票

跳转链接： 点击invoice account setting跳转到公司管理列表页 

列表

按 店铺维度展示数据，数据来源， 订单侧勾选的订单中位绑发票账号的 店铺。 按店铺名进行过滤

store

展示店铺名称， 及所属平台

Invoice account

下拉单选框，必填项。 内容来源 发票账号。发票账号仅展示 状态为 active的发票账号 

下拉内容：

空状态：

回显文案： No Invoice Account Available。 点击Add Invoice Account跳转发票账号列表页

有值状态：

选项内容分为俩级： 每级涵盖俩组信息

第一级： 公司名+ CNPJ

第二级： 州2字码+公司税务类型

空状态：

![YBimdhF7loGh.png](images/YBimdhF7loGh.png)

有值状态

![IAUkdrxeKo6m.png](images/IAUkdrxeKo6m.png)

Product Value

根据平台规则，复用绑定店铺处了逻辑。 保持一致， 未来改动规则要关联改动到。 选择自定义后， 右侧浮现百分比输入框。 

Includes Buyer's shipping fee

根据平台规则，复用绑定店铺处了逻辑。 保持一致， 未来改动规则要关联改动到。

