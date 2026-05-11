文档作者：杨兴兴
评审时间：2025-8-20
参与评审：xx、xx

## 1、相关文档

1. 产品设计：  story 【产品-B+】Magalu产品发布/更新等接口更新 产品已验收 黄承武;     s 【产品-B+】Magalu产品发布/更新等接口更新     2025-09-18 截止 产品已验收        P0  
1. UI设计：无
1. 其它：无
## 2、需求背景

Magalu平台，9月1日后，会正式切换到新的API接口。历史的创建/更新产品、价格、库存等接口，将不能再继续使用。

## 3、技术方案

### 业务流程

- 明确流程范围：确定业务流程的起点和终点。明确流程涉及的用户角色和系统模块。
- 流程图：描述业务流程图，包括主要的用户路径和系统交互节点。
![KwCLdpNygoCG.png](images/KwCLdpNygoCG.png)

### 任务拆解

#### 公共修改（规范 ）

- 公共组件：
- 公共方法：
#### 页面/组件/接口设计

任务类型：(组件/接口设计)

1、magalu在线产品列表页状态栏改造为主状态和子状态

位置：src\views\products\magalu\publish\list\module\ListTable.vue

![ExWkdDbetof4.png](images/ExWkdDbetof4.png)

2、magalu在线产品创建/编辑页基础信息模块“描述”下方新增“产品状况”下拉选项

位置：src\views\products\magalu\publish\edit\module\BasicInfo.vue

![Q0gLdjPUdo40.png](images/Q0gLdjPUdo40.png)

3、magalu在线产品创建/编辑页属性模块“品牌”下方新增“模型”输入框，“保修期”修改为下拉选项，和“原产地”位置互换，隐藏模块ISBN&NCM，ANVISA&MAPA未点击不适用时改为必填

位置：src\views\products\magalu\publish\edit\module\AttributesInfo.vue

![PCaUdIljIoiU.png](images/PCaUdIljIoiU.png)

4、magalu在线产品创建/编辑页销售模块单品ean码新增勾选“我现在没有”，除勾选时为非必填，否则必填；多变种包裹尺寸/重量修改为SKU维度设置；“重量”的单位，修改为“g”

单品位置：src\views\products\magalu\publish\edit\module\salesInfo\Single.vue

![NvNJdiTrUoXB.png](images/NvNJdiTrUoXB.png)

多变种位置：src\views\products\magalu\publish\edit\module\salesInfo\VariantsList.vue

5、magalu在线产品创建/编辑页媒体文件模块新增“视频”字段，非必填仅支持输入“YouTube”视频链接

位置：src\views\products\magalu\publish\edit\module\mediaInfo\Index.vue

6、magalu在线产品列表页状态修改

位置：src\views\products\magalu\publish\list\module\ListTable.vue

7、旧结构数据兼容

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

