# 一、 需求背景

为前端后续系统代码管理，需要进行公共组件抽离，本需求只针对Modal弹窗组件进行抽离，不影响业务逻辑

# 二、 需求范围

- 公共Modal组件抽离
# 三、 功能详细说明

1.代码层将MyModal组件抽离到up-ui目录，原MyModal文件保留

2.增加对新MyModalV2组件的单测和组件交互文档说明

# 四、测试范围

1.通用设置，开票范围-设置弹窗（基础效果验证）

![JVqpdJJBGoyk.png](images/JVqpdJJBGoyk.png)

2.手工订单-导入sku-弹窗（验证左侧插槽效果-按钮）

![WPgSdx8kmoBD.png](images/WPgSdx8kmoBD.png)

3.商品列表-商品分类-添加分类弹窗（验证右侧插槽-按钮）

![LyzKdRByyolj.png](images/LyzKdRByyolj.png)

