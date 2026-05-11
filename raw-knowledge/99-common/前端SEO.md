## 1、分享背景

有新的业务和需求可以参考复用

总结目前所做过的一些实践和案例便于查阅，巩固SEO业务知识

## 2、SEO是什么

SEO代表“搜索引擎优化”（Search Engine Optimization）。它是一系列旨在提高网站在搜索引擎（如Google、百度等）中的自然排名的技术和策略。SEO的目的是通过使网站更容易被搜索引擎理解和索引，从而提高网站在搜索结果中的可见性，吸引更多的有机流量。

前端优化方向

#### 1. 页面速度

- 压缩文件：压缩CSS、JavaScript、图片等资源，减小文件大小。
- 延迟加载：推迟加载图片和视频，提高初始加载速度。
#### 2. 移动友好

- 响应式设计：确保网站在所有设备上显示良好。
- 视口标签：设置视口属性，确保适配移动设备。
#### 3. 页面结构

- 语义化标签：使用<header>、
- 、<main>等语义化HTML标签。
- 标题层级：合理使用H1-H6标签，确保页面结构清晰。
#### 4. Meta标签

- 标题标签：每个页面都有唯一且描述准确的<title>标签。
- 描述标签：简短、具描述性的<meta name="description">标签。
#### 5. 图片优化

- Alt属性：为每张图片添加描述性的alt属性。
#### 6. 内部链接

- 内部链接：通过内部链接改善网站结构和用户体验。
### 总结

通过优化页面速度、移动友好性、页面结构、Meta标签、图片、内部链接、结构化数据和URL结构，你可以显著提升网站的SEO效果，提高其在搜索引擎中的排名和可见性。

## 3、搜索引擎工作原理

1. 百度
1. 谷歌
## 4、实战项目案例

让搜索引擎识别多语言
在进行多语言网站的SEO优化时，hreflang 标签是一个非常有用的工具。它告诉搜索引擎特定页面的语言和地理目标，从而有助于确保合适的用户在适合的语言版本中看到内容。以下是如何使用 hreflang 标签以及一些相关的最佳实践。

hreflang 标签的基本语法：
hreflang 标签通常放在页面的 head 部分，用于定义页面不同语言版本的关系。基本格式如下

假设你有一个英文主页和一个葡语主页，它们的URL如下：

### 设置默认版本：

为了处理搜索引擎在找不到语言/地区匹配时的情况，你可以设置一个默认版本，使用 x-default：

注意: "x-default" 指向的是默认语言版本，当没有明确语言匹配时将会引导用户到这个页面。

Open Graph 示例

Open Graph 协议 (Open Graph Protocol, 简称 OG) 是一种用于在网页上插入元数据的技术标准，它允许网页在社交媒体平台（如 Facebook、Twitter、LinkedIn 等）上分享时显示更丰富和自定义的内容预览。这些元数据可帮助社交平台准确地获取并展示网页的标题、描述、图像和其他相关信息，从而增强用户的分享体验。

- og:title：网页的标题。
- og:type：网页的简要描述。
- og:description：网页的简要描述。
- og:image：用于展示的图片 URL。
- og:url：网页的唯一 URL。
- og:site_name：网站的名称。
- og:locale：网页的语言和地区设定。
### 搜索引擎robots.txt文件

这是放在网站根目录下的文本文件，链接在HTML代码中，用于控制搜索引擎蜘蛛在网站上的行动，甚至拒绝它们访问网站。

- User-agent: *：适用于所有抓取机器人。
- Disallow: /_nuxt/：禁止抓取 /private/ 目录。
### 分析工具

### 谷歌分析

Google Analytics 是由 Google 提供的一款网络分析工具，用于追踪和报告网站流量及用户行为。它帮助网站所有者和营销人员了解网站的用户互动情况、用户来源、流量趋势、转化路径等，从而优化用户体验和营销策略。

1. 创建 Google Analytics 账户和属性
1. 访问 Google Analytics，并使用 Google 账户登录。
1. 如果是第一次使用，点击“开始使用免费工具”。
1. 创建一个新的账户，填写账户名称。
1. 创建新属性，填写网站名称和 URL，并选择行业类别和时区。
1. 完成设置后，你会获得一个跟踪 ID 和相应的跟踪代码。
1. 在网站中嵌入跟踪代码
将生成的跟踪代码复制并粘贴到每个网页的 <head> 部分，通常放在全局 HTML 模版中。以下是一个示例代码：

将 YOUR_TRACKING_ID 替换为实际的 Google Analytics 跟踪 ID（格式如 UA-XXXXXX-X 或 G-XXXXXXXXXX）。

1. 设置目标和事件追踪
除了基本的页面视图追踪，你可能还需要设置具体的目标和事件追踪，以获取更深入的用户互动数据。以下是一些常见的事件追踪示例：

##### 事件追踪示例

1. 按钮点击事件：
1. 表单提交事件：
##### 设置目标

在 Google Analytics 后台的“Admin”部分，导航到“View”下的“Goals”，然后点击“New Goal”来创建新目标，按照步骤设置目标类型（如页面访问、事件等）和目标细节。

1. 测试跟踪代码和事件
在网站发布之前，确保跟踪代码和事件追踪功能正常工作。你可以使用 Google Tag Assistant（Chrome 扩展程序）或 Google Analytics 实时报告来验证数据是否正确传输。

通过上述步骤，你可以将 Google Analytics 完美集成到你的网站中，并开始收集和分析用户互动数据，从而优化网站性能和用户体验。

### feacebook分析

Facebook 分析（Facebook Analytics）是 Facebook 提供的一项数据分析工具，帮助网站和应用开发者衡量用户行为和活动，优化营销策略。通过 Facebook Analytics，你可以了解用户来源、用户参与情况、转化路径等，从而提升用户体验和业务增长。

