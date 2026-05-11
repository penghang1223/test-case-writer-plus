## 问题类型

### 1、资源缓存，访问跨越，正常刷新无法获取最新资源

#### 特征

![MnCHdKey3osN.png](images/MnCHdKey3osN.png)

![QLHddTfYOoPG.png](images/QLHddTfYOoPG.png)

#### 原因

1、端口不一致

http://localhost:63342/ 无法从 http://localhost:63343 获取资源

2、ng响应的Access-Control-Allow-Origin 是根据当前访问的域名相应的然后静态资源又是强缓存，如果在不同的域名下访问同一个资源就能复现出来，静态资源建议Access-Control-Allow-Origin：*

#### 解决方式

1. 强刷，清除浏览器缓存
1. 配置：Access-Control-Allow-Origin： * 
![NGgkdcGlwosr.png](images/NGgkdcGlwosr.png)

### 2、Service Work无法获取最新资源，资源缓存

#### 特征

![JSH3djXjHoUO.png](images/JSH3djXjHoUO.png)

#### 原因

未知

#### 解决方式

1. 强刷，清除浏览器缓存
### 3、DNS解释错误，无法访问cdn

#### 特征

ping 域名（upseller.com, app.upseller.com）ip不正确

#### 原因

未知

#### 解决方式

一、发网络检测工具给用户自测

点击链接加入微盘共享空间【Upseller】https://drive.weixin.qq.com/s?k=ABMAQQcHAAY2qHUUZh

二、远程用户

1. 刷新DNS缓存
1. 修改hosts
1. 重启路由器
### 4、本地时间和时区时间不一致，导致无法访问前端cdn资源

#### 特征

![RvKZdXct0olu.png](images/RvKZdXct0olu.png)

![OK5ydcQrBoav.png](images/OK5ydcQrBoav.png)

#### 原因

未知

#### 解决方式

更新时间和当前时区时间一致

### 5、

#### 问题：

巴西部分用户，访问不了 upseller.com, https://print-label.upseller.com/pdf/2024-10-23/d31f2efc53440c1c24567c359a6a19b0.pdf

#### 特征：

无法访问未配置 cdn 加速的域名，app.upseller.com 能访问

![MpPcdEkJ6oaD.png](images/MpPcdEkJ6oaD.png)

![XOaqdayziobL.png](images/XOaqdayziobL.png)

#### 原因：

upseller.com, https://print-label.upseller.com 未配置cdn

#### 解决：

配置域名 upseller.com cdn 加速，打印文件域名替换cdn域名

#### 其它：

出现问题后大概过了 1个小时左右，解决方式未处理，访问又正常了，具体情况未知（运维说是那个区域的运营商问题）

