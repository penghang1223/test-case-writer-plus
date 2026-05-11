## 1. 背景

需求链接：

开发分支：

后台分支：feature/wip-summaryData-cxy

## 2. 技术方案

### 2.1 概要

（1）汇总数据新增5个统计字段

（2）新增VIP客户统计、VIP年费客户统计列表

（3）新增VIP套餐定时任务

### 2.2 核心流程图

核心指标处理

![QPqgdtgaNoFi.png](images/QPqgdtgaNoFi.png)

## 2.3 数据库ER图

#### 2.3.1 表结构修改

## 3. 接口设计

（1）改造原汇总统计定时任务syncSummaryStatJob

com.meiyunji.upseller.manage.service.impl.SummaryStatServiceImpl#insertSummaryStat新增取t_package_data_stat任务表数据的逻辑

（2）新增syncPackageStatJob，执行完成时间早于syncSummaryStatJob

流程如上

（3）获取VIP客户统计分页列表

按月份倒序，取t_package_data_stat

（4）获取年费客户统计分页列表

按月份倒序，取t_package_data_stat

## 4. 数据处理

上线后重跑历史数据，重跑历史数据写另外脚本

## 5. 风险评估

## 6. 测试方案

### 6.1 影响点

数据统计，对业务无影响

## 7. 问题沟通&待办

[嵌入表格]

## 8. 开发周期

后端三天半

