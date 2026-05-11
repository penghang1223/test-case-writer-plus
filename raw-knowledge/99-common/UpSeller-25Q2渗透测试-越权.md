# 产品模块越权：

相关接口：

Nuvemshop/Tiendanube平台

/api/nuvemshop/product/add  创建/发布接口   垂直越权

/api/nuvemshop/product/edit 编辑

/api/nuvemshop/product/sync-id 单个同步

/api/nuvemshop/product/sync 勾选/全部同步

/api/nuvemshop/product/one-delete   单个/批量删除

/api/nuvemshop/product/batch-publish   批量发布

/api/nuvemshop/product/batch-online-price   批量编辑价格

/api/nuvemshop/product/batch-online-promotion-price 批量编辑促销价格

/api/nuvemshop/product/batch-online-cost-price 批量编辑成本价

/api/nuvemshop/product/batch-online-stock   批量编辑库存

/api/nuvemshop/product/copy 复制为“新产品”

/api/nuvemshop/product/one-update-unlist 上下架

/api/nuvemshop/product/online-edit-price  单个修改价格/促销价/成本价

/api/nuvemshop/product/online-edit-stock 单个修改库存

复现示例1：/api/nuvemshop/product/add

1. 设置子账号无任何nuvemshop/Tiendanube店铺权限
![doxcn9WOPOkG.png](images/doxcn9WOPOkG.png)

1. 录制主账号创建产品接口，替换为子账号cookie多次调用，创建成功未做拦截处理。
![doxcntehuTEV.png](images/doxcntehuTEV.png)

![doxcnIN5ow45.png](images/doxcnIN5ow45.png)

复现示例2：/api/nuvemshop/product/online-edit-price

1. 设置子账号无产品模块权限或子账号无任何nuvemshop/Tiendanube店铺权限：
![doxcnuCfpSCL.png](images/doxcnuCfpSCL.png)

![doxcnkeGKnle.png](images/doxcnkeGKnle.png)

1. 录制主账号单个修改价格接口，原价格为111122，替换为子账号cookie调用，修改价格为123456，价格还是被修改成功
![doxcnt2mFaD3.png](images/doxcnt2mFaD3.png)

![doxcnkWOxFmg.png](images/doxcnkWOxFmg.png)

# 库存模块越权：

## 2.1 相关接口：

/api/warehouse/default  设置默认仓库

/api/sku-shelf-space/by-self-ids 货架位打印标签获取信息

/api/self-label-template/list 货架位模板列表

/api/self-label-template/save-update 货架位打印标签

/api/tpl-warehouse-sku/get-stock-list 同步三方仓库存

/api/tpl-warehouse-sku/sync-stock 同步三方仓库存更新

/api/inventory-count/index 库存盘点列表

/api/inventory-count/save 库存盘点单保存，更新库存

/api/inventory-count/detail 库存盘点详情

/api/inventory-push-record/index 库存同步列表

/api/inventory-push-record/batch-retry 库存同步失败，同步库存到店铺

/api/inventory-push-record/detail 库存同步记录

/api/inventory-push-record/warehouse-sku-record 库存同步记录-库存流水

以上接口均为垂直越权：子账号没有模块权限，仍可以通过接口进行操作

## 2.2 相关示例：

设置默认仓库：

1. 设置-权限设置-子账号，设置子账号无库存模块权限
![doxcnHWcWVmu.png](images/doxcnHWcWVmu.png)

1. 录制主账号设置默认仓库
![doxcniHKGSz8.png](images/doxcniHKGSz8.png)

1. 重放器替换为子账号cookie进行调用，没有做权限拦截处理，设置默认仓库成功
![doxcnuccVnvL.png](images/doxcnuccVnvL.png)

## 

## 

