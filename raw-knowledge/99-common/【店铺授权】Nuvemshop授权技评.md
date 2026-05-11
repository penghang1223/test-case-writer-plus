1. 需求概述
1. 对接Nuvemshop平台卖家店铺授权
1. 存储店铺关键信息
#### 1.2 需求⽂档

【【设置】Nuvemshop店铺授权】
https://www.tapd.cn/66310825/prong/stories/view/1166310825001050848

#### 1.4 影响范围

1、设置-店铺授权-Nuvemshop。

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

Nuvemshop授权方式：

![Fo5EdmaIvo7o.png](images/Fo5EdmaIvo7o.png)

Nuvemshop授权交互图：

![HGsUd60Cwo2r.png](images/HGsUd60Cwo2r.png)

![Oql0dsAWEojc.png](images/Oql0dsAWEojc.png)

#### 2.3 数据库ER图

#### 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?

无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1、Nuvemshop授权回调接口。

2、应用市场授权认证接口。

#### 3.2 内部服务接⼝

Nuvemshop jar包:

1、通过授权码code获取token接口。

2、获取店铺信息详情接口。

#### 3.3 第三⽅接⼝

1,https://www.tiendanube.com/apps/authorize/token(通过code获取token接口)
2,https://api.nuvemshop.com.br/v1/5730664/store(获取店铺信息接口)

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

无

#### 4.3 定时任务

无

## 5. 开发周期

#### 5.1 ⼈⼒和排期

[嵌入表格]

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

1、t_shop

#### 6.2 权限配置

⽆

#### 6.3 上线服务和顺序

⽆

#### 6.4 定时任务

有

#### 6.5 执⾏脚本

无

## 7. 待办清单

无

