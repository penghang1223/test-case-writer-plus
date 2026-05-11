文档作者：邓全华
评审时间：2024-08-25
参与评审：李文勇、张露

## 相关文档

1. 产品设计：无
1. UI设计：无
1. 其它：无
## 需求概述

### 背景

首页页面加载慢，通过腾讯云性能分析 3秒内打开率最高 p74，首次打开耗时长

### 分析问题

1、数据分析

腾讯云性能统计数据

分析统计：星期一 1天数据

![BKltd8dc0oLt.png](images/BKltd8dc0oLt.png)

分析统计：星期一 ~ 星期五 5天数据

![UxmMdOMYMog9.png](images/UxmMdOMYMog9.png)

页面加载数据

test1现状

![RZo1d7nF8oDd.png](images/RZo1d7nF8oDd.png)

test2优化后

![DWsNdfpTZoDN.png](images/DWsNdfpTZoDN.png)

打包代码

现状

![W2wkdUAccocJ.png](images/W2wkdUAccocJ.png)

优化后

![Zzn8d1ZwPoGw.png](images/Zzn8d1ZwPoGw.png)

上线后表现
1、上线后第一天对比数据
首页优化上线后
订单性能表现对比：下降了，原因：资源变化，缓存失效，重新加载资源，整体时间增加
前一天 9/23-9/24

![TGXKdKLZBo8R.png](images/TGXKdKLZBo8R.png)

最近一天 9/24-9/25

![EsJddlUJnozb.png](images/EsJddlUJnozb.png)

首页优化上线后

首页性能表现对比：提升了，原因：加载方式优化

前一天 9/23-9/24

![IDROdtqaeoSC.png](images/IDROdtqaeoSC.png)

最近一天 9/24-9/25

![V1vMd3npsoO6.png](images/V1vMd3npsoO6.png)

2、上线后第二天对比数据

首页优化上线后

订单性能表现对比：

最近一天 9/25-9/26

![UBVudUadVoW6.png](images/UBVudUadVoW6.png)

首页优化上线后

首页性能表现对比：

最近一天 9/25-9/26

![SRRydUR09oz9.png](images/SRRydUR09oz9.png)

首页性能统计数据： 9-30 ~ 10-06

整体提升10%左右，提升不明显

![O94Kdn74SoZF.png](images/O94Kdn74SoZF.png)

2、业务方面分析

1. 模块多（11个模块）
1. http请求多（23个数据请求）
3、技术方面分析

1. 打包资源大，最大js文件4.6M
1. 资源请求慢，页面组件等待接口请求才开始加载
## 技术方案

### 实现步骤

1. 步骤一：拆分首页模块异步加载
1. 步骤二：拆分首屏相关弹窗模块异步加载
1. 步骤三：优化 wepack 构建
1. 步骤四：优化 首屏加载顺序和效果
1. 步骤五：测试调优
### 业务方向

1. 拆分首页模块：
- 将首页的功能模块化拆分，以便更灵活的管理和更快的加载，加载中显示骨架。
2.提前首屏加载效果：
- 优化首屏内容，使其能够更快呈现，提高用户对页面响应的感知。
### 技术方向

1. 异步加载非必要组件：
- 针对首页、导航弹窗（消息中心，微信扫码，公告，反馈）异步加载、左侧悬浮栏和多语言弹窗进行优化，非首屏显示的弹窗组件进行异步加载，减少初始加载时间。
1. Webpack相关优化：
- 大文件拆分：对大体积的JavaScript文件进行拆分，并发加载。
- Lodash转换为Lodash-es：采用Lodash-es以便通过tree shaking减少未使用代码。
- CSS合并到JS中：减少资源请求次数。
- SASS替换node-scss：提升编译效率和构建速度。
- 大于10KB的媒体资源转换为CDN链接：优化图片和视频等资源的加载速度和减少代码文件大小。
1. 首屏预加载需要进入页面组件：
- 在初次加载时，请求数据同时预加载将要进入，页面组件以提升用户交互时的响应速度。
1. Antd组件库通过CDN引入：
- 使用CDN加载Antd组件库以降低打包文件过大时间过长，提高加载速度。
1. 预先解析CDN的DNS：
- 通过DNS预解析加速CDN资源的访问，减少资源加载时间。
1. 代码升级Vue2.7版本：
- 升级框架以利用其性能改进和新特性，从而提高开发体验和应用性能。
## 评估工作量

1. 首页优化技术调研：（1人/天）
1. 首页优化首页拆分：（1.5人/天）
1. 首页优化其它优化：（1人/天）
## 影响范围

### 一、首页影响：

1、加载变化

公告，统计，右侧，先通过骨架视图占位，通过异步加载提升首次打开首页时间

2、首页自动打开弹窗业务：分别有下面4种和对应的自动打开前提条件

1. 填写用户信息：未填写用户信息 
1. 引导修改密码：已经填写用户信息，超过半年未修改密码，且1天内未打开关闭过 
1. 引导授权：已经填写用户信息，半年内修改过密码，未授权任何店铺 
1. 弹窗公告：已经填写用户信息，半年内修改过密码，已经授权店铺，有弹窗公告数据
页面内容加载，操作，共11个模块

![IZCqdlYWFoEl.png](images/IZCqdlYWFoEl.png)

![PPx0dQSgOob1.png](images/PPx0dQSgOob1.png)

### 二、其他影响：

1、首屏相关弹窗打开时加载，减少首屏资源加载

![Gvzod1Sieoph.png](images/Gvzod1Sieoph.png)

2、替换工具库改动代码

1. Lodash转换为Lodash-es
1. SASS替换node-scss，调整部分不合理导致警报样式
样式代码调整

非子级样式提前

![OD9Kddlluo66.png](images/OD9Kddlluo66.png)

需要使用别名路径

![KCiud7AeAo3g.png](images/KCiud7AeAo3g.png)

部分穿透写法调整vue3 (tab切换组件：页面二级菜单)

![TtjedvIROoFd.png](images/TtjedvIROoFd.png)

搬家同步弹窗样式

![KacVd0p6go3t.png](images/KacVd0p6go3t.png)

3、打包构建流程和生成资源

去掉自定义拆包代码，按webpack默认配置拆包，避免拆出较多小文件

![NGMJdVAlAotN.png](images/NGMJdVAlAotN.png)

拆分路由和翻译单独打包

![WgMgdq8wHoLq.png](images/WgMgdq8wHoLq.png)

样式合并js代码

![HSIEdts8io9i.png](images/HSIEdts8io9i.png)

图片，字体，xlsx，音频等媒体文件，大于10kb单独文件加载，较少代码文件大小

![X3K6d0t2AoAK.png](images/X3K6d0t2AoAK.png)

## 非功能属性概要

1. 性能：有
1. 稳定性：无
1. 兼容性：无
1. SEO配置：无
1. 安全性：无
## 上线方案

1. 权限配置：无
1. 前端版本：无
1. 上线顺序：无
1. 环境部署：无
1. 监控和报警：无
## 回滚处理方案

1. 回滚条件：线上出现严重异常无法及时修复。
1. 回滚步骤：那前一版tag重新上线。
## 代办清单

1.xxx 于 时间：2023-11-06 完成

