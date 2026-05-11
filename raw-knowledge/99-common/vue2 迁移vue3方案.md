# 一、迁移思路

Vue3升级迁移拆分步骤：

1. 基础环境硬性要求
- Vue3版本
- Node.js，要求最低版本、推荐版本
- Vite，选择版本和对应配置
- pnpm
1. Vue本身核心语法 / API 差异解决方案
- 输出总结语法差异性，和迁移策略，尤其是非兼容情况下的处理方法✅
- 迁移工具的辅助, 使用第三方工具，减少手动改造，提升效率（vue-codemod）✅
1. 结合pina、router、抽离公共方法，多语言，组件进行模块改造
- pina 方案✅
- router方案✅
- 公共方法✅
- 多语言✅
- 组件
1. 测试验证
# 基础环境硬性要求

## 1.1 环境要求

| 依赖 | 最低版本要求 | 推荐版本 | vue | - | 3.5.27 | Node.js | ≥ 20.19.0 | 20.x LTS（20.19.0+） | vite | - | 7.2.4 | @vitejs/plugin-vue（Vue 单文件组件解析插件） | - | 7.1.2 | npm/pnpm | npm 6.14+ / pnpm 7+ | 包管理器无强制要求，建议锁定版本 |
依赖

最低版本要求

推荐版本

vue

-

3.5.27

Node.js

≥ 20.19.0

20.x LTS（20.19.0+）

vite

-

7.2.4

@vitejs/plugin-vue（Vue 单文件组件解析插件）

-

 7.1.2

npm/pnpm

npm 6.14+ / pnpm 7+

包管理器无强制要求，建议锁定版本

注意：

1. node.js 22.x（22.12.0+）最新稳定版，性能更优，但部分老旧第三方依赖可能未完全适配
1. Vite 7.x 完全移除对require()/module.exports的 Node API 支持
### 1.2 核心目标

1. 升级依赖：Vue2 → Vue3，旧依赖，工具库，基于 Webpack/CommonJS 适配
1. 语法迁移：选项式 API 兼容、组合式 API 升级、废弃 API 替换
1. vue全家桶部分迁移：v-router，pina
1. 测试验证：组件功能、样式渲染、打包构建全流程校验
## 二、第一步：安装核心依赖

因为vue3是使用在子应用，又使用vite，所以子应用本身不存在旧依赖和其他构建工具

### 2.1 安装核心依赖

## 三、第二步：Vue 核心语法与 API 差异及迁移策略

阅读:

## 四、第三步：接入Router

阅读：

## 五、第四步：接入Pina

阅读：

## 六、第五步：公共方法，请求，多语言处理

参考：

公共数据，多语言整理方案

## 七、第六步：模块迁移

迁移工具：官方推荐https://github.com/vuejs/vue-codemod，该工具参考的也是react-codemod

- 指定修改指令
- 仅预览修改
- 打印修改后的代码到控制台
- 自定义转换规则
全局安装 npm install -g vue-codemod

vue-codemod <转换规则> <目标路径> [可选参数]

示例：

| 规则名称 | 核心用途 | 适用场景 | 示例命令 | v-bind-sync | 转换 Vue2 .sync 修饰符 → Vue3 v-model（Vue3 废弃 .sync） | v-bind:xxx.sync 的场景 | npx vue-codemod v-bind-sync src | v-on-native | 移除 v-on 的 .native 修饰符（Vue3 组件事件默认原生行为） | 组件绑定原生事件用了 .native 的场景 | npx vue-codemod v-on-native src | new-vue | 单独转换 new Vue() → createApp()（仅改实例创建逻辑） | 仅需调整入口文件的 Vue 实例，不碰其他代码 | npx vue-codemod new-vue src | filter-to-computed | 将 Vue2 过滤器（filter）→ Vue3 计算属性 / 方法（Vue3 废弃过滤器） | 使用过滤器的场景 | npx vue-codemod filter-to-computed src | slot-syntax | 转换 Vue2 旧插槽语法（slot="xxx"）→ Vue3 v-slot 语法 | 旧插槽语法的场景 | npx vue-codemod slot-syntax src | lifecycle | 单独转换 Vue2 生命周期钩子 → Vue3 新版（如 destroyed→unmounted） | 仅需调整生命周期，不做其他迁移 | npx vue-codemod lifecycle src | composition-api | 选项式 API → 组合式 API（仅基础转换，复杂逻辑需手动调整） | 尝试从选项式迁移到组合式 API 的项目 | npx vue-codemod composition-api src |  |  |  |  |
规则名称

核心用途

适用场景

示例命令

v-bind-sync

转换 Vue2 .sync 修饰符 → Vue3 v-model（Vue3 废弃 .sync）

 v-bind:xxx.sync 的场景

npx vue-codemod v-bind-sync src

v-on-native

移除 v-on 的 .native 修饰符（Vue3 组件事件默认原生行为）

组件绑定原生事件用了 .native 的场景

npx vue-codemod v-on-native src

new-vue

单独转换 new Vue() → createApp()（仅改实例创建逻辑）

仅需调整入口文件的 Vue 实例，不碰其他代码

npx vue-codemod new-vue src

filter-to-computed

将 Vue2 过滤器（filter）→ Vue3 计算属性 / 方法（Vue3 废弃过滤器）

使用过滤器的场景

npx vue-codemod filter-to-computed src

slot-syntax

转换 Vue2 旧插槽语法（slot="xxx"）→ Vue3 v-slot 语法

旧插槽语法的场景

npx vue-codemod slot-syntax src

lifecycle

单独转换 Vue2 生命周期钩子 → Vue3 新版（如 destroyed→unmounted）

仅需调整生命周期，不做其他迁移

npx vue-codemod lifecycle src

composition-api

选项式 API → 组合式 API（仅基础转换，复杂逻辑需手动调整）

尝试从选项式迁移到组合式 API 的项目

npx vue-codemod composition-api src

市面上开源的一些工具最新更新时间其实都已经比较久了，他们能做到的转换语法还是在3.0初级的版本，像后面新增的宏或者语法变更其实也不能很好的支持，所以对于场景多又是新语法的的还是得通过自定义转换规则去实现

## 八、第七步: 打包构建

1. 语法解析层面
- Vue2 特有语法无法被 Vite 解析：如 filters 过滤器（Vue3 已移除）、v-on.native 修饰符（Vue3 移除）、<slot name="xxx"></slot> 旧插槽语法、this.$scopedSlots 等，Vite 的 Vue3 插件会直接报语法错误；
- 全局 API 冲突：Vue2 的 Vue.prototype 与 Vue3 的 app.config.globalProperties、Vue2 的 new Vue() 与 Vue3 的 createApp() 不兼容，打包后会出现 this.xxx is undefined。
1. 构建插件层面
- Vite 官方的 @vitejs/plugin-vue 仅支持 Vue3 的 SFC 规范，无法解析 Vue2 的 SFC 差异（如 scoped 样式的 ::v-deep 写法、functional 函数式组件）；
- Vue2 依赖的 vue-template-compiler 与 Vite 生态不兼容，而 Vue3 使用 @vue/compiler-sfc，混合环境下模板编译会失败。
综上一些原因，迁移进子应用的模块已被移除和修改的语法必须得修改

虽然有一些第三方工具库打包支持vue2和vue3，但是既然是为了升级，又是模块迁移，对于vue2破坏性语法修改必须得调整

