# 一、背景

前端技术栈vue2到vue3的升级需要将原项目构建工具webpack转成使用开发构建速度更快更精简的vite开发构建工具，Vite 是一个现代前端构建工具，核心定位是 极速的开发服务器和高效的构建打包工具。

# 二、vite版本

最新版本：v8.0.0-beta.10
稳定版本：7.3.1

差异：最大的改变就是Vite 8 使用基于 Rolldown 和 Oxc 的工具，而不是 esbuild 和 Rollup。v8.0.0-beta.10已经使用 Oxc 替代了之前的 esbuild 来进行 JavaScript 转换，esbuild 不再被 Vite 直接使用，现在是一个可选依赖，将来会被移除，官方鼓励迁移到 oxc，但是现在oxc仍处于实验特性阶段，相关的工具链也还在积极开发完善阶段。

结论：本方案基于使用7.3.1的稳定版本展开，后续如果v8版本稳定后性能提升显著再进行升级迁移。

核心特点：

- 开发环境：利用浏览器原生 ES Module（ESM）支持，实现 按需编译，启动速度和热更新几乎瞬间完成，无需预先打包整个项目。
- 生产环境：基于 Rollup 进行打包，确保构建产物优化且稳定，同时提供丰富的插件生态和配置灵活性。
- 框架无关：虽然常与 Vue 搭配，但通过插件支持 React、Svelte 等多种框架。
- 开箱即用：内置对 TypeScript、JSX、CSS 预处理器、静态资源等的支持，配置简单。
# 三、项目初始化

# 四、配置文件结构

为了兼顾以往的开发习惯，这里延续之前的配置文件的目录结构，在根目录下新建build文件夹，存放vite生产和开发环境的配置文件，含纯开发配置文件vite.dev.config.js、纯生产配置文件vite.prod.config.js、通用配置文件vite.base.config.js及其它配置等文件，根目录下的vite.config.js文件只做整合配置的作用，开发配置修改后端服务和以往的方式一致，修改配置一下devLocal.json即可。


![QQxAdf8GtoJZ.png](images/QQxAdf8GtoJZ.png)

主要的整合设计：

# 五、主要配置内容

## Plugins插件配置

在 Vite 的配置文件中，插件系统plugins是Vite的核心特性，提供了丰富的功能扩展能力,plugins 数组的顺序决定了插件的执行顺序。代码会依次经过数组中前面的插件，最后才到达后面的插件。

### apply属性：按需区分生产和开发使用插件

解决以往区分生产开发插件时需要条件判断（process.env.NODE_ENV === 'production'）的窘境，只有插件有此配置，其它的还需要继续使用条件判断

### @vitejs/plugin-vue Vue 单文件组件插件

@vitejs/plugin-vue 是 Vite 官方提供的 Vue 单文件组件（SFC，Single File Components）支持插件。它使得在 Vite 项目中能够直接使用 .vue 文件，并提供了热更新（HMR，Hot Module Replacement）、模板编译等核心能力。

原配置webpack配置：

![O0ivdAnGXoiJ.png](images/O0ivdAnGXoiJ.png)

### VueDevTools 开发调试插件

直接在浏览器中为 Vue 应用提供一个专用的调试面板

效果：页面内直接使用

![D6Jkde14vocY.png](images/D6Jkde14vocY.png)

### vite-plugin-pwa 离线缓存插件

原webpack service worker离线缓存有以下替代方案，此处采用方案一

##### 方案一：build.rollupOptions.external + rollup-plugin-external-globals + vite-plugin-pwa手动 CDN

更底层、更原生的方式进行控制。

- 优点：
1. 完全可控，稳定性高：external 是 Rollup 的原生配置，绝对稳定。你可以精确地决定哪些模块不打包，并完全掌控 HTML 中 CDN 链接的每一个细节。
1. 逻辑清晰，易于排查：构建和运行时的行为非常确定，一旦出现问题，排查路径非常清晰：要么是 external 、externalGlobals配置错了，要么是 CDN 链接有问题。
1. vite-plugin-pwa还可配置自动缓存 Vite 构建产物的规则
- 缺点：
1. 配置繁琐，容易出错：你需要手动维护三份配置（external 数组ernalGlobals 和 index.html），并确保它们之间的对应关系完全正确。版本号更新时，很容易遗漏某处导致线上事故。
1. 开发体验稍差：修改 CDN 版本需要同时改两处，无法享受到插件那种“一处修改，全局生效”的便利。
##### 方案二：vite-plugin-cdn-import

