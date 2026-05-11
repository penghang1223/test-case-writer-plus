## 1、对比 Pinia 和 Vuex4

明确核心前提：

1. Vuex 分版本：Vuex3 适配 Vue2，Vuex4 是唯一适配 Vue3 的版本，API 与 Vuex3 基本一致但做了 Vue3 响应式适配，若在 Vue3 子应用选 Vuex，只能用 Vuex4；
1. Pinia 是 Vue 官方主推的新一代状态管理库，诞生就是为了适配 Vue3，同时兼容 Vue2，也是 Vue 团队未来的维护方向；
Pinia vs Vuex4 核心维度优劣对比

1. 官方态度与长期维护：Vue 官方已明确不再为 Vuex 新增核心功能，仅做 bug 修复和维护，属于「维持性版本」，未来会逐步被 Pinia 替代。
1. 与 Vue3 的适配性：Pina深度适配组合式 API（setup 语法）,vuex4在 Vuex3 基础上适配 Vue3 的响应式，但核心架构还是为选项式 API 设计，在 setup 中使用需要通过useStore()获取实例后，再用store.state.xxx/store.dispatch()调用，代码风格与 setup 脱节；且 Vuex4 仍保留了对 Vue2 的兼容层，存在少量冗余的响应式处理。
1. API 设计与开发体验:Pina无Mutations：彻底移除了 Vuex 中「必须通过 Mutations 修改状态」的约束，可直接在Actions中修改状态，也可在组件中直接修改（支持按需管控），减少 50% 以上的样板代码。无需像 Vuex 那样创建「根 Store + 嵌套子模块」，每个 Pinia Store 都是独立的实例，通过defineStore直接创建，子应用按业务模块拆分 Store（如订单、商品、用户）时，无需考虑模块嵌套，符合你分块迁移的需求；
1. 状态管理模式：Pina支持选项式API和组合式API两种调用方式，子应用中部分老代码用选项式、新代码用 setup 时，Pinia 可无缝适配，vuex4模式不变；
1. 性能：
Pinia：基于 Vue3 的原生响应式系统（Proxy）实现，无额外的响应式封装，状态更新的触发更精准，且每个 Store 都是独立的，不会因某个 Store 的状态变化导致其他 Store 的组件重新渲染；

Vuex4：虽适配了 Vue3 的响应式，但核心架构仍保留了 Vuex3 的「全局状态树」设计，状态更新时存在少量的冗余响应式检测，且嵌套模块的状态变化可能导致无关组件的轻微重渲染（性能差异在实际业务中感知不明显，但高频更新场景下 Pinia 更有优势）

1. 迁移成本
迁移成本分两部分：

1. 团队学习成本，一天足矣
1. 适配成本：vuex与pina差不多
| 对比维度 | Pinia（Vue3 官方推荐） | Vuex4（Vue3 适配版） | 官方态度 / 长期维护 | ✅主推，持续迭代，无废弃风险 | ⚠️仅维护，无新功能，逐步被替代 | Vue3+setup 适配性 | ✅主推，持续迭代，无废弃风险 | ⚠️适配但脱节，setup 中调用繁琐 | API 设计 / 开发体验 | ✅极简，无 Mutations，天然模块化，样板代码少 | ❌繁琐，保留 Mutations，嵌套模块化，样板代码多 | 迁移成本 | ⚠️学习成本，适配层 | ✅  提供适配层 | 性能 | ✅略优，原生响应式，无冗余检测 | ❌稍逊，存在少量冗余响应式处理 | 调试 / 生态 | ✅ Devtools 更友好，生态快速迭代 | ❌生态成熟但停滞，Devtools 嵌套查看繁琐 |
对比维度

Pinia（Vue3 官方推荐）

Vuex4（Vue3 适配版）

官方态度 / 长期维护

✅主推，持续迭代，无废弃风险

⚠️仅维护，无新功能，逐步被替代

Vue3+setup 适配性

✅主推，持续迭代，无废弃风险

⚠️适配但脱节，setup 中调用繁琐

API 设计 / 开发体验

✅极简，无 Mutations，天然模块化，样板代码少

❌繁琐，保留 Mutations，嵌套模块化，样板代码多

迁移成本

⚠️学习成本，适配层

✅  提供适配层

性能

✅略优，原生响应式，无冗余检测

❌稍逊，存在少量冗余响应式处理

调试 / 生态

✅ Devtools 更友好，生态快速迭代

❌生态成熟但停滞，Devtools 嵌套查看繁琐

最终结论：优先选择 Pinia

## 2、Pina迁移方案

### 2.1  迁移面临的问题

问题1：vuex和 Pinia 是完全独立的状态管理实例，怎么磨平他们之间的差异

问题2：状态变更之后，主应用和子应用怎么同步

### 2.2  方案

思路：

1. 主应用connectMainStore暴露出connect方法，接收一个字符串数组参数。用以指明哪些state需要与子应用共享。
1. connect方法返回值为connectVueStore。提供给Vue子应用使用。通过qiankun的props传递。
1. store.subscribe：Vuex 内置的监听方法，所有 mutation 提交（状态修改）都会触发这个回调，监听主应用状态变化的核心。
1. 微任务（Promise.resolve().then）：如果一次操作触发多个 mutation（比如同时改 globalAutoModals 和 language），会先把所有变化模块收集到 changeQueue，再一次性同步给子应用，提升性能。
改变主应用Store

子应用使用Store:

总结：

connectMainStore 是主应用的 Vuex 状态同步工具，监听指定模块的变化，批量将纯 JS 状态对象同步到子应用，并触发子应用 Pinia 的状态更新；通过 changeQueue 收集变化模块 + 微任务批量处理，避免频繁同步子应用导致性能问题；状态本质是纯 JS 对象，主应用提取状态后，子应用通过 Pinia 的 $patch API 手动更新，实现 Vuex → Pinia 的同步；子应用必须为需要同步的 Pinia Store 定义 setStoreState 方法，作为接收主应用状态的统一入口。

