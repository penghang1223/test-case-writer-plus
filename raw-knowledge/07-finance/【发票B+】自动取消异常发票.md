# 一、 需求背景

订单由于出现， 退票，取消等原因。 导致用户的发票，没有意义需要取消或者开具退票。 针对这些场景的发票， 用户想自动化取消这些发票。 

# 二、 需求范围

- 发票设置中， 增加自动取消开关（取消、退票）
- 自动取消逻辑
# 三、 功能详细说明

## 3.1 自动取消开关

![IXySdNtzpoeD.png](images/IXySdNtzpoeD.png)

![E7FzdV8IIolc.png](images/E7FzdV8IIolc.png)

说明：

| 自动取消异常发票 | 在自动发票的 自动开票下增加自动取消异常发票功能按钮 |  | 开关 | 1、开关文案：Auto Cancel Abnormal Invoices2、右侧回显 VIP2标签3、下方回显解释文案：When enabled, it will automatically perform a daily scheduled task to cancel abnormal invoices 交互：初始为关闭状态， 点击时， 调权益接口是 >=VIP2。 通过时， 打开成功 ， toast提示成功。 权益未通过时， 弹出该弹窗。开启成功后， 下方回显 复选框 点击关闭动作时， toast提示结果 |  | 复选框 | 仅在 自动取消开启状态时展示，默认不勾选点击勾选框时， 校验权益。二次确认弹窗。 动作为 开启 和失败 有对应不同的二次弹窗文案。 确认后， 调后端接口， 进行更改。 |  |
自动取消异常发票

在自动发票的 自动开票下增加自动取消异常发票功能按钮

开关

1、开关文案：Auto Cancel Abnormal Invoices

2、右侧回显 VIP2标签

3、下方回显解释文案：When enabled, it will automatically perform a daily scheduled task to cancel abnormal invoices 

交互：

初始为关闭状态， 点击时， 调权益接口是 >=VIP2。 通过时， 打开成功 ， toast提示成功。 权益未通过时， 弹出该弹窗。

开启成功后， 下方回显 复选框 

点击关闭动作时， toast提示结果

![WoqedRlTFoB7.png](images/WoqedRlTFoB7.png)

复选框

仅在 自动取消开启状态时展示，默认不勾选

点击勾选框时， 校验权益。二次确认弹窗。 动作为 开启 和失败 有对应不同的二次弹窗文案。 确认后， 调后端接口， 进行更改。  

![My6LdX7SaoUr.png](images/My6LdX7SaoUr.png)

![E6ygdzgWFoeC.png](images/E6ygdzgWFoeC.png)

## 3.2 取消任务执行逻辑

[画板/思维导图]

执行频率， 自动取消 一天俩次。 自动退票 一天一次

退票CFOP取值逻辑： 取 原发票 第一件商品使用税种 对应场景的 CFOP，没有时， 拦截无CFOP，打入 失败状态。  

## 3.3 列表增加  处理中， 处理失败， 已处理， 增加 自动处理的标签。 

![DnFldteSJoi8.png](images/DnFldteSJoi8.png)

说明： 自动处理的任务， 在operation result中， 增加自动标签

## 3.4 权益

![AqCudGEFXoYD.png](images/AqCudGEFXoYD.png)

| 异常发票自动取消 | VIP最低等级：进阶版 |  | 套餐权益新增 | 在自动开票下方增加（套餐页， 官网套餐页） |  | 过期 | 过期后， 自动任务执行失败黄条解释原因， 并引导升级 |  |
异常发票自动取消

VIP最低等级：进阶版

套餐权益新增

在自动开票下方增加（套餐页， 官网套餐页）

![Kw1ldVAFVoQ6.png](images/Kw1ldVAFVoQ6.png)

过期

过期后， 自动任务执行失败黄条解释原因， 并引导升级

![QvY7dRX3yoZi.png](images/QvY7dRX3yoZi.png)

## 3.5 异常发票页面增加 筛选， 增加 

![I9WCdVj1GoS9.png](images/I9WCdVj1GoS9.png)

| 筛选排序更改 | 平台店铺理由时间筛选检索 | 增加时间筛选： | 全状态存在选项： | 列表增加字段 | 开票时间： 原发票的开票时间和 创建时间 合并。 全状态添加 | 增加排序 | 排序项： Created time\processed time 和 issued time。 默认为created time倒序 | 自动取消 跳转入口 | 点击 跳转， 自动开票设置页， |
筛选排序更改

平台

店铺

理由

时间筛选

检索

增加时间筛选：

全状态存在

选项： 

待处理时， 选项为： 发票开票时间， 和 创建时间

其他状态时：  发票开票时间， 和 处理时间

列表增加字段

开票时间： 原发票的开票时间

和 创建时间 合并。 全状态添加

增加排序

排序项： Created time\processed time 和 issued time。 默认为created time倒序

自动取消 跳转入口

点击 跳转， 自动开票设置页，

![CsJddrp1BoEs.png](images/CsJddrp1BoEs.png)

## 3.6 操作日志

[嵌入表格]

---

