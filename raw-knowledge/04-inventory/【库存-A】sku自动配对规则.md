文档作者：杨兴兴
评审时间：2025-8-05
参与评审：xx、xx

## 1、相关文档

1. 产品设计：  story 【库存-A】sku自动配对规则 产品已验收 何雨龙;     s 【库存-A】sku自动配对规则     2025-08-20 截止 产品已验收        P1  
1. UI设计：https://codesign.qq.com/app/s/584509439680502
1. 其它：无
## 2、需求背景

用户比较复杂的sku命名规则会导致自动配对规则没办法命中，用户在配对上需花费大量时间，为节省用户在sku配对上的操作和时间成本，需完善提供更多的配对规则方案。

## 3、技术方案

### 业务流程

- 明确流程范围：确定业务流程的起点和终点。明确流程涉及的用户角色和系统模块。
- 流程图：描述业务流程图，包括主要的用户路径和系统交互节点。
![GK4WddJdqovt.png](images/GK4WddJdqovt.png)

### 任务拆解

#### 公共修改（规范 ）

- 公共组件：
1、新增sku配对规则内容部分的通用组件，需要使用到的地方或弹窗进行直接引用
组件位置：src\views\common\skuMappingRule\SkuMappingRule.vue
![JMhDdYOhuo55.png](images/JMhDdYOhuo55.png)

2、新增sku配对规则的通用弹窗，满足通用的设置需求

组件位置：src\views\common\skuMappingRule\SkuMappingRuleModal.vue

![XjIYdyx94orj.png](images/XjIYdyx94orj.png)

- 公共方法：
#### 页面/组件/接口设计

任务类型：(组件/接口设计)

1、库存设置页面里SKU匹配规则中新增设置按钮和引入sku配对规则弹窗，新增url query打开sku配对规则弹窗功能及首次打开sku自动配对功能时主动打开sku配对规则弹窗功能（浏览器缓存实现）

位置：src\views\settings\inventory\module\InventoryFeaturesSet.vue

![USTGdYhCuoGa.png](images/USTGdYhCuoGa.png)

2、店铺sku配对页面中自动配对按钮变更为下拉菜单（新增MoreBtn组件），包含按店铺配对和按勾选配对，选择打开对应的业务组件弹窗

位置：src\views\products\goods\manageMapping\storeSkuMapping\module\MoreBtn.vue

![I67NdoLMBo7l.png](images/I67NdoLMBo7l.png)

位置：src\views\products\goods\manageMapping\storeSkuMapping\module\ListHeader.vue

![LO3idMZFNoox.png](images/LO3idMZFNoox.png)

3、店铺sku配对页面中新增按店铺配对弹窗组件，处理按店铺配对的业务逻辑

位置：src\views\products\goods\manageMapping\storeSkuMapping\modal\ShopsSkuMapModal.vue

![CmIXd4ehOodp.png](images/CmIXd4ehOodp.png)

4、店铺sku配对页面中新增按勾选配对弹窗组件，处理按勾选配对的业务逻辑

位置：src\views\products\goods\manageMapping\storeSkuMapping\modal\CheckedSkuMapModal.vue

![FDFPdpffMo3n.png](images/FDFPdpffMo3n.png)

5、产品自动生成商品页面新增hover的pop提示以及二次确认的当前sku规则弹窗

位置：src\views\products\generationSku\modal\SkuRuleModal.vue

![KkKDd6NFJoED.png](images/KkKDd6NFJoED.png)

位置：src\views\products\generationSku\EditProductsSku.vue

![RfA4dJmF2o4A.png](images/RfA4dJmF2o4A.png)

4、操作日志页面设置模块下新增SKU配对规则的子模块，新增按url query参数搜索相应模块功能

位置：src\views\settings\operationLog\module\ListFilter.vue

![MBLIdwvVcoD1.png](images/MBLIdwvVcoD1.png)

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

