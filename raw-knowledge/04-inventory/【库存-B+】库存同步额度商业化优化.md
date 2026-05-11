# 【库存-B+】库存同步额度商业化优化

## 1. 背景

需求链接：https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001055157

开发分支：feature/wip-stockBusiness-cxy

## 2. 技术方案

### 2.1 概要

（1）初始化库存权益

（2）新注册用户发放库存权益

（3）购买套餐库存权益发放

（4）核销库存权益

（5）升级套餐后置动作-袁敏处理

（6）定时刷新过期定时任务

（7）全局拦截权益校验

（8）功能权益拦截校验

### 2.2 核心流程图

初始化库存权益

之前修复数据写的工具接口，后续兼容了添加权益的功能，针对全部用户发放权益还需要做逻辑、性能优化

## 2.3 数据库ER图

#### 2.3.1 表结构修改

原来t_charge_goods_benefit和t_charge_goods_benefit_relation，t_charge_goods_benefit未维护type、common_flag，本次可以删除common_flag，新增period_fresh_type标记权益刷新周期类型

#### 2.3.2 sql语句

## 3. 接口设计

涉及接口

（1）初始化库存权益

/api/crontab/init-free-benefit

（2）新注册用户发放库存权益

原在com.meiyunji.upseller.service.charge.service.ChargeGoodsUserService#insertBaseCharge注册后进行用户基础版套餐的生成插入，插入后进行基础权益发放com.meiyunji.upseller.service.charge.strategy.benefitAllocation.PackageBenefitAllocationStrategy#allocation

原基础权益发放，用goodsId和goodsType把上架权益都拿出来了之后，代码校验写死了只支持Upcoins和Orders_Quantity两种权益发放，现有两种处理方式，1-代码增加库存推送Inventory_Sync_tips 2-维护t_charge_goods_benefit表的上架权益

组装批量插入的权益

（3）购买套餐库存权益发放

原购买套餐库存权益发放，用goodsId和goodsType把上架权益都拿出来了之后，代码校验写死了只支持Upcoins和Orders_Quantity两种权益发放，现有两种处理方式，1-代码增加库存推送Inventory_Sync_tips 2-维护t_charge_goods_benefit表的上架权益。这里有特殊情况需要确认处理方式

发放需要写入权益表，现在需要变化的是两个字段。

权益值、周期过期时间

![CjlEdQ1bgoQx.png](images/CjlEdQ1bgoQx.png)

在t_charge_goods_benefit里的存储如下，高等级无限制

![DUBKdIfKgo5Y.png](images/DUBKdIfKgo5Y.png)

在权益表里的存储形式，权益需要多字段匹配

[嵌入表格]

如果匹配到1+0这种情况，权益表写入的权益值为0，正常走周期进行刷新

如果匹配到1+1这种情况，权益表写入的权益值使用Integer.MAX_VALUE，正常走周期进行刷新

（4）核销库存权益

无需修改

（5）升级套餐后置动作-袁敏处理

在最后增加方法根据行为类型做不同场景event发送

（6）定时刷新过期定时任务

针对周期刷新任务处理

拿到周期类型之后枚举映射写新的周期权益失效时间

（7）全局拦截权益校验

无需改动

（8）功能权益拦截校验

需要在限制场景前置调用strategyCheckService.checkUsedValue进行校验，strategyCheckService.checkUsedValue方法内新增兜底，判断当前权益为库存同步时且校验失败时执行过期时间同步，执行后再次进行校验

## 4. 数据处理

整理t_charge_goods_benefit的上架状态benefit_status，把当前未使用的都改为0;type整理global和function类型；权益刷新周期类型整理。

## 5. 风险评估

（1）使用t_charge_goods_benefit和t_charge_goods_benefit_relation替换原来代码写死的逻辑，改动点较多。好处是后续维护多个权益值接入时有统一一套方案，不用过于依赖代码写死

（2）库存同步是定时任务处理，与订单权益不同，实时性要求较高，需要有兜底

## 6. 测试方案

### 6.1 影响点

套餐全流程

## 7. 问题沟通&待办

[嵌入表格]

## 8. 开发周期

后端三天

