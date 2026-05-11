⽂档作者：陈永逵、张宏伟

评审时间：

参与评审：陈永逵、张宏伟

---

## 1. 需求概述

产品规划需要，对接店小秘WMS（以下简称店小秘）、及谷仓WMS（以下简称谷仓），一期主要完成从三方仓商品创建到出库的正向流程。

#### 1.2 需求⽂档

https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007237

#### 1.3 TAPD链接

https://www.tapd.cn/66310825/prong/stories/view/1166310825001040632

#### 1.4 影响范围

仓库管理、商品管理、库存采购管理、订单管理

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app、定时任务xxl-job

第三⽅：店小秘、谷仓

#### 2.2 架构图/流程图/思维导图等

![CAURdbRcvo2y.png](images/CAURdbRcvo2y.png)

![GMY3dHsCRoi0.png](images/GMY3dHsCRoi0.png)

![UqFNdMKIHowQ.png](images/UqFNdMKIHowQ.png)

![Lye8dda3noJ9.png](images/Lye8dda3noJ9.png)

# 2.3 数据库ER图

![LGd3dr1gpoJK.png](images/LGd3dr1gpoJK.png)

## 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

店小秘WMS API文档：[文件：WMS-API文档.html]
谷仓WMS API文档：https://open.elogistic.com/docs_api/auth/get-access-token

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

1.店小秘、谷仓WMS 查询入库单定时任务。

## 5. 开发周期

#### 5.1 ⼈⼒和排期

[嵌入表格]

## 6. 上线⽅案

1、

2、

3、

4、

5、上线

#### 6.1 新增/修改数据库表

#### 6.2 权限配置

⽆

#### 6.3 上线服务和顺序

⽆

#### 6.4 定时任务

有

#### 6.5 执⾏脚本

有

## 7. 待办清单

