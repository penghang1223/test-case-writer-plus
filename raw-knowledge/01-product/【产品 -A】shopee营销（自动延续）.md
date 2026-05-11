文档作者：杨兴兴
评审时间：2026-01-22
参与评审：

## 1、相关文档

1. 产品设计：
1. UI设计：https://codesign.qq.com/app/s/639728936184056
1. 其它：无
## 2、需求背景

解决用户定期要创建相同的活动来促销，减少反复操作；

## 3、技术方案

### 任务拆解

编辑页

1、新增自动延续开关、使用情况、自动延续时间选择

![ZhLidEx0Voi9.png](images/ZhLidEx0Voi9.png)

![VWcJdY0SgoSk.png](images/VWcJdY0SgoSk.png)

2、时间统一取用户设置的时区时间，前端转换成对应的utc时间给导后端，后端返回utc时间再由前端转成用户时区时间

![Ik2wdBCTWo4k.png](images/Ik2wdBCTWo4k.png)

列表页

1、活动项新增自动延续按钮，点击打开自动延续弹窗，免费用户和次数用完用户弹新增的升级弹窗。

![LGHTdnWi2oUT.png](images/LGHTdnWi2oUT.png)

![RhUpd2MN9oG8.png](images/RhUpd2MN9oG8.png)

2、列表展示项目新增自定延续记录，点击打开自动延续记录弹窗

![ClSdddpNEozm.png](images/ClSdddpNEozm.png)

3、新增自动延续状态筛选

![Z2RcdyqQHoCi.png](images/Z2RcdyqQHoCi.png)

4、删除和结束弹窗新增关于自动延续状态判断的展示文案

![Z61LdgfeTo04.png](images/Z61LdgfeTo04.png)

![NAFWd0UPXo6R.png](images/NAFWd0UPXo6R.png)

5、列表新增按钮和列

![OWogdrNPuoRl.png](images/OWogdrNPuoRl.png)

6、列表活动新增错误提示，可展开收起


![POjnd703UodN.png](images/POjnd703UodN.png)

#### 核心页面/组件设计

任务类型：(组件/页面设计)

1. 新增common.js，将部分常量和自动延续逻辑抽离到中，方便列表页自动延续弹窗&编辑页自动延续复用
1. 新增AutoRenewRecordModal延续记录弹窗组件，路径： up-main/src/views/products/shopeeMarketing/dicountPromotion/list/modal/AutoRenewRecordModal.vue
1. 新增AutoRenewSetModal自动延续设置弹窗组件,路径： packages/up-main/src/views/products/shopeeMarketing/dicountPromotion/list/modal/AutoRenewSetModal.vue
1. 列表展示由a-table改为使用MyTable组件，方便错误信息的展示
![HElmdMWvyolU.png](images/HElmdMWvyolU.png)

1. 主要时间转换处理函数
## 4、非功能属性概要

1. 性能：无
1. 稳定性：无
1. 兼容性：无
1. SEO配置：无
1. 安全性：无
## 5、测试范围

1. 功能测试（原测试用例）
1. 非功能测试（性能/安全等）
1. 回归测试（原检查清单部分）
1. 监控验证（原上线方案部分）
1. 其他重点 - 组件改动（例如，列表组件改动影响到XXX模块调用的XXX功能）
检查清单：

- 代码检查
- 是否遵循开发规范？
- 是否充分考虑了兼容性？
- 是否有多余或难以理解的代码？
- 新增参数或行为是否对原功能有影响？
- 功能测试
- 修改后的旧功能是否可用？
- 新增或修改的功能是否行为正确？
- 边界条件是否经过测试？
- 性能是否有明显变化？
- 文档与沟通
- 修改是否在文档或注释中清楚描述？
- 是否通知了其他开发者？（团队沟通是否充分？）
- 测试覆盖率
- 是否增加或覆盖了单元测试？
- 是否对受影响的场景进行了功能验证？
## 6、评估工作量

1. 开发：负责人x人/天
1. 联调：负责人x人/天
1. 测试：负责人x人/天
## 7、上线方案

1. 公共组件：无
1. 公共方法：无
1. 权限配置：无
1. 前端版本：有
1. 上线顺序：无
1. 环境部署：无
1. 监控和报警：无
## 8、回滚处理方案

1. 回滚条件：出现严重bug，导致用户无法打开页面；导致用户无法通过其它方式解决问题；导致用户产生经济影响。
1. 回滚步骤：找到前一个tag版本，打开（Jenkins发版 / UpSeller）重新发布。
## 9、代办清单

1.xxx 于 时间：2023-11-06 完成

