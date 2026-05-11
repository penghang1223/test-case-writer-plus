### 1.解决问题

upseller前端项目, 依赖不同的node版本, 为了方便前后端人员启动不同的前端项目, 推荐安装 nvm node 版本管理工具.

1. upseller项目当前使用node版本
(1) upseller_web(app): 20,

(2) upseller_management_web(管理后台): 18.18.0,

(3) upseller_cpa_web(会计师客户端): 18.18.0,

(4) 其它前端项目: 18.18.0

### 3.nvm - 介绍

NVM 是一个用于管理 Node.js 版本的工具，它允许你在同一台机器上安装和切换不同版本的 Node.js。使用 NVM 可以很方便地在不同的项目中使用不同的 Node.js 版本。

1. nvm - 下载地址
安装包: nvm-setup.exe
官网: https://github.com/coreybutler/nvm-windows/releases

![D4BCddXvsoX5.png](images/D4BCddXvsoX5.png)

### 4.nvm - 安装步骤

(1) 将本机电脑的node卸载.
(2) 双击下载好的文件, 根据提示进行安装.
(3) 安装完成命令终端输入 nvm install 18.18.0 下载指定版本node.
(4) 查看当前node版本 nvm ls , 当前版本node前会带 ' * '.
(5) 如果发现不是当前需要的版本node, nvm use 20.0.0 切换到指定版本node.

### 5.nvm - 常用命令

(1) nvm -h (查看所有nvm命令)
(2) nvm ls (查看当前已安装的node版本列表, 当前版本前面会显示 ' * ')

![F3sRdoLfCor6.png](images/F3sRdoLfCor6.png)

(3) nvm ls available (查看所有可用node版本, 可能网络差会报错)

![NJ3ndAhiFoKt.png](images/NJ3ndAhiFoKt.png)

(4) nvm install 18.18.0 (下载node18.18.0版本, 此版本号通过 nvm ls availible 查看可用版本号)
(5) nvm use 18.18.0 (将当前电脑node环境切换到指定版本)

安装项目依赖：
(6) npm install -g pnpm@9.0.6 (安装pnpm 依赖下载工具，已安装忽略)
(7) pnpm i --frozen-lockfile (下载依赖)

