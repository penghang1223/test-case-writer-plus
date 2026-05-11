| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | xxx |  |  | 默认版本1.0，评审或开发过程中有修改，增加修改记录 | 2025-06-02 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

xxx 

默认版本1.0，评审或开发过程中有修改，增加修改记录

2025-06-02

# 一、项目背景

## 背景介绍

平台方上线订单类型【直播福袋】：指卖家直播间抽奖活动，中奖者即免费获得奖品；

单价为0，订单金额为0，需按样品订单开票，限制CFOP 5910,6910

![XKHjdymRYoEQ.png](images/XKHjdymRYoEQ.png)

![PRXOd7oMOoDj.png](images/PRXOd7oMOoDj.png)

# 二、项目概述

## 功能概述

1、同步订单：区分【直播福袋】类型订单，加标识及订单筛选项；

2、开票：开票逻辑 与 样品订单保持一致

接口文档：

# 三、需求描述

1、同步订单，order_type = ZERO_LOTTERY，即订单列表展示标识【Live Giveaway】；order_type= SELLER_FUND_FREE_SAMPLE，即【Sample Order】。

![JpU9dJhKYo7e.png](images/JpU9dJhKYo7e.png)

2、高级筛选：下拉多选【全部，样品单，直播福袋】

![CZoPd92JDoqv.png](images/CZoPd92JDoqv.png)

3、开票逻辑：和样品单保持一致，需求参考如下：

- 税种规则取值优先级，和样品一样；
- 开票单价取值在线产品，取不到按订单产品价格0开票；和样品一样
- 税务信息保存（NCM等），和样品一样
【【发票】样品发票规则 - 4.22 上线】

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001053539

【【订单】样品订单税种选择优化】

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001058250

