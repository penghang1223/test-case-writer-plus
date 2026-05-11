前提：业务的基础镜像使用非slim镜像，否则进入pod里面无jstack，jmap这些命令，如pod里没这些命令联系运维修改基础镜像
这里以UpSeller的upseller-app服务为例：
1、通过命令查看pod详细信息
kubectl -n us-prod-1 get pod -o wide

![QYStdjtQQoub.png](images/QYStdjtQQoub.png)


2、根据pod NAME进入到pod里面 (如有多个pod，按需进入指定的pod即可)
kubectl -n us-prod-1 exec -it upseller-app-85d9cb766c-bf5sg -- bash

![WD1AdzFQIoQl.png](images/WD1AdzFQIoQl.png)


3、查看java进程的pid
ps -ef |grep java

![QMEMd7MwqolL.png](images/QMEMd7MwqolL.png)


4、接下来pod里面和服务器上执行命令一样,如导出jstack信息执行如下命令：
注：执行jstack 或jmap命令最好进入到/logs目录，因为/logs目录有映射到节点服务器的宿主机目录，这样后面下载导出的jstack文件或heap.hprof文件到本机比较方便，当然你在别的目录执行了后面再拷贝到Pod的/logs目录也是可以的。
jstack pid > xxx.log
又或者下载内存信息：
jmap -dump:format=b,file=heap.hprof pid

![NXbgd0Pe3o14.png](images/NXbgd0Pe3o14.png)

![X4B3digi0otM.png](images/X4B3digi0otM.png)

退出pod (pod里面执行exit命令)

![XmjidpD46o2s.png](images/XmjidpD46o2s.png)



5、下载内存文件到宿主机或者Windows本机 (这里以内存文件为例，其它文件同理)
拷贝内存文件至/logs目录：mv heap.hprof /logs

![NLymdCfL5o2g.png](images/NLymdCfL5o2g.png)

还记得图一的NODE ip 吗？（把鼠标放到node节点上面可看到其ip地址，或直接在上方搜索ip地址）对，没错，根据node节点的IP登录到指定的节点服务器，进入/data/logs目录；在此目录可查看到刚才的heap.hprof文件

![TKapdycFfouC.png](images/TKapdycFfouC.png)


下载内存文件至Windows：
下载前对文件进行压缩：
zip heap.hprof.zip heap.hprof

由于内存文件比较大，并且服务器在巴西，无法直接下载，需要通过代理进行下载

在/data/script/目录下有个 download_heap_file.sh文件

![UWwvdxb05ocf.png](images/UWwvdxb05ocf.png)

执行sh download_heap_file.sh，会将文件下载到公网路径下，通过下载链接直接下载

![FvAwdz0liovM.png](images/FvAwdz0liovM.png)

