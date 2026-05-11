## 一、vue2和vue3的差异

### 1、非兼容性差异

#### 1-1、全局API应用实例

##### Vue.prototype 替换为 config.globalProperties

##### Vue.extend 移除

vue3统一用createApp 这个全局 API 来挂载组件

##### app.provide vue3新增

全局API实例集合

| 2.x全局API | 3.x实例API | 备注 | Vue.config | app.config | 平替 | Vue.config.productionTip | 移除 | 控制 Vue 在启动时是否在浏览器控制台输出生产环境提示语。 | Vue.config.ignoredElements | app.config.compilerOptions.isCustomElement | 忽略对指定标签的解析和警告。 | Vue.component | app.component | 平替 | Vue.directive | app.directive | 平替 | Vue.mixin | app.mixin | 平替 | Vue.use | app.use | 平替 | Vue.prototype | app.config.globalProperties |  | Vue.extend | 移除 | https://cn.vuejs.org/api/options-composition#extends | Vue.observable | 移除 | reactive 代替 |
2.x全局API

3.x实例API

备注

Vue.config

app.config

平替

Vue.config.productionTip

移除

控制 Vue 在启动时是否在浏览器控制台输出生产环境提示语。

Vue.config.ignoredElements

app.config.compilerOptions.isCustomElement

忽略对指定标签的解析和警告。

Vue.component

app.component

平替

Vue.directive

app.directive

平替

Vue.mixin

app.mixin

平替

Vue.use

app.use 

平替

Vue.prototype

app.config.globalProperties

Vue.extend

移除 

https://cn.vuejs.org/api/options-composition#extends

Vue.observable

移除

reactive 代替

#### 1-2、全局API支持TreeShaking（摇树优化）


| Vue2 全局 API | Vue3 用法 | Tree-shaking 影响 | Vue.nextTick | import { nextTick } from 'vue' | 未导入则不打包，减小体积 | Vue.observable | import { reactive } from 'vue' | 未导入则不打包 | Vue.version | import { version } from 'vue' | 未导入则不打包 | Vue.compile | import { compile } from 'vue' | 仅完整构建版支持，未导入则不打包 | Vue.set / Vue.delete | 无需使用，直接操作响应式对象 | 彻底移除，无冗余代码 |
Vue2 全局 API

Vue3 用法

Tree-shaking 影响

Vue.nextTick

import { nextTick } from 'vue'

未导入则不打包，减小体积

Vue.observable

import { reactive } from 'vue'

未导入则不打包

Vue.version

import { version } from 'vue'

未导入则不打包

Vue.compile

import { compile } from 'vue'

仅完整构建版支持，未导入则不打包

Vue.set / Vue.delete

无需使用，直接操作响应式对象

彻底移除，无冗余代码

Vue2 ：Vue.set(obj, key, val) / Vue.delete(obj, key) 解决响应式对象新增 / 删除属性不触发更新的问题；

Vue3 ：由于响应式系统基于 Proxy 实现，直接操作对象即可实现响应式，无需这两个 API

#### 2、模板指令

#####  v-model

- 非兼容：用于自定义组件时，v-model prop 和事件默认名称已更改：
- prop：value -> modelValue；
- 事件：input -> update:modelValue；
- 非兼容：v-bind 的 .sync 修饰符和组件的 model 选项已移除，可在 v-model 上加一个参数代替；
- 新增：现在可以在同一个组件上使用多个 v-model 绑定；
- 新增：现在可以自定义 v-model 修饰符。
Vue 3.4 开始，推荐的实现方式是使用 defineModel() 宏

https://cn.vuejs.org/guide/components/v-model.html

迁移策略

#####  Key的变化

- 新增：对于 v-if/v-else/v-else-if 的各分支项 key 将不再是必须的，因为现在 Vue 会自动生成唯一的 key。
- 非兼容：如果你手动提供 key，那么每个分支必须使用唯一的 key。你将不再能通过故意使用相同的 key 来强制重用分支。
- 非兼容：<template v-for> 的 key 应该设置在 <template> 标签上 (而不是设置在它的子节点上)。
迁移策略：代码语法检测工具

##### v-if 与 v-for 的优先级对比

非兼容：两者作用于同一个元素上时，v-if 会拥有比 v-for 更高的优先级。

2.x 版本中在一个元素上同时使用 v-if 和 v-for 时，v-for 会优先作用。

3.x 版本中 v-if 总是优先于 v-for 生效。

迁移策略：统一v-if优先，能统一过滤再渲染的最好

##### v-bind 合并行为 

