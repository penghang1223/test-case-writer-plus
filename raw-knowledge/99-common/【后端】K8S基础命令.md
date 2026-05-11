## 针对服务自动重启的常用运维命令/工具

### 1. 获取 Pod 状态概览

- -n us-prod-1：指定命名空间为 us-prod-1。在 Kubernetes 中，命名空间可将资源进行逻辑隔离。
- get pod：用于获取 Pod 资源的信息。
- upseller-app-75c9bc4dbf-lpzj4：明确要获取信息的 Pod 名称。
- -o wide：以详细格式输出信息，除了基本信息，还会包含如节点名称、IP 地址等额外信息。
### 2. 提取关键事件（重点关注 Recent Terminations）

- kubectl -n us-prod-1 describe pod upseller-app-75c9bc4dbf-lpzj4：描述指定命名空间下 Pod 的详细信息，其中包含了 Pod 的各种事件。
- |：管道符号，用于将前一个命令的输出作为后一个命令的输入。
- grep -A 20 "Events"：查找包含 "Events" 的行，并显示其后的 20 行内容，这样能获取到 Pod 的关键事件信息。
### 3. 获取 JVM 基础状态

- kubectl -n us-prod-1 exec upseller-app-75c9bc4dbf-lpzj4：在指定命名空间下的 Pod 中执行命令。
- --：用于分隔 kubectl exec 的参数和要在容器内执行的命令。
- jcmd 1 VM.flags：在容器内，使用 jcmd 工具向进程 ID 为 1 的 JVM 发送 VM.flags 命令，以获取 JVM 的标志信息。
- | grep -E 'MaxHeapSize|UseContainerSupport'：通过正则表达式筛选出包含 MaxHeapSize 或 UseContainerSupport 的行，这两个参数分别表示 JVM 的最大堆大小和是否使用容器支持。
### 4.查看容器退出状态码（OOMKilled 对应 137）

- kubectl get pod -n us-prod-1 upseller-app-75c9bc4dbf-lpzj4：获取指定命名空间下 Pod 的信息。
- -o jsonpath：以 JSONPath 格式输出信息。
- {.status.containerStatuses[0].lastState.terminated.exitCode}：从 Pod 的状态信息中提取第一个容器的最后终止状态的退出码。通常，退出码 137 表示容器因内存不足（OOMKilled）而被终止。
#### 正常退出状态码

- 0：代表容器正常结束运行。例如，一个简单的脚本在执行完任务后正常退出，就会返回状态码 0。
#### 常见错误退出状态码

- 1：这是一个通用的错误状态码，表明容器在执行过程中遇到了未明确分类的错误。像脚本中存在语法错误、调用的命令不存在等情况都可能导致返回此状态码。
- 126：意味着找到了命令，但无法执行。可能是因为文件没有可执行权限，比如执行一个没有设置 x 权限的脚本文件。
- 127：表示命令未找到。即容器尝试执行一个系统中不存在的命令，例如输入了拼写错误的命令名。
- 128：这是一个基础错误码，用于和其他信号码结合。当容器接收到一个信号来终止进程时，退出状态码会是 128 加上信号编号。
- 130：表示容器通过 Ctrl+C（即 SIGINT 信号，信号编号为 2）被手动终止。比如在交互模式下运行容器，用户按下 Ctrl+C 停止容器。
- 137：代表容器因内存不足（OOMKilled）而被系统强制终止。当容器使用的内存超过了其资源限制时，就会出现这种情况。
- 143：表示容器接收到 SIGTERM 信号（信号编号为 15）后正常关闭。通常在容器需要优雅关闭时，系统会发送这个信号。
### 5.死锁检测

- jcmd <PID> Thread.print：在容器内，使用 jcmd 工具向指定进程 ID 的 JVM 发送 Thread.print 命令，该命令会打印出 JVM 中所有线程的堆栈信息，有助于检测死锁情况。
### 6.GC 频率

- jstat -gcutil <PID> 1000 10：在容器内，使用 jstat 工具监控指定进程 ID 的 JVM 的垃圾回收情况。-gcutil 表示输出垃圾回收统计信息，1000 表示每隔 1000 毫秒（即 1 秒）输出一次，10 表示总共输出 10 次。
### 7.检查内核日志

- dmesg -T：在容器内，使用 dmesg 命令查看内核日志，并显示时间戳。
- | grep -E -i -B100 'killed process'：通过正则表达式查找包含 "killed process" 的行，-i 表示忽略大小写，-B100 表示显示匹配行之前的 100 行内容，有助于定位进程被终止的原因。
### 8.检查容器资源限制

- kubectl get pod -n us-prod-1 upseller-app-75c9bc4dbf-lpzj4 -o json：获取指定命名空间下 Pod 的信息，并以 JSON 格式输出。
- | jq '.spec.containers[0].resources'：使用 jq 工具从 JSON 数据中提取第一个容器的资源限制信息。
### 9.堆转储

- jmap -dump:live,format=b,file=/tmp/heapdump.hprof 1：在容器内，使用 jmap 工具对进程 ID 为 1 的 JVM 进行堆转储。-dump:live 表示只转储存活的对象，format=b 表示以二进制格式保存，file=/tmp/heapdump.hprof 表示将堆转储文件保存到 /tmp/heapdump.hprof。
### 10.查看历史事件的方法

#### 方式一：通过kubectl describe直接查看

#### 方式二：专用事件查询命令

#### 方式三：通过审计日志（需集群开启审计功能）

