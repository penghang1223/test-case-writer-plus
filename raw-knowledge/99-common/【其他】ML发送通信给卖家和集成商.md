文档作者：杨兴兴
评审时间：2025-7-16
参与评审：xx、xx

## 1、相关文档

1. 产品设计：  story 【其他 - B】ML发送通信给卖家 产品已验收 宋新月;     s 【其他 - B】ML发送通信给卖家      产品已验收        P0  
1. UI设计：无
1. 其它：无
## 2、需求背景

美客多平台通过api方式推送给每个卖家和集成商当前所有的通信，我们需要对接通信api，将平台消息展示卖家以及我们自己，方便查看。

## 3、技术方案

### 业务流程

- 明确流程范围：确定业务流程的起点和终点。明确流程涉及的用户角色和系统模块。
- 流程图：描述业务流程图，包括主要的用户路径和系统交互节点。
![Zw36d1Idio1Z.png](images/Zw36d1Idio1Z.png)

### 任务拆解

#### 公共修改（规范 ）

- 公共组件：
1、新增平台消息弹窗组件AppPlatfromMsgModule，全局弹窗模块组件GlobalModalIndex中引入，vxPlatformMsgData触发
组件位置：src\views\common\globalModal\AppPlatfromMsgModule.vue
![NtovdaKFaok8.png](images/NtovdaKFaok8.png)

- 公共方法：
1、新增美客多 平台消息类型映射
位置：src\views\notification\js\NotificationConfig.js
![YYoWdvQ1iof2.png](images/YYoWdvQ1iof2.png)

2、消息路由新增

位置：src\router\routerNames.js

![B0USdNb5joTp.png](images/B0USdNb5joTp.png)

#### 页面/组件/接口设计

任务类型：(组件/接口设计)

1、首页新增消息通知模块组件NotifyModule，使用tab组件插槽收纳引入的公告组件AnnouncementModule和平台消息PlatformMsgModule组件（新增）

组件位置：src\views\home\module\NotifyModule.vue

2、首页公告组件卡片组件和标题样式抽离到消息通知模块组件NotifyModule

组件位置：src\views\home\module\AnnouncementModule.vue

![PtjNdZ8duo2h.png](images/PtjNdZ8duo2h.png)

![FIPqdDWfyouP.png](images/FIPqdDWfyouP.png)

3、新增路由

组件位置：src\router\index.js

![O3AYdYUcGo2R.png](images/O3AYdYUcGo2R.png)

4、导航栏消息通知弹窗消息点击增加判断类型展示消息弹窗及全部通知按钮跳转路由修改

组件位置：src\views\common\messageCenter\MessageCenter.vue

![BDNgd7eaNo6f.png](images/BDNgd7eaNo6f.png)

5、消息中心页面新增【销售消息】、【平台消息】两个子菜单

组件位置：src\views\notification\Index.vue

页面链接：/#/zh-CN/notification/mercado-sales

![PDehdKBnGoNv.png](images/PDehdKBnGoNv.png)

6、【销售消息】、【平台消息】子菜单页面沿用之前通用的页面，通过判断条件展示相应页面功能模块

组件位置：src\views\notification\platform\ListIndex.vue

![GsX6dBrRCogA.png](images/GsX6dBrRCogA.png)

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

