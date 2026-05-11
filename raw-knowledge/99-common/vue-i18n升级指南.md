# Vue-i18n升级指南（Vue 2 → Vue 3，v8 → v9+）

## 一、核心区别概述

1. API设计理念：
- Vue 2（v8）：基于Options API设计，通过Vue.use()安装，使用new VueI18n()创建实例。
- Vue 3（v9）：基于Composition API设计，使用createI18n()工厂函数创建实例，支持Tree-shaking。
- Vue 3.5+ (v11) :  v11 适配 Vue 3.5 及以上版本。 vue-i18n 从 v9 开始就专门为 Vue 3 设计，而 v11 是当前的最新稳定版本，进一步优化了对 Vue 3.5+ 的支持。
1. 响应式系统：
- v8：依赖Vue 2的响应式系统，通过Vue.observable()实现。
- v9：完全重构，使用Vue 3的reactive()系统，性能更优。
1. 全局注入方式：
- v8：自动注入$t、$i18n等全局方法到Vue原型链。
- v9：默认不注入全局方法（需显式设置legacy: true开启传统模式）。
- v9.2开始：默认注入全局方法。
1. TypeScript支持：
- 提供完整的TypeScript类型定义，支持类型推断。
1. 最新维护和更新版本：
1. Vue I18n v9 和 Vue I18n v10 已达到生命周期终止，不再主动维护
- 官网: https://vue-i18n.intlify.dev/guide/maintenance
- v9,v10 Maintenance(only hotfix)
- v11 Avtive
![ZKs8diHgloAc.png](images/ZKs8diHgloAc.png)

# Vue-i18n 升级指南：Vue 2 → Vue 3 全面迁移方案

## 一、核心差异概览

[嵌入表格]

1. 破坏性变更（Breaking Changes）：
- v9：https://vue-i18n.intlify.dev/guide/migration/breaking.html
### new VueI18n =》createI18n

     Vue I18n v8.x:

Vue I18n v9 or later:

### 重命名 datetimeFormats =》dateTimeFormats（暂无用到）

### 更改warnHtmlInMessage选项默认值

在Vue I18n v8.x中，warnHtmlInMessage的值为“off”。因此，默认情况下，即使消息包含HTML，也不会向控制台输出警告。

在Vue I18n v9及更高版本中，按如下方式更改默认值：

传统API模式：warnHtmlInMessage属性：“warn”

组合API模式：warnHtmlMessage布尔属性，默认为true

在开发模式下，除非更改此值，否则默认情况下，您将收到控制台的警告。

在生产模式下，它不会检测消息是否包含HTML以最大限度地提高性能。

### 版本信息

现在可以通过导入语法而不是VueI18n类静态属性访问版本信息。

Vue I18n v8.x:

Vue I18n v9 or later:

### 删除自定义格式化程序（legacy模式）

formatter选项实现代码将在v10中完全删除。作为替代方案，vue-i18n具有自定义消息格式作为实验功能。

原因：由于在新的编译器和运行时API中难以提供自定义格式。我们计划在下一个主要版本中支持它，以支持这些API。如果你想使用ICU消息格式，你可以使用@formatjs/vue intl

### 翻译组件

#### 从i18n重命名为i18n-t

Vue I18n v8.x:

Vue I18n v9 or later:

#### 从path 重命名为keypath

Vue I18n v8.x:

Vue I18n v9 or later:

#### 移除 place attr and places prop

原因：能够用插槽做同样的事情

Vue I18n v8.x:

参数：

- path {Path}：必填，关于语言环境信息的键名路径
- locale {Locale}：可选，语言环境
- tag {string}：可选，默认值 span
- places {Array | Object}：
Vue I18n v9 or later:

#### v10主要破坏性更新
https://vue-i18n.intlify.dev/guide/migration/breaking10.html

![ICT4dUzFSoRk.png](images/ICT4dUzFSoRk.png)

从v10开始，Legacy API模式可以使用与Composition API模式相同的$t和t重载签名。

# 详细步骤：

## 安装vue-i18n v11

## 修改i18n的初始化代码

在Vue2中，我们通常这样初始化：

在Vue3中，我们需要改为：

注册i18n插件：调用use将其注册为插件，它的一些职责包括，

1. Adding the global properties and methods such as $t, $i18n
1. Enabling the useI18n composables
1. Globally registering the i18n-t, i18n-d, and i18n-n components.
注意：在vue-i18n v9中，为了兼容Vue3，它提供了两种模式：Composition API和Legacy API（兼容Vue2的写法）。 

![TWnkd5PzPo1b.png](images/TWnkd5PzPo1b.png)

![BYl3dG2DRosB.png](images/BYl3dG2DRosB.png)

#### 

v9-v9.2以前：

默认情况下，createI18n创建的是Composition API模式，但是为了兼容旧项目，我们可以使用legacy模式来平滑过渡如果你的项目中有大量使用this.$t这样的写法，你可能希望继续使用legacy模式，以避免立即修改所有组件。 设置legacy: true来启用legacy模式。

![Ia6LdSBQUork.png](images/Ia6LdSBQUork.png)

#### v11：不推荐使用legacy模式，并将在v12中被删除

![SDfRdytvPotu.png](images/SDfRdytvPotu.png)

- Migration from Legacy API mode to Composition API mode: https://vue-i18n.intlify.dev/guide/migration/vue3.html
- Composition API usage: https://vue-i18n.intlify.dev/guide/advanced/composition.html
如果你在组件中使用Composition API，你可以这样使用：allowComposition: true（v10删除） 

组件中使用

# 总结步骤：

1. 升级依赖：卸载v8，安装v11。
1. 修改初始化代码，使用createI18n和app.use。
1. 设置legacy: false,v9.2-v11默认true，v12将弃用。
- 在legacy模式下,或使用了globalInjection全局注入，模板中的用法不变： vue     <p>{{ $t('message.hello') }}</p>     
- 逐步将组件迁移到Composition API，并使用useI18n代替this.$t。
- 在setup中暴露了t函数，可以这样： vue     <p>{{ t('message.hello') }}</p>     
1. 检查和修改相关破坏性变更。
1. 逐步迁移使用Composition API。
# 注意事项

#### 隐式注入属性与函数

您需要将globalInjection:true和legacy:false一起指定为createI18n的选项，因为默认情况下是禁用的。
vue-i18n v9.2-beta.34 or later, globalInjection 默认为 true 

引用全局作用域 Composer 实例的另一种方式是通过隐式注入到组件中的属性和函数
这允许Vue I18n将以下属性和函数注入到组件中：

- $i18n: An object wrapped with the following global scope Composer instance properties
- locale
- fallbackLocale
- availableLocales
- $t: t function of Composer that is global scope
- $rt: rt function of Composer that is global scope
- $d: d function of Composer that is global scope
- $n: n function of Composer that is global scope
- $tm: tm function of Composer that is global scope
![YdgydGlsgo2e.png](images/YdgydGlsgo2e.png)

##### VueI18n实例和Composer实例之间的映射

https://vue-i18n.intlify.dev/guide/advanced/composition.html

[嵌入表格]

### TypeScript支持

https://vue-i18n.intlify.dev/guide/advanced/typescript.html

Supported Versions

🆕 9.2+

# 常见问题解决方案

1. $t is not defined 错误
![LjPad47guohE.png](images/LjPad47guohE.png)

- 检查是否配置 legacy: false，且globalInjection ：false，导致。
![XM1RdGl3Hoxy.png](images/XM1RdGl3Hoxy.png)

