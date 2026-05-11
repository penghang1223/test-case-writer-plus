## 1、Mock配置

####   创建一个Mock配置：Mock管理 -> Mcok配置 -> 我的 -> 添加

![KNqBdK3O9oGe.png](images/KNqBdK3O9oGe.png)

- 【我的】仅显示当前用户下的所有Mock配置，操作按钮有：新增、修改、删除、复制
- 新增：如上图所示
- 修改：上图字段均可修改
- 删除：删除当前选中的Mock配置
- 复制：复制当前Mock配置，如果当前Mock有：规则、自定义变量、关联Mock则都会复制过去，如果重复则不会新增。
- 【全部】显示所有用户的Mock配置，操作按钮有：复制
- 复制：同上
- 字段讲解
- 接口名称【必填】：自定义的接口名称
- 接口路径【必填】：需要mock 的接口路径，提供两种路由方式
- 普通路由，无数据：/api/config
- 带数据的路由：/api/config/*
- 请求方式【必填】：Mock接口的请求方式
- 关联接口【非必填-默认为空】：暂时仅支持关联一个接口
- 返回数据【必填】：需要填写一个json的数据，如果在返回的数据中，是变量需要引用的话，提供了以下几种方式
- 全局数据引用：{{$timestamp}}，例如：{"timestamp": "{{$timestamp}}"}，再返回数据时，会去取值全局配置的数据
- 请求对象数据引用：{{$request.body.data.id}}，在请求中有以下三种数据引用的方式，在不同地方取值的时候，进行替换即可，“data.id”，则是对应数据的路径，例如请求体中的数据为：{"data": {"id": 1234}}，则取值为1234
- body
- query（url上面携带的参数，例如：/api/config?id=1234，其中的id就是可以取值的参数）
- header
- 路由数据引用：{{$path.0}}，此方法需要结合带数据的路由方式，其中的0则代表数据所在的位置，因为url上面可能存在多个数据，例如：/api/config/1234/8888，使用以上方法，则取值1234，如果为{{$path.1}}，则取值8888
- 用户自定义变量引用：{{#user_id}}，自定义变量，在相关页面进行设置即可，如果填写了未设置的变量key，则不处理
- 关联接口的返回数据引用：{{@data.id}}，此方法需要该设置关联的mock接口，实现方式为：每次接口mock成功以后，会在Redis中缓存一个5分钟的结果，然后在保存到数据库中，然后当这个有引用接口的数据的请求进来是，就会去查该关联Mock的缓存数据，如果缓存数据不存在，则取最后一次数据库中的返回数据，然后通过设置的路径进行取值返回。
## 2、Mcok变量

 添加一个Mock变量：Mock管理 -> Mock变量 -> 添加

![E5BOdxrLWoDD.png](images/E5BOdxrLWoDD.png)

- 字段讲解
- 变量名称：基于变量的自定义名称
- 变量Key：当前变量的引用key
- 变量值：变量的值
- 备注：用于对当前变量的描述
- 相关操作：
- 新增：同上
- 修改：全字段可修改
- 删除：删除当前变量
## 3、Mock 历史

主要用于记录当前账号下，Mock请求的历史记录，页面无操作按钮，仅作页面展示

## 4、Mcok规则

添加一个规则：Mock管理 -> Mock规则 -> 添加

![KmdLdEdV9o5R.png](images/KmdLdEdV9o5R.png)

- 操作按钮
- 新增：同上
- 修改：全字段可编辑
- 删除：删除当前规则
- 字段讲解
- Mock ID：下拉选择项，用于选择一个当前账号下，已有的Mock配置，进行关联
- 取值字段：提供四种方式进行选择（query、body、header、path），例如：需要从请求的body中进行取值，“body.data.id”
- - query.param (URL参数)
- - body.field (JSON请求体)
- - header.X-Header (请求头)
- - path.index (参数的索引)
- 预期值：预设一个值，在执行规则时，会去已配置的数据位置进行取值，与当前预期值进行比较
- 返回数据：提供一个json数据，同样支持上述的多种数据引用方式，此返回数据只会在条件满足时才会进行返回。
- 对比方式：
- - eq (等于)
- - neq (不等于)
- - in (在列表中)
- - contains (包含)
- - gt (大于)
- - lt (小于)
- - regex (正则匹配)
## 5、如何调用

- Host地址：
- 本地启动的服务：http://ip地址:端口号/auto/user_id/ ,目前每个mock都是通过user_id的方式进行的隔离，所以在设置Mock的时候，会默认带上自己的user_id，对应的user_id可以通过简单方式进行获取
- 服务器：对应https://xxx.xxx.xxx/auto/user_id/
- postman中调用：
- 填写对应的地址、请求方式、参数
![ZSpudteJmocg.png](images/ZSpudteJmocg.png)

- 进行请求，查看返回参数是否符合预期效果
![YUUGd5ynwotj.png](images/YUUGd5ynwotj.png)

- 在项目中使用
- 在后端项目中找到对应配置文件，这里拿Mercado举例，如下图所示，找到mercado-sdk.properties，其他同平台同样的方法 
![OkcfdFY17oJ2.png](images/OkcfdFY17oJ2.png)

- 找到配置的平台的Host地址，然后进行替换，https://api.mercadolibre.com/   ->   http://192.168.41.34:8000/auto/4/
- 服务重启后，所有原先请求Mercado的平台接口都会，请求到Mock这个地址来。
