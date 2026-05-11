### 申请堡垒机权限：

审批-基础设施权限申请-访问权限清单【https://jump-ops.meiyunji.net】-申请对应资源组【test环境为test-k8s-dev】-填写申请理由【如查看日志】

测试环境：10.200.0.16 都在这个IP的pod里。

### 访问日志文件目录：

cd /data/logs/upseller-testx 进入到具体的测试环境日志目录

### 找到当前运行的日志文件：

sudo su root

 kubectl get pods -n us-test-1|grep test6

![Bl7IdBnZYoLI.png](images/Bl7IdBnZYoLI.png)

### 语句：

不允许用tail，只能用less、vi。访问对应文件后，/命令，输入日志内容，回车进行搜索

