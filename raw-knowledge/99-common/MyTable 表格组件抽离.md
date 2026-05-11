文档作者：邓全华
评审时间：2025-12-03
参与评审：邓全华

## 1、相关文档

1. 产品设计：无
1. UI设计：无
1. 其它：无
1. 代码：https://git.meiyunji.net/upseller/upseller_web/-/merge_requests/3504
## 2、需求背景

1、后续微前端拆分项目应用需要

## 3、技术方案

### 业务流程

目标迁移组件 MyTable, MyListDataEmpty

1. 抽离组件代码
1. 输出组件文档
1. 输出组件单元测试
1. 抽模块应用新抽离组件
#### 关键改造

##### 解决table样式冲突

![ZDkCdY6JGoSa.png](images/ZDkCdY6JGoSa.png)

##### 添加拖拽库cdn

文档库

![M0ScdBUPXohv.png](images/M0ScdBUPXohv.png)

UI库

![MFLmdT24GoJ0.png](images/MFLmdT24GoJ0.png)

##### 使用AI优化图片组件文档库

![XQT9djtInody.png](images/XQT9djtInody.png)

##### 修复表格组件空数据文案初始值校验问题

![AtXodMr9yofH.png](images/AtXodMr9yofH.png)

##### 优化空数据组件传值格式不合理问题内部要求对象

![FOxnddYhmoon.png](images/FOxnddYhmoon.png)

![MBkTdtwCxo2Y.png](images/MBkTdtwCxo2Y.png)

##### 修复按钮组件如果传 title 会拼接文案

![Ua53dsIq6ov3.png](images/Ua53dsIq6ov3.png)

##### 修复迁移图片组件的shopee置顶活动展示文案未配置正确翻译

![HZsudJSygoUI.png](images/HZsudJSygoUI.png)

##### 优化组件应用页面展示样式，盒子加标题展示

![MllEdMLuRoWr.png](images/MllEdMLuRoWr.png)

##### 解决UI库报错

![BcbBdqzCboD3.png](images/BcbBdqzCboD3.png)

![S1qDdfz0FoVM.png](images/S1qDdfz0FoVM.png)

##### 解决UI库内部组件引用报错

![D4BBdMiFXoc4.png](images/D4BBdMiFXoc4.png)

![L9ivdaffIo1v.png](images/L9ivdaffIo1v.png)

##### 优化分片加载方法

1. 支持取消
1. 支持多实例
1. requestAnimationFrame 替换 setTimeout 避免卡帧
![GSF9dOlE3oXU.png](images/GSF9dOlE3oXU.png)

##### 删除无效文件

![YZMCdcmF9oHT.png](images/YZMCdcmF9oHT.png)

##### 检测新代码是否未使用新组件

后续新增组件需要加配置

![RTpOdUCoCoUM.png](images/RTpOdUCoCoUM.png)

##### 业务替换

###### 库存同步列表

![UobZdXdfOouA.png](images/UobZdXdfOouA.png)

###### 订单列表（测试抽样，上线不替换）

![Sr2mdgTDEoWc.png](images/Sr2mdgTDEoWc.png)

## 4、非功能属性概要

1. 性能：有 （库存同步列表分片加载效果）
1. 稳定性：无
1. 兼容性：无
1. SEO配置：无
1. 安全性：无
## 5、测试范围

1. 功能测试 测试列表加载是否正确（订单列表，库存同步列表，库存报表 - 商品销量列表）
1. 其他重点 - 组件改动（列表组件，图片组件，空数据组件，迁移按钮组件）
1. 测试地址
1. 组件库：http://192.168.36.200:5173/
1. 文档库：
1. 空数据组：http://192.168.36.200:8080/components/basic/myListDataEmptyV2/
1. 列表组件：http://192.168.36.200:8080/components/basic/myTableV2/
1. 图片组件：http://192.168.36.200:8080/components/business/myImgBoxV2/
1. APP：http://192.168.36.200:8015/
1. 测试重点公共组件
 列表组件 packages/up-main/src/components/table/MyTable.vue

背景：入参类型和默认值不正确

改动：修正类型和默认值

测试：表格空数据展示

![GyoedwvlVohJ.png](images/GyoedwvlVohJ.png)

空数据组件 packages/up-main/src/views/common/MyListDataEmpty.vue

背景：优化空数据组件传值格式不合理问题内部要求对象

改动：优化传入值

测试：空数据加载中展示

![QtFFdUzr3odp.png](images/QtFFdUzr3odp.png)

![TV7Nd2bcgo1G.png](images/TV7Nd2bcgo1G.png)

迁移按钮组件 packages/up-ui/packages-ui/btn/MyButtonV2.vue

背景：修复按钮组件如果传 title 会拼接文案

改动：删除拼接值

测试：迁移按钮通过配置标题展示

![WJZnd8cNOoor.png](images/WJZnd8cNOoor.png)

迁移图片组件 packages/up-ui/packages-bs/myImgBoxV2/index.vue

背景：修复迁移图片组件的shopee置顶活动展示文案未配置正确翻译

改动：配置正确翻译

测试：迁移图片组件的shopee活动展示文案

![A8ehdd0RKoh8.png](images/A8ehdd0RKoh8.png)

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

1. 开发：负责人3人/天
1. 联调：负责人x人/天
1. 测试：负责人x人/天
## 7、上线方案

1. 公共组件：有
1. 公共方法：有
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

