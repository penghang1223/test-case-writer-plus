## 1、背景

运营通过Google Search Console，百度资源平台的 “站点地图” 或 “URL 检查” 等一些工具，检测到官网页面爬取与索引不理想，具体总结文档查看，需要针对总结内容做相应的SEO优化工作

## 2、优化方向

1. 切换主域名
1. 生成站点地图
1. 二级域名优化
1. 结构化数据优化
## 3、优化策略

### 3.1 针对切换主域名需要调整的方向

#### 1、 路径配置调整

迁移后新域名链接

新：https://upseller.com/zh-CN/help-started-10
旧： https://help.upseller.com/zh-CN/module-0-get-started/10-新手入门指南

- 环境变量与 API 地址调整，需在项目中.env.production，.env.development 这些文件调整。
VITE_BASE_URL，
VITE_BASE_HOST影响范围

E:\upseller_help_web\upseller_help_web\src\composables\useGo.ts
E:\upseller_help_web\upseller_help_web\src\layouts\default.vue

#### 2、避免静态资源硬编码，如有的话

如<img src="https://help.upseller.com/xxx/xxxx.png">

调整<img src="@/assets/logo.png"> 

#### 3、实施 301 重定向

如

状态码为 301（而非 302 临时重定向）

子域名的首页（help.upseller.com）应定向到主域名下的对应目录首页（upseller.com/help）；404 页面可定向到主域名的 404 页面。

#### 4、处理跨域（CORS）设置

1. 更新前端项目中的跨域配置，确保新域名能正常访问后端 API
1. 检查第三方服务（如 CDN等）的域名白名单，添加新域名权限。
#### 5、Cookie 和本地存储

1. 如果依赖 Cookie，需确认 Cookie 的domain属性是否需要调整，确保在新域名下能正常读取。
1. 检查localStorage/sessionStorage中是否存储了旧域名相关数据，必要时迁移或清理。
### 3.2、生成站点地图

使用 @nuxtjs/sitemap 模块生成站点地图

选择原因：nuxt本身生态，也天生支持@nuxtjs/i18n和nuxt-i18n-micro集成，契合现项目内使用的@nuxtjs/i18n，生成对应语言版本的站点地图，并且可以分模块配置。如通过其他生成站点地图，项目内也可以直接使用外链。

### 3.3 二级域名优化

项目内处理拼接跳转文件
E:\upseller_help_web\upseller_help_web\src\composables\useGo.ts
全局跳转方法：$go
去搜索页：$goSearch
去模块页：$goModule
去分类页：$goCategory
去详情页： $goDetail


中间件内的跳转拦截和重定向处理

### 3.3、结构化数据（Schema）调整

JSON-LD（JavaScript Object Notation for Linked Data）是一种用于在网页中嵌入结构化数据的格式，由 W3C 标准化。它通过键值对的形式描述页面内容的 “语义信息”（如文章的作者、发布时间，商品的价格、评分，面包屑的层级关系等），帮助搜索引擎（谷歌、百度等）更清晰地理解页面内容，从而：

- 提升搜索结果的展示效果（如显示 “富媒体摘要”：文章作者头像、商品价格、评分星级等）；
- 增强页面与搜索关键词的相关性，间接辅助 SEO 排名；
- 支持特殊搜索功能（如语音搜索、知识图谱展示）。
基础Schema

文章形式Schema

hasPart自定义，突出网页部分内容标记Schema

问题:

1. nuxt.config.js最外层配置baseURL: env.VITE_BASE_URL,，这个配置方式在官方是无效的,除非有特殊的第三方模块，但是看请求也是用内置的$fetch和useFetch，所以这个baseURL是不是真的无作用？
1. i18n.config.ts文件strategy: 'no_prefix'，为啥关闭了自带的多语言前缀，help是有多语言服务区分吗？
1. help项目nuxt.config.js打包资源目录配置是没有的，看了下Blog项目，也是没有的，那help项目打包访问资源配置也是一样运维处理？需要跟运维沟通明确