插件会自动处理模块外部化并将 CDN 链接注入 HTML

- 优点：
1. 配置简单，开发体验好：你只需要在插件的 modules 数组里声明要用 CDN 的库，它会同时处理好 external 和 HTML 注入两件事。对于 vue、react 等流行库，甚至支持 autoComplete 自动补全版本和路径。
1. 自动化程度高：它能智能地仅在 build 生产构建时生效，开发环境仍使用 node_modules 的模块，不影响热更新速度。
- 缺点：
1. 维护状态不明确：这是最大的风险点。根据多个开发者的反馈和 npm 仓库的健康度评分，这个插件可能存在不稳定性。如果插件不再维护，当 Vite 或你的项目依赖升级时，它可能成为阻碍。
1. 潜在的复杂 Bug：有开发者记录了使用该插件时遇到的几个棘手问题，例如 Failed to resolve module specifier、useEffect 为 null 以及 React.jsx is not a function 等。这些问题往往与插件处理全局变量和 JSX 运行时的方式有关，排查起来比较困难。
### JavaScript 兼容性处理 （Babel 转译 + Polyfill）

原配置：

![CCZDdKqVRoKf.png](images/CCZDdKqVRoKf.png)

vite中可使用 @vitejs/plugin-legacy

这种方式不需要单独安装Babel，插件已内置，core-js 也由插件自动管理并自动处理 core-js 的按需注入，无需再手动引入 useBuiltIns: 'usage',。而原来transform-vue-jsx的jsx的处理在vite中无需额外配置，正常安装jsx插件使用即可，将 JSX 语法转换为 Vue 3 的 render 函数

打包后产物：

![Fn1QdDwuQo9y.png](images/Fn1QdDwuQo9y.png)

![Z4umdQqGYoX7.png](images/Z4umdQqGYoX7.png)

工作流程：

- 现代浏览器（Chrome、Firefox 等）：
- 识别 type="module"，加载并执行 index-D_Zg1Fmo.js。
- 忽略带有 nomodule 属性的脚本（因为浏览器支持模块，自动忽略 nomodule 脚本）。
- 旧浏览器（如 IE11、UC 浏览器等）：
- 不支持 type="module"，因此完全忽略 <script type="module">。
- 支持 nomodule 属性（或不识别该属性但将其作为普通脚本执行），会依次加载并执行 polyfills-legacy-*.js 和 index-legacy-*.js。
- 由于 polyfills 先执行，应用代码中的 ES6+ API 调用（如 Promise、Array.from）都能正常工作。
这种机制确保了每个浏览器只加载自己需要的代码，既保证了现代浏览器的性能（不加载多余的 polyfills），又兼容了旧浏览器。

### 自定义 HTML 模板  vite-plugin-html

原webpack配置通过html-webpack-plugin插件注入cdn变量以及样式压缩

vite中通过vite-plugin-html插件实现同等效果，配置如下

html中变量正常替换
开发环境效果：


![GC3td8cYoomF.png](images/GC3td8cYoomF.png)

生产打包效果：

![BAHgdGgtzoSN.png](images/BAHgdGgtzoSN.png)

![EUnxd6uFWoFz.png](images/EUnxd6uFWoFz.png)

### 特定文件代码混淆 javascript-obfuscator + 自定义混淆后置插件

原Webpack 配置中对 http-encryption.js 使用了 webpack-obfuscator，增强加密文件安全性。

在 Vite 中前期想通过rollup-obfuscator插件来实现，它是一个专为 Rollup 和 Vite 设计的插件，底层也是 javascript-obfuscator，配置项可以平滑迁移即可，但此处的混淆会被esbuild压缩处理一遍，导致混淆失效，Vite中又无单独排除压缩的选项，后面又写了一个插件排除压缩但是没有生效。

解决方案：
经平滑迁移和复杂度各项评估后这里选择直接使用javascript-obfuscator插件，然后将混淆滞后到压缩chunk生成之后再去执行混淆操作

1. 安装插件并新建obfuscateFiles.js文件，里面存放默认混淆配置以及新增的混淆后置方法。
1. vite.base.config.js文件中引入obfuscateFiles方法使用，配置混淆的文件打包为单独的chunk以便被后置混淆方法识别进行混淆的处理。
1. 检查混淆效果
![OgRKdvbUgoY7.png](images/OgRKdvbUgoY7.png)

