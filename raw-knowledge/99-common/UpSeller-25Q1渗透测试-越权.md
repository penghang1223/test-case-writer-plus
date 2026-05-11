# 产品模块越权：

相关接口：

Amazon平台

/api/amazon/product/add     创建/编辑/更新/发布接口    垂直越权

/api/amazon/product/one-delete   单个删除

/api/amazon/product/batch-publish   批量发布

/api/amazon/product/batch-update-price   批量修改价格

/api/amazon/product/batch-update-stock   批量修改库存

/api/amazon/product/batch-delete   批量删除

/api/amazon/product/save-batch-edit  批量编辑

/api/amazon/product/online-edit-price  单个修改价格

/api/amazon/product/online-edit-stock  单个修改库存  

/api/amazon/product/check-price   在线批量修改价格

/api/amazon/product/batch-online-stock   在线批量编辑库存

Kwai平台

/api/kwai/product/add       创建/编辑/更新/发布接口    垂直越权

/api/kwai/product/batch-publish    批量发布

/api/kwai/product/batch-update-price     草稿批量编辑价格

/api/kwai/product/batch-update-stock      草稿批量编辑库存

/api/kwai/product/batch-size      草稿批量编辑尺寸

/api/kwai/product/batch-delete    批量删除

/api/kwai/product/one-delete    单个删除

/api/kwai/product/check-single-price    单个编辑价格

/api/kwai/product/online-edit-stock     单个编辑库存

/api/kwai/product/one-update-unlist    上下架

/api/kwai/product/copy    复制新产品

/api/kwai/product/check-price    在线批量编辑价格

/api/kwai/product/batch-online-stock   在线批量编辑库存

/api/kwai/product/batch-size    在线批量尺寸

Tiktok平台

/api/tiktok/product/add     创建/编辑/更新/发布接口    垂直越权

/api/tiktok/product/batch-size     批量修改尺寸       垂直越权

/api/tiktok/product/batch-certifications    批量合规信息    垂直越权

/api/tiktok/product/batch-update-price   批量编辑价格    垂直越权

/api/tiktok/product/batch-update-stock    批量编辑库存   垂直越权

/api/tiktok/product/one-delete    批量删除             垂直越权

/api/tiktok/product/batch-publish    批量发布          垂直越权

/api/tiktok/product/one-update-unlist   上下架         垂直越权

/api/tiktok/product/check-single-price  单个修改价格  垂直越权

/api/tiktok/product/online-edit-stock   单个修改库存   垂直越权

/api/tiktok/product/check-price   在线批量价格        垂直越权

/api/tiktok/product/batch-online-stock  在线批量编辑库存         垂直越权

/api/tiktok/product/batch-size     在线批量尺寸       垂直越权

/api/tiktok/product/batch-delete   在线批量删除      垂直越权

/api/tiktok/product/copy     复制为新产品             垂直越权

复现示例1：

例如：/api/tiktok/product/add

1. 设置子账号无任何tiktok店铺权限
![doxcngwaKzFr.png](images/doxcngwaKzFr.png)

1. 录制主账号创建产品接口，替换为子账号cookie多次调用，创建成功没有做拦截处理。
![doxcnjsuzlU8.png](images/doxcnjsuzlU8.png)

![doxcnm8YGm2n.png](images/doxcnm8YGm2n.png)

示例2：/api/tiktok/product/batch-update-price

1. 设置子账号无任何tiktok店铺权限：
![doxcn1ibCmAE.png](images/doxcn1ibCmAE.png)

1. 录制主账号修改价格接口，修改价格为4443 替换为子账号cookie调用，价格还是被修改了
![doxcnY3YqcHD.png](images/doxcnY3YqcHD.png)

![doxcnMWMbpfF.png](images/doxcnMWMbpfF.png)

![doxcnK5Bus5S.png](images/doxcnK5Bus5S.png)

# 订单发票越权：

## 2.1 相关接口

订单

创建手工订单

/api/physical/add                               创建手工订单                                  垂直越权

开票

/api/invoice/account/tax/check-exist-tax        单个/批量开票&应急

/api/order/upload-invoice-xml                   手动上传发票

开票失败

/api/order/validate-xml                         验证NF-E XML                                 垂直越权

上传失败

