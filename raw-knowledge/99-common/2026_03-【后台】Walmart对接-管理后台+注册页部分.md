| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 匡紫嫣 | 前端：赖长宽后端：梁志钢 | 产品自测 | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2026-03-23 | 1.1 |  |  |  | 补充官网落地页页面说明 | 2026-03-30 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

匡紫嫣

前端：赖长宽

后端：梁志钢

产品自测 

默认版本1.0，评审或开发过程中有修改，增加修改记录

2026-03-23

1.1

补充官网落地页页面说明

2026-03-30

# 一、项目背景

## 背景介绍

今年UpSeller将对接Walmart平台，支持用户管理自己的Walmart店铺。为了给运营侧解答用户疑问、统计数据时提供相关支持帮助，需要在管理后台的相关模块页面增加显示Walmart的相关数据和操作。

## 竞品调研/平台调研

Walmart对接全项目流程：

# 二、项目概述

## 功能概述

1. 管理后台相关平台页面展示Walmart的数据信息、操作功能
1. 新用户注册授权第二步页面，各站点增加显示walmart的logo
## 预期收益

配合walmart对接的整体需求；运营可在管理后台查看用户授权walmart店铺后的相关数据

## 注意事项

暂无

## 名词解释

暂无

# 三、需求说明

## 

### “User detail”页面

#### 信息展示

平台多选项增加“Walmart”，如果被查询的用户有授权Walmart店铺，则“授权店铺”表格下需要显示该用户Walmart店铺的详情信息

![AeDGdNT3Ioq2.png](images/AeDGdNT3Ioq2.png)

#### 操作要求

授权店铺表，操作列中的同步数据，支持运营在后台手动同步用户Walmart店铺的产品信息和订单信息

![UiOjdVA4voER.png](images/UiOjdVA4voER.png)

### “信息查询”页面

可选平台增加选项“Walmart”。平台选择Walmart时，“接口”字段可选项如下：

- 同步产品（单个）
- 同步订单（单个）
![WYDbdWHuEofN.png](images/WYDbdWHuEofN.png)

### 3.其他数据展示页面

其他由于新增Walmart平台需要进行数据展示、选项调整的模块如下

#### 店铺统计

平台选项增加Walmart；展示每天用户授权Walmart平台的各项数据

![Q677dT4lyoVq.png](images/Q677dT4lyoVq.png)

#### 产品功能统计

##### 刊登平台统计

![ZkS1dyTQgoRS.png](images/ZkS1dyTQgoRS.png)

##### 采集来源统计

![SKtodmYhUoqX.png](images/SKtodmYhUoqX.png)

#### 订单平台统计

![BnvDdPi5QoIl.png](images/BnvDdPi5QoIl.png)

#### 店铺查询-平台选项

![NGB9dWOSYoKP.png](images/NGB9dWOSYoKP.png)

#### 删除店铺日志-平台选项

![IflBdssiIoPU.png](images/IflBdssiIoPU.png)

#### 刊登报错查询-平台选项

![AntddC2i1ozW.png](images/AntddC2i1ozW.png)

#### 订单全部日志-平台选项

##### 订单报错查询

![Ip7mdSMfgoAZ.png](images/Ip7mdSMfgoAZ.png)

##### 订单开票报错

![PejudGZ5FohE.png](images/PejudGZ5FohE.png)

## 注册授权页

用户经营地区选择“墨西哥”，进入授权第二步时，授权平台logo增加Walmart；选择其他站点时，则在“其他平台”下方增加Walmart的logo。同时，最下方的其他未对接平台中需要去掉Walmart的选项

各个站点授权第二步的Walmart logo位置如下：

![DDb2doHFtoZG.png](images/DDb2doHFtoZG.png)

![DzcCdR2vno9m.png](images/DzcCdR2vno9m.png)

![TDwtd4Inlo8Z.png](images/TDwtd4Inlo8Z.png)

![LA5zdaIZ1oGQ.png](images/LA5zdaIZ1oGQ.png)

![Xw6HdgzFUorT.png](images/Xw6HdgzFUorT.png)

同时，后台“授权转化统计”的walmart选项删除。

![DKj1ddKmdos5.png](images/DKj1ddKmdos5.png)

## 官网

添加walmart选项及walmart落地页，落地页复用官网速卖通落地页的样式、图标等

![DBSOdJSstoef.png](images/DBSOdJSstoef.png)

Walmart落地页“特色功能”展示内容如下（具体的功能logo和间距排版复用速卖通落地页）：

![JNmOdTDt6odR.png](images/JNmOdTDt6odR.png)

# 四、参考资料

1. 授权页翻译：https://doc.weixin.qq.com/sheet/e3_AAMA9AbzAH8TVmPYSUBRLOJO0IB2g?scode=ABMAQQcHAAYuX0ozCTAYcA5wZDAF4&tab=BB08J2
1. 官网Walmart落地页翻译文档：https://doc.weixin.qq.com/sheet/e3_AMgA5wb9ANAqhKxHghJTqqJXRbb9D?scode=ABMAQQcHAAY1E0Rw1XAYcA5wZDAF4&tab=BB08J2
# 五、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 否 |  | 统计需求 | 是 | 对接Walmart完成后，需要统计用户授权Walmart店铺、刊登产品、生成订单等数据，并展示在管理后台相应模块 | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 是 | 根据现有已对接平台的同步频次，定时同步Walmart的数据 | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  | 是否影响移动端， CPA，后台 | 否 |  |
需求项

是/否

具体说明

系统日志

否

统计需求

是

对接Walmart完成后，需要统计用户授权Walmart店铺、刊登产品、生成订单等数据，并展示在管理后台相应模块

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

是

根据现有已对接平台的同步频次，定时同步Walmart的数据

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

是否影响移动端， CPA，后台

否

