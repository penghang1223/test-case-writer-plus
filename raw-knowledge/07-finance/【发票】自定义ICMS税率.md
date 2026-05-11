# 一、需求背景

场景1： 不同NCM， 使用不同 ICMS rate

场景2：采购退票 和 采购票 退票不一致

# 二、功能概述

- 税种增加 ICMS rate自定义配置 和 ICMSST Rate 自定义配置
- 范围： app税种管理、 
# 三、需求描述

![OUHrdeZj1onK.png](images/OUHrdeZj1onK.png)

说明：当用户选的任意场景的 CST 或 CSOSN为以下时

| ICMS税率自定义CST | ICMS税率自定义CSOSN | ICMSST税率自定义CST | ICMSST税率自定义CSOSN | 00、02、10、15、20、30、51、53、61、70、90 | 201、202、203、900 | 10、30、70、90 | 201、202、203、900 |
ICMS税率自定义CST

ICMS税率自定义CSOSN

ICMSST税率自定义CST

ICMSST税率自定义CSOSN

00、02、10、15、20、30、51、53、61、70、90

201、202、203、900

10、30、70、90

201、202、203、900

| 范围 | 税种， CPA 税种管理 | Custom ICMS Rate | 交互：在ICMS卡片的配置中， 任意一个场景配置了含以上 cst或 csosn时， 浮现该卡片 | 提示条 | This configuration is optional. Once configured, the ICMS tax rate set here in shall be applied with priority. If no ICMS tax rate is set for the state, the default ICMS tax rate of UpSeller will be adopted. | 税率 | 展示27个州的税率输入框， 非必填， 范围 0.00~100 | Custom ICMSst Rate | 交互：在ICMSst卡片的配置中， 任意一个场景配置了含以上 cst或 csosn时， 浮现该卡片 | 提示条 | This configuration is optional. Once configured, the ICMSS Tax rate set here in shall be applied with priority. If no ICMSST tax rate is set for the state, the default ICMSST tax rate of UpSeller will be adopted. | 税率 | 展示27个州的税率输入框， 非必填， 范围 0.00~100 |
范围

税种， CPA 税种管理

Custom ICMS Rate

交互：在ICMS卡片的配置中， 任意一个场景配置了含以上 cst或 csosn时， 浮现该卡片

提示条

This configuration is optional. Once configured, the ICMS tax rate set here in shall be applied with priority. If no ICMS tax rate is set for the state, the default ICMS tax rate of UpSeller will be adopted.

税率

展示27个州的税率输入框， 非必填， 范围 0.00~100

Custom ICMSst Rate

交互：在ICMSst卡片的配置中， 任意一个场景配置了含以上 cst或 csosn时， 浮现该卡片

提示条

This configuration is optional. Once configured, the ICMSS Tax rate set here in shall be applied with priority. If no ICMSST tax rate is set for the state, the default ICMSST tax rate of UpSeller will be adopted.

税率

展示27个州的税率输入框， 非必填， 范围 0.00~100

[画板/思维导图]

操作日志

| 时间 | 账号/全名 | IP | 模块 | 数据编号 | 操作类型 | 详情 | 备注 | 11/01/2026 23:29:27 | xxxxx@xxx.com | 112.95.77.23 | 设置/发票设置 | xxxxx | 编辑 | 公司名称:11.798.869 ARIANA BARBARA TONIOLI;默认:否;税务类型:Tributação Normal ou Simples Nacional, excesso sublimite de receita bruta;描述:1;ICMS:[{州内交易 - 出库,自然人 (Física),5115,20,,};{跨州交易 - 出库,自然人 (Física),6108,00,,};{州内交易 - 出库,法人 (Jurídica),5110,00,,};{跨州交易 - 出库,法人 (Jurídica),6412,41,,}];Custom ICMS Rate: [{AC:10.2, PA: 10 }]; IPI:[{通用（适用所有场景）,自然人 (Física),00,999,0.00,,};{通用（适用所有场景）,法人 (Jurídica),00,999,0.00,,}];PIS:[{通用（适用所有场景）,自然人 (Física),02,0.00,,};{通用（适用所有场景）,法人 (Jurídica),02,0.00,,}];COFINS:[{通用（适用所有场景）,自然人 (Física),02,0.00,,};{通用（适用所有场景）,法人 (Jurídica),02,0.00,,}]] | 备注： 仅记录 有值是数据， 无任何一州配置自定义税率时。 
Custom ICMS Rate: [NULL]; Custom ICMSst Rate: [NULL]; |
时间

账号/全名

IP

模块

数据编号

操作类型

详情

备注

11/01/2026 23:29:27

xxxxx@xxx.com

112.95.77.23

设置/发票设置

xxxxx

编辑

公司名称:11.798.869 ARIANA BARBARA TONIOLI;默认:否;税务类型:Tributação Normal ou Simples Nacional, excesso sublimite de receita bruta;描述:1;ICMS:[{州内交易 - 出库,自然人 (Física),5115,20,,};{跨州交易 - 出库,自然人 (Física),6108,00,,};{州内交易 - 出库,法人 (Jurídica),5110,00,,};{跨州交易 - 出库,法人 (Jurídica),6412,41,,}];Custom ICMS Rate: [{AC:10.2, PA: 10 }]; IPI:[{通用（适用所有场景）,自然人 (Física),00,999,0.00,,};{通用（适用所有场景）,法人 (Jurídica),00,999,0.00,,}];PIS:[{通用（适用所有场景）,自然人 (Física),02,0.00,,};{通用（适用所有场景）,法人 (Jurídica),02,0.00,,}];COFINS:[{通用（适用所有场景）,自然人 (Física),02,0.00,,};{通用（适用所有场景）,法人 (Jurídica),02,0.00,,}]]

备注： 仅记录 有值是数据， 无任何一州配置自定义税率时。 
Custom ICMS Rate: [NULL]; Custom ICMSst Rate: [NULL];

Webmainar接口：

![KrNodAt9MoiR.png](images/KrNodAt9MoiR.png)

![Vg6SdAFP1ojq.png](images/Vg6SdAFP1ojq.png)

