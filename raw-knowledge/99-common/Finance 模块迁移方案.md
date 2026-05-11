## 1. 背景与目标

| 项目 | 说明 | 主应用 | packages/up-main：Vue 2.7、Webpack、Vue Router 3、Vuex、ant-design-vue 1.x | 子应用 | packages/up-main-micro：Vue 3、Vite、vite-plugin-qiankun、ant-design-vue 4.x、Pinia | 目标 | 将 views/finance 内页面迁入子应用，路由仍经主应用 URL 访问；子应用内渲染业务并完成语法与 UI 库升级 |
项目

说明

主应用

packages/up-main：Vue 2.7、Webpack、Vue Router 3、Vuex、ant-design-vue 1.x

子应用

packages/up-main-micro：Vue 3、Vite、vite-plugin-qiankun、ant-design-vue 4.x、Pinia

目标

将 views/finance 内页面迁入子应用，路由仍经主应用 URL 访问；子应用内渲染业务并完成语法与 UI 库升级

明确排除（本次不迁移）：views/settings/finance（设置-财务科目等）与 views/finance（利润/发票等报表）为不同模块，不纳入本次迁移。

## 2. 迁移范围清单

按 整体范围 → 路由入口 → 全部 .vue → 配套 .js → 跨模块引用 矩阵排期。

### 2.1 整体范围说明