/api/order/batch-upload-invoice                 单个/批量上传发票                              垂直越权

/api/print-invoice                              批量打印发票-danfe/简易danfe/简易danfe面单

/api/invoice/batch-order-canceled-invoice       单个/批量取消发票                              垂直越权

近期发票

/api/invoice/account/invoice-account            近期发票列表                                   垂直越权

/api/invoice/state-count                        左侧状态栏状态计数                              垂直越权

/api/invoice/issue-state-count                  tab状态计数                                   垂直越权

/api/invoice/taxes-invoice                      发票金额统计                                   垂直越权

/api/order/detail                               重开发票数据获取                                垂直越权

/api/invoice/reissued                           重开                                          垂直越权

/api/invoice/batch-return-invoice-cfop          查询订单对应税种cfop                            垂直越权

/api/invoice/batch-return-invoice               单个/批量开退票                                 垂直越权

/api/invoice/canceled-invoice                   单个取消发票                                   垂直越权

/api/invoice/batch-canceled-invoice             批量取消                                      垂直越权

/api/invoice/cce-log                            开具CC-e历史记录                               垂直越权

/api/invoice/batch-invoice-issue-cce            单个/批量开具cc-e                              垂直越权

/api/invoice/invoice-download-geturl            单个导出xml                                   垂直越权

/api/invoice/detail                             单个打印PDF                                   垂直越权

/api/print-invoice                              批量打印发票-danfe/简易danfe/简易danfe面单

/api/invoice/invoice-export                     导出xml/Excel 勾选/按日期                      垂直越权

 历史发票

/api/invoice-history/index                      获取历史订单列表                                垂直越权

/api/invoice-history/issue-state-count          获取tab状态计数                                垂直越权

/api/invoice-history/state-count                左侧状态栏状态计数                              垂直越权

/api/invoice-history/taxes-invoice              历史发票发票金额统计                            垂直越权

/api/invoice-history/batch-return-invoice       批量开退票                                    垂直越权

/api/invoice-history/batch-return-invoice-cfop  获取多个开退票CFOP                             垂直越权

/api/invoice-history/cce-log                    开具CC-e历史记录                               垂直越权

/api/invoice-history/cfop-icms                  获取开票cfop                                  垂直越权

/api/print-invoice                              批量打印PDF                                   垂直越权

/api/invoice-history/detail                     单个打印PDF                                   垂直越权

/api/invoice-history/invoice-export             导出xml/Excel                                垂直越权

/api/invoice-history/taxes-invoice              发票税额总计                                  垂直越权

## 2.2示例相关：

### 创建手工订单

![doxcnpfpsQq1.png](images/doxcnpfpsQq1.png)

![doxcnRTMLirc.png](images/doxcnRTMLirc.png)

1. 开票接口
![doxcnx4gBlOX.png](images/doxcnx4gBlOX.png)

1. 验证xml
![doxcn4sqI9qg.png](images/doxcn4sqI9qg.png)

4.上传发票

![doxcnEVRSHu8.png](images/doxcnEVRSHu8.png)

![doxcnImk4zFw.png](images/doxcnImk4zFw.png)

5.取消发票

![doxcnuaxdXQj.png](images/doxcnuaxdXQj.png)

![doxcnbzJx1ic.png](images/doxcnbzJx1ic.png)

### 二、近期发票

1.左侧状态栏计数

![doxcn3ZN1Z9i.png](images/doxcn3ZN1Z9i.png)

2.访问近期发票列表

![doxcnLsT0JuZ.png](images/doxcnLsT0JuZ.png)

3.子账号访问tab页计数

![doxcntLdDfnd.png](images/doxcntLdDfnd.png)

4.发票金额

![doxcnmPwPFi4.png](images/doxcnmPwPFi4.png)

5.重开发票数据获取

![doxcnsLwHl2c.png](images/doxcnsLwHl2c.png)

6.查询cfop

![doxcnSM2uXyv.png](images/doxcnSM2uXyv.png)

7.子账号开退票

![doxcntndFvyU.png](images/doxcntndFvyU.png)

8.开具cc-e

![doxcnIMBKRU8.png](images/doxcnIMBKRU8.png)

9.子账号单个导出xml

