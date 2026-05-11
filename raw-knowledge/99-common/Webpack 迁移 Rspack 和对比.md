## 引言

了解rspack，让热更新构建性能提升10倍，提高工作效率。

## 背景信息

### Webpack 构建问题

首次启动慢，本地开发热更新慢

### 比 Webpack 更快 的 Rspack

官网：https://rspack.dev/zh/index

Rspack 1.0 发布公告：https://rspack.dev/zh/blog/announcing-1-0

简介：https://v0.rspack.dev/zh/guide/start/introduction

![MmvqdDlTZo04.png](images/MmvqdDlTZo04.png)

参考文章：

https://juejin.cn/post/7407789342578425907?searchId=202412260619026E0074E94063F7B311B8

https://juejin.cn/post/7407789342578425907?searchId=202412260619026E0074E94063F7B311B8

参考视频：

【《Rspack 应对大型项目挑战》Web infra 部门前端工程师杨健 | 2023 D2-哔哩哔哩】 https://b23.tv/8uXFO3T

【2-杨健-字节跳动Rspack的原理与实践-哔哩哔哩】 https://b23.tv/ZF7G67r

## 迁移实践

参考RSpack 官方文档：https://rspack.dev/zh/guide/migration/webpack

### 迁移改造过程

引用核心

![YWrkdtI2zo8G.png](images/YWrkdtI2zo8G.png)

html插件更换

![JIORdp6zio9i.png](images/JIORdp6zio9i.png)

![N4o1dbZFNogD.png](images/N4o1dbZFNogD.png)

解决修改css不更新问题

![EJCFdTIcko1k.png](images/EJCFdTIcko1k.png)

https://blog.csdn.net/qq_35459724/article/details/139406985

移除webpack缓存配置，通过cache: true使用Rspack缓存，开发默认开启，但是缓存只是内存缓存，未实现数据缓存

https://rspack.dev/zh/blog/announcing-1-0#%E5%8F%AF%E7%A7%BB%E6%A4%8D%E7%9A%84%E7%BC%93%E5%AD%98

![KbMkdwJdko9f.png](images/KbMkdwJdko9f.png)

配置启动

![PdCVdaAMZo3c.png](images/PdCVdaAMZo3c.png)

核心依赖

![Rw13dR9Hoo5O.png](images/Rw13dR9Hoo5O.png)

## webpack 打包效果

第一次 2分21秒

![Awcmd54hXoLu.png](images/Awcmd54hXoLu.png)

第二次 1分42秒

![U5bhd2oo7opf.png](images/U5bhd2oo7opf.png)

修改热更 4秒

![AWQTdUXeMoF5.png](images/AWQTdUXeMoF5.png)

## Rspack 打包效果

第一次启动 2分20秒

![IcwBd8HEMomP.png](images/IcwBd8HEMomP.png)

第一次启动 1分40秒

![WE0HdWLKvoKF.png](images/WE0HdWLKvoKF.png)

第二次启动 1分20秒

![OfabdUFEmotC.png](images/OfabdUFEmotC.png)

修改热更 0.4秒

![FrOydAmHIoxF.png](images/FrOydAmHIoxF.png)

## 代办任务

1、路由不支持 require 需要修改 import

![Zq5td0yh8oOg.png](images/Zq5td0yh8oOg.png)

![CmEHdQWsNoVm.png](images/CmEHdQWsNoVm.png)

## 待调研问题

1、使用更快的 js loader，Rspack loader: 'builtin:swc-loader'，但是不支持 vue JSX

https://rspack.dev/zh/guide/migration/webpack#loader

![W6v4dnhPsoYA.png](images/W6v4dnhPsoYA.png)

JSX部分内容编译报错

![BYLTdYrRoobj.png](images/BYLTdYrRoobj.png)

2、生产环境打包使用Rspack？

本地打包直接报错，还需要优化生产打包配置

![LU90dWhwxobK.png](images/LU90dWhwxobK.png)

3、目前webpack生产环境打包变慢 10 分钟左右？

![VyCKdhddmoOE.png](images/VyCKdhddmoOE.png)

![AxkkdjzHCofi.png](images/AxkkdjzHCofi.png)

![NGETdoaTro7G.png](images/NGETdoaTro7G.png)

## 其他

### Rspack，Vant 开源库被投毒

https://mp.weixin.qq.com/s/Lnm7pcpGiV4W-KQ0pqq0TQ?from=industrynews&version=4.1.31.8018&platform=win&nwr_flag=1#wechat_redirect

https://juejin.cn/post/7450044184697258011?searchId=202412260619026E0074E94063F7B311B8

