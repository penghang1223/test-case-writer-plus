### 一. 需求背景

由于shopee产品代码处于早期开发, 存在以下问题:

1. 代码逻辑混乱, 逻辑关联性强(导致开发容易出错, 开发难度变大)
1. 页面加载慢, 卡顿(用户体验差)
以上两点促使shopee代码优化, 从代码互相解耦, 页面在家优化两部分出发

### 二. 现状

1. 性能分析
![JBA3dUzL5oiL.png](images/JBA3dUzL5oiL.png)

1. 页面结构
![RMwndGRAho2c.png](images/RMwndGRAho2c.png)

1. 组件大小
![MSC7dScrxojb.png](images/MSC7dScrxojb.png)

1. 代码结构
![YnRJdThm0oLQ.png](images/YnRJdThm0oLQ.png)

### 三. 现状分析

1. 通过性能分析我们可以看到, 整个加载过程分为三部分
1. 系统资源加载, (改动影响范围较广, 方案复杂, 时间有限)
1. 用户信息请求, (登录, 权限, 平台等信息是系统必须信息, 优化需要配合后端, 暂无简单有效方案)
1. 当前页面数据请求, 这部分可以看到持续时间长, 只跟当前页面资源加载有关
1. 页面结构主要分为上图所说的几部分, 可以看到中间的table是占比最大, 节点最多的
1. 从代码来看, 整个组件达到了2400多行, 对于一个vue组件来说, 是非常庞大的, 必定会引起诸多问题, 比如逻辑多且混杂, 解耦困难, 改动影响范围大, eslint保存格式化卡顿, 加载当前页面缓慢等
1. 从代码结构来看, 从页面切割来说, 完全是可以将上图的几个模块切割开来, 封装成单独的组件, 将众多模块写再一个vue组件内, 解耦困难.
### 四. 优化思路

经过上面的前提介绍, 优化大体的方向也比较简单了, 由于时间有限, 关于代码执行效率等等一些可以优化的小点, 并不作为此次优化目标, 毕竟多且杂, 优化起来也麻烦, 目前有的思路有一下几点:

1. 代码优化
1. 拆分ListIndex组件为 ListSideMenu、ListHeader、ListTableHeader、ListTable等等组件
1. 解决拆分组件带来的, 原本直接在ListIndex内部的事件流及数据交互问题, 存放公共状态
1. 页面附加功能众多, 非渲染需要, 单独模块管理, 处理好事件流
1. 性能优化
1. 优先首屏渲染, 从页面结构来说, ListTable节点多, 请求慢, 相对来说对于渲染方面影响是最大的, 懒加载.
1. 优化资源加载, 可以看到性能分析, 第三阶段的资源加载是最慢的, 也是目前可以优化的点, 那这些资源是谁触发的加载, 如果我只想首屏渲染除ListTable意外的其它组件(结构简单, 关联小), 这样就会提升首屏渲染的速度, 还有, 这些所有加载的资源都是为首屏渲染所用吗? 其实仔细分析并不是.
1. 组件级加载及渲染加速, 熟悉vue的同学知道, 当组件合理拆分的更细, 渲染性能越好.
1. 功能组件懒加载, 目前将功能组件写在父组件内, 功能组件的资源加载, 组件挂载等等会影响整个页面的加载和渲染
### 五. 实现

1.组件拆分

![OVjtdtqXso3d.png](images/OVjtdtqXso3d.png)

![KmRLd8cheoj5.png](images/KmRLd8cheoj5.png)

1. 公共状态存放, 第一反应使用vuex, 但是列表各组件之间的状态关联较小, 使用vuex过于笨重, 这里使用轻量级的Vue.observable创建响应式数据, 并存放于js文件闭包中, 模拟一个小型vuex, 需要时导入使用
![LXU5dGPrSoNo.png](images/LXU5dGPrSoNo.png)

![CFafdLLjyo2c.png](images/CFafdLLjyo2c.png)

1. 组件通讯, 事件流
![NkTyd7dw1okw.png](images/NkTyd7dw1okw.png)

![WhTGdkFP4oQe.png](images/WhTGdkFP4oQe.png)

1. 非首屏资源懒加载(8m左右)
![EIDLdHza2oC6.png](images/EIDLdHza2oC6.png)

