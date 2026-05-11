1、参考下面的教程，从官网下载GIT并安装

https://download.csdn.net/blog/column/12622702/131104523

2、使用邮箱生成公钥

查看是否已经生成了公钥

ls -al ~/.ssh

![B3ggd4LG6ooP.png](images/B3ggd4LG6ooP.png)

若没有，使用邮箱生成公钥、私钥

ssh-keygen -t rsa -b 4096 -C "你的邮箱@dianxiaomi.com"，输入后，点击根据提示敲三次回车

![Rl8HdwQ87owE.png](images/Rl8HdwQ87owE.png)

获取公钥

cat ~/.ssh/id_rsa.pub

![KPmMdQHdgofB.png](images/KPmMdQHdgofB.png)

3、在GitLab上添加公钥

![LKuQd4SXYoJu.png](images/LKuQd4SXYoJu.png)

![LAoXdqfp0oL2.png](images/LAoXdqfp0oL2.png)

