## 一、创建 hotfix 主分支

1、线上有问题，被定义为紧急问题，需要紧急修改上线
2、打开 app.upseller.com 控制台查看 id="app" 标签上的（data-tag="x.x.x"），获取当前tag号

![HDpHdD5ABo5t.png](images/HDpHdD5ABo5t.png)


3、创建hotfix主分支
打开1：https://cd-pipeline.meiyunji.net/
进入2：https://cd-pipeline.meiyunji.net/view/upseller/job/upseller-web-branch/build?delay=0sec


创建3：

![RTPkdMXl8oyS.png](images/RTPkdMXl8oyS.png)

## 二、修复线上紧急问题

4、创建子分支修复问题

5、修复问题测试完成，申请合并到主hotfix分支 3、以主hotfix分支, 前端在本地触发tag, 将tag号给到测试发车上线

## 三、合并 hotfix 主分支到 release

6、测试发车测试上线发完上线通告后，技术需要在正常发车前把 3、创建的 hotfix 主分支申请合并到 release

7、申请合并前注意：需要把 version.js const version = '1.1.714.1' 和 package.json 版本的后一位删除掉，保持合 release 的版本一致，再申请合并

![W5CtdlELQoJL.png](images/W5CtdlELQoJL.png)

8、测试正常发车，hotfix 流程走完

说明：

后一位：代表 hotfix 打的 tag 版本（1.1.714.1 四位）,正常release发车版本（1.1.714 三位）

