## 1. 需求概述

1、创建单品

2、创建单品到不同销售信息

3、创建多变种

4、创建多变种到不同销售信息

5、更新family_name

6、item维度展示

7、更改UP价格

8、更改Family中的UP信息

9、更改UPs中的销售数据

10、改UP库存

11、Webhook families改变

12、关联 尺码表

13、促销列表可以同步到新产品

14、新产品支持发布catalog

#### 1.2 需求⽂档

【【产品】ML User Product对接】https://www.tapd.cn/66310825/prong/stories/view/1166310825001046458

#### 1.4 影响范围

## 2. 技术⽅案

- 方案
- 在t_mercado_product表新增字段family_name，family_code，family_id，item_type字段。
- 新增t_mercado_user_product表，保存up数据，非full库存总数，full库存总数
- 新增up系列接口，和原有mercado产品接口分开
- 影响范围：保存，发布，更新，所有同步，产品列表页，搬家列表页，整店搬家，产品数量展示，草稿箱产品数量限制，产品导出，产品销量统计。
注意事项：

1.修改item中信息时，会同步更新该up下的以下信息

![Vr5Wd9TX4oi0.png](images/Vr5Wd9TX4oi0.png)

2.item草稿箱数量限制5000

3.发布中产品数据限制300

4.修改item新的familyName，会将up移至其他family下或创建一个新的family

5.发布，更新不传变种字段，有变种主题将主题放在产品属性中

6.有销量的item不支持修改familyName

7.修改familyName，通过当前item中保存的upId同步up信息即可，再保存up信息，并将up信息同步更新到该up下每个item中

8.开启family的webhook

9.familly的webhook同步

- 通过webhook中的familyId调用接口获取upId，再获取每个up的信息，将up信息更新至对应up下的所有item中
- 通过webhook中的familyId调用接口获取upId，再通过upId获取每个up下的itemId，同步接口返回的所有item信息
#### 2.1 涉及技术和服务

技术：Java、MySQL 、Springboot

服务：app

#### 2.2 架构图/流程图/思维导图等

mercado user product 草稿箱编辑保存流程图

![DnCMdLvlYofO.png](images/DnCMdLvlYofO.png)

mercado user product 发布更新流程图

![DyKQdAu0foHg.png](images/DyKQdAu0foHg.png)

#### 2.3 数据库ER图

## 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

1. 保存，更新，发布接口
1. 单个编辑价格
1. 单个编辑库存
1. 在线产品数量
1. 主状态产品数量
1. 产品详情接口
1. 产品列表以及筛选
1. 单个/批量上下架
1. 删除产品
1. 单个/批量发布
1. 发布到catalog
1. 修改familyName
无

#### 3.2 内部服务接⼝

无

#### 3.3 第三⽅接⼝

![GfGAdv9Fnoxa.png](images/GfGAdv9Fnoxa.png)

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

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

