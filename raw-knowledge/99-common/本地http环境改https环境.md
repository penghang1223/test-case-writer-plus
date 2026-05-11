https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007319

关于有些功能需要https环境才可以测试，本地http环境无法测试的问题，可以通过以下方式配置：

1、 先去下载PostMan，可用这里上传的安装程序直接安装Postman-win64-8.1.0-Setup.exe 

![R3Gdd5pkeoSK.png](images/R3Gdd5pkeoSK.png)

2、 打开PostMan之后新建一个请求，填写请求地址和请求参数，具体查看截图
请求地址：http://mdph.meiyunji.net/api/setup/dxm/lixuemin (注意后面的/dxm/lixuemin是自定义的，用来避免大家使用的htpps地址一致，自定义内容为：项目名+你的名字)
请求参数：

注意：这个https地址时效是两个小时，每两个小时需要重新发送一下请求

![LvijdMCQhoNc.png](images/LvijdMCQhoNc.png)

3、发送完请求之后，如果是Vue项目需要在webpack.dev.js文件里面的devServer对象中配置上以下几个配置项，其中headers和disableHostCheck二选一配置即可；

如果是jQuery项目则不需要配置，直接用那个地址即可：

![LLf3dNcnOo0q.png](images/LLf3dNcnOo0q.png)

注意：以上是Vue项目的前端配置，个别项目可能还需要后端配合把配置好的那个https地址加入白名单，比如店小秘的CRM项目，扫码登录时跳转的地址，需要找后端在后端服务项目里面配置上改成这个https地址之后才行

![JsIZdFwbZoQ0.png](images/JsIZdFwbZoQ0.png)

