一、需求背景（简要描述需求的背景和相关信息）： 
随着 Upseller 业务发展，upseller-web 项目内容越来越多，目前各模块已经有变臃肿的趋势且难管理，为了让项目能以一个比较健康的状态继续发展下去，本次计划将项目改造成 Monorepo 架构，各模块分包维护，方便后续使用和拓展

二、功能需求（详细描述需求的功能和特性）：

本次需求主要是将项目改造成 Monorepo 架构，涉及范围如下：

1. 目录结构调整
- 使用 lerna 初始化项目，将原来的 upseller-web 迁移到 packages 下的 up-main
![C2EKdqBo1oy6.png](images/C2EKdqBo1oy6.png)

1. 依赖调整
- 新增 lerna，rimfaf
- 新增 husky， eslint 检验相关依赖（从原来项目中移到最外层依赖）
![HB8xdpxsboTU.png](images/HB8xdpxsboTU.png)

1. 配置文件调整
- 新增 lerna.json， pnpm-workspace.yaml
- 新增 eslint 检验相关配置文件（从原来项目中移到最外层）
- 新增 i18n.yml，多语言部署配置文件，需要修改部署路径
- 新增 devLocal.json ? 暂不处理，后续再考虑是否需要将本地开发配置抽离到最外层
- 新增 version.js ? 暂不处理，后续再考虑是否需要将版本配置抽离到最外层
1. 脚本调整
- 安装依赖
- 删除依赖
- 项目运行
- 项目打包
- eslint 检验
- 多语言检测
- 项目打 tag
![EDdWdVLdmoOh.png](images/EDdWdVLdmoOh.png)

1. CI/CD 调整
- 项目打包部署（打 Tag）流程
1. 打包产物 dist 路径由 /dist 变更为 /packages/up-main/dist
1. 更新版本号
- 版本文件 version.js 路径由 src/version.js 变更为 /packages/up-main/src/version.js
- package.json 保持不变
- 多语言打包部署流程
- i18n.yml 中的 path 由 src/i18n/langs/modules/{mod}_{lang}.js 变更为 packages/up-main/src/i18n/langs/modules/{mod}_{lang}.js
- 新增打包任务
- 测试环境：upseller-micro-test
- 打tag：upseller-micro-tag
- alpha环境：upseller-micro-alpha
- 线上环境：upseller-micro
1. 相关操作
1. 迁移文件到 packages 下
1. 根目录下创建 package.json
pnpm-workspace.yaml

lerna.json

1. 复制 up-main 下 .eslintrc.js，lint-staged-fix-css.js， lint-staged.config.js，pnpm-lock.yaml 到根目录
1. 修改 packages/up-main 下 package.json 的 name 为 up-main
1. 上线后开发中需求代码合并注意事项
1. 修改或者删除文件的操作，git能跟踪到并迁移到新目录下
1. 新增的文件位于旧文件的当前目录下（直接新增文件），git能跟踪到，需要手动处理下冲突
1. 新增的文件位于旧文件的新增目录下（新增文件夹下再新增文件），git不能跟踪到，需要通过命令将文件迁移到对应的目录下。例如：
git mv src/utils/newtest  packages/up-main/src/utils 
三、上线方案：
本次需求主要是项目架构及CI/CD改动，不涉及后端和业务改动

1. 上线前一天拉取线上最新代码，验证最新功能是否已合并进来
1. 测试修改发车工具（需要提前验证发车工具正确性）：
1. 影响范围 ：主要确认上一辆车功能是否缺漏
1. 审代码 （责任人：各小组负责人）：上线前一天晚上(邓全华)
1. 合并代码（如果为分支则给出分支名。责任人：邓全华）: 分支上线
1. 分支发车：上线当天早上 （打包任务：upseller-micro-test）10:00 分支：feature/monorepo
1. 分支上alpha：（打包任务：upseller-micro-alpha）10:40
1. 分支上线：（打包任务：upseller-micro）11:20
1. 灰度方案：无
1. 回滚方案（责任人：邓全华）：代码回滚至上一版本（1.1.2265）， 需要注意回滚要使用旧的打包任务进行回滚
1. 分支合回主干：13:30
