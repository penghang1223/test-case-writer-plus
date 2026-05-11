## 1. 需求概述

![VSvzd6vlIo9x.png](images/VSvzd6vlIo9x.png)

1，发布，更新新增汽配信息

2，同步时保存产品的汽配信息

3，同站点搬家，复制保留汽配信息，其他情况清空

4，同步保存mercado车辆信息

5，同步保存mercado分类域车辆属性信息

6，同步保存mercado车辆位置信息

7，汽车模板的增删改查

#### 1.2 需求⽂档

【【产品】ML汽配】https://www.tapd.cn/66310825/prong/stories/view/1166310825001047324

#### 1.4 影响范围

mercado产品的发布，更新，同步，搬家，复制，产品列表页以及筛选

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

#### 2.3 数据库ER图

## 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1.查询汽车信息接口

2.模板列表接口

3.已启动模板列表接口

4.添加，删除，更新模板接口

5.更新模板状态接口

6.批量编辑汽配信息接口

7.根据产品id复制其他用户产品汽配信息接口

8.复制用户自身产品列表页接口

| 接口描述 | url | 请求方式 | 请求参数 | 获取mercado汽配属性 | /api/mercado/product-vehicle/vehicle | post | {"type":0,"site":"","brandIdList":[],"modelIdList":[],"yearIdList":[],"versionIdList":[],"engineIdList":[],"fuel":"","power":"","bodywork":"","transmission":"","marches":"","doors":"","address":"","traction":"","valves":"","steeringSystem":"","typeOfAddress":"","typeOfTraction":"","transmissionControlType":"","numberOfTransmissionSpeeds":"","absBrakes":""} | 根据查询条件生成汽车信息 | /api/mercado/product-vehicle/list | post | {"type":0,"site":"","brandIdList":[],"modelIdList":[],"yearIdList":[],"versionIdList":[],"engineIdList":[],"fuel":"","power":"","bodywork":"","transmission":"","marches":"","doors":"","address":"","traction":"","valves":"","steeringSystem":"","typeOfAddress":"","typeOfTraction":"","transmissionControlType":"","numberOfTransmissionSpeeds":"","absBrakes":""} | mercado汽车模板列表页 | /api/mercado/product-vehicle-temple/index | post | {"searchType":0,"searchValue":"","id":0,"state":0} | mercado汽车模板添加 | /api/mercado/product-vehicle-temple/add | post | {"type":0,"site":"","brandIdList":[],"modelIdList":[],"yearIdList":[],"versionIdList":[],"paramList":[]} | mercado汽车信息高级筛选值获取 | /api/mercado/vehicle/filter | get | {"site":""} |
接口描述

url

请求方式

请求参数

获取mercado汽配属性

/api/mercado/product-vehicle/vehicle

post

{"type":0,"site":"","brandIdList":[],"modelIdList":[],"yearIdList":[],"versionIdList":[],"engineIdList":[],"fuel":"","power":"","bodywork":"","transmission":"","marches":"","doors":"","address":"","traction":"","valves":"","steeringSystem":"","typeOfAddress":"","typeOfTraction":"","transmissionControlType":"","numberOfTransmissionSpeeds":"","absBrakes":""}

根据查询条件生成汽车信息

/api/mercado/product-vehicle/list

post

{"type":0,"site":"","brandIdList":[],"modelIdList":[],"yearIdList":[],"versionIdList":[],"engineIdList":[],"fuel":"","power":"","bodywork":"","transmission":"","marches":"","doors":"","address":"","traction":"","valves":"","steeringSystem":"","typeOfAddress":"","typeOfTraction":"","transmissionControlType":"","numberOfTransmissionSpeeds":"","absBrakes":""}

mercado汽车模板列表页

/api/mercado/product-vehicle-temple/index

post

{"searchType":0,"searchValue":"","id":0,"state":0}

mercado汽车模板添加

/api/mercado/product-vehicle-temple/add

post

{"type":0,"site":"","brandIdList":[],"modelIdList":[],"yearIdList":[],"versionIdList":[],"paramList":[]}

mercado汽车信息高级筛选值获取

/api/mercado/vehicle/filter

get

{"site":""}

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

v2.product.get_all_vehicle_list

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

无

#### 4.3 定时任务

是

## 5. 开发周期

#### 5.1 ⼈⼒和排期

| 职位 | 负责⼈ | 时间 | 产品 | 殷瑞 |  | 后端 | 康谱华 |  | 前端 | 杨尘立 |  | 测试 | 张超 |  | 上线 | 张超 |  |
职位

负责⼈

时间

产品

殷瑞

后端

康谱华

前端

杨尘立

测试

张超

上线

张超

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

#### 6.2 权限配置

⽆

#### 6.3 上线服务和顺序

⽆

#### 6.4 定时任务

无

#### 6.5 执⾏脚本

无

## 7. 待办清单

无

