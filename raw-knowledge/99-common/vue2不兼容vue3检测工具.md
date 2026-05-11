Vue 官方提供检测工具

https://github.com/vuejs/vue-migration-helper

正则检测

下面是 IntelliJ IDEA / JetBrains 系列里“Find in Files（在路径中查找）”可直接用的正则（记得勾选 Regex/正则）。

## 一次扫全量（一个正则）

## 分项（更便于逐条确认）

- 过滤器定义：
- 模板过滤器管道（只建议在 .vue 中查）：
- .sync：
- v-model：
- scopedSlots：
- functional: true：
- 旧 slot 语法：
- 生命周期：
- Vue2 入口/插件：
- off/$once：
- provide/inject（先定位，再人工看是否依赖 this）：
财务模块全量不兼容检测结果，会有部分误报情况例如 |sting 字符匹配为过滤器，但是整体结果比较符合

![BlQrd9emhouN.png](images/BlQrd9emhouN.png)

