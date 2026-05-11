## 背景

优化官网、blog等网站SEO，增加流量，提高搜索排名。

## 目标

整改路径层级，提高SEO，增加流量

## 方案设计

总体目标-去掉blog/topic，blog/article，blog/search三个目录

1.去掉顶层目录blog、topic、article

旧页面路径

优化后路径

2.简化去掉了相关目录后，由于官网、blog等项目都是投放在 www.upseller.com 域名下，所以需要做页面隔离区分-增强页面路径标识，总结处理后格式：

3.剔除topic话题页的文字后缀

![MwKmdldrLolW.png](images/MwKmdldrLolW.png)

## 方案执行

### blog系统内部处理

1.路由层-去掉blog/topic路径，blog/article路径

![FGhqdmMD7oY6.png](images/FGhqdmMD7oY6.png)

2.相关跳转整改

![JF8Ld9gl2oWu.png](images/JF8Ld9gl2oWu.png)

3.剔除topic话题页的文字后缀

![L6HHdQ7E7oY7.png](images/L6HHdQ7E7oY7.png)

4.相关方法判断场景优化

![DbOPdPkTMohe.png](images/DbOPdPkTMohe.png)

### blog系统外部影响处理

场景：

1.后台预览

![MRLIdyrMyoOM.png](images/MRLIdyrMyoOM.png)

2.旧地址跳转处理

![OpaJdhqDNoWG.png](images/OpaJdhqDNoWG.png)

3.还有各个项目（官网，帮助中心）的跳转地址修改

以上场景都是旧链接如何定向到新链接问题，通过nuxt的中间件来拦截路由，对路由转以下规则转换

具体代码处理

外部系统：

帮助文档：没有需要修过得blog数据链接

官网：四处数据链接需要整改

![DhU2dQzzvofr.png](images/DhU2dQzzvofr.png)

