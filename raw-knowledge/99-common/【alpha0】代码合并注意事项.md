alpha0分支：feature/wip-alpha0

## alpha0更新步骤

（1）feature/wip-alpha0和主干分支都更新到最新

（2）主干分支往feature/wip-alpha0上合并

（3）版本号冲突直接选择主干分支版本解决

（4）修改版本号

（5）检查service目录下所有sdk的配置是否是关闭的，有未关闭的需要进行关闭

（6）把application-alpha.yml文件复制粘贴到application-read.yml，检查是否有新增配置，并保证application-read.yml的账号是只读账号（redis需要申请只读账号）

（7）版本上线后在alpha0构建分支

## 背景说明

alpha0是Upseller系统的只读环境，用于：

- 开发调试期间查看真实用户数据
- 开发、测试人员验证业务逻辑
- 生产问题现场还原分析
⚠️ 环境特性：

1. 数据库账号绑定readonly角色（禁止INSERT/UPDATE/DELETE）
1. 平台SDK配置文件已注释app_id、app_secret等第三方接口调用操作相关配置
## 代码合并常见冲突与解决方案

tips：因alpha0使用分支维护，每次合并代码都需要手动维护代码冲突

常见冲突：

1、pom文件冲突

✅ 解决方案：以线上pom文件为主，保留最新版本号，使用分支发布时为避免打包时版本号冲突需在最新版本号后面加.x，例如

0.0.2886-SNAPSHOT  -->  0.0.2886.7-SNAPSHOT

2、properties配置文件冲突

✅ 解决方案：保留alpha0分支的注释配置，注释生产环境配置

3、项目代码冲突

✅ 解决方案：某些读操作会进行日志记录，如打印拣货单等。与alpha0禁止数据库写操作冲突，导致查询出现异常，影响运营排查问题，alpha0一般通过try、catch绕过异常检查，此时应联系相关功能的开发人员进行沟通，确认无误后再按照实际情况进行合并。线上的日志是否可以try、catch

代码不一致的类：PickListService，代码belike：

![J5VwdmpOMoKl.png](images/J5VwdmpOMoKl.png)

## 代码日常维护与检查

1、解决合并冲突，参考“代码合并常见冲突与解决方案”

2、检查service包下是否存在新增配置文件，如有新增则进行注释操作

![LsJzdxB8kow9.png](images/LsJzdxB8kow9.png)

3、read.yml配置文件只在alpha0环境维护，合并时应以alpha.yml配置环境为主。建议ctrl+a将alpha.yml复制至read.yml，然后批量修改数据库角色为yearning。（注意只有mysql的账号密码不一样），redis开一个只读账号？

如果配置文件不一致可能会导致打包失败、如@value缺少配置参数等。

![TQA0dUbLOou6.png](images/TQA0dUbLOou6.png)

## alpha0构建发布

1、后端：

![FtE9d5tokoQP.png](images/FtE9d5tokoQP.png)

2、前端：

![SoJgd7TTkoDh.png](images/SoJgd7TTkoDh.png)

![DjkgdyDlzoYT.png](images/DjkgdyDlzoYT.png)

