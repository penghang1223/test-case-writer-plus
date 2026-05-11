# 1、什么是YAPI？

官网介绍：YAPI旨在为开发、产品、测试人员提供更优雅的接口管理服务，可以帮助开发者轻松创建、发布、维护API。YAPI有以下优势：

- 权限管理：成熟的团队管理扁平化项目权限配置满足各类企业的需求
- 可视化接口：基于 websocket 的多人协作接口编辑功能和类 postman 测试工具，让多人协作成倍提升开发效率
- Mock Server：易用的 Mock Server，再也不用担心 mock 数据的生成了
- 自动化测试：完善的接口自动化测试,保证数据的正确性
- 数据导入：支持导入 swagger, postman, har 数据格式，方便迁移旧项目
- 插件机制：强大的插件机制，满足各类业务需求
省流版介绍：这是一个接口管理工具，类似swagger，主要是方便新需求开发时前后端同事对接口参数。

# 2、为什么选择YAPI？

用于提升前后端同事接口交互效率的工具有很多，如swagger、Apifox、java doc等，为什么选择YAPI呢？

这里主要是根据以下几点作出的选择：

- 单一来源：接口信息只能维护在一个地方，其他所有地方的接口信息只能是前者的复本，且复本可被原本轻松覆盖。根据经验，这个最合适的地方是代码本身。（根据这点可否决定人肉写接口文档，因为很难保证接口文档与代码的一致性）
- 维护成本：希望不因为引入接口管理工具而导致后端开发同事的工作量变大，最好是对后端开发同事无感。（根据这点可否决swagger，因为swagger的使用依赖于在项目的pom文件中引入swagger依赖、配置类中初始化swagger参数、代码中加入swagger专用注解--导致方法要同时写java注释和swagger注释）
- 开源且可私有化部署：接口信息作为敏感信息，为安全考虑，不能上传至其他公司的服务器，且应该开源（知道没有埋后门及可免费在内网部署）。（根据这点可否决Apifox，不能免费私有化部署）
- 简单易用：要让前后端研发同事，甚至是产品和测试无太高使用成本。（根据这点可否决java doc）
- 使用范围广：网上资料多，坑少。
根据以上几点考虑，我们选择了YAPI。

# 3、如何使用YAPI？

## 3.1、搭建YAPI私有化服务器

公司已搭好服务器，直接使用即可，服务器网址：http://dapi.meiyunji.net/

## 3.2、账号与权限分配

公司的YAPI打通了LDAP账号，可用LDAP账号（不用加邮箱后缀）和密码直接登陆

## 3.3、IDEA配置

我们需要快捷地将IDEA上的接口信息（代码）上传至YAPI，所以我们需要一个插件帮手：EasyYapi。可按以下步骤完成插件配置：

1. 安装EasyYapi插件，如下图：
![BYMVdNKREoMF.png](images/BYMVdNKREoMF.png)

1. 配置YAPI，填写YAPI服务器地址及接口返回格式，如下图：
![BzlOdAFNroNL.png](images/BzlOdAFNroNL.png)

## 3.5、上传接口到YAPI

1. 将鼠标定位到待上传的controller类中，右键选择【Export Yapi】：
![TNjndT3Iqou6.png](images/TNjndT3Iqou6.png)

1. 插件会出现提示让你输入token（同一个git工程只用输入一次），需要告诉插件要将这个接口传到哪个项目，这个token是从项目配置中获取的，如下图：(接口修改后再次上传会自动覆盖YAPI上之前的版本)
![GflDdIhXFohg.png](images/GflDdIhXFohg.png)

![BkpjdLF8To2b.png](images/BkpjdLF8To2b.png)

![RVpjdZSsxoK6.png](images/RVpjdZSsxoK6.png)

## 3.6、查看插件上传结果

![Md3RdUG90oxB.png](images/Md3RdUG90oxB.png)

# 4、Q & A

- Q：YAPI接口列表中的分类名为controller类名注释，可以将多个controller放于同一个分类下吗？类似以下结构：
![Yazhd0nYuo5V.png](images/Yazhd0nYuo5V.png)

A：不能，YAPI自身不支持分类嵌套，即YAPI只有两层：方法所属类、方法。有这类需求的建议（只能算小技巧）:

- 在controller类注释中做统一前缀，如上类中三个controller类的注释分别写为：【订单---订单查询】、【订单---订单编辑】、【订单---订单运维】（适用于一个服务但接口属于不同领域场景）
- 建不同的项目，每个接口根据归属上传到对应的项目token上（适用于待拆分大单体服务场景）
