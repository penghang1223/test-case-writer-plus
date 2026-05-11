# 起步

1. 获取项目
1. 安装依赖
1. 启动项目
![CvvBdEB8eoSh.png](images/CvvBdEB8eoSh.png)

项目启动完成

# 熟悉项目结构

pdf打印项目是有ess.js后端框架搭建，具体细节可以查看官方文档

1. 第一步查看入口，前端调用的地址，定义在router.ts文件里面
src/router.ts
1. 改动功能，对应模块去改动，
![SyOBdOiZ3oO7.png](images/SyOBdOiZ3oO7.png)

1. 中间件，后端一些验证异常报错处理
![AoFddgLwgoLW.png](images/AoFddgLwgoLW.png)

1. 服务层，也就是生成PDF
![K76QdITs7oFq.png](images/K76QdITs7oFq.png)

1. 不同模块生成需要具体到不同模块查看详细代码，所有关于PDF都在service目录下。需要改动对应模块，去找对应模块改动即可
# 配置文件

![Zvd8dbfGooN5.png](images/Zvd8dbfGooN5.png)

不同环境有不同的配置文件

# 项目上线

1. 运行打包 (打包生成js文件)
npm run lint
1. 部署
将代码部署到服务器，启动完成。
# 补充说明

目前上线部署直接有流水线，运维直接部署即可，项目支持流水线方式部署

