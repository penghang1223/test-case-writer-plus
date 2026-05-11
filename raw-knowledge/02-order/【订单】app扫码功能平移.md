# 一. 需求概述

## 1.1 简介：

目的是平台扫码发货功能到APP端，主要包含：

- 扫码发货功能。
- 订单详情展示功能和。
- 日志查询功能。
## 1.2  需求链接

https://www.tapd.cn/66310825/prong/stories/view/1166310825001046649

## 1.3 影响范围

- 扫码发货接口 APP端，WEB端
- 扫码后成功页面订单详情SKU展示，APP端，WEB端
- web端日志查询，筛选扫码发货日志
# 二. 技术方案

### 2.1 涉及接口流程图

![RWXIduAyJoLK.png](images/RWXIduAyJoLK.png)

### 2.2 改动范围

 扫描发货     api/order/scan

- 入参  新增   操作渠道 
- 出参 新增
- 新增国家化语言key值
## 2.3 数据模型

![Q5C2dMHxFoEe.png](images/Q5C2dMHxFoEe.png)

# 三.   上线⽅案

开发分支：feature/wip-scanShipOrder-zqm

#### 3.1 新增/修改数据库表

无

#### 3.2 权限配置

#### 3.3 上线服务和顺序

⽆

#### 3.4 定时任务

无

#### 3.5 执⾏脚本

无

