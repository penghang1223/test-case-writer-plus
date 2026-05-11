# 一、业务背景

        首先，想要实现Amazon刊登，必须要解析Amazon平台返回的Json Schema文件，这个Json Schema文件包含属性字段的控件类型、字段限制、属性之间的业务联动（父子属性）等等关键信息，这种Json Schema数据并不是前端常使用的Json数据，所以无法直接使用，目前采用的方案是将Json Schema数据转换成Json数据并且暴露出一些方法使用，这种方案是赛狐项目组已经有的成熟方案，所以现在我将以技术的视角来梳理这个业务逻辑和技术实现

# 二、 亚马逊平台专业名称解释：

        - 属性：亚马逊刊登的字段（与其它平台不同的是，标题，描述，物流等其它平台固定字段，在亚马逊平台都是在返回的属性里解析出来，不光光包括属性模块的属性）

        - 分类：分类

        - 商品类型：此字段是分类下字段，决定此分类下刊登的产品类型，会拿这个字段去请求解析好的Json Schema数据

# 三、Amazon刊登技术实现流程：

![Xx8XdRZyKol4.png](images/Xx8XdRZyKol4.png)

# 四、Amazon Json Schema 解析项目介绍

![FffTdHOfIo2e.png](images/FffTdHOfIo2e.png)

# 五、本地开发流程

1. 本地打包文件
![GvYqdFCwZoYS.png](images/GvYqdFCwZoYS.png)

1. 将打包出得到文件复制到app项目中
![HoEodbpAto7A.png](images/HoEodbpAto7A.png)

1. 在window上会挂载FromSchema变量
![IooJdP9jioit.png](images/IooJdP9jioit.png)

1. 使用提供的变量进行业务开发
# 六、线上打包

1. 自动编译：此亚马逊编译项目部署在服务器上，每周一由测试这边写好的脚本触发运维写好的打tag功能，自动触发编译编译
1. 手动编译：执行打tag命令，
![THzfdkzHKomr.png](images/THzfdkzHKomr.png)

1. 编译进度：
![PoK4dqWVxoJX.png](images/PoK4dqWVxoJX.png)