| 范围 | 路径 | 是否需要迁移 | 主导航【财务】 | /:lang?/finance/** → packages/up-main/src/views/finance/** | 是 | 设置里的财务 | settings/.../finance → views/settings/finance/** | 不迁移 | 数据模块中被财务引用 | @v/analytics/common/*（明细 §2.5） | 需迁移（随子应用可 import，拷贝或下沉包） |
范围

路径

是否需要迁移

主导航【财务】

/:lang?/finance/** → packages/up-main/src/views/finance/**

是

设置里的财务

settings/.../finance → views/settings/finance/**

不迁移

数据模块中被财务引用

@v/analytics/common/*（明细 §2.5）

需迁移（随子应用可 import，拷贝或下沉包）

### 2.2 路由入口页（迁移主单位）

订单利润：FINANCE_PROFIT_REPORT_ORDER 与 5 个子路由（Mercado / Shopee / Shein / TikTok / 手工）共用一个入口 profitReport/orderProfit/Index.vue；子路由 path 来自 appConfig.allPlatform，meta.state 区分平台（对齐 router/modules/finance/index.js）。子应用路由树须同构，勿拆成多个入口组件。

| 路由 name（routerNames.js） | 路径片段（相对 finance，无 /:lang?/finance） | 入口组件（@v = src/views） | 说明 | 优先级 | FINANCE | / | @v/redirect/Index.vue | 重定向进利润-订单利润 | 基座协调 | FINANCE_INVOICE_REPORT | invoice-report | @v/finance/invoiceReport/Index.vue | 发票侧栏 + router-view | P1 | FINANCE_INVOICE_REPORT_COMPANY | invoice-report/company | @v/finance/invoiceReport/nfeReport/companySummary/Index.vue | NF-e 公司汇总 | P2 | FINANCE_INVOICE_REPORT_STORE | invoice-report/store | @v/finance/invoiceReport/nfeReport/storeSummary/Index.vue | NF-e 店铺汇总 | P2 | FINANCE_INVOICE_REPORT_NCM_SALES | invoice-report/ncm-sales | @v/finance/invoiceReport/ncmReport/salesReport/Index.vue | NCM 销售 | P2 | FINANCE_PROFIT_REPORT | profit-report | @v/finance/profitReport/Index.vue | 利润侧栏 + router-view | P1 | FINANCE_PROFIT_REPORT_ORDER | profit-report/order | @v/finance/profitReport/orderProfit/Index.vue | 订单利润父级 | P4 | FINANCE_PROFIT_REPORT_ORDER_*（5 子路由） | profit-report/order/{平台} | 同上 | meta.state = 平台值 | P4 | FINANCE_PROFIT_REPORT_STORE | profit-report/store | @v/finance/profitReport/storeProfit/Index.vue | 店铺利润 | P3 |
路由 name（routerNames.js）

路径片段（相对 finance，无 /:lang?/finance）

入口组件（@v = src/views）

说明

优先级

FINANCE

/

@v/redirect/Index.vue

重定向进利润-订单利润

基座协调

FINANCE_INVOICE_REPORT

invoice-report

@v/finance/invoiceReport/Index.vue

发票侧栏 + router-view

P1

FINANCE_INVOICE_REPORT_COMPANY

invoice-report/company

@v/finance/invoiceReport/nfeReport/companySummary/Index.vue

NF-e 公司汇总

P2

FINANCE_INVOICE_REPORT_STORE

invoice-report/store

@v/finance/invoiceReport/nfeReport/storeSummary/Index.vue

NF-e 店铺汇总

P2

FINANCE_INVOICE_REPORT_NCM_SALES

invoice-report/ncm-sales

@v/finance/invoiceReport/ncmReport/salesReport/Index.vue

NCM 销售

P2

FINANCE_PROFIT_REPORT

profit-report

@v/finance/profitReport/Index.vue

利润侧栏 + router-view

P1

FINANCE_PROFIT_REPORT_ORDER

profit-report/order

@v/finance/profitReport/orderProfit/Index.vue

订单利润父级

P4

FINANCE_PROFIT_REPORT_ORDER_*（5 子路由）

profit-report/order/{平台}

同上

meta.state = 平台值

P4

FINANCE_PROFIT_REPORT_STORE

profit-report/store

@v/finance/profitReport/storeProfit/Index.vue

店铺利润

P3

### 2.3 views/finance 内全部 .vue

路径相对 packages/up-main/src/views/finance/。

| 文件路径 | 角色 | 归属 | 难度 | invoiceReport/Index.vue | 布局 | 发票报表 | 轻 | invoiceReport/nfeReport/companySummary/Index.vue | 路由页 | 公司汇总 | 中 | invoiceReport/nfeReport/companySummary/module/ListFilter.vue | 筛选 | 公司汇总 | 轻 | invoiceReport/nfeReport/companySummary/module/CompanyTable.vue | 表格 | 公司汇总 | 轻 | invoiceReport/nfeReport/companySummary/module/MonthTable.vue | 表格 | 公司汇总 | 轻 | invoiceReport/nfeReport/storeSummary/Index.vue | 路由页 | 店铺汇总 | 中 | invoiceReport/nfeReport/storeSummary/module/ListFilter.vue | 筛选 | 店铺汇总 | 轻 | invoiceReport/nfeReport/storeSummary/module/StoreTable.vue | 表格 | 店铺汇总 | 轻 | invoiceReport/nfeReport/storeSummary/module/MonthTable.vue | 表格 | 店铺汇总 | 轻 | invoiceReport/ncmReport/salesReport/Index.vue | 路由页 | NCM 销售 | 中 | invoiceReport/ncmReport/salesReport/module/ListFilter.vue | 筛选 | NCM | 轻 | invoiceReport/ncmReport/salesReport/module/ListTable.vue | 表格 | NCM | 轻 | profitReport/Index.vue | 布局 | 利润报表 | 轻 | profitReport/orderProfit/Index.vue | 路由页 | 订单利润（多平台） | 中 | profitReport/orderProfit/module/ListFilter.vue | 筛选 | 订单利润 | 轻 | profitReport/orderProfit/module/ListMoreFilter.vue | 筛选弹层 | 订单利润 | 轻 | profitReport/orderProfit/module/ListTableFilter.vue | 表头筛选 | 订单利润 | 轻 | profitReport/orderProfit/module/SummaryModule.vue | 摘要区 | 订单利润 | 中 | profitReport/orderProfit/list/ListFunction.vue | 工具/弹窗 | 订单利润 | 轻 | profitReport/orderProfit/list/ListTableCommon.vue | 列表 | 订单利润 | 轻 | profitReport/orderProfit/list/ListTableSheinByStatement.vue | 列表 | Shein 账单 | 轻 | profitReport/orderProfit/list/ListTableHeader.vue | 表头 | 订单利润 | 轻 | profitReport/orderProfit/modal/CostRecalculationModal.vue | 弹窗 | 订单利润 | 轻 | profitReport/orderProfit/modal/CostReEnterModal.vue | 弹窗 | 订单利润 | 中 | profitReport/orderProfit/modal/EditOrderCostModal.vue | 弹窗 | 订单利润 | 中 | profitReport/orderProfit/modal/SheinStatementDetailsModal.vue | 弹窗 | Shein | 轻 | profitReport/orderProfit/modal/SyncReportModel.vue | 弹窗 | 订单利润 | 轻 | profitReport/storeProfit/Index.vue | 路由页 | 店铺利润 | 重 | profitReport/storeProfit/module/ListFilter.vue | 筛选 | 店铺利润 | 轻 | profitReport/storeProfit/modal/AddStoreFeeFullModal.vue | 全屏弹窗 | 店铺利润 | 中 | profitReport/storeProfit/modal/FeeLogFullModal.vue | 全屏弹窗 | 店铺利润 | 轻 | profitReport/storeProfit/modal/ImportStoreFeeModal.vue | 弹窗 | 店铺利润 | 轻 |
文件路径

角色

归属

难度

invoiceReport/Index.vue

布局

发票报表

轻

invoiceReport/nfeReport/companySummary/Index.vue

路由页

公司汇总

中

invoiceReport/nfeReport/companySummary/module/ListFilter.vue

筛选

公司汇总

轻

invoiceReport/nfeReport/companySummary/module/CompanyTable.vue

表格

公司汇总

轻

invoiceReport/nfeReport/companySummary/module/MonthTable.vue

表格

公司汇总

轻

invoiceReport/nfeReport/storeSummary/Index.vue

路由页

店铺汇总

中

invoiceReport/nfeReport/storeSummary/module/ListFilter.vue

筛选

店铺汇总

轻

invoiceReport/nfeReport/storeSummary/module/StoreTable.vue

表格

店铺汇总

轻

invoiceReport/nfeReport/storeSummary/module/MonthTable.vue

表格

店铺汇总

轻

invoiceReport/ncmReport/salesReport/Index.vue

路由页

NCM 销售

中

invoiceReport/ncmReport/salesReport/module/ListFilter.vue

筛选

NCM

轻

invoiceReport/ncmReport/salesReport/module/ListTable.vue

表格

样式：随页面引用处理。

### 2.4 配套 .js

路径相对 views/finance/。

| 文件路径 | 作用 | 主要引用方 | 迁移要点 | invoiceReport/nfeReport/companySummary/js/index.js | 公司汇总数据/导出 | companySummary/Index.vue | 请求层；decimal/格式化 | invoiceReport/nfeReport/storeSummary/js/index.js | 店铺汇总 | storeSummary/Index.vue | 同上 | invoiceReport/ncmReport/salesReport/js/index.js | NCM 列表 | salesReport/Index.vue | 同上 | profitReport/storeProfit/js/index.js | 店铺利润接口/列配置 | storeProfit/Index.vue、弹窗 | CustomColumns | profitReport/orderProfit/js/listColumnConfig.js | 列/平台/VT | 多组件 | 核心；多平台 | profitReport/orderProfit/js/listObserver.js | 列表共享状态 | ListFilter 等 | Pinia/composable | profitReport/orderProfit/js/tool.js | 工具 | 订单利润 | 纯函数 | profitReport/orderProfit/js/platform/commonConfig.js | 通用平台配置 | 多平台 | 体量大，回归 | profitReport/orderProfit/js/platform/shopeeMercado.js | Shopee/Mercado | 订单利润 | 平台差异 | profitReport/orderProfit/js/platform/shein.js | Shein | 订单利润、ListFunction | 平台差异 | profitReport/orderProfit/js/platform/tiktok.js | TikTok | 订单利润 | 平台差异 | profitReport/orderProfit/js/platform/physical.js | 手工店 | 订单利润 | 平台差异 |
文件路径

作用

主要引用方

迁移要点

invoiceReport/nfeReport/companySummary/js/index.js

公司汇总数据/导出

companySummary/Index.vue

请求层；decimal/格式化

invoiceReport/nfeReport/storeSummary/js/index.js

店铺汇总

storeSummary/Index.vue

同上

invoiceReport/ncmReport/salesReport/js/index.js

NCM 列表

salesReport/Index.vue

同上

profitReport/storeProfit/js/index.js

店铺利润接口/列配置

storeProfit/Index.vue、弹窗

CustomColumns

profitReport/orderProfit/js/listColumnConfig.js

列/平台/VT

多组件

核心；多平台

profitReport/orderProfit/js/listObserver.js

列表共享状态

ListFilter 等

Pinia/composable

profitReport/orderProfit/js/tool.js

工具

订单利润

纯函数

profitReport/orderProfit/js/platform/commonConfig.js

通用平台配置

多平台

体量大，回归

profitReport/orderProfit/js/platform/shopeeMercado.js

Shopee/Mercado

订单利润

平台差异

profitReport/orderProfit/js/platform/shein.js

Shein

订单利润、ListFunction

平台差异

profitReport/orderProfit/js/platform/tiktok.js

TikTok

订单利润

平台差异

profitReport/orderProfit/js/platform/physical.js

手工店

API 注册：packages/up-main/src/utils/api/finance/；请求走主应用 $http / 子应用 props（见 §4、register.js；完整说明见仓库文档 §8 API 与网络层）。

### 2.5 财务引用 analytics（须一并可访问）

路径约 packages/up-main/src/views/analytics/common/（@v/analytics/common）；子应用须能 import（拷贝或下沉 up-ui 等）。

| 组件 | 别名路径 | 财务内引用方 | 用途 | TotalData | @v/analytics/common/TotalData（或 .vue） | 各 NF-e/NCM/storeProfit/SummaryModule | 汇总卡片、摘要 | LineChart | @v/analytics/common/LineChart（或 .vue） | 公司/店铺汇总、SummaryModule | 趋势图 | ExportResultModal | @v/analytics/common/ExportResultModal | 公司/店铺汇总、ListFunction | 导出结果 |
组件

别名路径

财务内引用方

用途

TotalData

@v/analytics/common/TotalData（或 .vue）

各 NF-e/NCM/storeProfit/SummaryModule

汇总卡片、摘要

LineChart

@v/analytics/common/LineChart（或 .vue）

公司/店铺汇总、SummaryModule

趋势图

ExportResultModal

@v/analytics/common/ExportResultModal

公司/店铺汇总、ListFunction

导出结果

### 2.6 网络与 Hooks（详见 §4、useMainEvents；展开见仓库文档 §8）

- Qiankun props 含 mainAppUtils.$http；子应用在 packages/up-main-micro/src/hooks/useMainEvents.js 封装 $http 出口。
- 主/子 Webpack / Vite 别名一致（@、@v、@c、@u、@a）。
### 2.7 其它主应用依赖（除 §2.5）

- @c/* 将主应用目录下文件平迁到子应用对应目录下，里面语法暂时不修改，UI组件隐式使用了V4版本的暂时也不管，除非会有破坏性的兼容问题，重点提示说明
- @v/common/* 这个地方用的如果是analytics下面的就平迁过去，如果已经迁移了就不再迁
- @u/* 优先使用子应用的utils内的方法，其次查找主应用是否通过props传递，如果传递并且子应用封装了hooks模式，优先使用hooks模式，否则使用props传入直接使用
- @/store 子应用优先 useSystemStore() 等与主应用对齐，再考虑用传入的dispatch直接处理
## 3. 微前端与路由协作

### 3.1 分层职责（方案思路）

| 层级 | 角色 | 职责 | 主应用 | 容器管控层 | 全局路由匹配、微应用 加载 / 挂载 / 卸载 生命周期、左侧菜单与布局（如 sideMenu、MicroPage） | 子应用 | 业务渲染层 | 维护完整业务路由树（含 children）；按浏览器完整路径做内部匹配并渲染页面组件 |
层级

角色

职责

主应用

容器管控层

全局路由匹配、微应用 加载 / 挂载 / 卸载 生命周期、左侧菜单与布局（如 sideMenu、MicroPage）

子应用

业务渲染层

维护完整业务路由树（含 children）；按浏览器完整路径做内部匹配并渲染页面组件

### 3.2 主应用 router/micros/allRoutes.js（由脚本生成，勿手改）

### 3.3 侧栏与布局

- 利润报表：meta.sideMenuName: 'profitReportMenu' 等，由主应用 sideMenu + micro-page.vue 挂载（与 components/sideMenu/index.js 的 require.context 规则一致）。
- 发票报表：侧栏若在主应用承载，同样通过独立 sideMenu 组件 + meta.sideMenuName 对齐；业务内容区由子应用渲染。
## 4. 主子数据关系（主应用 Vuex / 子应用 Pinia）

## 5. Vue 3 / Ant Design Vue 4 升级要点

子应用（up-main-micro）为 Vue 3 + ant-design-vue 4.x；主应用仍为 Vue 2.7 + ant-design-vue 1.x。语法与 API 以各自官方文档为准，勿混用主应用旧写法。

### 5.1 迁移标准（实施）

- 迁移如果使用到过滤器(filter) 优先查找up-main-micro/src/utils/filters.js是否支持
-如果使用到自定义指令 优先查找up-main-micro/src/utils/directives是否支持

-如果使用到eventBus 优先查找up-main-micro/src/utils/eventBus, 基于这个再实现迁移业务

| 领域 | 说明 | 文档入口 | Vue 2 → 3 迁移 | 破坏性变更、替换方案（filter、$listeners、v-model 等） |  |
领域

说明

文档入口

Vue 2 → 3 迁移

破坏性变更、替换方案（filter、$listeners、v-model 等）

财务页从主应用迁入子应用时：Vue 侧按 Vue 3 文档改写；UI 侧按 Ant Design Vue 4 文档替换，并对照 v4 迁移章节处理破坏性变更。

### 5.2 Vue 3 语法与写法（对齐  文档）

- 新迁与新建 .vue：优先 <script setup> + Composition API（ref、reactive、computed、watch、生命周期钩子命名），与 Vue 3 组合式 API 一致；与主应用共用的纯函数、类型需兼容 Vue 3 运行时。
- 路由：使用 Vue Router 4 的 useRouter、useRoute，勿在 setup 中依赖 Vue 2 式 this.$router。
### 5.3 Ant Design Vue 4（对齐 AntD4 文档）

- 组件用法：表单 Form、表格 Table、弹窗 Modal、抽屉 Drawer、分页 Pagination、选择器 Select 等，均以 Ant Design Vue 4 组件文档 的 当前版本 API 为准；禁止按主应用 1.x 的 props / 事件名照搬。
- 
### 5.4 其它依赖（财务页）

- vxe-table：遇到使用vxe-table直接复用并TODO说明，更改项也重点说明出来。
- G2Plot / ECharts：在子应用 按需安装 与主应用一样。
## 6. 先行阶段（仅路由 + 菜单第一步）

适用于：先把财务的「能进微前端 + 路由树 + 侧栏/菜单」搭好，

### 6.1 迁移finance模块路由，菜单

- 主应用：财务相关 URL 进入 Qiankun 子应用容器（micro-page.vue 激活逻辑命中财务 route.name）。
- 主应用：左侧菜单 / meta.sideMenuName 与现网一致（利润 profitReportMenu；发票按方案补主应用 sideMenu + meta）。
- 子应用：维护与主应用 router/modules/finance 同构 的路由（含 children、path、name、meta 约定部分），routerNames.finance* 不变。
### 6.2 骨架阶段验收（通过后再做业务迁移）

- 主导航进财务，侧栏与顶部表现与迁移前一致。
- 子应用成功 mount/unmount（离开财务路由时卸载行为符合预期）。
## 7. 验收检查（摘要，全量业务迁移完成后）

- 财务入口、侧栏、导航与迁移前一致
- 原 routerNames.finance* 可打开、URL 正确
- 登录态、店铺、权限一致
- 列表/导出/弹窗/平台切换无回归
- 打包子应用资源路径正确
## 8. API 与请求

- 推荐：mainAppUtils.$http（可经 up-main-micro/src/utils/network.js）；财务 API 注册仍在主应用 utils/api/finance/。
- Hooks：useMainEvents.js 统一 $http。独立调试子应用：无 Qiankun props 时 dev 兜底。
## 9. 风险摘要

路由 name/路径主子不一致；手改 micros/allRoutes.js 与脚本互相覆盖；sharedStore 漏配；重复 connect()；Qiankun 样式隔离；Pinia 单例。

## 10. 关键文件索引

| 用途 | 路径 | 主应用财务路由 | packages/up-main/src/router/modules/finance/index.js | 微前端路由表（脚本生成） | packages/up-main/src/router/micros/allRoutes.js | 子应用路由 | packages/up-main-micro/src/router/** | 容器 / 激活 | WebMain.vue、qiankun/setup/micro-page.vue | Qiankun 注册 | qiankun/setup/register.js | Vuex→Pinia | connectMainStore.js、register.js 的 sharedStore | 子应用入口 | up-main-micro/src/main.js、qiankun.js | Hooks | up-main-micro/src/hooks/useMainEvents.js |
用途

路径

主应用财务路由

packages/up-main/src/router/modules/finance/index.js

微前端路由表（脚本生成）

packages/up-main/src/router/micros/allRoutes.js

子应用路由

packages/up-main-micro/src/router/**

容器 / 激活

WebMain.vue、qiankun/setup/micro-page.vue

Qiankun 注册

qiankun/setup/register.js

Vuex→Pinia

connectMainStore.js、register.js 的 sharedStore

子应用入口

up-main-micro/src/main.js、qiankun.js

Hooks

up-main-micro/src/hooks/useMainEvents.js

