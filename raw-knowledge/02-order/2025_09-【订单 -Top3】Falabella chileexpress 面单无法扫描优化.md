| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | xxx |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2025-06-02 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

xxx 

默认版本1.0，评审或开发过程中有修改，增加修改记录

2025-06-02

# 一、项目背景

## 背景介绍

用户反馈扫描发货，无法识别chileexpress 面单。

原因：扫描出来的单号是一长串，需截取识别匹配运单号，类似mercado flex

https://upseller.feishu.cn/record/BmOsr0xY2eeibAcX1cGcNIwZnLf

![RzRDdtaavo1w.png](images/RzRDdtaavo1w.png)

## 业务调研

Chileexpress 物流

面单1（大部分是这种格式）：https://print-label.upseller.cn/pdf/2025-09-24/bea58307dc04b67e72c1bfc34aedfb47.pdf

![SsdQd1SBooJF.png](images/SsdQd1SBooJF.png)

面单2：https://print-label.upseller.cn/pdf/2025-09-24/23608c4278b0ef22fc1bec7e9815f8fd.pdf

![Heeid3Z78oKw.png](images/Heeid3Z78oKw.png)

home delivery corp 物流

https://print-label.upseller.cn/pdf/2025-09-24/3eca791ac5042aca57219eb41e1a6d58.pdf

![DqUUdVfgaofc.png](images/DqUUdVfgaofc.png)

# 二、项目概述

## 功能概述

1、Falabella CL 物流方式chileexpress, home delivery corp 扫描面单条码逻辑优化

2、范围：APP移动端（扫描发货，扫描查单），web端（扫描发货功能）

# 三、需求描述

1、Falabella CL 物流方式chileexpress, 扫描面单条码逻辑优化：

从倒数第二位往前截取12位 （不确定位数，需多找用户验证） > 平台订单号

2、Falabella CL 物流方式 home delivery corp / falaflex 扫描面单条码逻辑优化：

运单号 > 平台订单号

3、APP移动端（扫描查单）兼容mercado shipping_id 查询 和 平台订单号查询

