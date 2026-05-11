### 1、入口文件的模块规范

（CommonJS → ES Module）

Vite 原生不支持 CommonJS 写法（如 require/module.exports），如果入口文件（如 main.js）用了，必须改成 ES Module：

### 2、全局 API 挂载方式（Vue.prototype → app.config.globalProperties）

### 3、全局组件 / 指令 / 过滤器注册（Vue.xxx → app.xxx）

### 4、过滤器（Filters）：完全移除，必须替换

Vue3 正式删除了过滤器功能，组件内用 filters 会直接报错，必须替换为方法或计算属性（完全兼容 Vue2 用法）：

### 5、 生命周期钩子：2 个名称变更（必改，否则报警告 / 失效）

### 6、v-on.native 修饰符：移除，必须删掉

Vue2 中给组件绑定原生事件的 .native 修饰符被移除，用了会导致事件不触发，必须删掉：

说明：Vue3 中组件的原生事件无需 .native，直接绑定即可（组件内部如果用 emits 声明了 click，则触发组件事件；否则触发原生 click）。

### 7、.sync 修饰符：替换为 v-model:prop（必改，否则双向绑定失效）

看v-model

### 8、插槽废弃语法替换

slot-scope 废弃语法替换

### 9、$listeners

$listeners 在 Vue3 中被完全移除了

Vue3 将 $attrs 和 $listeners 合并，只需用 $attrs 即可兼容原有逻辑，几乎不用改业务代码。

1. 场景 1：透传所有属性 + 事件
1. 场景 2：手动访问某个事件监听器
1. 场景 3：部分透传事件（比如只透传 click）
### 10、异步组件defineAsyncComponent

看修改方案

### 11、$children

$children 在 Vue3 中被完全移除

1. 场景 1：获取单个子组件并调用其方法
1. 场景 2：遍历所有子组件并执行操作
1. 复杂场景：跨层级 / 动态子组件
如果 $children 用于跨层级通信（比如父组件给孙子组件传方法），或子组件是动态生成的，平迁阶段可结合 provide/inject

### 12、$on，$off 和 $once

看事件API

### 13、Transition根节点

看Transition根节点

### 14、按键修饰符

看按键修饰符

### 15、::v-deep

### 详情关注