非兼容：v-bind 的绑定顺序会影响渲染结果。

迁移策略：迁移时需确认绑定属性

##### 移除 v-on.native 修饰符

2.x语法默认情况下，传递给带有 v-on 的组件的事件监听器只能通过 this.$emit 触发。要将原生 DOM 监听器添加到子组件的根元素中，可以使用 .native 修饰符：

3.x语法v-on 的 .native 修饰符已被移除。同时，新增emits允许子组件定义真正会被触发的事件。

emits: 定义一个组件可以向其父组件触发的事件。

迁移策略

- 删除 .native 修饰符的所有实例。
- 确保所有组件都使用 emits 选项记录其事件。

##### 异步组件

现在，在 Vue 3 中，由于函数式组件被定义为纯函数，因此异步组件需要通过将其包裹在新的 defineAsyncComponent 助手方法中来显式地定义：

注意：Vue Router懒加载是类似机制，但是和vue的异步组件不同，配置路由不需要使用defineAsyncComponent；

component 选项现在被重命名为 loader

迁移策略：替换

##### 渲染函数

##### 插槽

作用域插槽，slot-scope废弃

动态插槽名,Vue2 不支持这种写法，只能通过条件渲染模拟，逻辑繁琐。

迁移策略

- 在 3.x 中，将所有 this.$scopedSlots 替换为 this.$slots。
- 获取插槽的 VNode 数组，将所有 this.$slots.mySlot 替换为 this.$slots.mySlot()
##### 移除 $listeners

$listeners 对象在 Vue 3 中已被移除。事件监听器现在是 $attrs 的一部分：

迁移策略

删除所有的 $listeners 用法。

##### $attrs 包含 class & style

$attrs 现在包含了所有传递给组件的 attribute，包括 class 和 style。

迁移策略

inheritAttrs 未使用，样式应该不会受影响，如果使用了需要确认样式是否受影响，

#### 3、移除API

##### 按键修饰符

不再支持使用数字 作为 v-on 修饰符；不再支持 config.keyCodes

迁移策略

对于那些在代码库中使用 keyCode，将它们转换为对应的 kebab-cased (短横线) 命名。

##### 事件API

$on，$off 和 $once 实例方法已被移除，组件实例不再实现事件触发接口。

迁移策略

事件总线模式可以被替换为使用外部的、实现了事件触发器接口的库，例如 mitt 或 tiny-emitter。

Props 和事件应该是父子组件之间沟通的首选；状态管理。

##### 过滤器

vue3已移除过滤器filters

迁移策略

用计算属性或方法代替过滤器，如果使用了全局过滤器，通过创建一个方法挂载到全局属性上，所有组件都能使用。

##### $children 

$children 实例 property 已从 Vue 3.0 中移除，不再支持。

迁移策略:使用ref

#### 4、其他修改

##### 自定义指令

指令的钩子函数已经被重命名

vue2.x

- bind - 指令绑定到元素后调用。只调用一次。
- inserted - 元素插入父 DOM 后调用。
- update - 当元素更新，但子元素尚未更新时，将调用此钩子。
- componentUpdated - 一旦组件和子级被更新，就会调用这个钩子。
- unbind - 一旦指令被移除，就会调用这个钩子。也只调用一次。
vue3.x

- created - 新增！在元素的 attribute 或事件监听器被应用之前调用。
- bind → beforeMount
- inserted → mounted
- beforeUpdate：新增！在元素本身被更新之前调用，与组件的生命周期钩子十分相似。
- update → 移除！该钩子与 updated 有太多相似之处，因此它是多余的。请改用 updated。
- componentUpdated → updated
- beforeUnmount：新增！与组件的生命周期钩子类似，它将在元素被卸载之前调用。
- unbind -> unmounted
##### Mixin 合并行为

来自组件的 data() 及其 mixin 或 extends 基类被合并时，合并操作现在将被浅层次地执行

迁移策略

官方：建议重构，因为 mixin 的深度合并非常隐式

平滑迁移方案：

- 全局自定义 data 合并策略
- 局部手动合并
全局自定义

步骤1实现深层合并工具函数

步骤2：全局配置 data 合并策略

局部手动合并

##### Transition根节点

使用 <transition> 作为根结点的组件从外部被切换时将不再触发过渡效果。

Vue3 中，若组件根节点是 <transition>，父组件通过 v-if/v-show 直接切换该组件（销毁 / 创建），不会触发内部的过渡；Vue2 会触发

迁移策略

- 把 <transition> 移到父组件，直接包裹要切换的组件；
- 子组件内部通过 prop 控制元素显示，而非外部销毁 / 创建组件。
##### watch数组侦听变化

