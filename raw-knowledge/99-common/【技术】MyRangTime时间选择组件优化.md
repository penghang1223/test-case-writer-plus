## 背景：

由于MyRangTime时间选择组件不限制开始时间小于结束时间，并且只要开始时间等于结束时间就显示一整天，

所以会导致一个问题：

如果现在选择的时间是 周一 3:00AM - 3:00AM 

1、组件内包括页面列表都会显示一整天，而后端实际生效的时间是 周一 3:00AM - 23:59:59PM , 周二时间在这个设置内不会生效，生效时间不是一整天，显示错误，导致用户理解错误，

![CHdCdHzTRooU.png](images/CHdCdHzTRooU.png)

![RfTSdKK74o8p.png](images/RfTSdKK74o8p.png)

## 调整：

1、限制开始时间必须小于结束时间

2、对于一整天的显示进行调整，直接显示选择的时间段

【客服】增加两个翻译：

列表

![Kfu9dY1i5oee.png](images/Kfu9dY1i5oee.png)

选择时间

![QXkHdL7gmox9.png](images/QXkHdL7gmox9.png)

## 组件涉及范围

1、【订单】订单设置-自动安排

2、【客服】消息管理 -自动回复

3、【客服】问答管理 -自动回复

