# Vxe-table v3 升级 v4 调研技术文档

## 1. 升级背景与目标

### 1.1 背景

- 当前项目使用的是 vxe-table v3 版本，随着升级vue3，需要利用 v4 版本的新特性和性能优化
- vxe-table v4 版本在架构、性能和功能上都有显著提升，为了保持技术栈的先进性和稳定性，决定进行版本升级
### 1.2 目标

- 新旧共存，在不改变业务功能表现的前提下完成 v4 升级
- 充分利用 v4 版本的新特性和性能优化
- 确保升级后的代码稳定运行，功能不受影响
- 提供详细的迁移指南和最佳实践
## 2. 版本对比与核心改进

### 2.1 核心改进

| 特性 | V3 版本 | V4 版本 | 改进点 | 架构 | 选项式 API | 组合式 API | 更好的类型支持，代码分割优化 | 虚拟滚动 | scrollX/scrollY | virtualXConfig/virtualYConfig | 配置项更灵活，性能提升 30%+ | 事件系统 | 分散事件 | 统一事件总线 | 减少内存占用，提高响应速度 | 样式系统 | 全局样式 | CSS 变量 + 模块化主题 | 定制更便捷，样式冲突减少 | 类型定义 | 基础类型 | 完整 TS 类型 | 开发体验优化，减少类型错误 |
特性

V3 版本

V4 版本

改进点

架构

选项式 API

组合式 API

更好的类型支持，代码分割优化

虚拟滚动

scrollX/scrollY

virtualXConfig/virtualYConfig

配置项更灵活，性能提升 30%+

事件系统

分散事件

统一事件总线

减少内存占用，提高响应速度

样式系统

全局样式

CSS 变量 + 模块化主题

定制更便捷，样式冲突减少

类型定义

基础类型

完整 TS 类型

开发体验优化，减少类型错误

### 2.2 兼容性说明

- V4 版本最低支持：
- Vue 3.2.0+
- TypeScript 4.5.0+
- 现代浏览器（Chrome 80+、Firefox 75+、Edge 80+）
## 3. 迁移准备工作

### 3.1 环境检查

在开始迁移前，请确保开发环境满足以下要求：

### 3.2 项目结构调整

V4 版本推荐采用模块化导入方式，建议在项目中创建专用的表格配置文件：

## 4. 核心 API 变更

### 4.1 安装与引入方式

V3 版本：

V4 版本：

### 4.2 表格配置项迁移

V4 版本对配置项进行了系统化重构，以下是主要变更：

虚拟滚动配置

V3 版本：

V4 版本：

废弃的配置项

| 废弃配置 | 替代方案 | 示例 | resizable | column-config.resizable | :column-config="{ resizable: true }" | rowId | row-config.keyField | :row-config="{ keyField: 'id' }" | rowGroupConfig | aggregateConfig | :aggregate-config="{ groupFields: ['name'] }" | dragConfig | rowDragConfig/columnDragConfig | :row-drag-config="{ enabled: true }" |
废弃配置

替代方案

示例

resizable

column-config.resizable

:column-config="{ resizable: true }"

rowId

row-config.keyField

:row-config="{ keyField: 'id' }"

rowGroupConfig

aggregateConfig

:aggregate-config="{ groupFields: ['name'] }"

dragConfig

rowDragConfig/columnDragConfig

:row-drag-config="{ enabled: true }"

### 4.3 事件系统变更

V4 版本统一了事件命名规范，所有事件均采用 kebab-case 格式：

V3 版本：

V4 版本：

注意：虽然部分事件名称保持不变，但事件参数结构有所调整，详细请参考事件参数对比表。

### 4.4 样式迁移

V4 版本采用 CSS 变量替代了原有的 Less 变量，主题定制方式变化如下：

V3 版本（Less）：

V4 版本（CSS 变量）：

## 5. 项目代码升级实践

### 5.1 依赖升级

当前项目依赖：

### 5.2 组件实现变更

扫描影响代码

upseller_web/scripts/scan-vxe-table-v3-usage.js

检测结果

![TbKad15QVoyP.png](images/TbKad15QVoyP.png)

升级对比

V3 版本（示例）：

V4 版本（当前项目实现）：

### 5.3 核心功能迁移

1. 虚拟滚动迁移

V3 版本：

V4 版本：

2. 表格列配置

V3 版本：

V4 版本：

3. 编辑功能迁移

V3 版本：

V4 版本：

## 6. 常见问题与解决方案

### 6.1 组件注册问题

问题：V4 版本组件注册方式变更，导致组件无法正常使用。

解决方案：采用新的注册方式：

### 6.2 样式冲突问题

问题：升级后样式出现冲突或丢失。

解决方案：

1. 检查 CSS 变量是否正确设置
1. 确保引入了正确的样式文件
1. 避免全局样式覆盖
### 6.3 事件参数变更问题

问题：事件参数结构发生变化，导致事件处理函数出错。

解决方案：

1. 查看 V4 版本的事件参数文档
1. 调整事件处理函数以适应新的参数结构
1. 使用调试工具确认事件参数的具体变化
### 6.4 性能问题

问题：升级后表格性能下降。

解决方案：

1. 启用虚拟滚动：virtual-x-config 和 virtual-y-config
1. 优化数据处理，避免频繁更新
1. 使用 row-config.keyField 提高渲染性能
1. 合理设置 column-config 减少不必要的计算
## 7. 参考资料

1. vxe-table 官方文档 v3
1. vxe-table 官方文档 v4
1. vxe-table v3 升级 v4 迁移指南
1. vxe-table GitHub 仓库
## 8. 附录

### 8.1 完整的 CSS 变量列表

### 8.2 事件参数对比表

| 事件名称 | V3 参数结构 | V4 参数结构 | cell-click | { row, column, $event } | { row, column, $event } | header-sort-change | { column, order } | { column, order } | page-change | { currentPage, pageSize } | { type, currentPage, pageSize } |
事件名称

V3 参数结构

V4 参数结构

cell-click

{ row, column, $event }

{ row, column, $event }

header-sort-change

{ column, order }

{ column, order }

page-change

{ currentPage, pageSize }

{ type, currentPage, pageSize }

### 8.3 配置项映射表

| V3 配置 | V4 配置 | 说明 | scroll-x | virtual-x-config | 虚拟滚动配置 | scroll-y | virtual-y-config | 虚拟滚动配置 | resizable | column-config.resizable | 列是否可调整宽度 | rowId | row-config.keyField | 行唯一标识字段 | edit-config | edit-config | 编辑配置 | filter-config | filter-config | 筛选配置 | sort-config | sort-config | 排序配置 |
V3 配置

V4 配置

说明

scroll-x

virtual-x-config

虚拟滚动配置

scroll-y

virtual-y-config

虚拟滚动配置

resizable

column-config.resizable

列是否可调整宽度

rowId

row-config.keyField

行唯一标识字段

edit-config

edit-config

编辑配置

filter-config

filter-config

筛选配置

sort-config

sort-config

排序配置

