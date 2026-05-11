# SEO 优化实战手册

## 一、分享背景与文档目的

### 1.1 背景

- 有新的业务和需求可以参考复用。
- 总结目前所做过的一些实践和案例便于查阅，巩固 SEO 业务知识。
- 当前项目涵盖官网、Blog、APP 等多端，使用 Nuxt3（SSR）、单页应用、多语言等能力，需要系统化规范与落地指引。
### 1.2 文档目的

- 系统梳理当前项目已实践的 SEO 手段与案例。
- 形成一套在官网 / 单页应用 / Blog / APP 场景均可参考复用的前端 SEO 实战手册。
- 帮助团队成员快速理解 SEO 基础与实现方式，降低沟通与实现成本。
---

## 二、SEO 是什么

SEO 即「搜索引擎优化」（Search Engine Optimization），是一系列旨在提高网站在搜索引擎（如 Google、百度等）中的自然排名的技术和策略。

- 目标：通过使网站更容易被搜索引擎理解和索引，提高在搜索结果中的可见性，吸引更多有机流量。
- 核心思路：对搜索引擎友好（结构清晰、可抓取、语义明确）+ 对用户友好（加载快、可读性好、内容有价值）。
---

## 三、前端优化方向

### 3.1 页面速度（Page Speed）

- 压缩文件：压缩 CSS、JavaScript、图片等资源，减小文件大小；开启 Gzip / Brotli。
- 延迟/懒加载：推迟加载图片和视频，提高初始加载速度；非首屏组件按需加载。
### 3.2 移动友好（Mobile Friendly）

- 响应式设计：确保网站在所有设备上显示良好。
- 视口标签：
### 3.3 页面结构（HTML Structure）

- 语义化标签：使用 <header>、<nav>、<main>、<section>、<article>、<footer> 等语义化 HTML 标签。
- 标题层级：每页仅一个 H1，合理使用 H1–H6，确保页面结构清晰。
### 3.4 Meta 标签

- 标题标签：每个页面都有唯一且描述准确的 <title> 标签。
- 描述标签：简短、具描述性的 <meta name="description">（建议 50–160 字符）。
### 3.5 图片优化

- Alt 属性：为每张图片添加描述性的 alt 属性。
### 3.6 内部链接

- 通过内部链接改善网站结构和用户体验，便于搜索引擎发现更多页面。
---

## 四、搜索引擎工作原理

### 4.1 通用流程

1. 爬取（Crawling）：爬虫抓取网页内容。
1. 收录（Indexing）：解析 HTML、提取文本与链接，存入索引库。
1. 排名（Ranking）：根据相关性、权威度、用户行为等排序。
### 4.2 百度（Baidu）

- 更依赖中文语义、站内结构、外链质量。
- 对 robots.txt、sitemap、服务器稳定性、加载速度敏感。
### 4.3 谷歌（Google）

- 爬虫和渲染能力较强（支持 SPA 渲染），更重视用户体验与内容质量。
- 善用结构化数据（Schema.org）、移动友好和 HTTPS。
---

## 五、搜索引擎评价维度：E-E-A-T

搜索引擎越来越重视内容质量与可信度，可从四个维度理解：

- Experience（经验）：是否体现真实使用/实战经验（案例、数据、踩坑总结）。
- Expertise（专业性）：内容是否有专业深度和结构化知识。
- Authoritativeness（权威性）：作者、品牌在该领域是否具备权威（媒体引用、外链、品牌搜索量）。
- Trustworthiness（可信度）：网站是否安全、有公司信息、隐私政策、联系方式等。
落地建议：文章页/解决方案页增加作者信息、发布日期；官网页提供公司介绍、隐私政策、服务条款、联系方式；高价值内容引用可信数据并附出处。

---

## 六、结构化数据（Schema.org）与富摘要

结构化数据帮助搜索引擎理解内容类型，可带来富摘要（星级、FAQ 折叠、面包屑等）。

### 6.1 常用类型

- Organization：公司/品牌信息（logo、官网、社交账号）。
- BreadcrumbList：面包屑，利于在搜索结果中展示导航路径。
- Article / BlogPosting：博客、教程。
- Product：产品/套餐（价格、库存、评分等）。
- FAQPage：常见问题，可在 SERP 中展开 Q&A。
### 6.2 推荐实践

- 使用 JSON-LD 格式，在 <head> 内插入 <script type="application/ld+json">。
- 对首页、产品页、博客文章、FAQ 等核心页面优先添加。
- 发布后用 Google Search Console 的「结构化数据」报告或测试工具验证。
---

## 七、多语言 SEO：hreflang 实战

### 7.1 基本语法

告诉搜索引擎特定页面的语言和地理目标，确保合适用户看到对应语言版本。

- hreflang 使用语言代码（如 en、pt）或语言-地区（如 en-US、pt-BR）。
- 所有互为多语言版本的页面必须互相指向，形成闭环。
### 7.2 设置默认版本（x-default）

当没有明确语言匹配时，引导用户到默认版本：

### 7.3 国际化常见坑点

