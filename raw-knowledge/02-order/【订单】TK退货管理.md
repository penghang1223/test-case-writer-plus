一、需求背景

- 
二、技术方案

2-1 修改/api/order-return/sync同步接口--新增tk退款&退货信息同步逻辑

         sdk：/return_refund/202309/returns/search接口（已存在）

         新增表t_tiktok_returns保存tk退款&退货信息、表t_tiktok_returns_line_items保存退货&退款产品信息

![A6KzdSBo1o6x.png](images/A6KzdSBo1o6x.png)

![Qnyzdy95Wo6H.png](images/Qnyzdy95Wo6H.png)

![LWundQBsjo92.png](images/LWundQBsjo92.png)

![GjWcd69X4oGQ.png](images/GjWcd69X4oGQ.png)

2-2 新增tk退货&退款查询接口：/api/tiktok/returns/list -- t_tiktok_returns

2-3 新增tk退货&退款分状态查询接口：/api/tiktok/returns/state-count -- t_tiktok_returns
         All、 Awaiting your action、 Awaiting Tiktok Shop/customer action、 Appealed/dispute、 Resolved

2-4 新增tk退货&退款操作接口：/api/tiktok/returns/action

         Approve:sdk:/return_refund/202309/returns/{return_id}/approve（已存在）

         reject:sdk:/return_refund/202309/returns/{return_id}/reject（已存在）

![FA42dQ75eo66.png](images/FA42dQ75eo66.png)

2-5 新增tk图片证明上传接口：/api/tiktok/returns/upload-return-file --- 参考shopee退货退款接口写法

          sdk:/product/202309/images/upload（已存在）

2-6  改造标记已完成接口:/api/order-return/mark-complete 新增标记已签收逻辑

         【注意】标记已签收的退货订单，不能因为下次同步的物流状态再改变

         【注意】标记已完成的退货订单，不能修改任何信息

2-7 退货枚举值待确认，实时取卖家拒绝原因list。

          sdk:/return_refund/202309/reject_reasons（已存在）

2-8  退货追踪查询接口(原退货&退款查询接口)：/api/order-return/page--- 复用，无需修改，前端适配

