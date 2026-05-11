---

## 1. 本次迁移相关变更摘要（便于对照代码）

| 方向 | 典型路径 / 说明 | 子应用页面与组件 | packages/up-main-micro/src/views/finance/**、侧栏/布局/通用列表组件等 | 子应用路由 | packages/up-main-micro/src/router/modules/finance/index.js、allRoutes.js | 主应用微路由挂载 | packages/up-main/src/router/micros/allRoutes.js（脚本生成，勿手改逻辑源） | 主应用权限与标题 | packages/up-main/src/router/permissionRouter.js（setTitle）、router/index.js 聚合 | 路由同步脚本 | scripts/sync-micro-routes.mjs（Node 侧加载子应用路由时的 i18n 等 stub） | 主子通信 | packages/up-main/src/qiankun/setup/register.js 下发 props；子应用 qiankun.js + hooks/useMainEvents.js | 子应用入口绑定主应用工具 | packages/up-main-micro/src/main.js（mainAppUtils → globalProperties） | 样式与变量 | packages/up-main-micro/src/assets/style/base_vars.scss（含 $ant-prefix）等 | 工具与过滤器 | packages/up-main-micro/src/utils/filters.js、@u/utils 中与路由 SEO 相关的导出 | Workspace 共享包 | up-utils（深路径引用 filter）、up-ui、up-i18n（glob 扫模块）；根目录 pnpm run dev-prepare |
方向

典型路径 / 说明

子应用页面与组件

packages/up-main-micro/src/views/finance/**、侧栏/布局/通用列表组件等

子应用路由

packages/up-main-micro/src/router/modules/finance/index.js、allRoutes.js

主应用微路由挂载

packages/up-main/src/router/micros/allRoutes.js（脚本生成，勿手改逻辑源）

主应用权限与标题

packages/up-main/src/router/permissionRouter.js（setTitle）、router/index.js 聚合

路由同步脚本

scripts/sync-micro-routes.mjs（Node 侧加载子应用路由时的 i18n 等 stub）

主子通信

packages/up-main/src/qiankun/setup/register.js 下发 props；子应用 qiankun.js + hooks/useMainEvents.js

子应用入口绑定主应用工具

packages/up-main-micro/src/main.js（mainAppUtils → globalProperties）

样式与变量

packages/up-main-micro/src/assets/style/base_vars.scss（含 $ant-prefix）等

工具与过滤器

packages/up-main-micro/src/utils/filters.js、@u/utils 中与路由 SEO 相关的导出

Workspace 共享包

up-utils（深路径引用 filter）、up-ui、up-i18n（glob 扫模块）；根目录 pnpm run dev-prepare

---

## 2. 样式类名与覆盖组件库样式

### 2.1 现象

子应用在 App.vue 中通过 a-config-provider 使用了 自定义 prefixCls（如 up-micro），Ant Design Vue 实际 DOM 类名是 .up-micro-*，而不是主应用时代的 .ant-*。

### 2.2 约定

- 禁止在子应用业务样式里写死 .ant- 选择器去覆盖组件库（除非确认未改前缀）。
- 统一在公共变量中维护前缀，与 prefix-cls 保持一致，深度选择器里使用变量拼接，例如：
- packages/up-main-micro/src/assets/style/base_vars.scss 中的 $ant-prefix: up-micro（与 ConfigProvider 一致）。
- SCSS 中： .#{$ant-prefix}-tabs、.#{$ant-prefix}-menu 等。
### 2.3 后续迁移注意

迁移从主应用拷贝的 .vue/.scss 时，全局搜索 .ant-，按页面分批改为 $ant-prefix（或等价变量），避免子应用内样式不生效或误伤主应用容器。

![WQn5dMJvYo6k.png](images/WQn5dMJvYo6k.png)

![GBCSdYpF0oKf.png](images/GBCSdYpF0oKf.png)

---

## 3. 浏览器标签标题（document.title）与路由 meta

### 3.1 原因说明

- 手写主应用路由：不少页面在定义路由时已经对 meta.title / meta.seo.title 使用了 getTitle(i18n.t(...), ...)，得到的是带  - UpSeller 的成品字符串。
- sync-micro-routes 落盘到主应用：子应用路由被序列化成 JSON 后，meta 里往往只保留 i18n 的 key 字符串（甚至两个 key 用空格拼接）。若在运行时直接把该字符串赋给 document.title，标签页会显示 key，且缺少与全站一致的 getTitle 行为（含中文环境下的语序，见 packages/up-main/src/utils/utils.js 中 getTitle）。
### 3.2 主应用中的处理（permissionRouter.js）

| 项 | 说明 | 解决什么问题 | 保证 浏览器标签 始终是「当前语言可读标题 + 品牌后缀」，且与历史主应用页面规则一致。 | 谁来做 | 主应用 packages/up-main/src/router/permissionRouter.js 里路由 afterEach 调用的 setTitle(to)（读 meta.seo.title 或 meta.title）。 | 业务要做什么 | 子应用在路由 meta 里写 key 或约定格式 即可；不必在子应用页面里改 document.title（特殊页面除外）。 |
项

说明

解决什么问题

保证 浏览器标签 始终是「当前语言可读标题 + 品牌后缀」，且与历史主应用页面规则一致。

谁来做

主应用 packages/up-main/src/router/permissionRouter.js 里路由 afterEach 调用的 setTitle(to)（读 meta.seo.title 或 meta.title）。

业务要做什么

子应用在路由 meta 里写 key 或约定格式 即可；不必在子应用页面里改 document.title（特殊页面除外）。

setTitle 内部会区分：已是 … - UpSeller 成品 则直接用；否则 i18n.t + getTitle（含「两个 key 分词」等细节），不必在业务里重复这套分支。

### 3.3 translateIfRouteI18nKey 用在哪、和标题的区别

| 项 | 说明 | 解决什么问题 | 某段字符串可能仍是 i18n key（或「多段 key 用空格连在一起」），要在 页面/SEO/描述 里显示成当前语言可读文案，但不需要按标签规则加  - UpSeller、也不需要 getTitle 的两级标题语序。 | 典型使用场景 | 读取 meta.seo.description 等（主应用里 setSEODescription 已内部调用 translateIfRouteI18nKey）；自定义面包屑、侧栏标题等若直接绑 $route.meta.title，而 meta 来自同步 JSON、可能是 key 时，用 translateIfRouteI18nKey(meta.title) 做纯展示文案。 | 不要用它的场景 | 不要用它代替 setTitle 去算 浏览器标签；它不会替你完成 getTitle 的品牌与语序规则。若 UI 上需要和标签一字不差同款标题，应抽 与 setTitle 共用的规则 或单独产品约定，而不是只调 translateIfRouteI18nKey。 |
项

说明

解决什么问题

某段字符串可能仍是 i18n key（或「多段 key 用空格连在一起」），要在 页面/SEO/描述 里显示成当前语言可读文案，但不需要按标签规则加  - UpSeller、也不需要 getTitle 的两级标题语序。

典型使用场景

读取 meta.seo.description 等（主应用里 setSEODescription 已内部调用 translateIfRouteI18nKey）；自定义面包屑、侧栏标题等若直接绑 $route.meta.title，而 meta 来自同步 JSON、可能是 key 时，用 translateIfRouteI18nKey(meta.title) 做纯展示文案。

不要用它的场景

不要用它代替 setTitle 去算 浏览器标签；它不会替你完成 getTitle 的品牌与语序规则。若 UI 上需要和标签一字不差同款标题，应抽 与 setTitle 共用的规则 或单独产品约定，而不是只调 translateIfRouteI18nKey。

它和 i18n.t(整串) 不一样：整串 t 要求语言包里真有这一条长 key；而 meta 里常见的是 「多个短 key 拼在一行」 或 key 和明文混排，用这个函数可以按段处理。

它和 setTitle 不一样：translateIfRouteI18nKey 只翻译、不加  - UpSeller，也 不走 getTitle 的两级标题顺序。浏览器标签仍必须由 setTitle 统一处理。

你什么时候要自己调它：当你在页面上要展示 meta.seo.description、meta.title 等，且这些字段可能是同步过来的 key 时，先包一层 translateIfRouteI18nKey(...) 再绑到模板。

---

## 4. 主应用下发的方法与属性（mainAppUtils 等）

### 4.1 数据从哪来

- 主应用在 packages/up-main/src/qiankun/setup/register.js 的 loadMicroApp props 中传入 mainAppUtils（定义见 packages/up-main/src/main.js 导出）、mainUtils、go 等。
- 子应用在 packages/up-main-micro/src/qiankun.js 的 mount 里将 props 挂到 qiankunWindow.props，再调用 render。
### 4.2 子应用内正确使用方式

1. main.js 已做的：把 mainAppUtils 各 key 挂到 app.config.globalProperties，模板里仍可用 $http、$xxx（与主应用对齐的命名）。
1. <script setup> / 组合式：优先使用 useMainAppUtils()（packages/up-main-micro/src/hooks/useMainEvents.js）返回的 mainAppUtilsProxy：
- 通过 Proxy 在每次访问时从 qiankunWindow.props.mainAppUtils 取最新值，避免子应用模块在 props 尚未挂载 时就把 undefined 缓存进闭包。
- 对函数会做 apply(host)，保证函数内 this 与主应用侧一致。
1. 不要在子应用某个模块顶层写死 const $http = props.mainAppUtils.$http（若在 mount 之前执行会拿到空对象）；应在函数/生命周期/composable 内访问 Proxy(useMainAppUtils) 或 getCurrentInstance().appContext.config.globalProperties。
### 4.3 与 dispatch / getMainState

二者来自 props.store.connectVueStore（见 qiankun.js），同样在 mount 后写入 qiankunWindow.props。使用 useMainStoreDispatch / useMainStoreState 时应理解：首次调用时机应晚于 mount（与现有 useAppload 等用法一致）。

---

## 5. 过滤器（Filters）与格式化

### 5.1 背景

Vue 3 子应用不再使用 Vue 2 全局 filter。主应用迁移来的模板若曾依赖 | formatDate 等，需在子应用中改为函数调用或 composable。

### 5.2 当前子应用做法（utils/filters.js）

- useFormatFilters() 聚合：up-utils 中的纯过滤方法 + 通过 getGlobalProperties() 从当前 Vue 应用实例读取 $utils.formatDate、$utils.platformName 等（见 packages/up-main-micro/src/utils/appInstance.js）。
- 注意：getGlobalProperties 依赖 setAppInstance(app)（在 main.js 的 mount 之前已调用）。若在 app.mount 之前调用 useFormatFilters() 且立即使用 formatDate，可能拿到空对象——应将依赖 $utils 的逻辑放在 组件 setup / 已挂载上下文 中执行。
### 5.3 后续迁移注意

- 从主应用复制组件时，全局搜索 | （filter 语法）与 filters: 选项，逐处改为 composable 或方法。
- categoryName（见 utils/filters.js）来自子应用 @u/mainUtils：该文件是 Qiankun props.mainUtils 的代理，不是 up-utils。嵌入主应用时由主应用提供实现；独立打开子应用时可能退化为原样返回等兜底（见 mainUtils.js）。勿与 up-utils/src/filter/filter 混淆。
---

## 6. 路由同步脚本 sync-micro-routes（Node 环境）

### 6.1 典型问题

子应用路由源文件在 Node 中被 import() 时，仍会执行 i18n.t() 等。脚本内使用 stub 模块替代真实 @/i18n/i18n。

### 6.2 注意点

- stub 需与路由写法一致：若路由里调用 i18n.t()，占位模块必须提供 default.t（历史上曾出现仅 global.t 导致 i18n.t is not a function）。
- @u/mainUtils 的 getTitleFn 等在 stub 中可用无 i18n 的占位实现，仅用于生成静态路由 JSON。
---

## 7. Workspace 共享包：up-utils

### 7.1 up-utils（子应用中的引入方式）

- 依赖声明：packages/up-main-micro/package.json 中 up-utils: workspace:^，与仓库内源码联动。
- 当前财务相关常见写法：从 up-utils/src/filter/filter 按需导入 toThousands、nullData 等（见 utils/filters.js、若干 *Table.vue）。这是 直连源码路径，不经过 包入口的 dist/index.*.js（package.json 里 main/module 指向 dist）。
- 这样做的效果：
- 开发：Vite 直接编译 workspace 里的源文件，一般无需先 build 也能跑表格格式化等逻辑。
- 风险 / 注意：若将来 up-utils 调整目录或迁文件，深路径会 集体失效；与主应用侧若混用 from 'up-utils' 聚合入口 时，要确认两边取到的是 同一套实现（避免一处读 dist、一处读 src 导致行为漂移）。
### 7.2 与 mainAppUtils.$utils 的关系

- 模板/组合式里使用的 $utils.formatDate 等来自主应用 mainAppUtils 注入（见 main.js 挂 globalProperties），不是 up-utils 自动挂载的全局对象。
- useFormatFilters 中的 formatDate 实际读的是 globalProperties.$utils，因此仍受 主应用实现与子应用 mount 时机 约束（与 §5.2 一致）。
# 8、scripts/sync-micro-routes.mjs 变动说明

## 原先做法的局限

- 在 Node 里用字符串路径对 packages/up-main-micro/src/router/allRoutes.js 做 import()。
- 子应用路由模块及其依赖里大量使用 Vite 别名（@/、@u/、@v/），Node 默认无法解析，易导致 模块找不到。
- 路由文件会 静态依赖 @/i18n/i18n、@/hooks、@u/mainUtils、@u/appConfig 等：在 Node 环境会拉起 真实 i18n / Vue 运行时 / 主应用工具，要么跑不起来，要么过重、易报错（例如财务路由里调用 i18n.t()，桩不完整时出现 i18n.t is not a function）。
---

## 9、vite自动导入组件

当前配置(release)，这里只配了 resolvers，插件默认：递归扫描 src/components 下所有 .vue（deep: true）。

![OjindGZnSogn.png](images/OjindGZnSogn.png)

不扫描 src/components

## 变动一：临时目录 + 拷贝整个 router 目录

做法：mkdtemp 建临时目录，把 up-main-micro/src/router 递归复制 进去，在副本上做改写后再 import 副本里的 allRoutes.js。

原因与解决问题：

- 路由按目录拆分（如 modules/finance/index.js），只处理单文件无法覆盖全部 import 链；复制整树后，所有子文件都能被统一改写。
- 不污染仓库里子应用源码，脚本失败或中断时不留脏文件。
---

## 变动二：把 @/、@u/、@v/ 转成真实路径的 file:// URL（在脚本内）

做法：对拷贝出的 .js / .mjs 做正则替换 from '...'，将别名解析到 packages/up-main-micro/src 下具体文件（含 .js / index.js 等尝试），再转为 pathToFileURL(...).href。

原因与解决问题：

- Node 的 import() 不认识 Vite 的 @ 别名，必须变成可加载的绝对路径。
- 使用 file:// URL 而非裸 Windows 路径，减少 ESM 加载在跨平台下的异常。
---

## 变动三：入口 import 使用 pathToFileURL

做法：对最终要加载的 allRoutes.js 使用 import(pathToFileURL(modulePath).href)。

原因与解决问题：

- 在 Windows 等环境下，裸路径的 ESM 动态导入行为依赖版本与配置；file URL 更稳定。
---

## 变动四：调用方式简化

做法：dynamicImportAndWrite 只接收输出文件路径，子应用入口路径改为在内部由 prepareTempRouterEntry() 返回。

原因与解决问题：

- 入口不再是仓库里固定的单一 allRoutes.js 字符串路径，而是临时目录中已改写后的路径，对外只关心写主应用 micros/allRoutes.js 即可。
---

---

