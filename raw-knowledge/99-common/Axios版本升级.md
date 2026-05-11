## 一、版本现状

Axios 是一个基于 promise 网络请求库，作用于node.js 和浏览器中。 它是 isomorphic 的(即同一套代码可以运行在浏览器和node.js中)。在服务端它使用原生 node.js http 模块, 而在客户端 (浏览端) 则使用 XMLHttpRequest。

upseller_web现使用版本："^0.21.1"

最新版本："1.13.4"
现需要将代码库axios版本升级到最新的"^1.13.4"版本，对于一些旧api的差异需要做修改，一些新增的api项目按项目的需要进行引入使用

## 二、主要差异点

#### 取消请求API的变化

###### AbortController

Starting from v0.22.0 Axios supports AbortController to cancel requests in a fetch API way:

从 v0.22.0 版开始，Axios 支持 AbortController，以获取 API 的方式取消请求：

###### CancelToken 👎deprecated

You can also cancel a request using a CancelToken.

The axios cancel token API is based on the withdrawn cancellable promises proposal.

This API is deprecated since v0.22.0 and shouldn't be used in new projects

You can create a cancel token using the CancelToken.source factory as shown below:

自版本 0.22.0 起，该 API 已被弃用，不应在新项目中使用。

您可以使用 CancelToken.source 工厂创建取消令牌，如下所示：

### 三、安装使用

###### 1、基本使用

###### 2、新增自动loading功能

现在项目的请求loading都需要手动去控制全局loading状态，可在axios二次封装中添加loading开启关闭的可选配置项，减少每次请求都需要手动关闭开启全局loading状态

现状：


![FJSwdOT0AoUl.png](images/FJSwdOT0AoUl.png)

改进：
新增axiosLoading.js文件，axios封装时引入，在拦截器中控制loading的状态，如需单独控制loading的请求，通过传入closeLoading配置参数控制关闭

###### 3、新增取消请求功能

新增axiosCancel.js文件，axios封装时引入，在创建请求时生成请求id，暴露取消请求方法，方便页面随时取消请求。

### 四、结论

升级到最新版 Axios 整体是平滑的，主要需要关注取消请求 API 的变化和与 Vite 环境变量的配合。需先在测试环境验证所有功能。

