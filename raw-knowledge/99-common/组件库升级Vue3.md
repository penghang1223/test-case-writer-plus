## 目标

1. 升级Antd组件库版本 v1.7.8 → v4.2.6
1. 升级公共组件库到vue3版本 "up-ui" → "up-ui-v3"
## 现状

Antd组件库: 当前项目中使用的Antd组件库为基于Vue2框架的v1.7.8版本，无法应用于Vue3项目，且无论是组件的新特性、api丰富度、组件性能上均落后于最新版v4.2.6

up-ui公共组件库：基于antd(v1.7.8)二次封装的公共组件库，代码使用的是Vue2语法，antd组件库升级到v4.2.6版本后，组件原有功能使用以及样式等均会受影响，需同步进行升级，底层框架升级为Vue3，使用setup语法进行改造，兼容组件功能。

## 影响点

[画板/思维导图]

## 

## 主要变更点：

- 全局引入
- 按需自动引入，无需手动import（样式文件无论全局或是按需引入仍需手动）
- 图标使用
- 自定义主题配置：使用 ConfigProvider 全局配置
- Ant Design Vue v1.7.8 → v4.2.6 破坏性变更对照表（部分，仅参考）
![MvzkdovLpo9Q.png](images/MvzkdovLpo9Q.png)

## 主要流程

[画板/思维导图]

1. 新增项目up-ui-v3，基于最新版的antd组件库v4.2.6，以及vue3.5+
1. 迁移up-ui中的组件
- 保留原语法(vue3支持兼容)，根据控制台报错警告和功能自测，自行兼容，像比较常见的有插槽问题等，迁移策略参考：
- props、api变更兼容：ant组件库一些组件的props和api存在变更，需进行兼容并尽量保持外部页面使用方式及传参不变
- 样式：组件基于@meiyunji/ant-design-vue，基础默认样式以该组件库为准， 所有组件必须引入AntConfig组件进行包裹，迁移业务组件样式到组件自己的`index.scss`文件中，需要调整样式优先看AntConfig中的主题配置看是否有支持的，由于组件库会将前缀样式名"ant-xxx"替换为自己的专有前缀"up-micro-xxx"，原先迁移过来的组件样式中通过"ant-"类名deep重写样式的，需将前缀"ant-"改为"up-micro"
![Zn4tdiZUGox5.png](images/Zn4tdiZUGox5.png)

- 图标：可以引入新封装的AIcon组件用来兼容平替，会自动将旧版本icon名转为新版进行动态引入，也可自行配置映射(此方案为懒加载形式，页面会先加载其他资源后才加载图标，可能会闪烁，不过在vue3微应用引入组件库测试发现，闪烁基本感知不到)。其他方案：改换为iconfont图标或是自行引入ant新版对应图标。
![MNXId0zgcoBm.png](images/MNXId0zgcoBm.png)

- 工具类库：从up-utils中引入即可，ant日期相关组件中需要用day.js替换掉moment.js(ant日期相关组件内部已改换为day.js)
- 自定义指令：vue2和vue3的钩子函数存在些差异，迁移时还需自测验证下功能
- 单元测试用例：需重新兼容vue3和新版本的ant组件库，可将原vue2版本代码丢给AI帮忙优化（常见调整比如有：新的类似下拉选项是懒加载的，需要先触发点击事件才会渲染；ant-类名前缀需改写成主题配置里的up-micro-等等）
- 组件文档：待办，vue3版本的文档库项目还未搭建（vue2版的文档库会受到新版ant的icon图标库影响，暂时还未处理）
- 迁移暂不使用ts（考虑到改造复杂度及工作量）
- ant控制台的一些不影响功能的奇怪警告提示：暂时可通过consoleFilter进行过滤，后续看能否解决或是直接在构建配置中处理
1. 构建配置相关调整
1. 页面中直接使用ant组件的，按官网文档调整兼容，保持与原生api文档用法一致
1. 全局主题：目前在组件库中会把主题配置文件抛出，子应用引入组件库时可获取配置，应用在自己的ant组件库配置组件中，这样后续只需维护一份配置文件即可
## 组件迁移问题记录：

1. 组件若是不用setup语法，而是保留原来的options语法，则组件内绑定同名事件如：@mousedown="$emit('mousedown')"，外部页面使用时由于冒泡会导致触发两次，需改为@mousedown.stop="$emit('mousedown')"或者设置 inheritAttrs 为 false（不推荐）
1. 插槽语法变更，slot属性已废弃
1. ant组件的一些属性关联使用警告，比如select组件绑定@search是需要同时绑定showSearch属性为true，否则会有以下警告，但在MySelect组件中我们设置showSearch是动态绑定的且默认值为false，就会导致这种警告，目前通过consoleFilter.js中添加忽略警告配置临时处理。
![Ul1qdHa7xo2W.png](images/Ul1qdHa7xo2W.png)

![Fd1gdXrEro4D.png](images/Fd1gdXrEro4D.png)

## 构建相关问题记录：

1. pnpm依赖提升：目前项目在.npmrc中配置开启了依赖提升，在monorepo中安装依赖时，pnpm会默认选择最高版本(或者被多个项目依赖数最多的版本)作为主要版本放在根目录下的node_modules中，如果子包中同时有用vue2的和用vue3的，则会将其中一个放在根node_modules中，另一个会隔离到子包各自的node_modules。如果有子包(up-docs)自身是没有安装vue依赖的，但是其有其他插件依赖引用了vue，就会引用找到根目录下的vue版本去，导致出现版本不匹配等问题，可检查pnpm-lock.yaml里的引用版本。
目前的解决方案，在根目录的pageage.json中添加pnpm的packageExtensions配置，指明依赖引用的其他依赖版本。

![VmRsdkH3noKp.png](images/VmRsdkH3noKp.png)

1. 引入up-utils包报错，由于up-utils里存在一些Vue2实例相关的引用，在Vue3子应用中是存在问题的，目前临时方案是在up-utils打包配置中，通过replace将Vue2相关代码，替换为兼容Vue3的，打包出对应vue3的cjs、esm资源，然后在Vue3应用中的vite配置alias别名路径，引用对应的vue3.esm.js。（字符串替换存在局限性，只能处理简单代码，后续需考虑使用外部动态引入vue实例的方案）
## 官网升级文档

从v1到v2：https://www.antdv.com/docs/vue/migration-v2-cn

从v2到v3：https://www.antdv.com/docs/vue/migration-v3-cn

从v3到v4：https://www.antdv.com/docs/vue/migration-v4-cn

