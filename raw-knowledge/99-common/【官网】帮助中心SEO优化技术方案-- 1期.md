文档作者：章文强

评审时间：
参与评审：产品，测试，前端，运维，后端

### 背景

帮助中心项目内页面被爬取和索引覆盖率较低，收录数少（参考文档），现针对该问题运营提出一期4个优化方向（运营优化方案文档）

1. 目录结构优化（更换域名，优化链接路径）
1. 关键词和标签优化
1. 页面布局优化
1. 页面结构化优化
其中第三点是页面布局的调整，需产品出方案确认，在本技术方案内不做处理。

### 一、需求分析

#### 1、目录结构优化（更换域名，优化链接路径）

目录结构优化包含两点：

1. 域名更换
1. URL 路径优化
现二级域名help.upseller.com需更换为www.upseller.com一级域名；

优化URL路径，现在的页面路径比较冗余，需要做精简处理

| 优化范围 | 优化前 | 优化后 | 优化规则 | 主域名 | help.upseller.com/语种/ | www.upseller.com/语种/help | 增加help前缀 | 开始使用、知识库、常见问题报错解答 | https://help.upseller.com/zh-CN/module-0-get-started/10-新手入门指南 | https://www.upseller.com/zh-CN/help-module-0-get-started-10 | 增加help前缀，目录精简1层, 尾部去掉模块名称 | 开始使用、知识库、常见问题报错解答对应的所有文章详情页 | https://help.upseller.com/zh-CN/doc-article/162-UpSeller订单功能介绍 | https://www.upseller.com/zh-CN/help-doc-article-162 | 增加help前缀，目录精简1层，尾部去掉文章名称 | 视频子模块页 | https://help.upseller.com/zh-CN/module-1-video-tutorials/6-产品 | https://www.upseller.com/zh-CN/help-module-1-video-tutorials-6 | 增加help前缀，目录精简1层，尾部去掉子模块名称 | 视频类详情页 | https://help.upseller.com/zh-CN/doc-video/676-upseller-手动刊登-Mercado Libre-美客多 | https://www.upseller.com/zh-CN/help-doc-video-676 | 增加help前缀，目录精简1层，尾部去掉子模块名称 | 搜索页 | https://help.upseller.com/zh-CN/search?q=mei | https://www.upseller.com/zh-CN/help-search?q=mei | 增加help前缀 |
优化范围

优化前

优化后

优化规则

主域名

help.upseller.com/语种/

www.upseller.com/语种/help

增加help前缀

开始使用、知识库、常见问题报错解答

https://help.upseller.com/zh-CN/module-0-get-started/10-新手入门指南

https://www.upseller.com/zh-CN/help-module-0-get-started-10

增加help前缀，目录精简1层, 尾部去掉模块名称

开始使用、知识库、常见问题报错解答对应的所有文章详情页

https://help.upseller.com/zh-CN/doc-article/162-UpSeller订单功能介绍

https://www.upseller.com/zh-CN/help-doc-article-162

增加help前缀，目录精简1层，尾部去掉文章名称

视频子模块页

 https://help.upseller.com/zh-CN/module-1-video-tutorials/6-产品

 https://www.upseller.com/zh-CN/help-module-1-video-tutorials-6

增加help前缀，目录精简1层，尾部去掉子模块名称

视频类详情页

https://help.upseller.com/zh-CN/doc-video/676-upseller-手动刊登-Mercado Libre-美客多

https://www.upseller.com/zh-CN/help-doc-video-676

增加help前缀，目录精简1层，尾部去掉子模块名称

搜索页

https://help.upseller.com/zh-CN/search?q=mei

https://www.upseller.com/zh-CN/help-search?q=mei

增加help前缀

总结URL路径变化规律：www.upseller.com/语种/help-*****-[category_id, detail_id]

#### 2、关键词和标签优化

通过useHead()，在页面组件内设置头部信息，可参考blog项目，注意设置头部内容时，getSeo方法内关联到link获取时，方法的拼接处理。

#### 3、页面结构化优化

blog项目内同样做了结构优化，但help项目相比于blog项目更加复杂，需要做页面内视频，FAQ模块的位置，内容信息的独立标记，因此需要对页面内容模块增加定位处理，对应模块信息分解优化。

### 二、技术方案

#### 1、更换域名，优化链接路径

#### 1.1 更换域名

1.1.1 环境变量地址调整，需在项目中.env.production，.env.development 这些文件调整。

1.1.2 避免静态资源硬编码

如<img src="https://help.upseller.com/xxx/xxxx.png">

调整<img src="@/assets/logo.png"> 

1.1.3、路由匹配构造新链接拼接规则内使用https://help.upseller.com、help.upseller.com、help.upseller. 替换

| 使用key | 使用范围 | 调整方式 | 影响范围 | https://help.upseller.com | \src\assets\js\myUtils.ts | useUrlParamsByName方法内用于构造地址，直接更换 | getUrl，isMobileVisit，useVisitSourceAddAHref |  | \src\assets\js\utils\links.js | getBaseUrl方法返回值，直接替换 | getBaseUrl |  | \src\utils\useAdSourceStatistics.js | sourceTypeMap配置，替换为https://help.upseller.com/help | 广告来源配置 | help.upseller.com | \src\assets\js\log\myj-report.js | (['upseller.com', 'upseller.cn'].some(v => window.location.href.includes(v)) && window.location.href.includes('/help')) | isProdFn上报正式环境的错误判断， | help.upseller. | src\utils\useAdSourceStatistics.js | cookieValue.includes('help.upseller.') ->cookieValue.includes('www.upseller.') && cookieValue.includes('/help') | 广告来源配置 |
使用key

