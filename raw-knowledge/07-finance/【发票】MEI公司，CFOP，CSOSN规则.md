# 一、需求背景

帮助文档链接： 针对MEI类型的公司，该商品的CSOSN或CFOP设置错误，请前往【税种管理】检查并修改——UpSeller ERP 帮助中心

![YgoEdOK1zoKJ.png](images/YgoEdOK1zoKJ.png)

![ZfTsdBZsioNp.png](images/ZfTsdBZsioNp.png)

![GBLZdGHE6o8J.png](images/GBLZdGHE6o8J.png)

![I1Y6dPNKooQG.png](images/I1Y6dPNKooQG.png)

改动范围： 

1、创建公司，税务信息为MEI时， 生成 MEI税种， 并在Webmaniar进行创建（后端要考虑不重复创建）

2、 定义MEI税种： 整体使用 Simple 转销的税种， 针对 出库的场景 CSOSN 统一按102, CFOP 分别对应 5102 和6102. 

3、订单的税种默认匹配规则

# 二、需求描述

1. 创建公司的税务类型为MEI时，在税种管理列表新增一个MEI公司的税种，可以使用此税种补充公司信息，新增公司的同时创建新的MEI税种并且同步Webmaniar进行创建，同时新税种为MEI公司的默认税种
1. 新增的MEI税种信息：ICMS中跨州交易-出库场景的CFOP默认为6102，其他信息与simple的转销税种一致
1. 添加税种时，增加判断，如果选择的公司是MEI，则使用新增的MEI税种补充下方的税种信息
# 三、需求描述

## 新增1个默认税种规则

当用户新增了1个税务类型为“MEI（年营业额≤R$8.1万）”的发票账号时，税种管理默认新增1个MEI税种，并同步Webmaniar进行创建；

1）触发节点：保存公司信息时，获取到公司的税务类型，当税务类型为“MEI”的时候，同步Webmaniar进行创建1共个新的MEI税种且为此公司的默认税种

2）原有的simlpe2个税种模板不变，依旧创建，是只有公司的税务类型为MEI的时候新增一个默认的MEI税种

![AIOzdCwheo6N.png](images/AIOzdCwheo6N.png)

![F9JUdAaVvovX.png](images/F9JUdAaVvovX.png)

![HsCzd69dRo9f.png](images/HsCzd69dRo9f.png)

## 新增MEI税种信息

除去以下字段内容，剩余的字段以及默认值均与Classe de impostos para Saída de produtos de revenda（采购经销）的税种模板一致

1）备注：Classe de impostos para Saída de produtos de revenda（MEI）

2)  ICMS中跨州交易-出库场景的CFOP默认为6102

3）税种编号：从Webmaniar创建时获取

![ClWldu58Ro8q.png](images/ClWldu58Ro8q.png)

## 添加税种展示增加判断

3.1 当公司列表中，对MEI公司进行编辑的详情页中，点击税种管理tab，进行添加税种时，默认使用新增的Classe de impostos para Saída de produtos de revenda（MEI）的税种模板，ICMS中跨州交易-出库场景的CFOP默认为6102

![CvwJdQEm3ok6.png](images/CvwJdQEm3ok6.png)

3.2 当在税种管理列表点击添加税种时，在创建税种的页面，根据所选的“公司列表”字段值的税务类型增加判断，如果所选公司的税务类型为MEI，则默认使用新增的Classe de impostos para Saída de produtos de revenda（MEI）的税种模板，ICMS中跨州交易-出库场景的CFOP默认为6102

![ULxtdtmyhoP7.png](images/ULxtdtmyhoP7.png)

# 四、非功能需求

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

