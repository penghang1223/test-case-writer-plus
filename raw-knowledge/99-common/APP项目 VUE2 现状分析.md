要把 Vue2.7 项目升级到 Vue3，先把“现状摸清楚”做扎实，才能把路径拆成可控的阶段、明确收益与风险。

下面实现路径

项目现状分析清单 → 升级方案选择 → 路径规划/里程碑的做法（偏落地）。

## 现状分析：先做“可升级性体检”

目标是回答三件事：升级阻塞点是什么、改动量在哪、怎么切分上线风险。

### 1.1 基础信息盘点（输出：升级基线）

- Vue 现状：Vue 2.7.16 构建工具是 webpack
- Node 版本、包管理器（pnpm）、Monorepo（pnpm workspace）
- 运行端：仅 Web
### 1.2 依赖与生态扫描（输出：依赖风险分级表）

把依赖分三类分级：阻塞（无 Vue3 版本）/高风险（可替代但改动大）/低风险（平滑）。重点关注：

- 状态管理：Vuex（vuex@3.6.2 升级到 Vuex4 或迁 "pinia": "^2.2.4"）
- 路由：vue-router（vue-router@3.5.3→"vue-router": "^4.4.5" 变化大）
- UI 组件库：Antd （1.7.8 → 4.2.6 变化大）
- 表格（原生table表格，antd表格 1.7.8，vxe-table表格("vxe-table": "^3.6.13")）
- 图表（"@antv/g2plot": "^2.4.7"，"echarts": "^5.4.3"）
- 富文本：("@ckeditor/ckeditor5-vue2": "^3.0.1")
- 表单校验：无
- 国际化：vue-i18n（vue-i18n@8.26.5→"vue-i18n": "^10.0.4"）
- 旧插件：vue-property-decorator、vue-class-component、各种基于 Vue.prototype 的插件
- 自研组件库/业务组件：存在大量使用 $listeners、$scopedSlots、filters、sync、slot-scope 等 Vue2 特性
建议做一个表（至少字段：包名/当前版本/Vue3 替代版本或方案/改动影响面/负责人/风险等级/是否阻塞）。

### 1.3 代码形态与“Vue2 特性使用面”统计（输出：改造热点清单）

用全局搜索/AST 扫描都行，至少把这些点的出现频次与模块分布统计出来：

- new Vue() 入口、render: h => h(App)、全局 mixin、全局 filter、Vue.use
- Vue.prototype.$xxx 挂载
- Options API vs Composition API 使用比例（2.7 已支持组合式 API，这对迁移很关键）
- filters（Vue3 已移除）
- .sync、slot-scope、scopedSlots、functional: true
- $listeners、$attrs 依赖方式（合并逻辑变了）
- this.$set / this.$delete（Vue3 响应式不同）
- 事件修饰符/自定义事件（v-model 变更：value/input → modelValue/update:modelValue）
- JSX/TSX、render 函数、手写指令（directive 钩子差异）
- 依赖 ref 行为、$children/$parent 等不稳定 API
### 1.4 构建与工程能力评估（输出：迁移保障缺口）

升级成功往往取决于工程保障：

- 单元测试/组件测试覆盖率：公共UI组件100%
- 监控：性能指标（LCP/CLS）腾讯云
- 发布策略：是否支持灰度（待调研方案）
### 1.5 业务与页面拆分（输出：迁移切片方案）

把系统按“可独立上线的单元”拆成切片，优先选：

- 边缘页面（低流量/低复杂度）→ 试点
- 强复用组件（改一次影响大）→ 早期验证，但要有测试兜底
- 核心链路（下单/支付/登录）→ 最后迁或在强保障下迁
---

## 方案选择：

### 微前端/多应用拆分并行迁移（适合超大项目、历史包袱重）

把新功能/新模块用 Vue3（甚至 Vite）新建子应用，旧系统维持 Vue2.7：

- 通过基座统一登录/路由/通信
- 逐步把旧模块替换为 Vue3 子应用
 优点：可持续交付；缺点：架构复杂、通信与样式隔离成本高。
