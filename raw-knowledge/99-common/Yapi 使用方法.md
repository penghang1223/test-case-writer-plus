Yapi的安装与优势：

https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007926

# YAPI 是什么？

## 核心定位

YAPI是开源的企业级 API 管理平台，旨在为前端、后端、测试人员提供统一的接口平台，减少api沟通和使用成本，提供了接口文档管理、Mock 服务、自动化测试、权限控制等功能，覆盖 API 全生命周期。

![GnPldFyyloWZ.png](images/GnPldFyyloWZ.png)

## 背景与业务痛点

1. 前后端协作低效
传统文档散落在Wiki/Word/Excel中，修改无法实时同步，接口变更时需多方人工通知，需求迭代时沟通成本极高。

1. Mock 数据管理分散
前端开发依赖手工编写静态Mock数据，无法动态响应接口字段变更，存在数据与真实接口不匹配风险。

1. 接口测试流程割裂
开发与测试人员需在多平台（Postman/Swagger）维护测试用例，回归测试缺乏统一管理，发版前漏测风险高

## YAPI 核心能力介绍

YAPI 是高效、易用、功能强大的API管理平台，具备以下核心能力：

[嵌入表格]

## 现有产品对比

![Otd7de9H2o8l.png](images/Otd7de9H2o8l.png)

## 常用业界方案对比

[嵌入表格]

结论：YAPI 以 轻量、开源、可视化协作 为核心优势，平衡功能与易用性。

# YAPI使用实践

YApi地址：http://dapi.meiyunji.net/project/743/interface/api     账号：LDAP账号

## 场景一：接口线上化协作（前后端协作）

目标：统一管理接口定义，降低沟通成本。
步骤：

1. 创建项目：
- 按业务模块划分（如数据模块、订单模块）
1. 导入/定义接口：
- 手动创建：填写URL、参数、响应结构。
- 导入：通过EasyYapi导入同步。
1. 前后端协作：
- 前端通过接口文档提前开发。
- 后端通过“在线调试”验证逻辑。
安装好EasyYapi插件后，右键想要上传的controller类，选择EasyYapi --> Export Yapi，将当前controller所属的所有接口上传至yapi

![ER4sdXUm0oTI.png](images/ER4sdXUm0oTI.png)

如果不想上传所有接口，也可以EasyYapi --> Export Api，选择其中部分接口进行上传

![BAGVdV0oUoH3.png](images/BAGVdV0oUoH3.png)

看到控制台打印出Yapi地址，即为上传成功

![QoqYdxck8o4y.png](images/QoqYdxck8o4y.png)

### 接口设置

进入项目页，可以看到项目下的所有接口，需要注意的是，YApi有 接口集合 和 测试集合 两个概念。

- 接口集合 将接口进行分类，使接口结构更清晰，一个接口只能属于一个集合，且不允许与其他接口重名。
- 测试集合 为了方便我们测试接口，测试集合 将若干接口组合在一起，在这里一个接口可以属于不同集合。
![HzhEdRKCroWe.png](images/HzhEdRKCroWe.png)

### 基本设置

- 接口路径：可以更改 HTTP 请求方式，并且支持 restful 动态路由，例如 /api/{id}/{name}, id和name是动态参数
- 选择分类：可以更改接口所在分类
- 状态：用于标识接口是否开发完成。
- Tag：用于标识接口tag信息（v1.0.1）,在接口list页可以根据tag过滤接口
### 请求参数设置

- Query参数： 接口 url 的查询字符串，点击“添加Query参数”按钮来添加参数，可以通过拖动来交换参数位置
- 请求Body：http 请求 body 部分，如果http请求方式是 post, put 等请求方式时会有 req_body 部分。req_body_type 形式有4种，分别是 form, json, file 和 raw 。
- Headers: http 请求头字段，在 req_body 形式是 form 格式下会在 header 中自动生成 'Content-Type application/x-www-form-urlencoded'，其他3种格式也会自动生成不同 header
### 返回数据设置

- 返回数据分为 json & raw 两种形式。基于 mock.js 和 json5，使用注释方式写参数说明，具体可参考 https://hellosean1025.github.io/yapi/documents/mock.html。
- 选择json-schema 则进入了 json 结构可视化编辑器形式, 数据以 json schema 格式解析。
### 接口运行

接口运行功能，是用来测试真实接口的，类似『Postman』的功能。

上传controller至Yapi后，点击IDEA控制台链接，即可进入到接口测试页面

1、首先来到编辑页，我们可以定义接口的请求方式、路径、参数、请求头、返回值、备注等信息。