- hreflang 未闭环（A 指 B，B 未指回 A）。
- URL 与 hreflang 语言/地区不一致。
- 不同语言内容极度相似且无本地化，易被判定为重复内容。
- 建议：统一 URL 规范（如 example.com/en/、example.com/pt/）；在 Search Console 中按地区/语言观察表现。
---

## 八、Open Graph 与社交分享

Open Graph 协议让网页在 Facebook、Twitter、LinkedIn 等分享时显示自定义标题、描述、图片。

### 8.1 常用字段

- og:title：网页标题。
- og:type：类型（如 website、article）。
- og:description：简要描述。
- og:image：预览图 URL。
- og:url：规范 URL。
- og:site_name：网站名称。
- og:locale：语言地区（如 zh_CN）。
### 8.2 示例

---

## 九、robots.txt 与站点级技术 SEO

### 9.1 robots.txt

放在网站根目录（如 https://example.com/robots.txt），用于控制爬虫抓取范围。

- **User-agent: ***：适用于所有抓取机器人。
- Disallow：禁止抓取的路径。
- Sitemap：声明站点地图，利于收录。
### 9.2 Sitemap（站点地图）

- 使用 XML Sitemap 列出希望被收录的 URL，可附带 lastmod、changefreq。
- 大型站点可拆多个 Sitemap，用 sitemap_index.xml 汇总。
- 在 robots.txt 和 Google Search Console / 百度搜索资源平台提交。
### 9.3 Canonical（规范化 URL）

- 解决重复内容：多语言、带参数、分页等可能产生多个相似 URL。
- 使用 <link rel="canonical" href="https://example.com/target-url" /> 指明主版本。
- Nuxt3 可在布局层根据当前路由统一生成 canonical。
### 9.4 301 与 404

- 301 重定向：URL 变更、栏目下线、HTTPS 迁移时使用，将权重迁移到新 URL；避免多级跳转链。
- 404 页：提供导航和推荐内容，而非纯「404 not found」；定期排查大量 404 原因（历史链接、错误路径等）。
### 9.5 分页与列表页

- 避免仅「无限滚动」而无分页链接，导致后续内容无法被抓取。
- 建议保留可抓取的分页链接（如 ?page=2 或 /page/2）。
---

## 十、URL 规范与 urlHandle

### 10.1 URL 设计规范

[嵌入表格]

### 10.2 urlHandle

urlHandle 是 URL 中用于标识特定资源的可读片段，常用于博客、分类、详情页。

- 特点：简短且描述性、利于 SEO、用户友好、在同类资源中唯一。
- 生成规则：空格替换为连字符（-）、转小写、移除标点与特殊字符。
---

## 十一、Core Web Vitals 与性能

Core Web Vitals 直接影响用户体验与搜索表现，建议作为前端与 SEO 的共同 KPI。

- LCP（Largest Contentful Paint）：最大内容可见时间，建议 < 2.5s。
- FID/INP：首次输入延迟，交互响应要快。
- CLS（Cumulative Layout Shift）：布局稳定性，建议 < 0.1。
落地建议：首屏大图优化尺寸与压缩、延迟非关键第三方脚本、懒加载占位避免布局跳动；定期用 PageSpeed Insights / Lighthouse / CrUX 检查。

---

## 十二、内容策略与信息架构

### 12.1 关键词与需求

- 整理核心关键词、长尾词、问题型搜索（「如何…」「为什么…」）。
- 将关键词映射到栏目、专题、单篇文章。
### 12.2 信息架构（IA）

- 顶层：产品线、解决方案、行业、价格、Blog、帮助中心。
- 下层：每个核心页面下拆解相关子页面（案例、功能、FAQ）。
### 12.3 内容模板

- 为 Blog、解决方案、案例定义统一模板：标题结构（含关键词）、目录（H2/H3）、标配模块（痛点→方案→效果→数据→CTA）。
---

## 十三、链接建设

### 13.1 内链进阶

- 正文中自然插入指向专题、产品页、帮助文档的链接。
- 高价值页面（转化页）设置更多合理入口。
- 每篇 Blog 至少链到 1–2 篇相关文章 + 1–2 个产品/解决方案页；重要关键词优先指向目标落地页。
### 13.2 外链与品牌（简述）

- 行业媒体/社区投稿、合作伙伴互链、官方账号（知乎、GitHub 等）指回主站，均在合规前提下进行。
---

## 十四、实战项目案例

### 14.1 服务端渲染（Nuxt3 SSR）

- Nuxt3 SSR 在服务端输出完整 HTML，利于搜索引擎识别内容与结构，提升首屏速度。
- 在页面或布局中统一设置 head：title、meta、link、hreflang、canonical、og:* 等。
### 14.2 单页应用（SPA）SEO

- 问题：传统 SPA 依赖 JS 渲染，部分爬虫不执行或延迟执行 JS。
- 现状：Google 对 SPA 支持较好，但仍存在延迟与失败风险。
- 方案：优先使用 SSR/SSG（Nuxt3）；或使用预渲染（如 prerender-spa-plugin）；配合 vue-meta / Nuxt 内置 meta 管理，确保每路由独立 Meta/OG。
### 14.3 Blog：子目录 vs 子域名