使用范围

调整方式

影响范围

https://help.upseller.com

\src\assets\js\myUtils.ts

useUrlParamsByName方法内用于构造地址，直接更换

getUrl，

isMobileVisit，useVisitSourceAddAHref

\src\assets\js\utils\links.js

getBaseUrl方法返回值，直接替换

getBaseUrl

\src\utils\useAdSourceStatistics.js

sourceTypeMap配置，替换为https://help.upseller.com/help

广告来源配置

help.upseller.com

\src\assets\js\log\myj-report.js

(['upseller.com', 'upseller.cn'].some(v => window.location.href.includes(v)) && window.location.href.includes('/help'))

isProdFn上报正式环境的错误判断，

help.upseller. 

src\utils\useAdSourceStatistics.js

cookieValue.includes('help.upseller.') ->cookieValue.includes('www.upseller.') && cookieValue.includes('/help')

广告来源配置

1.1.4 如果是直接访问https://www.upseller.com/help需要重定向为https://www.upseller.com/{语言}/help

目前app项目内是没有用到/help路径的，后期也需要注意，避免冲突

1.1.5 实施 301 重定向【运维周少洪】

注意：.com和.cn国内外站点的区别

如

状态码为 301（而非 302 临时重定向）

子域名的首页（help.upseller.com）应定向到主域名下的对应目录首页（upseller.com/help）；404 页面可定向到主域名的 404 页面。

重定向导致资源访问问题：由于blog项目和帮助中心更新同为nuxt项目，在都重定向www.upseller.com会冲突，帮助中心项目打包时需要进行配置修改

nuxt.config.js

1.1.6 处理跨域（CORS）设置

1.1.7 Cookie 和本地存储

1. 如果依赖 Cookie，需确认 Cookie 的domain属性是否需要调整，确保在新域名下能正常读取。
1. 检查localStorage/sessionStorage中是否存储了旧域名相关数据，必要时迁移或清理。
#### 1.2 优化链接路径

1.2.1 中间件跳转拦截

匹配/help-module-0-get-started/，/help-module-1-video-tutorials/， /help-module-3-faq/， /help-module-2-knowledge-base/， help-doc

1.2.2  路由处理

跳转拼接处理src\composables\useGo.ts

1. $goDetail
1. $goCategory
新的详情页url优化路径，原拼接冗余

src\app\router.options.js 路由定义处理

1.2.3 其他项目内使用help.upseller.com域名更改

前端部分：官网项目，APP项目，Blog项目，后台管理，

后端：需要在上线后，确认更换域名没有问题，处理后台数据域名替换，最好是二级域名也按照新的规则更换

语言：

英语：en;

 西语：es; 

 葡语：pt; 

 中文：zh-CN

#### 2、关键词和标签优化

调整范围：帮助中心主页， 帮助中心详情页，帮助中心目录页（新手入门，视频，知识库，常见问题&报错）

调整规则： 

#### 3、页面结构化优化

在上面提到过相比于blog的结构化优化需要做模块定位所以，和模块突出标记

示例：

注意：视频类标记，thumbnailUrl，uploadDate，contentUrl， embedUrl这4个字段是不能为空的，否则会导致收录失败或收录告警

#### 公共修改（规范 ）

- 公共组件：无
- 公共方法：无
#### 页面/组件/接口设计

任务类型：页面/组件

无

## 三、非功能属性概要

1. 性能：无
1. 稳定性：无
1. 兼容性：无
1. SEO配置：无
1. 安全性：无
## 四、测试范围

1. 功能测试（原测试用例）
1. 非功能测试（性能/安全等）
1. 回归测试（原检查清单部分）
1. 监控验证（原上线方案部分）
1. 其他重点 - 组件改动（例如，列表组件改动影响到XXX模块调用的XXX功能）
检查清单：

- 代码检查
- 是否遵循开发规范？
- 是否充分考虑了兼容性？
- 是否有多余或难以理解的代码？
- 新增参数或行为是否对原功能有影响？
- 功能测试
- 修改后的旧功能是否可用？
- 新增或修改的功能是否行为正确？
- 边界条件是否经过测试？
- 性能是否有明显变化？
- 文档与沟通
- 修改是否在文档或注释中清楚描述？
- 是否通知了其他开发者？（团队沟通是否充分？）
- 测试覆盖率
- 是否增加或覆盖了单元测试？
- 是否对受影响的场景进行了功能验证？
## 五、评估工作量

1. 开发：负责人章文强 4.0人/天
1. 联调：负责人x人/天
1. 测试：负责人x人/天
## 六、上线方案

1. 公共组件：无
1. 公共方法：无
1. 权限配置：无
1. 前端版本：有
1. 上线顺序：无
1. 环境部署：保留旧域名的部署版本和配置，若新域名出现严重问题，可临时切回旧域名，降低影响。
1. 监控和报警：无
## 七、回滚处理方案

1. 回滚条件：出现严重bug，导致用户无法打开页面；导致用户无法通过其它方式解决问题；导致用户产生经济影响。
1. 回滚步骤：找到前一个tag版本，打开（Jenkins发版 / UpSeller）重新发布。
## 八、代办清单

1、help项目没有测试环境，需要运维配置alpha环境的重定向，作为上线前测试

2、测试通过后，上线前，提前通知运维，确认时间无误后，修改配置上线，

问题确认：

1. 中文和国外域名确认：.cn /  .com  已确认
前端代码src\assets\js\utils\links.js内，wwwBaseUrlCom，appBaseUrlCom，需要加上wwwBaseUrlCn，appBaseUrlCn，用于处理帮助中心内跳转到官网和品牌落地页站点匹配。