![doxcnWUg0UNT.png](images/doxcnWUg0UNT.png)

10.单个打印PDF

![doxcnCCBMV8R.png](images/doxcnCCBMV8R.png)

### 历史发票

1.导出xml

![doxcnQUjqYH3.png](images/doxcnQUjqYH3.png)

2.访问历史发票列表数据

![doxcn8djdyD0.png](images/doxcn8djdyD0.png)

3.获取cfop

![doxcnHimB7pE.png](images/doxcnHimB7pE.png)

4.历史订单开退票

![doxcnsxHenzu.png](images/doxcnsxHenzu.png)

5.查询cce历史记录

![doxcnpDnEd0R.png](images/doxcnpDnEd0R.png)

---

# 库存模块越权：

## 3.1 相关接口：

| 添加/编辑仓库 | /api/warehouse/save-update | 垂直越权：子账号没有模块权限，仍可以通过接口进行添加仓库 | 删除仓库 | /api/warehouse-sku/del | 垂直越权：子账号没有模块权限，仍可以通过接口删除仓库 | 编辑库存清单SKU | /api/warehouse-sku/update-onhand-price | 垂直越权：子账号没有模块权限，仍可以通过接口编辑仓库信息 | 设置低库存 | /api/warehouse-sku-low-stock/set-low-stock | 垂直越权：子账号没有模块权限，仍可以通过接口设置低库存 | 更换货架位 | /api/warehouse-sku/update-shelf | 垂直越权：子账号没有模块权限，仍可以通过接口更换货架位 | 库存配置 | /api/warehouse-sku-low-stock/global-set-low-stock | 垂直越权：子账号没有模块权限，仍可以通过接口进行库存配置 |
添加/编辑仓库

/api/warehouse/save-update

垂直越权：子账号没有模块权限，仍可以通过接口进行添加仓库

删除仓库

/api/warehouse-sku/del

垂直越权：子账号没有模块权限，仍可以通过接口删除仓库

编辑库存清单SKU

/api/warehouse-sku/update-onhand-price

垂直越权：子账号没有模块权限，仍可以通过接口编辑仓库信息

设置低库存

/api/warehouse-sku-low-stock/set-low-stock

垂直越权：子账号没有模块权限，仍可以通过接口设置低库存

更换货架位

/api/warehouse-sku/update-shelf

垂直越权：子账号没有模块权限，仍可以通过接口更换货架位

库存配置

/api/warehouse-sku-low-stock/global-set-low-stock

垂直越权：子账号没有模块权限，仍可以通过接口进行库存配置

## 3.2 相关示例：

添加仓库：

1. 设置-权限设置-子账号，设置子账号无库存模块权限
![doxcnz0Boiwh.png](images/doxcnz0Boiwh.png)

![doxcnwYEgNiD.png](images/doxcnwYEgNiD.png)

1. 录制主账号创建仓库接口
![doxcnQTZPefl.png](images/doxcnQTZPefl.png)

1. 替换为子账号cookie进行调用，没有做权限拦截处理，创建仓库成功
![doxcnqsu0Gyx.png](images/doxcnqsu0Gyx.png)

![doxcniqXvd5n.png](images/doxcniqXvd5n.png)

![doxcnk2jqGca.png](images/doxcnk2jqGca.png)

删除仓库：

1. 设置-权限设置-子账号，设置子账号无库存模块权限
![doxcnFtQhxsD.png](images/doxcnFtQhxsD.png)

1. 录制主账号删除仓库接口，替换为子账号cookie进行调用，没有做权限拦截处理，删除仓库成功
![doxcn0bmbDim.png](images/doxcn0bmbDim.png)

![doxcnqJ88Zh0.png](images/doxcnqJ88Zh0.png)

库存清单编辑SKU：

1. 设置子账号无库存模块权限，录制主账号编辑库存清单sku接口，替换为子账号cookie进行调用，没有做权限拦截处理，编辑成功
![doxcn60pL4DQ.png](images/doxcn60pL4DQ.png)

设置低库存：

1. 设置子账号无库存模块权限，录制主账号设置低库存接口，替换为子账号cookie进行调用，没有做权限拦截处理，设置成功
![doxcnCDCIEQG.png](images/doxcnCDCIEQG.png)

## 

## 

## 