### css压缩cssnano

开发环境使用esbuild，生产环境使用cssnano，压缩效果较优于esbuild

###  Gzip 压缩

### 打包分析插件 rollup-plugin-visualizer

用于分析和可视化打包产物（bundle）构成的插件。可以直观地了解哪些模块占用了较大的空间，是进行性能优化时非常有用的工具。

- 可视化展示包体积分布，直观了解项目结构
- 支持多种展示方式（树状图、旭日图、网络图）
- 提供gzip和brotli压缩后的体积分析
- 支持sourcemap分析，精确定位问题代码
### 组件和hook按需导入

让 Vue 项目中自动按需导入组件和vue hook，无需手动 import 和组件注册的繁琐工作，同时还能优化打包体积。

配置：

效果：
main.js无需导入ElementPlus

![Ogkad5GXrosL.png](images/Ogkad5GXrosL.png)

组件直接使用无需导入：

![Rj92daHiHoEA.png](images/Rj92daHiHoEA.png)

hook无需导入直接使用：

![FQ4td8rIEoPK.png](images/FQ4td8rIEoPK.png)

组件正常展示

![Z4icdM7qhokQ.png](images/Z4icdM7qhokQ.png)

### 其它可考虑插件

#### Vite-plugin-vue-images

作用：无需 import自动导入图像，同级目录的文件名不能重复
使用方式：

#### vite-plugin-vue-setup-extend

作用：在使用 <script setup> 语法时，能够方便地为组件添加 name 属性（以及其他如 inheritAttrs 等选项），从而优雅地解决需要组件名称的场景，如 keep-alive 组件缓存和递归组件调用

使用方式:

#### @vitejs/plugin-vue-jsx

作用：支持在vue3中使用jsx/tsx语法

使用方式:

#### 4、vite-plugin-purgecss

作用：可以删除没有使用的css样式代码

缺点：动态生成的代码没法识别，需要添加白名单，第三方库的样式难以控制和维护，打包后非常容易误删样式的情况

使用方法：

## 全局常量和环境变量配置

#### 全局常量

可以定义一些在代码中随处可用的全局常量，这些常量在开发时存在于全局，在构建时会被静态地替换成具体的值。

使用：

#### 环境变量

Vite 使用 import.meta.env 对象来暴露环境变量。它内置了几个常用的变量：

- import.meta.env.MODE: 当前应用运行的模式（默认是 development 开发模式或 production 生产模式）
- import.meta.env.BASE_URL: 部署应用时的基础 URL（对应 vite.config.js 中的 base 配置）
- import.meta.env.PROD: 是否是生产环境（boolean）
- import.meta.env.DEV: 是否是开发环境（boolean）
- import.meta.env.SSR: 是否运行在服务器端（boolean）
除了这些内置变量，你还可以定义自己的环境变量。

使用:

## CSS 预处理器配置 & 全局样式注入

原webpack配置：

![SgUcdmxoXoUz.png](images/SgUcdmxoXoUz.png)

Vite 内置了对 CSS、SCSS、SASS 的支持，你只需要安装对应的预处理器依赖，并在 Vue 组件的 <style> 标签上添加 lang 属性即可

全局样式变量文件：

![EY9ydZrfqoiu.png](images/EY9ydZrfqoiu.png)

变量和前缀正常生效：

![V0Bqdt861o1o.png](images/V0Bqdt861o1o.png)

![CJ7Gd6hyhoHe.png](images/CJ7Gd6hyhoHe.png)

打包出来的css前缀正常生效：

![IctqdrItPo3y.png](images/IctqdrItPo3y.png)

## 静态资源处理（图片、字体、媒体等）

原webpack

![HL7RdEFYeo4w.png](images/HL7RdEFYeo4w.png)

Vite 内置了资源处理模块，直接对应 Webpack 5 的 Asset Modules 。Webpack 配置中根据环境动态切换资源处理逻辑，在 Vite 中可以这样实现：

内联打包生成base64，dist中无图片文件

![G08ldRDQyoKA.png](images/G08ldRDQyoKA.png)

![NzxHd8JOio9Q.png](images/NzxHd8JOio9Q.png)

![XIYJdZMoaox8.png](images/XIYJdZMoaox8.png)

## 路径解析

## 打包优化

