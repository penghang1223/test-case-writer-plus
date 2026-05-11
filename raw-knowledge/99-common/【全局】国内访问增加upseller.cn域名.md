⽂档作者：邓全华

评审时间：2024-07-04

参与评审：邓全华

## 相关文档

1. 产品设计：  story 【全局】国内访问增加upseller.cn域名 产品已验收 马浩琳;     s 【全局】国内访问增加upseller.cn域名  2   2024-07-01 - 2024-07-05 产品已验收       4 P1  
1. UI设计：无
1. 其它：无
## 需求概述

增加国内域名优化国内访问速度：upseller.cn, app.upseller.cn, cdn.upseller.cn

### 背景

目前upseller.com, app.upseller.com, cdn.upseller.com 域名属于外国域名，不能在国内备案，访问速度慢

### 影响范围

1. App
1. cdn资源（统一使用 app.upseller.cn）
1. 访问外部代理接口 （已排查）
1. 谷歌验证区分中文 (国外也有可能访问 cn 或者开代理访问 cn，如果判断cn就访问国内域名存在不确定性，导致资源加载失败，兼容方案：加载国内失败再次加载国外)
1. 图片编辑器 （已排查）
1. 打印标签组件 （已排查）
1. 打印标签Node 服务 （支持cn域名）
1. 跨域配置（图片，其它外部代理相关接口（3个），下载资源）
1. 代理域名：查询发票状态请求 https://app.upseller.com/nfe/nfe-val.aspx > https://www.sefaz.rs.gov.br/nfe/nfe-val.aspx
1. 插件
1. 请求登录态判断
1. 跳转链接
1. 官网
1. 中文seo标题
1. 底部备案入口
1. 访问app link 接口
1. https://upseller.cn 无www这个无法访问
1. 打包预渲染SEO相关地址域名优先 https://www.upseller.com
1. cdn 域名
1. cdn.upseller.cn 国内和国外都已经启用加速可以不再使用 cdn.upseller.com 域名
1. 需要验证 upseller.com 下应用 cdn.upseller.cn 是否正常
1. 谷歌分析/广告
1. 
1. facebook 广告
1. 
1. 
### 其它

node 服务打印权限

![IvK9dzEhAoff.png](images/IvK9dzEhAoff.png)

## 非功能属性概要

1. 性能：有
1. 稳定性：有
1. 兼容性：无
1. SEO配置：无
## 技术方案

1. App
1. 官网
1. 插件
## 评估工作量

1. xxx功能点：（人/天）
## 上线方案

1. 权限配置：无
1. 前端版本：无
1. 上线顺序：无
1. 环境部署：无
## 回滚处理方案

1. 不涉及业务改动，无须回滚
1. 拿到线上最新tag号，在jenkins回滚
## 代办清单

1.xxx 于 时间：2023-11-06 完成

