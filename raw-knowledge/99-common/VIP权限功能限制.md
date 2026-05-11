  story 【订单】订单VIP权限整理 产品已验收 殷瑞;     s 【订单】订单VIP权限整理     2025-07-04 - 2025-07-22 产品已验收        P0  

# 背景

商业化落地后，对大层面得VIP已经有限制，但每个功能要求VIP限制颗粒度是不一样得，所以需要进行VIP+功能限制结合

# 业务场景

## 场景一：

功能级别限制提示：比如功能-子按钮，打印面单-高速插件

![VMYVdOJgEo0T.png](images/VMYVdOJgEo0T.png)

## 场景二：

页面级别限制提示：整个功能层面卡控

![TFWxdjMwooYu.png](images/TFWxdjMwooYu.png)

# 方案+代码设计

## 数据设计：前后端数据交互基于权益key【BenefitKey】

### 前端维护得BenefitKey

![C1TKdp131o0W.png](images/C1TKdp131o0W.png)

权限key表格

![B97xdeaVnoxo.png](images/B97xdeaVnoxo.png)

### 后端返回得全量VIP BenefitKey

接口数据结构和文件（看附件）

前端代码维护在vxVipBenefitKeyList，可以获取该数据获取全量权限key

![X6C1dcbFFopl.png](images/X6C1dcbFFopl.png)

### BenefitKey绑定得提示数据

![MSE4dp8Acoum.png](images/MSE4dp8Acoum.png)

## 场景拦截提示触发设计

### 拦截场景1：http接口拦截

适用业务场景：由接口的兜底拦截，比如保存按钮

重要方法：dealVipLimitRedirect函数统一的判断权限key跳到对应的提示场景

![GzNudHAtKoKG.png](images/GzNudHAtKoKG.png)

### 拦截场景2：页面交互拦截

适用业务场景：页面交互的前置拦截

情况一：将页面路由和benefitKey关联配置在VIP_PAGE_LIMIT_MENU，即完成页面拦截

![BxWfdfgFwouF.png](images/BxWfdfgFwouF.png)

情况二：某些页面级拦截里面触发的是弹窗，并非借助路由，需要借助手动调用checkVipFuncLimit包裹

重要方法：checkVipFuncLimit主要用来判断功能权限是否通过，通过执行原来回调，不通过走dealVipLimitRedirect跳到对应的拦截提示场景

![K0VqdbRZtoFK.png](images/K0VqdbRZtoFK.png)

## 后续其他业务如何接入

步骤1：接口兜底拦截-接口层面让后端进行接口拦截返回code=300005,res.msg=benefitKey即可

步骤2：页面交互拦截-涉及路由，配置配置VIP_PAGE_LIMIT_MENU即可；不涉及路由的，可以采用checkVipFuncLimit方法进行嵌套点击回调，带参对应得Benefitkey即可