![MNoxdf5IQo1Y.png](images/MNoxdf5IQo1Y.png)

2、编辑好相关参数后，来到运行栏目，在测试前还需要安装『chrome crossRequest』扩展插件，才可正常使用此功能。

![Owv6dKQDUoy3.png](images/Owv6dKQDUoy3.png)

将下载好的ZIP压缩包解压好添加到谷歌浏览器扩展程序中，点击背景页，即可打开谷歌浏览器，Yapi请求的控制台调试页面。

![IYgHdDWdCoUs.png](images/IYgHdDWdCoUs.png)

![LQnSdmCicoc1.png](images/LQnSdmCicoc1.png)

3、安装好插件后，如果发送按钮依然置灰，可以手动刷新页面或清除浏览器缓存，即可点击“发送”，即可拿到后端真实返回数据

![BHWEdmfPToGZ.png](images/BHWEdmfPToGZ.png)

![NlKRdalx3ows.png](images/NlKRdalx3ows.png)

可在通过『chrome crossRequest』扩展插件打开的控制台查看具体的请求报文

![Vh23d6pyIo6g.png](images/Vh23d6pyIo6g.png)

在测试接口的时候，建议先在设置 --> 环境配置栏，配置好域名，请求头、Cookie等信息，后续接口就不需要重复配置了。

![YZcYdWusoofj.png](images/YZcYdWusoofj.png)

![NZ4NdXmNLocP.png](images/NZ4NdXmNLocP.png)

## 场景二：Mock测试场景（测试/前后端协作）

目标：解耦前后端依赖，支持并行开发。
步骤：

1. 配置Mock规则：
- 随机Mock：通过随机参数占位符返回不同响应。
- 自定义脚本：通过script脚本生成复杂数据。
1. 使用Mock地址：
- 前端调用Mock URL（如http://dapi.meiyunji.net/mock/770/order/getById）。
- 测试团队编写用例依赖的Mock数据。
1. 异常测试：
- 在YAPI中预设HTTP 500/超时等异常场景。
### mock数据

YApi的 Mock 功能可以根据用户的输入接口信息如协议、URL、接口名、请求头、请求参数、返回数据，生成 Mock 接口，这些接口会自动生成模拟数据，创建者可以自由构造需要的数据。

我们可以在接口编辑页中自定义mock数据，包括自定义请求与返回参数，操作如下方所示，支持单个添加、批量添加与json导入。

在 YApi 中，可以在接口的响应字段中使用 Mock随机参数占位符，每次请求该接口时会返回动态生成的不同结果。这是 YApi 提供的 Mock 功能的核心特性之一，可以方便开发者在没有真实后端的情况下测试前端动态数据。

具体占位符类型，参考 Mock.js 文档https://hellosean1025.github.io/yapi/documents/mock.html。

### 方式1. json-schema

在mock输入框，输入@会自动出现占位符提示，如果不使用@，则为写死的数据

Yapi提供了许多种不同场景与格式的随机mock数据

![K7ZKdNvqhoD5.png](images/K7ZKdNvqhoD5.png)

### 

### 方式2. mock.js

![JBUXd4ihqoqk.png](images/JBUXd4ihqoqk.png)

![AWw3dJXc2ocv.png](images/AWw3dJXc2ocv.png)

点击“保存”后，回到预览页，复制mock地址，即可发送mock请求

![Qq5kdfVyyoxW.png](images/Qq5kdfVyyoxW.png)

![W1zDdBw6Yov6.png](images/W1zDdBw6Yov6.png)

而对于使用了Yapi随机参数占位符的字段，每次请求都会拿到不同的结果。

![YhvSdOCrGolM.png](images/YhvSdOCrGolM.png)

问题：如果请求不是GET方法，该怎么办？

可以在环境列表项，新增环境配置，将预览页的mock地址复制进去，点击“保存”

![XKlSdV5EpoGC.png](images/XKlSdV5EpoGC.png)

回到运行栏目，路径下拉框选择创建好的mock路径，点击“发送”按钮，即可获取mock数据。

![OENpddktyoak.png](images/OENpddktyoak.png)

另外Yapi高级Mock还支持Mock期望和自定义Mock脚本，具有一定学习成本，有兴趣自行了解：https://hellosean1025.github.io/yapi/documents/adv_mock.html#mock-%E6%9C%9F%E6%9C%9B

## 场景三：自动化测试（测试/后端回归）

目标：整合、串联业务流程涉及的关键接口，提升回归测试效率，保障接口稳定性。

