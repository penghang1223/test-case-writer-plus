已迁移到 https://doc.weixin.qq.com/doc/w3_AEsAUAYJAMkyFS081BwQt60UzWFtR?scode=ABMAQQcHAAYwgWgnbNAEsAUAYJAMk

## 接入前期准备工作

了解 SonarQube 是什么？如何使用？

赛狐-王强 Sonarqube 最佳实践分享：https://dianxiaomi.yunxuetang.cn/search/#/gs/composite?keyword=Sonarqube

## 接入过程

如何接入到项目？

运维 - 杨泽茂 对接文档：（需要申请阅读权限）https://r116suvv9vi.feishu.cn/wiki/T9GVwcb3iiVeMikPteTcCnWJnwc

赛狐使用分享

https://doc.weixin.qq.com/doc/w3_AdYA5waJAGsmJlRIfpHRdaX1rK7MO?scode=ABMAQQcHAAYu322WC1AMgA5wb9ANA

### 1. 打开 SonarQube后台

#### 1.1 使用 gitLab 代码仓库账号登陆 (**同时指引开发组员登录该系统，关系到后续扫描发现的问题能否分配到对应的开发负责人**)

#### 1.2 申请导入权限（找运维（杨泽茂）申请，申请权限后需要及时导入项目，换浏览器，或者关闭页面后权限会失效（问题未知），所以导入项目需要配置公开）

![EaTTd2FR0okA.png](images/EaTTd2FR0okA.png)

### 2. 首次导入项目，需要创建项目令牌（签名令牌，需要及时保存，用于导入项目）

#### 2.1 访问Gitlab仓库生成令牌：https://git.meiyunji.net/-/user_settings/personal_access_tokens

![CIivdMUffoXu.png](images/CIivdMUffoXu.png)

![TXr8dzzbvoyr.png](images/TXr8dzzbvoyr.png)

### 3. 导入项目

下图文以运维项目alarm为例

#### 3.1 选择导入项目

![XX7WdkHSqo4i.png](images/XX7WdkHSqo4i.png)

#### 3.2 确认默认配置

![QhtgdDXp5ou4.png](images/QhtgdDXp5ou4.png)

#### 3.3 检测配置

![Wv4YdmTV8og9.png](images/Wv4YdmTV8og9.png)

#### 3.4 选择导入项目

![Oh0YdUofYo4I.png](images/Oh0YdUofYo4I.png)

#### 3.5 创建检测令牌

![WPVkdcduuopT.png](images/WPVkdcduuopT.png)

令牌：sqp_f7b2c20b5797373ad8d1856072d5910622f6b7ba

![KYQzdw7oLoPy.png](images/KYQzdw7oLoPy.png)

记录值：用于创建 .gitlab-ci.yml 文件配置

### 4. 项目 根据当前最新分支，新建develop 分支（用于检测）

示例：git工具创建，也可以开发工具创建

![QNNSdFHJIoXx.png](images/QNNSdFHJIoXx.png)

### 5. 在develop分支下新建.gitlab-ci.yml文件（如果文件已经存在，增量编辑）

### 6. 设置合并代码到develop分支自动扫描

注意：

1、合并代码有可能存在有冲突情况，需要到develop分支手动解决冲突

2、一定不能把devlop分支合并到当前开发分支，有可能会把其它人员未测试或者未能上线代码合并过来

![GH58dEsymo8k.png](images/GH58dEsymo8k.png)

代码合并后会自动创建扫描任务

![UxW2drLFBoaU.png](images/UxW2drLFBoaU.png)

![VIOcdITXHoM7.png](images/VIOcdITXHoM7.png)

后续每次提交或者合并代码到该分支都会自动触发检测任务

### 7. 检测成功后

![MA5Bd8TzPo8y.png](images/MA5Bd8TzPo8y.png)

### 8. 检测失败

8.1）一直等待中

![HHZFd5YyVoLF.png](images/HHZFd5YyVoLF.png)

原因： tags 配置冲突

![MIhpdclkuolV.png](images/MIhpdclkuolV.png)

解决： 找运维帮忙调整

## 使用问题

### 1. 可优化问题

![BCAddznr6o6U.png](images/BCAddznr6o6U.png)

### 2. 推荐解决方式

![AvXsd7xmYoV9.png](images/AvXsd7xmYoV9.png)

### 3. 问题未分配

![J6vidrDlWoL9.png](images/J6vidrDlWoL9.png)

### 4. 不需要处理问题，标记误报

![K2tbdk4WVows.png](images/K2tbdk4WVows.png)

![DffPdCfgKoaI.png](images/DffPdCfgKoaI.png)

### 5. 查看检测结果

![Rn8tdgFr1osW.png](images/Rn8tdgFr1osW.png)

## 本地开发 插件检测

vscode / idea 都有插件

### VSCode 示例

vscode配置sonarLisnt插件

1、插件市场搜索sonarLisnt并安装，安装完菜单栏会多一个插件图标（如图）

![K2YodDUB3oaN.png](images/K2YodDUB3oaN.png)

2、添加配置

![Xhl8dTpPBoUt.png](images/Xhl8dTpPBoUt.png)

打开链接会跳转到连接页面（如图），点击允许连接，vscode中token和name会被回填（如图）

![JXB6dCO91ojQ.png](images/JXB6dCO91ojQ.png)

![QJ5udESPUoAy.png](images/QJ5udESPUoAy.png)

点击save connection按钮 ，旁边会提示success，并且connected mode菜单栏会多出sonarQube选项（如图）

![W45wd39TMo5b.png](images/W45wd39TMo5b.png)

然后绑定我们的项目（如图）

![JryBdC2b4oIM.png](images/JryBdC2b4oIM.png)

绑定成功（如图）

![CQqwdXNyloH7.png](images/CQqwdXNyloH7.png)

3、使用

![KajKdIas2oAp.png](images/KajKdIas2oAp.png)

![BOLMdDUczoDY.png](images/BOLMdDUczoDY.png)

4、检测时间较长，需慢慢等待

### idea 示例

#### 安装

![YhbCdD4eIo5F.png](images/YhbCdD4eIo5F.png)

#### 提交检测

![ZxTrdrX7foBo.png](images/ZxTrdrX7foBo.png)

#### 处理问题1

![ZagLd89nEoFM.png](images/ZagLd89nEoFM.png)

#### 处理问题2

![YS5edpdECouM.png](images/YS5edpdECouM.png)

#### 问题类型种类

问题1（注释，TODO）

![WElEd0NLOoNy.png](images/WElEd0NLOoNy.png)

问题2（重复导入）

![LmOgdpDzlo96.png](images/LmOgdpDzlo96.png)

问题3（方法业务复杂）

![MAFZdW1Syo6Q.png](images/MAFZdW1Syo6Q.png)