#### 如何应用 Facebook 分析

1. 创建 Facebook Analytics 账号：
- 访问 Facebook Analytics 并登录 Facebook 账户。
- 创建新的项目，将其与网站或应用关联。
1. 集成 Facebook Pixel：
- 访问 Facebook Business 网站，创建并获取 Facebook Pixel 代码。
- 将代码嵌入到网站的全局 HTML 模版中，如下所示：
将 YOUR_PIXEL_ID 替换为实际的 Facebook Pixel ID。

1. 设置事件追踪：- 在网站中设置特定事件追踪，如点击按钮、提交表单等。
#### 通过浏览器插件验证是否成功

Meta Pixel Helper

![RvdzdUH7vofJ.png](images/RvdzdUH7vofJ.png)

### 服务端渲染 Nuxt3

服务端渲染页面

设置head相关内容

![MDQkdENLbomz.png](images/MDQkdENLbomz.png)

### 页面URL规范

1. 简短清晰：
- https://example.com/about-us
- https://example.com/long-about-us-page-description
1. 包含关键词：
- https://example.com/seo-tips
- https://example.com/page123
1. 用连字符：
- https://example.com/web-development
- https://example.com/web_development
1. 避免复杂参数：
- https://example.com/product/laptop
- https://example.com/product?id=1234
1. 小写字母：
- https://example.com/contact-us
- https://example.com/Contact-Us
1. 使用HTTPS：
- https://example.com
- http://example.com
1. 目录简洁：
- https://example.com/category/product
- https://example.com/store/category/product
### 官网

### 单页应用SEO

搜索引擎无法抓取单页应用，但是谷歌支持。因为谷歌已经开发和优化了其搜索引擎爬虫（如Googlebot）以处理单页应用程序（Single Page Applications, SPAs）

如何解决？ 
页面预渲染：使用插件 prerender-spa-plugin

![Yq1Zd2fDaop1.png](images/Yq1Zd2fDaop1.png)

head内容处理：使用插件 vue-meta-info

![OAO2d6aycoEx.png](images/OAO2d6aycoEx.png)

#### Blog

为什么不使用子域名。

在SEO的实践中，避免不必要的子域名是一个重要的策略，主要有以下几个原因：

1. 分散权重：
- 搜索引擎视子域名为独立的网站，这意味着主域名和子域名之间的权重和流量不会共享。这可能导致分散网站的整体权重，减少主域名的SEO优势。
1. 内容的重复和混淆：
- 如果同一内容出现在主域名和子域名上，搜索引擎可能会认为这是重复内容，从而影响SEO排名。同时，搜索引擎可能会被混淆，不知道哪个版本应该在搜索结果中显示。
1. 链接建设的复杂性：
- 链接建设（Link Building）是SEO中非常重要的一部分。将链接分配到子域名和主域名会增加复杂性，并且可能不会集中在主域名上，由此可能降低网站的整体权重和排名。
1. 用户体验：
- 用户体验也会受到多子域名的影响。用户可能不知道不同子域名之间的关系，从而造成混乱，增加跳出率。这不利于用户的长期留存，也会间接影响SEO。
1. 统计和管理的复杂性：
- 使用多个子域名会增加网站分析和管理的复杂性。你需要分别为每个子域名进行SEO监控和报告，这需要更多的资源和时间。
1. 域名权威：
- 域名的权威性是搜索引擎排名的重要因素。将内容分散到多个子域名会减少主域名的内容丰富度和相关性，从而可能降低其在搜索引擎中的权威性。
为了获得最佳SEO效果，通常建议使用子目录而非子域名。例如，将blog.upseller.com转换为upseller.com/blog，这样可以集中文件的权重，提升主域名的SEO表现。 

当然，这并不意味着子域名永远不应该使用。在某些特定情况下（如针对不同地区、服务或者品牌），子域名可能是一个更加合适的选择。

urlHandle
urlHandle 是 URL 中用于标识特定资源的一个部分，通常用于创建人类可读且SEO友好的网址。在博客平台或内容管理系统（CMS）中，urlHandle 常用来代表文章、类别或页面的唯一标识符。

##### 主要特点和作用

1. 简短且描述性：urlHandle 通常从标题或名称生成，经过优化后的文本是简短而具有描述性的。
1. SEO优化：包含关键词有助于搜索引擎优化，提高在搜索引擎结果页中的排名。
1. 用户友好：易于阅读和记忆，让用户能够通过URL大致了解内容。
1. 唯一性：每个urlHandle通常是唯一的，确保资源的地址唯一，避免内容重复问题。
##### 生成规则

一些常见的生成规则包括：

- 将标题或名称中的空格替换为连字符（-）。
- 转换为小写字母。
- 移除标点符号和特殊字符。
### APP

上报谷歌分析

![HWFQd6RiboEp.png](images/HWFQd6RiboEp.png)

## SEO效果检查

1. 页面 SEO 相关信息分析
谷歌浏览器分析插件
![ENurdlr7Wo7z.png](images/ENurdlr7Wo7z.png)

浏览器 lighthose 分析

![MmKVd6Bg1osj.png](images/MmKVd6Bg1osj.png)

1. 分享页面地址效果
1. 企业微信
![L5OldjvKuoST.png](images/L5OldjvKuoST.png)

1. fackbook
![WkA8dHtWRorh.png](images/WkA8dHtWRorh.png)

1. 搜索内容展示效果
![IZstdoy6EorO.png](images/IZstdoy6EorO.png)

## 参考资料

SEO艺术第三版 
SEO实战密码

## 总结