优先使用子目录（如 upseller.com/blog）的原因：

1. 权重集中：子域名常被当作独立站点，权重不集中。
1. 避免重复与混淆：主域与子域相似内容易被判重复内容。
1. 链接建设简单：外链集中到主站。
1. 用户体验与统计统一：同一域名下更清晰，GA/Pixel 分析一致。
在针对不同地区、独立品牌等特定场景下，可再考虑子域名。

### 14.4 APP 与埋点

- APP 本身不直接被搜索引擎抓取，可通过 Deep Link / App Link 与官网打通。
- 官网与 H5 页保持与 Web 一致的 GA、Pixel 埋点规范，便于跨端分析。
---

## 十五、分析工具

### 15.1 Google Analytics（GA）

- 作用：追踪流量来源、用户行为、转化路径，指导 SEO 与产品优化。
接入要点：

1. 创建 GA 账户与属性，获取跟踪 ID（如 G-XXXXXXXXXX）。
1. 在全局 <head> 中嵌入跟踪代码：
1. 设置事件追踪（如按钮点击、表单提交）与目标（Goals）。
1. 使用 Google Tag Assistant 或实时报告验证数据。
### 15.2 Facebook Pixel（Meta Pixel）

- 作用：衡量从 Facebook 渠道来的用户行为，用于广告与转化优化。
接入要点：

1. 在 Facebook Business 创建并获取 Pixel 代码。
1. 将代码嵌入全局 <head>，将 YOUR_PIXEL_ID 替换为实际 ID。
1. 设置事件（如 CompleteRegistration、Purchase）。
1. 使用浏览器插件 Meta Pixel Helper 验证是否成功触发。
---

## 十六、运维与监控

### 16.1 日志与抓取

- 分析服务器日志中 Googlebot、Baiduspider 的抓取频次与状态码，发现 404、5xx、重定向链问题。
- 对超大站点注意抓取预算：用 robots、noindex、内链策略控制无价值页面被抓取。
### 16.2 指标与告警

- 关键指标：有效收录页数、品牌词/核心词排名、自然流量、核心页面 CTR、Core Web Vitals 通过率。
- 工具：Google Search Console、百度搜索资源平台；可自建简单监控（定期检查关键页的 title/meta/canonical/OG 是否异常）。
---

## 十七、SEO 效果检查

### 17.1 页面级

- 浏览器插件：检查 title、description、h1、canonical、OG 等是否完整。
- Lighthouse（Chrome DevTools）：查看 Performance、SEO、Best Practices 评分；关注可访问性、可索引性、Meta、移动端适配。
### 17.2 分享效果

- 企业微信/微信：检查链接展示的标题、摘要、封面图是否正确。
- Facebook 等：使用官方 Debug 工具刷新抓取，验证 OG 配置。
### 17.3 搜索结果

- 在 Google/百度搜索品牌词与核心词，检查标题、描述、富摘要是否符合预期。
---

## 十八、实战 Checklist（快速自检）

### 页面级

- 每页有唯一 <title>，含主关键词与品牌。
- <meta name="description"> 已配置且与内容匹配。
- 仅一个 <h1>，H2/H3 结构清晰。
- 重要图片有合理 alt。
- OG 标签齐全（title、description、image、url、site_name、locale）。
### 站点级

- robots.txt 正确，并声明 Sitemap。
- Sitemap 可访问且已提交到搜索引擎。
- Canonical 逻辑正确，无错误指向。
- 重要 URL 变更使用 301，无过长重定向链。
### 多语言

- hreflang 闭环完整，x-default 设置正确。
- URL 结构统一（如 /en/、/pt/、/zh-cn/）。
### 性能与埋点

- Lighthouse SEO ≥ 90，Performance 可接受。
- GA、Pixel 关键事件正常上报。
- Core Web Vitals 处于绿色区间。
---

## 十九、参考资料

- 《SEO 的艺术》第三版  
- 《SEO 实战密码》  
- Google Search Central、百度搜索资源平台官方文档
- 帮助中心SEO优化方案（一期） https://doc.weixin.qq.com/sheet/e3_AcwAIwYOAC8CNdoT0dB0RRUGPh9Mo?scode=ABMAQQcHAAYjTMQka3AMgA5wb9ANA&tab=BB08J2
- SEO阶段性工作复盘和Q1规划 https://doc.weixin.qq.com/doc/w3_AcwAIwYOAC8CNvC4YPZ0fS0yAuDL6?scode=ABMAQQcHAAYhIR8GhTAMgA5wb9ANA
---

## 二十、总结

通过优化页面速度、移动友好、页面结构、Meta 标签、图片、内部链接、结构化数据、URL 与站点级技术，并配合 E-E-A-T、内容策略、链接建设与持续监控，可以显著提升网站在搜索引擎中的排名和可见性。

当前项目建议：充分利用 Nuxt3 SSR 与多语言 hreflang；统一维护 Meta/OG/robots/URL 规范；用 GA、Pixel、Lighthouse、Search Console 持续监控；将本手册规范沉淀为组件与模板级能力，便于新页面快速落地 SEO。

