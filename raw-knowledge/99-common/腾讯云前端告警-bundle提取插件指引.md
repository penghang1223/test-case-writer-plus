## 背景

        前端告警锁定代码位置，需要依赖具体bundle文件来查找对应代码位置，手动复制打开很繁琐，所以希望借助工具提高排查效率。

### 操作指引

#### 安装油猴插件

访问以下链接进行下载油猴插件，然后打开chrome拓展程序进行安装使用-自行处理

https://chrome.zzzmh.cn/info/dhdgffkkebhmkfjojejmpbldmpobfkfo

#### 插件使用

1.先访问文档，知悉前端告警排查的步骤

https://doc.weixin.qq.com/doc/w3_AccA_AZCAJQCNWAf1Vrh5QnWUmHaA?scode=ABMAQQcHAAYPf1y5uUAccA_AZCAJQ

2.来到以下告警页面，点开油猴插件管理

https://console.cloud.tencent.com/cls/search?region=ap-guangzhou&topic_id=f0bb2c9a-9b4d-48bd-8a84-c39642dcf69d&interactiveQueryBase64=eyJmaWx0ZXJzIjpbXSwic3FsIjp7InF1b3RhcyI6W10sImRpbWVuc2lvbnMiOltdLCJzZXF1ZW5jZXMiOltdLCJsaW1pdCI6MTAwMCwic2FtcGxpbmdSYXRlIjoxfSwic3FsU3RyIjoiIn0&analysis=eyJ0eXBlIjoidGFibGUifQ

![SXjidGfROoX4.png](images/SXjidGfROoX4.png)

3.安装脚本文件

将以下插件代码复制到油猴新增脚本里，保存即可使用

![KLRSdOSLnoZ9.png](images/KLRSdOSLnoZ9.png)

!!#ff0000 ！！！插件代码-底部附件自取!!

4.插件使用

切换脚本按钮可以打开和关闭脚本功能

![XOhud61Cyoz5.png](images/XOhud61Cyoz5.png)

场景1：鼠标移动到event_properties.name会自动展示bundle提取弹出内容，可以直接复制打开，打开控制台找到source，ctrl+g可以搜索行列信息

![E3R6dJI7qoi3.png](images/E3R6dJI7qoi3.png)

![T7bPdDZl1oOq.png](images/T7bPdDZl1oOq.png)

场景2：如果event_properties.name没有数据，可以使用event_properties.stack，支持自定义修改url，后续步骤场景1

![Nn41do7ieopX.png](images/Nn41do7ieopX.png)

打开url会同时将行列信息粘贴复制版，可以直接Ctrl+G进行粘贴搜索

![EQqgd6irkotw.png](images/EQqgd6irkotw.png)

[附件: 腾讯云前端告警-bundle链接处理-0.9.user.js]

