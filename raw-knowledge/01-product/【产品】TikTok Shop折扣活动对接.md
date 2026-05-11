文档作者：陈东鹏
评审时间：202x-xx-xx
参与评审：xx、xx

## 1、相关文档

1. 产品设计：  story 【产品-S】TikTok Shop折扣活动对接 产品已验收 黄承武;     s 【产品-S】TikTok Shop折扣活动对接     2025-07-14 截止 产品已验收        P1  
1. UI设计：无
1. 其它：无
## 2、需求背景

线上多位用户（PUID=129669、14等等）反馈，期望能在TikTok Shop的在线产品列表，展示产品的实际销售价是多少（活动折扣价）；

目前TikTok Shop平台仅是对接了产品刊登，还没有对接折扣活动；所以在线产品的列表页，还不支持展示产品当前的折扣价是多少；本次需求会对接TikTok Shop的折扣活动以及支持在产品列表回显产品的折扣价；

## 3、技术方案

### 业务流程

- 明确流程范围：确定业务流程的起点和终点。明确流程涉及的用户角色和系统模块。
- 流程图：描述业务流程图，包括主要的用户路径和系统交互节点。
![QPRBdzhnKoHe.png](images/QPRBdzhnKoHe.png)

![Wv9VdqvVoonB.png](images/Wv9VdqvVoonB.png)

### 任务拆解

#### 公共修改（规范 ）

- 公共组件：xxx
简单描述：背景 - 修复xxx，优化xxx，支持xxx
相关截图：
- 公共方法：xxx
简单描述：背景 - 修复xxx，优化xxx，支持xxx
相关截图：
#### 页面/组件/接口设计

任务类型：(组件/接口设计)

1. 新增或改动组件或页面；
活动列表页
up-main\src\views\products\tiktokMarketing\promotion\list\ListIndex.vue
活动编辑页
up-main\src\views\products\tiktokMarketing\promotion\edit\EditIndex.vue
基础信息
up-main\src\views\products\tiktokMarketing\promotion\edit\module\BasicInfo.vue
产品列表
up-main\src\views\products\tiktokMarketing\promotion\edit\module\ProductInfo.vue
添加产品弹窗
up-main\src\views\products\tiktokMarketing\promotion\edit\modal\AddProductModal.vue
添加/编辑活动价格弹窗
up-main\src\views\products\tiktok\publish\list\modal\EditActivityPriceModal.vue
批量编辑折扣
up-main\src\views\products\tiktokMarketing\promotion\edit\module\BulkEditPromotionDiscount.vue
批量编辑价格
up-main\src\views\products\tiktokMarketing\promotion\edit\module\BulkEditPromotionPrice.vue
1. 新增或改动缓存（本地缓存，内存缓存，其它）
1. 新增或改动交互接口
活动类型=产品， 不管是变种和单品类型的产品，数据都挂在产品那层结构
活动类型=变种， 产品是单品，数据挂在产品那层，产品时变种，数据挂在多变种那层
1. 新增或改动产品翻译
1. 非功能设计
步骤
1. 步骤一：描述步骤或任务，必要时附上代码或图例。
1. 步骤二：描述步骤或任务，标明负责人和预估时间。
1. 步骤三：描述步骤或任务，注明可能的技术难点及解决方案。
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
1. 前端版本：无
1. 上线顺序：无
1. 环境部署：无
1. 监控和报警：无
## 8、回滚处理方案

1. 回滚条件：出现严重bug，导致用户无法打开页面；导致用户无法通过其它方式解决问题；导致用户产生经济影响。
1. 回滚步骤：找到前一个tag版本，打开（Jenkins发版 / UpSeller）重新发布。
## 9、代办清单

1.xxx 于 时间：2023-11-06 完成

