文档作者：陈旭坚
评审时间：2026-01-xx
参与评审：

## 1、相关文档

1. 产品设计：
1. UI设计：无
1. 其它：无
## 2、需求背景

目前有部分用户是不使用CNPJ开票，以及巴西Correios不开票，变成巴西邮政不限制NF-e，但是需要开具DC-e，所以需要提供开具DC-e票据的能力，直接对接税局。

专门用于无需开具 NF‑e 的货物运输场景（如个人寄件、非 ICMS 纳税人、免税 / 小额等），作为运输合规凭证。

## 3、技术方案

### 任务拆解

#### 一：发票设置——发票账号列表

##### 列表页

页面分析

![HmqPdiEorowi.png](images/HmqPdiEorowi.png)

不希望在页面出现太多if else
DC-E主要复用了NF-E的表格部分，大致修改如下

1、组件内部写好总体（表格、公司列表模块的弹窗及按钮功能），采用配置&插槽的方式进行差异配置

![Y22wdxFesoWd.png](images/Y22wdxFesoWd.png)

2、action的显示隐藏也脱离到按钮维度,如下

![Xt4Adhknno6I.png](images/Xt4Adhknno6I.png)

3、主要策略：基本采用配置化方式，差异不大就在内部使用v-if，v-else处理，差异大视情况提取组件或者各自在父组件中使用插槽（例如toolbar和一些差异化较大的表格项）。

6、保留外部修改listitem的能力（待定）

总体来说就是layout集成了所有功能，但具体你需要用哪些就自己进行配置。

##### 发票设置

![GTnnd2TXroDd.png](images/GTnnd2TXroDd.png)

- 菜单信息
packages\up-main\src\views\settings\brazilNFe\common\modal\EditAllInfoModal.vue

在js文件中设置配置内容，

![I58wdb2MtoLC.png](images/I58wdb2MtoLC.png)

![GdxedHfiqo0s.png](images/GdxedHfiqo0s.png)

- 公司信息
packages\up-main\src\views\settings\brazilNFe\invoiceAccount\allInfo\module\companyInfo\Index.vue

NFe:基本信息，公司信息，其他信息

DCe:基本信息，公司信息

与上方同理进行配置

![Y4jkdsGY6o8j.png](images/Y4jkdsGY6o8j.png)

添加账号略有差异，可复用

packages\up-main\src\views\settings\brazilNFe\invoiceAccount\VerificationA1Modal.vue

![TxiwdePj9o5H.png](images/TxiwdePj9o5H.png)

![UlSjd4Z5SoDl.png](images/UlSjd4Z5SoDl.png)

#### 

#### 三、订单列表(产品这期不做了)

设置按钮：

单个按钮

修改下方js文件中的待开票-》待开票

packages\up-main\src\views\orders\orderManage\btnController\useOrderSingleBtn.js->getListBtn

批量按钮

packages\up-main\src\views\orders\orderManage\btnController\useOrderBatchBtn.js-》 useOrderBatchBtn

- 打印DACE
可能需要加个图标与解释 

packages\up-main\src\components\btn\MyDropdownBtn.vue

![DeUhdSrJAoyk.png](images/DeUhdSrJAoyk.png)

![RndvdT2Ykoin.png](images/RndvdT2Ykoin.png)

#### 四、发票管理

写一个巴西DCE，借鉴整合巴西NF-E代码

![JQfydvUyEo3f.png](images/JQfydvUyEo3f.png)

选择借鉴而不共用commonList的理由

1、一个是因为，多个状态已经让页面很复杂了，每加多一种类型就会+n种情况去做判定

2、像产品模块的product和user product也是这么做的

#### 

## 4、非功能属性概要

1. 性能：无
1. 稳定性：发票设置页需要回归测试（页面上每个按钮功能都要简单过一遍） nfe
1. 兼容性：无
1. SEO配置：无
1. 安全性：无
## 5、测试范围

1. 功能测试（原测试用例）
1. 非功能测试（性能/安全等）
1. 回归测试：发票设置页
1. 监控验证（原上线方案部分）
1. 其他重点 - 组件改动
发票设置页面 

添加账号功能：复用原有添加账号弹框，需测试nfe添加账号、公司数量回显、列表刷新等功能是否正常。

设置功能：着重看下公司信息和AI证书部分

![EWSvd2tqpouZ.png](images/EWSvd2tqpouZ.png)

检查清单：

- 代码检查
- 是否遵循开发规范？
- 是否充分考虑了兼容性？
- 是否有多余或难以理解的代码？
- 新增参数或行为是否对原功能有影响？
- 以下部分需要抽取模块，对原巴西NF-E会有一定影响
- 发票设置页——公司列表整体功能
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
## 

