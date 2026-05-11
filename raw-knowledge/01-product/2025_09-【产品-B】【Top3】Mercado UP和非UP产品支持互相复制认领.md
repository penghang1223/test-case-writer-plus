![EVKpd9DsXo9m.png](images/EVKpd9DsXo9m.png)

![B5tldt6p3oHp.png](images/B5tldt6p3oHp.png)

![HQbfdHChuoja.png](images/HQbfdHChuoja.png)

# 一、需求背景

用户只有一个店铺时，店铺升级为User Product了，用户像复制之前的"普通在线产品" 到 "User Product" 产品发布。目前无法支持。

目前Mercado的 普通在线产品只能复制到 普通店铺（非User Product店铺），"User Product"产品只能复制到 User Product店铺，还不支持 "UP"和"非UP" 产品/店铺互相复制认领；

# 二、需求描述

1、另针对Mercado在线产品，User Product产品页面，“复制为新产品”选择店铺的弹窗，支持的Mercado店铺，全部放开。即支持 "UP"和"非UP" 产品互相复制并认领到店铺；

![EEfydUz3boe1.png](images/EEfydUz3boe1.png)

2、复制为新产品的进度条弹窗

![LZTidIXBsosk.png](images/LZTidIXBsosk.png)

如复制为新产品的目标店铺，是"普通店铺"，则展示在"Product has been successfully duplicated and moved to draft" 下，点击"Draft"跳转到 "Mercado在线产品"草稿箱；

如复制为新产品的目标店铺，是"User Product店铺"，则展示在"Product has been successfully duplicated and moved to User Product draft" 下，点击"Draft"跳转到 "User Product"草稿箱；

3、复制为新产品的处理逻辑

Mercado在线产品（普通在线产品）

复制到 "在线产品"：现有线上流程不变；

复制到 "User Produtc"：与"在线产品搬家认领到User Product"流程一样。需要将"在线产品"转成 "User Produtc" 格式；

User Product ：

"Item维度"复制到 "在线产品"：按勾选/所选的"Item"进行复制；【复制为新产品的进度条弹窗，按"Item"数量进行计算】

"Family+UP 维度"复制到 "在线产品"：则与"family+UP产品搬家认领到在线产品"流程一样；【复制为新产品的进度条弹窗，按"Family"数量进行计算】

复制到 "User Produtc"：现有线上流程不变；

4、字段映射

字段过滤处理（√不过滤，×表示过滤）

[嵌入表格]

# 三、操作日志

暂无

# 四、异常场景/敏感数据处理

暂无

# 五、参考资料

【【产品】支持采集认领产品到Mercado-UP产品】

[附件: 【产品】支持采集认领产品到Mercado-UP产品-UpSeller 产研-TAPD平台.pdf]

【【产品-B】支持产品搬家和复制为新产品到Mercado UP】

[附件: 【产品-B】支持产品搬家和复制为新产品到Mercado UP-UpSeller 产研-TAPD平台.pdf]

# 六、非功能性需求

[嵌入表格]

