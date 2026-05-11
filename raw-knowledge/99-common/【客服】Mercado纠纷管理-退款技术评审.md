⽂档作者：吴炳隆、杨尘立  

评审时间：2024-05-29  

参与评审：吴炳隆、杨尘立 

---

## 1. 需求概述

Mercado接口更新，当前支持用户通过接口同意全额退款和发起部分退款的申请。本次需求上线后，可以提供更全面的纠纷管理功能操作，使用户可以在UpSeller执行纠纷管理全部操作。

注意事项：

由于本次需求涉及到用户金钱，交互会更注重慎重，同时加入操作日志。

#### 1.2 需求⽂档

https://www.tapd.cn/66310825/prong/stories/view/1166310825001042928

#### 1.3 影响范围

mercado 纠纷管理-退款、用户操作日志退款操作。

## 2. 技术⽅案

#### 2.1 涉及技术和服务

技术：Java、Springboot

服务：app、mercado-api-sdk

#### 2.2 架构图/流程图/思维导图等

![CzdCdHcwBonq.png](images/CzdCdHcwBonq.png)

#### 2.3 数据库ER图

无

#### 2.4 数据库表设计

#### 2.5 性能评估

预估对线上负载和性能的影响?无

#### 2.6 灰度⽅案

无

## 3. 接⼝设计

#### 3.1 主项⽬接⼝

#### 3.2 内部服务接⼝

#### 3.3 第三⽅接⼝

1.查询Mercado部分退款支持比例和金额：
(get)https://api.mercadolibre.com/post-purchase/v1/claims/$CLAIM_ID/partial-refund/available-offers
2.发起部分退款提案：
(post)https://api.mercadolibre.com/post-purchase/v1/claims/$CLAIM_ID/expected-resolutions/partial-refund
3.同意退全款：
(post)https://api.mercadolibre.com/post-purchase/v1/claims/$CLAIM_ID/expected-resolutions/refund

## 4. 数据处理

#### 4.1 初始化数据

无

#### 4.2 历史数据

#### 4.3 定时任务

## 5. 开发周期

#### 5.1 ⼈⼒和排期   

| 职位 | 负责⼈ | 时间 | 产品 | 殷瑞; |  | 后端 | 吴炳隆 |  | 前端 | 杨尘立 |  | 测试 | 温保权 |  | 上线 | 温保权 |  |
职位

负责⼈

时间

产品

殷瑞;

后端

吴炳隆

前端

杨尘立

测试

温保权

上线

温保权

## 6. 上线⽅案

#### 6.1 新增/修改数据库表

#### 6.2 权限配置

⽆

#### 6.3 上线服务和顺序

⽆

#### 6.4 定时任务

无

#### 6.5 执⾏脚本

无

## 7. 待办清单

无