---

## 升级里程碑

### 里程碑 0：产出《现状报告 + 风险清单》（1～3 天～1 周）

交付物：

- 依赖风险分级表（含阻塞项处理建议）
- Vue2 特性使用热点清单（按模块/页面分布）
- 迁移切片（试点模块 + 核心模块）
- 建议路径（A/B/C）与粗略工期
### 里程碑 1：工程保障与“可回滚”能力（并行 1～2 周）

- 接入错误监控与发布灰度（待调研）
- 启用性能分析
### 里程碑 2：先清阻塞依赖（1～4 周，视项目而定）

- UI 库/富文本/表格/校验等先替换或升级
- 统一封装 v-model、事件、表单组件接口（为 Vue3 适配做“隔离层”）
- 清理 filters、prototype 注入、全局 mixin 的滥用
### 里程碑 3：试点迁移（1～2 个切片）

- 选低风险页面/模块，跑通：路由、状态、请求、鉴权、埋点、样式
- 形成迁移模板与 codemod 规则（对源码做批量自动改写的规则/脚本”（常见基于 AST 解析），用来处理高频、可确定的 Vue2→Vue3 语法/API 差异，减少后续人工）
- slot-scope → v-slot
- .sync → v-model:xxx（并同步事件名）
- filters 用法 → 改成函数调用（如 {{ a | f }} → {{ f(a) }} 或 format.f(a)）
- $listeners/$scopedSlots 的常见迁移模式
- v-model：value/input → modelValue/update:modelValue（尤其是自研组件）
- 部分 Vue.use/全局注册模式的替换（按你们约定的插件化写法）
### 里程碑 4：批量迁移 + 稳态上线

- 按切片推进，保持每次发布可回滚
- 每个切片完成：测试、监控无异常、性能不退化
---

## 更多信息

## 运营周期

2021-11-11 ~ 现今 （4年+）

## 团队人数（8人）

## 项目架构

### 构建工具：webpack

### 依赖

### cdn依赖

### Node: 18.18.0

### 包管理器: pnpm@9.0.6

### Monorepo: workspace

### 浏览器支持范围：谷歌/火狐（最新两个版本）

## 路由数

469+

## 组件数

公共UI组件：80+

已抽离vue2：20+

已经升级vue3：0

公共业务组件：96+

已抽离vue2：0

已经升级vue3：0

## vue代码统计

### 文件数

#### 统计方式（根目录执行）

find packages/up-main/src -type f -name "*.vue" | wc -l

#### 统计信息

1778个vue文件

![R9Kod3zLCoZq.png](images/R9Kod3zLCoZq.png)

### 行数

#### 统计方式（根目录执行）

 find packages/up-main/src -type f -name "*.vue" -print0 | xargs -0 wc -l

#### 统计信息

41345行vue代码

![FUBad4TWMoAq.png](images/FUBad4TWMoAq.png)

## 阻塞项结论 + 目标架构 + 分阶段里程碑 + 每阶段验收标准

### 阻塞/高风险点

#### 关键结论

1. Ant Design Vue 1.7.8 → 4.2.6：这是一次“几乎等同换 UI 框架”的升级量（组件 API、样式变量、Form/Modal/Table 等差异巨大）。
1. vue-router 3 → 4：路由配置、守卫、滚动行为 等都有迁移成本；路由 469+，必须“分阶段”。
1. vue-i18n 8 → 10：API 与使用方式变化明显， lang-check/translate 检测，必须保证使用方法一致性。
1. CKEditor：ckeditor5-vue2：需要迁到 Vue3 对应包/封装方式（这是典型阻塞点，抽离业务层组件）。
1. 大量 Vue2 特性（filters、slot-scope、$listeners、scopedSlots、.sync）：这是“批量机械改造”+“少量复杂点位人工”的组合，适合 配置规则自动替换 + 规范化封装。
### 目标形态（建议的最终架构）

在 pnpm workspace 下形成“同仓双栈”：