原webpack optimization配置项解析，使用的terser压缩优化，开启多线程以及内部库分包等配置

vite中配置实现效果:

1. vite7中压缩选项默认使用esbuild，它比 terser 快 20 ~ 40 倍，但压缩率仅差 0.5~2%。基准测试。到了vite v8 beta版本的话默认使用 Oxc Minifier（实验性特性），它比 terser 快 30~90 倍，但压缩率仅差 0.5~2%。基准测试
1. esbuild配置项无法选择性移除指定 console 方法，如仍需要保留需采取以下方案：
1. 使用 Babel 插件 transform-remove-console进行控制。https://www.npmjs.com/package/babel-plugin-transform-remove-console
1. 使用插件 vite-plugin-nologdebugger 进行控制。https://www.npmjs.com/package/vite-plugin-keep-console
1. 使用插件 unplugin-remove/vite进行控制 https://www.npmjs.com/package/unplugin-remove
结论：追求极致构建速度，选 vite-plugin-nologdebugger，追求稳定性和成熟度，选 transform-remove-console、 unplugin-remove/vite，

1. 使用manualChunks进行手动分块拆分chunk,按书写顺序排列分块优先级
1. 使用 rollup-plugin-visualizer 插件分析产物体积，验证分包是否符合预期
原理解析：Vite是 如何实现 Webpack 的关键分包配置的

[嵌入表格]

需要注意的“坑”：副作用的处理

在 Webpack 中，我们很少需要关心模块的副作用。但在 Rollup 中，当您使用 manualChunks 手动拆分代码时，需要留意一个潜在的陷阱：副作用。

如果某个模块在导入时会执行一些操作（例如修改全局变量、给原型链添加方法、执行 DOM 操作等），而这些操作本应在页面初始化时立即发生，但您将它拆分到了一个非首屏加载的 chunk 中，那么这些副作用的执行就会被延迟，可能导致应用行为异常。

解决方案：

1. 审查您的依赖：了解哪些库或内部模块有副作用。大多数现代库（如 lodash-es）都已标明 "sideEffects": false，是安全的。
1. 合理分组：将有副作用的模块（通常是 polyfill、全局样式、初始化脚本）保留在首屏加载的 chunk 中，或单独打包并确保它们被正确加载。
![BDxcdhpA9oJ9.png](images/BDxcdhpA9oJ9.png)

备注：Vite 的 Tree Shaking 功能是默认开启的，不需要进行任何额外的操作来激活

## 开发服务配置

配置主要存放在vite.dev.config.js里，导入原先devEnv的配置文件，对于原先自定义的翻译插件需要进行改造成vite的插件版本，服务使用方式保持原先聚焦在devLocal.json中

## 公共基础路径配置

base

- 类型： string
- 默认： /
- 相关： server.origin
开发或生产环境服务的公共基础路径。合法的值包括以下几种：

- 绝对 URL 路径名，例如 /foo/
- 完整的 URL，例如 https://bar.com/foo/ （域名部分在开发环境中不会被使用，因此该值与 /foo/ 相同）
- 空字符串或 ./（用于嵌入形式的开发）
## 日志控制

logLevel

logLevel 的取值从详细到安静依次为：'info' > 'warn' > 'error' > 'silent' 

[嵌入表格]

## 依赖预构建

#### 预构建原因

1. CommonJS 和 UMD 兼容性:因为vite在开发阶段主要是依赖浏览器原生ES模块化规范，所以无论是我们的源代码还是第三方依赖都得符合ESM的规范，但是目前并不是所有第三方依赖都有ESM的版本，所以需要对第三方依赖进行预编译，将它们转换成EMS规范的产物。
1. 提升性能：为了提高后续页面的加载性能，Vite 将那些具有许多内部模块的 ESM 依赖项转换为单个模块，使浏览器将多个模块的 HTTP 请求合并成一个，防止请求阻塞。
#### 工作原理

vite会默认开启预构建，预构建产物会存放在：node_modules/.vite/deps文件夹内，里面会有一个_metadata.json的文件，这里保存着已经预构建过的依赖信息，对于预构建产物的请求，Vite会设置为强缓存，有效时间为1年，对于有效期内的请求，会直接使用缓存内容，仅当项目依赖dependencies、各种包管理器的lock文件、optimizeDeps配置内容这三者其中一项出现变更时Vite将会对依赖进行重新预构建。

#### 配置方法

