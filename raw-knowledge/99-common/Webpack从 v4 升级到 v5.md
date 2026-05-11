### 一、前提介绍

1. 采用 webpack5 + pnpm优化项目构建速度。原因是:
1. webpack5比4有着更快的构建速度
1. 更合理的缓存策略
1. 内置了更多的资源处理器及plugin
1. pnpm管理依赖包提供电脑级的缓存, 本地及ci/cd下载依赖包速度得到提升, 及更加友好的依赖版本分析提醒
1. Item 2
### 一、v4 升级到 v5 官方文档 https://www.webpackjs.com/migrate/5/#preparations , 有兴趣可以查看官方文档

### 二、实操升级步骤

1. 升级 webpack 4 至最新的可用版本 (若对版本有要求, 升级到指定5版本) 。
1. 升级 webpack-cli 到最新的可用版本 (如已使用的情况下) 。
1. 升级所有使用到的 plugin 和 loader 为最新的可用版本。先进行主要步骤改造, 下面的细节最后运行时统一解决。
1. 先在 package.json 文件中找出所有 loader、plugin, 升级到最新版本(除特殊, 比如 vue-loader, 在你没有升级vue版本的情况下)
1. 随着升级完成, 一般会出现运行会出现构建错误:
1. node版本报错, 采用 nvm 管理node版本, 一般采用20左右, 具体需要查看项目里使用到的包对node版本的要求。
1. 引入包错误, 引入方式改变, 之前 import v from 'module', 新的 import {v} from 'module, 具体根据报错信息找到报错的包, 到 npm官方网站 查看对应版本使用方法。
1. 包运行失败, 当前webpack5已不支持当前依赖包, 根据提示信息会推荐其它包或已内置功能, 或者到 npm官网网站 找到此包的相关信息。
1. 包版本不对, 一般是几个包之前有相互依赖关系, module1运行时需要依赖module2 7版本, 但是目前项目安装的module2 8版本。
1. 升级废弃的配置项
![YKC2dte8roCQ.png](images/YKC2dte8roCQ.png)

1. 清理配置 (由于内容比较多, 下面将挑选upseller项目目前用到的一些配置, 全部介绍可查看官方文档)
1. 当 webpack 配置中使用了 [hash] 占位符时，请考虑将它改为 [contenthash]。效果一致，但事实证明会更为有效。
1. 如果你定义了 rules，以使用 raw-loader，url-loader 或 file-loader 来加载资源，请使用 资源模块 替代，因为它们可能在不久的将来被淘汰。
1. 重新考虑 optimization.splitChunks 的配置：
- 推荐使用默认配置或使用 optimization.splitChunks: { chunks: 'all' } 配置。
- 当使用自定义配置时，请删除 name: false，并将 name: string | function 替换为 idHint: string | function。
- 使用 optimization.splitChunks.cacheGroups: { default: false, vendors: false } 配置可以关闭默认值。但我们不推荐这么做，如果你需要在 webpack 5 中获得与之相同的效果：请将配置改为 optimization.splitChunks.cacheGroups: { default: false, defaultVendors: false }。
1. 改造自定义plugin , 由于改造需要一定的学习成本, 可以找到 webpack官网里 的 自定义plugin 看一下相关Api, us项目可以仿造app
1. 改造Dev Server配置, 可与us app项目对比修改, 下面列举一些比较特殊的配置
1. host: 'local-ip', 配置启动打开本地ip地址。
1. hot: true, 热更新
1. proxy: [{                 context: ['/api'],                 target: TARGET,                 changeOrigin: true,                 secure: false             }, ...], 目前查看中文文档(9.0)是可以写成对象形式的, 但是启动过程中会报错, 后来查看英文官方文档是只能写成数组形式(9.1).
1. static: {             directory: path.join(__dirname, '../static'),             publicPath: '/static'         }, directory: 提供静态资源路径, publicPath: 提供的静态资源访问路径
1. cache: {         type: 'filesystem' // 使用文件缓存     }
1. 启动项目, 会出现各种情况, 如果出现启动失败, 回到第3点, 根据报错解决问题.
