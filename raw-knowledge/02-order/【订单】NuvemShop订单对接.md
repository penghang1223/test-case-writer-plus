## NuvemShop 涉及 API 接口汇总:

前缀:https://api.nuvemshop.com.br/2025-03/{store_id}

API文档链接： https://tiendanube.github.io/api-documentation/resources/order 

[嵌入表格]

## 表结构

## 订单同步:

a.先调订单列表接口:    传参如图：

![WsYKdtN5SoDz.png](images/WsYKdtN5SoDz.png)

### 订单状态对应

[嵌入表格]

### 待分配逻辑:

1、Nuvemshop 订单是线下物流，判断是否开启库存扣减，若未开启，再判断是否授权三方仓物流/三方物流：

若已授权，订单先同步到【待分配物流】，按分配规则执行，若命中，按3.1订单状态对应流转；若未命中，仍在【待分配物流】列表；

若未授权，流转到【待发货】

2、若开启库存扣减，走配对与占用逻辑，与目前逻辑保持一致；占用库存成功后，判断是否授权三方仓物流/三方物流：

若已授权，订单先同步到【待分配物流】，按分配规则执行，若命中，按3.1订单状态对应流转；若未命中，仍在【待分配物流】列表；

若未授权，流转到【待发货】

## 安排发货

![QHXJdPJKFoKR.png](images/QHXJdPJKFoKR.png)

## 获取运单号

![TdqtddsTko5J.png](images/TdqtddsTko5J.png)

## 创建面单

![Daxgd04t7oio.png](images/Daxgd04t7oio.png)

## 单号上传

![RJFgd2pAQolP.png](images/RJFgd2pAQolP.png)

