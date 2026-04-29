# DC-e发票税局API对接技术方案

## 一、系统概述

需求链接：https://upseller.feishu.cn/wiki/JL1dwVvHji1IS0kqdPxcdFWunWc

### 1.1 背景介绍

自 2026-04-06 起，原本依赖纸质声明的运输合规场景需切换为经 SeFAZ 数字授权的 DC-e。

### 1.2 架构设计

本次采用"DCE 新表族 + NFE 共享能力最小复用"的架构。

![架构图](../extracted/images/tech-design/feishu_DPPwd3LlyoXR.png)

### 1.3 服务流程交互

#### 状态机
![状态机](../extracted/images/tech-design/feishu_Vx0QdQsEGobO.png)

#### 核心数据流
![数据流](../extracted/images/tech-design/feishu_BCltd2ukYosG.png)

### 1.4 接口设计

#### 发票账号设置服务
支持DCE账号新增、详情查询、编辑、删除。

#### 订单开票服务
面向手工单提供单个同步开票能力。

#### 发票管理服务
提供提交流水、近期发票、历史发票分页查询。

#### 税局接口对接
1. 开票：组装XML → 计算44位key → 添加签名 → 请求税局
2. 取消：组装XML → 添加签名 → 请求税局
3. 查询：组装XML → 请求税局

### 1.5 定时任务
- 税局开DCE异常补偿任务
- 发票账号过期检测

### 1.6 MySQL设计

![ER图](../extracted/images/tech-design/feishu_Y8VwdBlCZorj.png)

DCE新表统一带puid、invoice_doc_type、create_time、update_time。