步骤：

1. 创建测试集：
- 按模块/版本分组，标记核心流程用例（如登录、支付）。
1. 自动化测试：
- 使用关联参数，串联起业务相关接口。
- 模拟非法参数（如字符串传入数字字段）、空数据、重复提交等异常行为。
1. 结果校验：
- 基础断言：状态码、响应时间。
- 业务断言：测试脚本校验（如$.data.totalCount > 0）。
- 结合数据库查询，验证数据一致性（如支付接口调用后，状态需更新为“已支付”）
当接口数量较多，需要在测试、发车、上线前进行回归测试时，我们就可以使用yapi的自动化测试功能。

来到左侧“测试集合”栏目，选择添加集合，输入集合名和简介（非必须）后，点击 "确认" 按钮。

![N0b0dfZCpobH.png](images/N0b0dfZCpobH.png)

在创建好的测试集合中导入你本次需求需要进行测试的接口。

![V4LAdLds2ok4.png](images/V4LAdLds2ok4.png)

![CjtAdMLW7oX5.png](images/CjtAdMLW7oX5.png)

### 变量参数

yapi提供了强大的变量参数功能，可以在测试的时候使用前面接口的参数和返回值作为后面接口的参数。

使得接口之间存在依赖关系，无需每次对单个接口参数进行设置，实现一键测试功能。

格式如下：

$.{key}.{params|body}.{path}

测试集合中的“查询user地址信息”接口需要传参数: 当前用户id、name，而参数id和name则需要通过上一个接口的请求参数和返回值获取

这时可以在测试集合中的参数输入框中根据前者的 key 找到对应的参数。

![BdC7dqXpIobL.png](images/BdC7dqXpIobL.png)

![IdFbdLRjroey.png](images/IdFbdLRjroey.png)

则“查询user详情”接口的参数可以做如下配置：

![VnDjdZBcJoDD.png](images/VnDjdZBcJoDD.png)

其中$. 是使用动态变量的标志，$.500.params即表示使用key值为500用例的请求参数，$.500.body.name即表示使用key值为500用例的返回值。

除了关联请求参数外，在通用规则配置页面中，我们还可以通过测试脚本校验接口返回的相关字段，检查返回结果与逾期结果是否一致

![Z9i3dZHzdogd.png](images/Z9i3dZHzdogd.png)

选择当前测试阶段的环境，点击"开始测试"，会自动从上往下依次执行测试集合中的接口

![Bsh0d5cKXo44.png](images/Bsh0d5cKXo44.png)

点击测试报告，可查看请求的具体报文信息，结合数据库数据验证接口的正确性。

![WWyJd2lkooys.png](images/WWyJd2lkooys.png)

### 环境隔离

- 统一管理不同环境的配置：例如不同环境的域名、端口、Cookie等。
- 快速切换测试环境：在调试或测试时一键切换环境，无需手动修改接口地址。
- 减少人为错误：避免因手动修改配置导致的误操作。
在Yapi 设置-->环境配置 可以创建多个环境，配置好域名、请求参数后点击保存。

![Mr53d4zyHoGv.png](images/Mr53d4zyHoGv.png)

![SCSsdBcQWoER.png](images/SCSsdBcQWoER.png)

在运行栏，选择请求路径下拉框，即可选择配置好的不同环境，实现环境隔离。

点击下拉框的“环境配置”按钮，也可以创建、编辑环境配置。

![Xsy8d6nrvozs.png](images/Xsy8d6nrvozs.png)

![FbNfdLgN9ohu.png](images/FbNfdLgN9ohu.png)

### 数据导入与导出

导入支持Postman、HAR、Swagger、Json

导出支持html、markdown、json、swaggerjson

![PYdadw3Paos2.png](images/PYdadw3Paos2.png)

导出后的html界面

![HfrZdWHpzoWr.png](images/HfrZdWHpzoWr.png)

# 常见FAQ

Q1：如何创建项目和接口？

- 登录后点击「新建项目」，填写基本信息，在项目中通过「添加接口」或「导入数据」创建接口。
### Q2：历史项目如何迁移？

- 使用Yapi数据管理的Swagger数据导入转换工具
### Q3：如何处理复杂参数校验？

- 结合JSON Schema定义数据结构约束
- 使用「高级Mock」脚本实现动态校验逻辑
### Q4：Mock数据如何动态生成？

- yapi内置占位符库：@name/@email/@region
- 支持自定义正则表达式：/^1[3-9]\d{9}$/