| 场景 | Vue2 侦听器行为 | Vue3 侦听器行为 | 数组被整体替换（如 arr = [1,2,3] | 触发侦听器（无需 deep） | 触发侦听器（无需 deep） | 数组被修改元素（如 arr[0] = 10） | 触发侦听器（无需 deep，Vue2 自动监听） | 不触发（必须加 deep: true 才触发） | 数组调用方法（如 push/pop） | 触发侦听器（无需 deep，Vue2 自动监听） | 不触发（必须加 deep: true 才触发） |
场景

Vue2 侦听器行为

Vue3 侦听器行为

数组被整体替换（如 arr = [1,2,3]

触发侦听器（无需 deep）

触发侦听器（无需 deep）

数组被修改元素（如 arr[0] = 10）

触发侦听器（无需 deep，Vue2 自动监听）

不触发（必须加 deep: true 才触发）

数组调用方法（如 push/pop）

触发侦听器（无需 deep，Vue2 自动监听）

不触发（必须加 deep: true 才触发）

Vue2 中侦听数组时，无论数组是替换、修改元素、调用变异方法，侦听器都会触发（无需 deep）；Vue3 中只有数组被整体替换才触发，修改元素 / 调用变异方法必须加 deep 才触发。

原因：实现逻辑的区别，vue2重写数组原型方法，Vue2 会先执行方法本身，再手动触发依赖更新（包括侦听器），同时对「数组侦听器」做了特殊处理；vue3基于 Proxy 实现响应式，能原生监听数组的所有变化，但为了性能优化，Vue3 对侦听器做了 “浅层默认” 的设计，侦听器默认只监听「引用变化」（数组被替换时引用改变），不监听「内部元素变化」，只有显式指定 deep: true，才会递归监听数组 / 对象的内部变化

迁移策略：所有侦听数组且依赖 “元素修改触发” 的场景，都需要给侦听器添加 deep: true 选项。

#### 5、生命周期

| 分类 | Vue2 选项式 API | Vue3 选项式 API | Vue3 组合式 API（script setup） | 关键修改说明 | 创建阶段 | beforeCreate | 保留（无修改） | 无（直接写 setup 顶层代码） | setup 替代 beforeCreate/created |  | created | 保留（无修改） | 无（直接写 setup 顶层代码） | setup 执行时机 ≈ beforeCreate + created | 挂载阶段 | beforeMount | 保留（无修改） | onBeforeMount | 无功能修改，仅组合式 API 改名 |  | mounted | 保留（无修改） | onMounted | 无功能修改，仅组合式 API 改名 | 更新阶段 | beforeUpdate | 保留（无修改） | onBeforeUpdate | 无功能修改，仅组合式 API 改名 |  | updated | 保留（无修改） | onUpdated | 无功能修改，仅组合式 API 改名 | 销毁阶段 | beforeDestroy | 重命名为 beforeUnmount | onBeforeUnmount | 语义优化：“销毁” 改为 “卸载”，更准确 |  | destroyed | 重命名为 unmounted | onUnmounted | 同上， | 新增钩子 | - | errorCaptured（增强） | onErrorCaptured | 增强错误捕获能力，支持返回值控制传播 |  | - | renderTriggered | onRenderTracked | 新增：调试响应式依赖追踪 |  | - | renderTriggered | onRenderTriggered | 新增：调试响应式依赖触发 |
分类

Vue2 选项式 API

Vue3 选项式 API

Vue3 组合式 API（script setup）

关键修改说明

创建阶段

beforeCreate

保留（无修改）

无（直接写 setup 顶层代码）

setup 替代 beforeCreate/created

created

保留（无修改）

无（直接写 setup 顶层代码）

setup 执行时机 ≈ beforeCreate + created

挂载阶段

beforeMount

保留（无修改）

onBeforeMount

无功能修改，仅组合式 API 改名

mounted

保留（无修改）

onMounted

无功能修改，仅组合式 API 改名

更新阶段

beforeUpdate

保留（无修改）

onBeforeUpdate

无功能修改，仅组合式 API 改名

updated

保留（无修改）

onUpdated

无功能修改，仅组合式 API 改名

销毁阶段

beforeDestroy

重命名为 beforeUnmount

onBeforeUnmount

语义优化：“销毁” 改为 “卸载”，更准确

destroyed

重命名为 unmounted

onUnmounted

同上，

新增钩子

-

errorCaptured（增强）

onErrorCaptured

增强错误捕获能力，支持返回值控制传播

## 重点关注

