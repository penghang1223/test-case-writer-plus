# 需求背景

 需求链接：

需求说明：

1、新用户店铺授权流程修改；

2、埋点上报

3、新用户有无店铺，后台管理

![CwicdsE3moPx.png](images/CwicdsE3moPx.png)

![FBU0dAaxnond.png](images/FBU0dAaxnond.png)

![Rs2wd3TVAoRI.png](images/Rs2wd3TVAoRI.png)

![WsyjdWZMYoEJ.png](images/WsyjdWZMYoEJ.png)

![QsM6dm0afowV.png](images/QsM6dm0afowV.png)

# 授权流程-业务流程

![H5AXdwB1OoSh.png](images/H5AXdwB1OoSh.png)

重点：

1. 三步状态记录和判断，如果用户未完成三步，下次登录进入对应步骤页面，子账号不进入
1. 第一步根据用户是否有地址信息，第二步根据用户是否授权店铺和后端返回的hasShowAuthGuide字段综合判断，第三步根据后端返回的hasShowGuide判断
1. 亚马逊校http://10.8.0.90:9000/#/amazon_callback_uri=xxx&amazon_state=xx&selling_partner_id=xx 校验进入链接是否带亚马逊合法参数，如果校验成功直接跳转亚马逊授权列表页
1. 有店铺，根据用户选择地区做站点分类，地区支持的为电商平台，独立站固定，不满足为其他平台类展示，
1. 有店铺，但不在upseller对接平台中，支持用户填写和选择，用户填写内容做特殊字符和长度校验
1. 第二步确认请求后端新增接口，数据入库，管理后台展示
1. 三步都需要埋点上报，进入授权列表页也需要上报，发起授权和授权成功需要上报，授权成功需要区分是否新用户，（新用户判定：注册24小时内并且授权店铺成功的用户）
# 授权流程-代码分析

APP MR链接
管理后台 MR链接

 packages/up-main/src/views/home/js/api.js

![FDbSdP1UUooS.png](images/FDbSdP1UUooS.png)

![L5AUd9mCsorT.png](images/L5AUd9mCsorT.png)

# 单例模式

简单说是一个构造函数创建一个实例，并且这个构造函数只用一次，怎么确保只new一次。

在开发过程中有三个层面保证书写正确

1. 路径唯一型
1. 错误提示型
1. bug反馈型
