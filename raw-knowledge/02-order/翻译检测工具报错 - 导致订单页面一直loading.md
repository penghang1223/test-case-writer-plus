根本原因

多语言翻译检测工具报错，入参是对象，无法调用 includes

![HlerdejARoIf.png](images/HlerdejARoIf.png)

多个原因

1、文件循环引用

![E4i2dh5kYoKg.png](images/E4i2dh5kYoKg.png)

![NOO4dbE17oRh.png](images/NOO4dbE17oRh.png)

![YoN5dzXZfonk.png](images/YoN5dzXZfonk.png)

2、线上环境判断失效

![QhK1durALonW.png](images/QhK1durALonW.png)

3、上报内容被过滤

![WZcgdDJrfoab.png](images/WZcgdDJrfoab.png)

4、开发测试工具不能线上执行的需要验证线上是否不执行

影响

前端js代码，调用异常，导致页面一直加载中，用户无法操作

解决

去掉循环引用 types.js导入 isProd 变量，直接使用原变量判断环境

![Gfqmdf769ok7.png](images/Gfqmdf769ok7.png)

