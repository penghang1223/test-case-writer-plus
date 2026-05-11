## 使用VsCode

VScode中启动的前端项目，本质是通过脚手架（如 Vite、Webpack-dev-server、vue-cli-service）启动的开发服务器（dev server），核心特点是

- 实时编译 / 热更新：为了支持代码修改后页面实时刷新（HMR），开发服务器会把所有源码（未压缩、未优化）加载到内存中，实时监听文件变化并重新编译，这些编译产物也会暂存到内存里；
- 加载大量开发依赖：会启动 ESLint、TypeScript 检查、SourceMap 生成、调试工具等开发专属功能，这些工具本身会占用大量内存；
- 无物理打包文件：开发模式下不会生成 dist 等打包目录，所有代码都在内存中处理，进一步增加内存占用。
## 1、vscode启动服务内存占用

实际检测，Vsocde 启动upseller-web一个前端项目服务占用内存，大概4个G左右

![VuJ5diIL6oOQ.png](images/VuJ5diIL6oOQ.png)

## 2、vscode本地打包启动服务内存占用

使用vscode本地打包，访问静态文件的方式占用内存只有 3-4M

![Q6MddA5qcoHx.png](images/Q6MddA5qcoHx.png)

## 3、使用Cursor启动服务内存占用

实际检测，cursor 启动upseller-web一个前端项目服务占用内存，大概9个G左右

![P03WdaICYoyG.png](images/P03WdaICYoyG.png)

## 4、使用Cursor本地打包启动服务内存占用

使用Cursor本地打包，访问静态文件的方式占用内存只有 30-40M

![MuEOdWt6woBR.png](images/MuEOdWt6woBR.png)

内存占用对比

|  | cursor | vscode | 直接启服务 | 9G左右 | 4G左右 | 本地打包访问 | 30-40M | 3-4M |
cursor

vscode

直接启服务

9G左右

4G左右

本地打包访问

30-40M

3-4M

本地打包时间只需要2-3分钟左右

## 5、推荐本地打包访问使用范围

1. 纯后端需求，但是需要启个前端配合
1. 需要前端，不处于开发中阶段，不需要频繁变更(联调完成，通过冒烟，测试中)，根据自己的需求实际情况评估
结论：通过本地打包的方式，基本可以解决配合其他同事需要启多个服务，导致电脑内存占用问题

## 6、使用步骤

1、本地打包

2、修改后端服务ip

文件地址：\node-local-server.js

执行命令：node .\node-local-server.js

直接配置原devLocal.json 

加上localServer配置

![FV6pdEW5moOi.png](images/FV6pdEW5moOi.png)

通过配置支持启动多个node服务，代理多个后端地址

代码分支：feature/local_server_zwq

已做过代理后端IP，启动，访问测试，如有问题欢迎反馈

后续优化：

1、命令配置直接完成打包和执行node-local-server.js，简化启动步骤。

已优化命令

![TiVQdao8woMx.png](images/TiVQdao8woMx.png)