- up-main-v2（现有 Vue2.7 应用，稳定运行）
- up-main-v3（新的 Vue3 应用，承接被迁移的业务切片）
- up-ui：公共 UI 组件库 拆两条产物线
- up-ui-v2（继续服务存量）
- up-ui-v3（新写/迁移后的组件）
- up-i18n：做成“框架无关层”+ “vue2/v3 适配层”
- up-utils：尽量框架无关
微前端方案

- 统一登录态/鉴权（基座做）
- 统一埋点/监控口径（adapter 做，“适配层”，把不同实现（Vue2/Vue3、Antd v1/v4、主/子应用）适配成同一套接口）
- 样式隔离策略（至少约定命名空间/前缀，Antd 尤其重要）
#### 统一能力适配层

封装：request、auth、埋点、feature flag、灰度策略、时间/时区、权限、全局提示、下载等，避免到处 Vue.prototype

### 依赖风险分级（按你项目“先动谁”的顺序）

[嵌入表格]

## 迁移里程碑（按 7 人团队、持续交付来拆）

### 里程碑 1：灰度/回滚与“同仓双应用骨架”（1–2 周）

目标：不改业务，也能把 V3 子应用跑起来并接入现有登录、菜单、监控。

- 基座（V2）增加“路由分发”：某些一级路由前缀（如 /v3/**）交给 V3 子应用
- 接入灰度策略（按puid）
- V3 子应用接入：鉴权、请求、埋点、国际化最小闭环、错误监控
验收：能灰度打开一个空白/示例页面；可一键回滚到 V2；监控能区分 v2/v3。
### 里程碑 2：依赖隔离层（Adapter）与“先封装后迁移”能力建设（2–4 周）

目标：把最痛的点变成“可替换实现”，而不是全局散落修改。

- filters：在 V2 侧统一替换为 utils/format 或 computed（禁止新增 filter）
- Vue.prototype.$xxx：迁入 up-adapter（导入式调用），V2 继续兼容一段时间
- Editor/Table/Message/Modal 做业务适配组件（对外 API 固定）
验收：新代码不再新增 Vue2 特性；核心能力都能通过 adapter 调用；封装组件有单测/快照。
### 里程碑 3：试点切片迁移（2–3 周 / 1 个切片）

选型建议：优先选“依赖简单、路由独立、表单少”的模块。

- V3 子应用：Vue3 + router4 + pinia + antdv4 + vue-i18n10
- 迁移内容：页面 + 依赖的业务组件（最少闭环）
验收：试点模块线上灰度 5% 无 P0；性能不退化；回滚无损。
### 里程碑 4：批量迁移（按“页面簇/业务域”滚动推进）

每个批次（比如 20–40 路由）固定节奏：

- 自动化改造（slot-scope/.sync/$listeners 等）+ 人工收口
- 迁移过程中禁止 V2 升 Antd 4（避免双倍成本）
验收：每批次都有对比指标（错误率、核心接口成功率、LCP/CLS）。
## 第一批切片（具体标准）

从 469 路由里挑试点，建议满足，从易到难：

- 不在核心交易链路
- 页面之间耦合低（不需要跨模块共享复杂状态）
## 微前端

基于：qiankun + V3 子应用走 bundler 引入，以及菜单域（首页/产品/订单/采购/库存/客服/数据/财务/设置），推荐用“基座(V2) 分发一级路由 → V3 子应用承接整块业务域”的方式推进，避免在同一路由树里混迁导致守卫/权限/面包屑/缓存策略反复改。

## qiankun 落地的目标切分（建议）

- 主应用（Vue2.7）：继续承载存量 + 统一登录态/权限/菜单/埋点/灰度/错误监控入口
- 子应用（Vue3）：承载被迁移的业务域（建议从“数据/设置/财务”里选一块开始）
路由分发建议（示例）：

- V2 保持：/home、/product/**、/order/** ...
- V3 接管：/data/**
## 第一批试点业务域推荐（按你菜单）

优先级（从易到难，且尽量避开表格/富文本“重灾区”）：

1. 设置（通常页面少、流程短、依赖相对少）
1. 数据（多为看板/图表，echarts、g2plot 迁移成本相对可控）
1. 财务（中风险：表格多，但业务链路通常可灰度）
不建议首批：订单/产品/库存/采购（高频核心链路 + 表格/复杂交互密集），客服（往往强耦合第三方/复杂状态）。

## qiankun + bundler 共存的关键约束（必须先定规则）

### 3.1 依赖与样式隔离

- Ant Design Vue：V2 用 1.x（CDN），V3 用 4.x（bundler）。为避免样式互相污染：
- 子应用容器加独立根节点（如 #subapp-v3）
- qiankun 开启严格样式隔离（或约定子应用样式命名空间），并验证 antd 的全局样式影响范围
- 子应用不要复用 V2 的全局 window.antd、window.Vue 等，全部 bundler 引入
### 3.2 通信与共享能力（建议做成一个最小“主子契约”）

主应用提供：

- getUser() / hasPermission(code)
- track(event) 埋点
- open(url) / go(routerName)（统一跳转）
- i18n：至少约定语言码与切换事件（先“跟随主应用语言”）
子应用只通过契约拿能力，不直接依赖主应用内部 store/router 结构。

## 里程碑（按你项目现状精简到可执行）

### M1（1–2 周）：跑通骨架

- 主应用接入 qiankun，注册 Vue3 子应用（空壳）
- 灰度开关（按puid）+ 回滚方案（路由开关）
- 子应用接入鉴权、请求、监控、国际化最小闭环
验收：线上可灰度访问 /v3/settings/xxx 这类页面，出错可秒回 V2。
### M2（2–4 周）：选一个业务域试点迁移（建议“设置”）

- V3 内部：router4 + pinia + antdv4 + i18n10
- 把该域的公共组件同步迁一小撮（只迁必要的）
验收：该域全量路由在 V3 可用，灰度 5% ，无 P0，性能指标不退化。
### M3（滚动）：按业务域扩大

按“个人中心 →财务 →数据 →设置 → 其它核心域”的顺序推进。

## 二、qiankun 注册与路由分发策略（含回滚）

方案是 V2 主应用 + V3 子应用（bundler 引入），推荐用“主应用负责菜单与顶层路由，子应用内部自管理二级路由”。

### 主应用（V2）路由分发策略

- 主应用新增一个“挂载页/容器页”：
- path：/v3/finance/:pathMatch(.*)*（或 Vue2 router3 写法用通配）
- component：MicroAppContainer（里面渲染 qiankun 容器 DOM）
- 主应用菜单中“财务（灰度）”指向 /v3/finance（先不要改原 /finance）
### qiankun 注册（主应用）

- registerMicroApps([{ name, entry, container, activeRule, props }])
- activeRule：匹配 /v3/finance
- props：传入最小“主子契约”
- getUser、locale、setLocale（或订阅语言变化）
- track、reportError
- go（统一跳转）
- featureFlags（灰度开关读取）
### 子应用（V3）路由策略

- 子应用用 vue-router@4，createWebHistory 的 base 设置为 /v3/finance/（或从 qiankun props 注入）
- 子应用内部路由从 / 开始定义，例如：
- / → 财务首页
- /bill-list、/bill-detail/:id、/reconcile …
### 回滚策略（必须可一键）

建议做 三层回滚：

1. 菜单级回滚：线上配置把“财务（灰度）”入口隐藏/移除（用户只会走 V2 财务）
1. 路由级回滚：主应用在进入 /v3/finance/** 时判断灰度开关，不满足则 replace('/finance' + 原子路径映射)
1. 发布级回滚：子应用独立发布，出问题回滚子应用版本，不动主应用
路径映射：建议在试点期先做“粗映射”（全部回到 V2 财务首页），稳定后再补细粒度 path 对应表。

---

## 三、2~4 周试点任务拆分（7 人团队 + 新增 2–3 人专做升级）

“不影响主线新业务”的组织方式拆：新增 2–3 人负责迁移，其余继续迭代业务；同时要求业务迭代遵循“新增页面尽量落 V3 财务域”或至少不继续加重 Vue2 特性。

### 人员角色建议（共 3 人升级小组）

- A（迁移负责人/架构）：qiankun 集成、主子契约、灰度/回滚、工程规范
- B（业务迁移）：财务域页面迁移、路由、状态、API 联调
- C（组件与适配层）：Antd v4 封装、i18n v10 接入、公共组件迁移（只迁必须的）
若只加 2 人：A+B 合并，C 由原团队支持。

---

## 四、可执行清单（按周）

### 第 1 周：骨架 + 灰度 + 回滚（必须完成）

-  主应用接入 qiankun，注册 finance-v3
-  主应用新增 /v3/finance/** 容器路由与菜单入口（可灰度展示）
-  子应用创建：Vue3 + router4 + pinia + antdv4 + i18n10（最小可运行）
-  主子契约：用户/语言/埋点/错误上报/跳转（最小集）
-  回滚：灰度开关不命中自动跳回 V2（至少回到 V2 财务首页）
验收：线上/预发可让白名单用户访问 V3 财务空页面；关闭开关立刻回 V2。
### 第 2 周：财务域“首批低风险页面”迁移（建议 5–10 个路由）

-  选定首批页面（报表/列表/明细优先）
-  请求层、错误码、loading/empty 标准化
-  i18n：文案读取与切换联动（跟随主应用）
-  监控：V3 子应用错误、接口失败率、核心性能指标可观测
验收：首批页面功能对齐 V2（或满足新业务需求），灰度 1% 无阻断问题。
### 第 3 周：补齐关键公共组件/交互（再迁 10–20 个路由）

-  封装 V3 侧常用 UI 能力（message/modal/表格封装一层，避免直接散用 antd API）
-  权限指令/组件
-  路由守卫：未登录/无权限/异常跳转一致
-  补路径映射表（V3→V2 回滚时能回到对应页面）
验收：灰度 5% 稳定，回滚能落到对应 V2 页面，线上无明显样式污染。
### 第 4 周：试点收口与推广条件达成

-  输出迁移模板（子应用骨架、页面模板、组件封装规范）
-  输出 codemod 规则（至少覆盖：slot-scope/v-slot、.sync、filters 替换策略的一部分）
-  产出“财务域迁移手册”：新增页面默认写 V3；V2 只修 bug
验收：升级小组可以“每周稳定迁移 N 个路由”的节奏跑起来；业务团队可复用模板继续迁。
---

##  V2 财务路由，转换成“V3 子应用首批接管范围（按第2周/第3周分批）”+“qiankun 分发/回滚映射表（草案）”。

---

## V2 财务域真实前缀与路由结构（当前）

- 顶层：/:lang?/finance
- 默认重定向：redirect -> { name: financeProfitReportOrder }
- 一级子路由： 
- invoice-report/**
- profit-report/**
展开后的实际 path（含可选 lang）：

- 发票报表 
- /:lang?/finance/invoice-report/company
- /:lang?/finance/invoice-report/store
- /:lang?/finance/invoice-report/ncm-sales
- 利润报表 
- /:lang?/finance/profit-report/order
- /:lang?/finance/profit-report/order/:platform（mercado/shopee/shein/tiktok/physical 等）
- /:lang?/finance/profit-report/store
---

## V3 子应用建议接管的首批路由范围（财务）

### 接管策略（强烈建议）

- V3 子应用先用影子前缀：/:lang?/v3/finance/**
 好处：不动原 /finance，上线/回滚都“零侵入”。
- V3 子应用内部 router base：/${lang?}/v3/finance/（实现上用动态 base 或在主应用传 lang）
### 第2周（首批：低风险、快速闭环）

优先迁移“发票报表”这组（结构扁平、无多平台动态段）：

- /:lang?/v3/finance/invoice-report/company
- /:lang?/v3/finance/invoice-report/store
- /:lang?/v3/finance/invoice-report/ncm-sales 并在 V3 内提供：
- /:lang?/v3/finance → 重定向到 .../profit-report/order 或你们现有默认页（建议先与 V2 保持一致）
### 第3周（第二批：利润报表，包含动态 platform 段）

- /:lang?/v3/finance/profit-report/order
- /:lang?/v3/finance/profit-report/order/:platform
- mercado | shopee | shein | tiktok | physical（来源 allPlatform.xxx.value）
- /:lang?/v3/finance/profit-report/store
这样分批的原因：第2周先用“无动态段+页面更独立”的模块跑通 qiankun、权限、i18n、埋点、样式隔离；第3周再处理 :platform 这类更容易引发路由/状态耦合的问题。

---

## qiankun 注册与路由分发（含回滚策略）

### 3.1 主应用（V2）路由新增一个容器页

新增路由（示意）：

- path：/:lang?/v3/finance/*（router3 用通配写法实现）
- component：MicroAppContainer（内部 <div id="subapp-finance-v3"></div>）
### 3.2 qiankun 注册（主应用）

- activeRule：匹配 /:lang?/v3/finance
- container：#subapp-finance-v3
- props（最小契约）： 
- getUser
- locale + onLocaleChange(cb)（或事件）
- hasPermission(code)（至少支持 finance.show）
- track/reportError
- go(routerName)（主应用跳转封装）
### 3.3 回滚策略（按你们财务域做“可用草案”）

灰度判断点：主应用进入 /:lang?/v3/finance/** 前置判断 featureFlag.financeV3 === true 且用户在白名单。

- 不满足灰度：直接回滚到 V2 对应路径（见下方映射表）
- 子应用挂载失败/白屏超时（比如 3–5 秒）：自动回滚到 V2 对应路径，并上报监控
---

## V3 ↔ V2 路径映射表（草案，可直接用来实现回滚）

规则：把 /v3/finance 去掉 v3 段即可回到 V2，同样保留 :lang?。

[嵌入表格]

实现上你可以用一条通用转换：

- path.replace('/v3/finance', '/finance')
---

## 2–4 周试点任务拆分（升级小组 2–3 人；其余继续做新业务）

假设新增 3 人（A 架构/基建、B 页面迁移、C 组件/i18n/适配），给出按周清单：

### 第1周：qiankun + 骨架 + 可回滚

- A：主应用接入 qiankun、容器路由、灰度开关、失败回滚、监控上报
- C：V3 子应用工程初始化（Vue3/router4/pinia/antdv4/i18n10）、接主子契约
- B：整理财务域接口调用清单、页面依赖（表格/图表/导出）并做迁移顺序确认
验收：白名单可打开 /:lang?/v3/finance，关闭开关必回 V2。
### 第2周：迁 “invoice-report” 3 个路由（首批上线灰度）

- B：迁移 company/store/ncm-sales 页面
- C：封装 V3 侧通用能力（request、message/modal、权限判断、i18n 取词方式）
- A：补齐路由守卫（权限 finance.show、lang 处理）、发布流水线/独立部署与回滚
验收：3 个页面线上灰度 1%–5%，错误率/核心接口成功率不劣化。
### 第3周：迁 “profit-report” + :platform 动态段

- B：迁移 profit-report/order + order/:platform + store
- C：把 allPlatform 映射与路由 params 逻辑固化（避免散落）
- A：补齐路径映射回滚的自动化、白屏兜底策略
验收：财务域主要路由在 V3 可用；可按用户灰度；异常自动回 V2。
### 第4周（若需要）：收口与模板化

- 输出迁移模板（子应用骨架、页面模板、权限/i18n/埋点标准）
- 输出最小 codemod（至少覆盖你财务域迁移中遇到的高频点）
验收：后续迁移其它域时可复制模板开干，升级小组节奏稳定。
---

###  lang 强依赖：建议主应用把当前 lang 作为 props.localePrefix 传给子应用，子应用统一按该前缀生成路由与跳转

