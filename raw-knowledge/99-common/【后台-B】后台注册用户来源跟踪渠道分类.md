# 背景

需求链接：

开发分支：feature/wip-userRegisterChannel-lyh

# 技术方案

### 2.1 概要

1. 支持对现有以及将来可能新增的注册渠道进行分类与配置
1. 支持分国家统计对应的渠道
1. 支持查看各渠道近期趋势
1. 国家选项中的“其他”用于存储注册用户没有选择国家的极少数情况
### 2.2 核心流程

每天定时任务按照 日期（yyyy-MM-dd） + 国家 + 注册渠道对用户注册数据和进行汇总，修改定时任务（registerChannelStatJob）统计维度

页面指标规则：

- 渠道注册人数：日期下，当日该渠道对应的注册人数 
- 渠道人数占比：当前渠道注册人数/当日注册总人数
- 次日有登录：当天注册的用户，第二天有登录的。
- 7日登录：当天注册的用户，未来7日内有登录的，需要跑未来7天数据修正。
- 当日绑店人数：当天注册的用户，当天进行店铺授权的用户数
- 7日绑店人数：当天注册的用户，7日内有登录，需要跑未来7天数据修正。
- 注册用户绑店率：7日绑店的人数/注册人数。不会超过100%。
- 授权店铺总数：当天注册的用户，授权的店铺总数。
## 2.3 数据库ER图

#### 2.3.1 表结构修改

# 接口设计

（1）分页查询注册渠道汇总数据接口，添加按国家、渠道组筛选参数

接口：http://dapi.meiyunji.net/project/999/interface/api/780634

![YfvOdnZfXoc4.png](images/YfvOdnZfXoc4.png)

（2）查询国家与渠道的关联关系（新增接口）

接口：http://dapi.meiyunji.net/project/999/interface/api/780635

![T1JhdWfVto6v.png](images/T1JhdWfVto6v.png)

（3）新增&编辑渠道组（新增）

接口：http://dapi.meiyunji.net/project/999/interface/api/780640

![FnTadAT6Jonx.png](images/FnTadAT6Jonx.png)

（4）分页查询渠道组配置（新增）

接口：http://dapi.meiyunji.net/project/999/interface/api/780641

![Hwa2dKnWyo4X.png](images/Hwa2dKnWyo4X.png)

（5）查询日期内所有渠道的统计数据（更新）(按照渠道维度展示)

接口：http://dapi.meiyunji.net/project/999/interface/api/780646

![Nvw3dY6TxoWK.png](images/Nvw3dY6TxoWK.png)

    (6) 查询渠道汇总折线图

  接口：http://dapi.meiyunji.net/project/999/interface/api/780815

![MZ52dz3Kdodj.png](images/MZ52dz3Kdodj.png)

# 数据处理

用户注册表按照从日期（yyyy-MM-dd）+ 渠道维度统计变为按日期（yyyy-MM-dd）+ 国家 + 渠道维度统计，需要重跑最近一个月的数据

# 风险评估

1、数据库的查询次数？

# 测试方案

## 6.1 影响点

# 问题沟通&待办

统计数据时，优先看手机号，如果不是中国，再判断国家，

## 8. 开发周期

后端三天

