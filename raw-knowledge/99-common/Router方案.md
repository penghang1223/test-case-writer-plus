## 一、新版Router选择

现状：现在使用的路由是 "vue-router": "^3.5.2"，这个是匹配vue2选项式API开发的版本；升级vue3，路由也需要更换为更适合组合式API开发的版本，目前Router匹配组合式API的大版本有两个，4.x和5.x；

分析：两个版本的核心其实没有太大差别，5.x 是 4.x 的增量更新版本，Vue Router 4.x 是专门为 Vue 3 设计的第一个正式版（彻底适配 Vue 3 的组合式 API、响应式系统），而 5.x 是在 4.x 基础上的小版本迭代（遵循语义化版本规范），核心架构和 API 完全继承 4.x，仅做细节优化和 bug 修复。

创建路由实例：createRouter、createWebHistory

路由配置：routes 数组的结构（path/name/component/children等）

导航守卫：beforeEach/beforeEnter/afterEach 等

路由跳转：useRouter/useRoute、router.push/router.replace

动态路由：router.addRoute/router.removeRoute

这些路由核心API两个API使用都没有变化

5.x 的核心变化集中在 TypeScript 支持完善、边缘 bug 修复和小幅性能优化

结论：选择5.x版本

但是由于3.x跟5.x还是有较大区别的，所以还是需要分析下现在项目中使用到的API迁移影响

## 二、核心差异分析及解决

### 2.1 new Router()变更，调用 createRouter:

### 2.2新的 history 配置取代 mode

mode: 'history' 配置已经被一个更灵活的 history 配置所取代。根据你使用的模式，你必须用适当的函数替换它：

- "history": createWebHistory()
- "hash": createWebHashHistory()
- "abstract": createMemoryHistory()
### 2.3 currentRoute 属性是一个 ref()

![NUGGdBRH1oCi.png](images/NUGGdBRH1oCi.png)

### 2.4 scrollBehavior 的变化

x 改名为 left，y 改名为 top

![F42TdxzIToxF.png](images/F42TdxzIToxF.png)

### 2.5 <router-view>、<keep-alive> 和 <transition>

router-view + keep-alive

router-view + transition

router-view + transition + keep-alive

Vue 3 对「函数式组件」的实现做了变更，导致 Vue 2 中直接把 <router-view> 包裹在 <keep-alive> 或 <transition> 里的用法彻底失效。

官方解决方案：

1、给 <router-view> 加「作用域插槽（v-slot）」

通过插槽暴露两个关键属性，让开发者手动控制组件渲染：

Component：<router-view> 要渲染的组件定义（可传给 <component :is="Component"> 或 h 函数）；

route：当前路由的标准化信息（和 $route 一致，方便 JSX/TS 类型提示）。

如果路由配置里写了 props: true（如下），<router-view> 会自动把路由参数（如 id）作为 props 传给组件；也可以手动用 v-bind="route.params" 替代这个配置：

 同时用 <keep-alive> + <transition> 的写法

必须遵循「先 Transition 再 KeepAlive」的嵌套顺序，示例：

项目中未使用KeepAlive，但是Transition是有用过，需要注意和router-view配合使用的情况

还有其他一些变更，更多可参考https://router.vuejs.org/zh/guide/migration/

## 三、主、子应用路由使用方案

### 1、方案思路

主应用作为 “容器管控层”，负责全局路由匹配、微应用生命周期（加载 / 挂载 / 卸载）、左侧菜单渲染；子应用作为 “业务渲染层”，自身维护完整路由体系，路由路径与主应用微路由配置形成 /{前缀}/ {路径} 映射关系，最终由主应用根据路由变化触发子应用的加载 / 卸载，子应用内部匹配路径渲染对应页面。

### 2、实现

#### 2.1 主应用路由处理逻辑

##### 2.1.1 拆分 microRoutes

职责解耦，主应用自身业务路由和微应用路由分离；

无需 component，主应用不渲染微应用页面，仅提供挂载容器，基于 microRoutes 的 path 拼接 /web 生成激活规则（activeRule），匹配子应用路径

##### 2.1.2 核心逻辑与方法

微应用激活匹配：isActive 计算属性

将迁移模块的菜单组件都抽离到了@/components/sideMenu/index

作用：通过当前路由（currentPath）是否以微应用激活规则（/web/ + microRoutes.path）为前缀，判断是否需要激活微应用；

激活规则来源：activeRule 由 microRoutes.map(item => /web/${item.path}) 生成，与子应用 /web/xxx 路径匹配。

微应用生命周期管理：onActiveChange

核心：监听 isActive 变化，激活时加载微应用，失效时卸载微应用，保证微应用仅在对应路由下挂载。

微应用初始化：qiankunInit

封装 qiankun 核心 API loadMicroApp，传入微应用的名称、入口、挂载容器、通信参数（store/api/ 路由跳转方法等），返回微应用实例：

左侧菜单渲染：sideMenuName 计算属性

作用：根据当前路由 meta.sideMenuName，匹配 qiankun/sideMenu 下的对应菜单组件，实现菜单与路由的联动。

性能优化：qiankunPrefetch

延迟预加载标记 prefetch: true 的微应用，避免阻塞主应用初始加载，提升后续微应用打开速度。

#### 2.2 子应用路由处理逻辑

##### 2.2.1 路由配置设计

1. 路径前缀统一，path 以 /web 开头;
1. 开发环境用 createWebHashHistory,生产环境用 createWebHistory（保持路由风格统一）；
##### 2.2.2 核心逻辑

子应用无需关心 “是否被激活”（由主应用管控），只需保证路由路径与主应用 microRoutes 匹配；当主应用加载并挂载子应用后，子应用路由会根据完整路径，匹配自身规则，渲染对应的页面组件。

补充：主应用传递 routerGo：保证子应用内的路由跳转能同步到主应用的路由状态

路由变化：迁移子应用路由会多一层/web；应该考虑的是区分主应用自身路由和微应用路由，避免路径冲突；

项目区别：BS的方案与我们现在项目有个最大区别就是他们的路由是扁平化的，所以他们匹配规则逻辑会简单很多，但是我们是嵌套路由；

讨论1：是否需要多一层特定的子应用路由设计？

讨论2：路由是否扁平化？ (个人不建议修改成扁平化)

#### 3、嵌套路由方案

如果使用BS方案，再搞个嵌套路由扁平化工具函数，来回转也能不用改，但是这种方式长期维护不推荐，这里讨论直接嵌套迁移的方案，思路其实大同小异

##### 3.1.1 通过路由配置name匹配激活状态(只本地测试使用)

##### 3.1.2 修改配置为嵌套模式 (只本地测试使用)

其他思路基本没变，但是这种方式迁移修改之后路由路径不变，路由结构也不变。

