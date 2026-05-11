# 飞书问题:

# 后端同步逻辑整理

## 关键平台字段(下面是驼峰命名的平台返回字段)

1. status: 平台退货状态
1. sellerProofStatus: 卖家举证状态
1. negotiationStatus: 协商状态
1. sellerCompensationStatus: 卖家赔偿状态（目前代码没有使用）
## 列表状态映射逻辑：

### 1. 已完成状态（返回COMPLETED）

当平台退货状态为以下之一时，直接标记为已完成：

- CLOSED - 已关闭
- CANCELLED - 已取消
- REFUND_PAID - 已退款
- ACCEPTED - 已接受
### 2. 已处理状态（返回PROCESSED）

当协商状态为TERMINATED（已终止）时

### 3. 等待卖家回复（返回WAITING_SELLER）

以下几种情况：

- 平台退货状态为PROCESSING（处理中）
- 平台退货状态为REQUESTED（已请求）且协商状态不是PENDING_BUYER_RESPOND
- 平台退货状态为SELLER_DISPUTE（卖家争议）且卖家举证状态为PENDING
- 平台退货状态为JUDGING（裁决中）且卖家举证状态为PENDING
### 4. 等待买家回复（返回WAITING_BUYER）

平台退货状态为REQUESTED且协商状态为PENDING_BUYER_RESPOND（等待买家回应）

### 5. 等待Shopee（返回WAITING_SHOPEE）

- 平台退货状态为SELLER_DISPUTE且卖家举证状态不是PENDING
- 平台退货状态为JUDGING且卖家举证状态不是PENDING
## 平台退货退款接口

PUID=203248，退货退款ID=26012909T9K9AYK

路径：GET https://openplatform.shopee.com.br/api/v2/returns/get_return_detail?access_token=eyJhbGciOiJIUzI1NiJ9.CNWaehABGJvT46QGIAEoxLXxywYwjs6GmgM4CUAB.8VDxDcMj48UuX4oTNwt4RrC8VR5IicfOavwcKW6FQg4&shop_id=1687742875&partner_id=2002261&sign=af0a165b9445ca7d5f83a18d61794584dd05986c7ed31b73e57dbe0d2ddd61be&timestamp=1770003233&return_sn=26012909T9K9AYK 

# 前端操作判断逻辑整理

根据提供的代码，这六个变量是在 handleDetailData 函数中计算得出的，用于控制前端界面上的操作按钮显示（例如是否允许卖家上传证据、退款、议价或发起纠纷）。

以下是对这几个变量的逻辑详细分析：

### 1. hasSendMsg (是否有上传证据)

这个变量控制卖家是否可以上传争议相关的证据/图片。

- 逻辑代码：
- 条件解析（必须同时满足）：
1. isWaitingSeller (当前在“待卖家处理”列表)： 
- row.status === 'waiting_seller'。
1. 主状态必须是“仲裁中”或“卖家争议中”： 
- platformStatus 为 JUDGING (Shopee仲裁中) 或 SELLER_DISPUTE (卖家发起争议)。
1. 子状态必须是“待处理”： 
- sellerProofStatus (卖方证明状态) 为 PENDING。
- 总结： 只有当Shopee正在仲裁或卖家发起争议，且系统明确要求卖家提供证据（状态为Pending）时，该变量为 true。
---

### 2. hasRefund (是否有退款选项)

这个变量控制是否显示“仅退款”的操作入口。

- 逻辑代码：
- 条件解析（满足基础前提后，满足下列任一条件即可）：
1. latestSolution 是 REFUND：当前的最新解决方案方案是“仅退款”。
1. offerRefundEligibility 为 1：API返回的数据表明该订单具备退款资格。
1. isNeedsLogistics 为 0：标识该售后单不需要物流，通常意味着是“仅退款”类型。
- 总结： 当卖家正在处理售后申请时，如果订单本身的性质倾向于“仅退款”（不需要退货），该变量为 true。
---

### 3. hasReturnAndRefund (是否有退货退款选项)

这个变量控制是否显示“退货退款”的操作入口。

- 逻辑代码：
- 条件解析（满足基础前提后，满足下列任一条件即可）：
1. latestSolution 是 RETURN_REFUND：当前的最新解决方案是“退货并退款”。
1. offerReturnRefundEligibility 为 1：API返回的数据表明该订单具备退货退款资格。
1. isNeedsLogistics 为 1：标识该售后单需要物流，通常意味着需要买家寄回商品。
- 总结： 当卖家正在处理售后申请时，如果订单涉及实体退货流程，该变量为 true。
---

### 4. hasOffer (是否有议价)

这个变量控制卖家是否可以发起新的退款/赔偿方案（Counter Offer）。

- 逻辑代码：
- 条件解析（必须同时满足）：
1. 议价次数未超限： 
- counterLimit 为空或者小于 3（通常Shopee限制卖家只能议价有限次数，防止无限扯皮）。
1. 当前支持“退款”或“退货退款”： 
- 即前文分析的 hasRefund 或 hasReturnAndRefund 至少有一个为真。
1. 谈判状态为“待回应”： 
- negotiationStatus 必须是 PENDING_RESPOND（待卖家回应买家的提议）。
- 总结： 只有在还有议价机会（次数未满）、且当前轮到卖家回应买家时，卖家才能发起议价。
---

### 5. hasAcceptOffer (是否有接受议价)

这个变量控制卖家是否可以直接接受买家提出的方案。

- 逻辑代码：
- 条件解析：
- 只要 latestOfferAmount（最新议价金额）存在值（Truthy），即视为有可以接受的议价。
- 总结： 如果字段中有买家提出的最新金额数据，卖家就可以点击“接受”。
---

### 6. hasRaiseDispute (是否有纠纷/向Shopee申诉)

这个变量控制卖家是否可以向平台发起争议（Raise Dispute to Shopee）。

- 逻辑代码：
- 条件解析：
- 这是一个非常宽泛的条件。只要是在“待卖家处理”列表中，且状态是“已申请”或“处理中”，代码就直接将其设为 true。
- 总结： 在这个代码逻辑中，几乎只要是轮到卖家处理的活跃售后单（未完结、未进入仲裁），卖家似乎都有权发起争议介入。
---

### 逻辑总结表

[嵌入表格]

