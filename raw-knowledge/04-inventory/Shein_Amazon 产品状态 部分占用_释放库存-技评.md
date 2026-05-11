现状:

Shein： 未占用前，取消的产品需要占库存，否则缺货.

![OJmCdzTfJoCE.png](images/OJmCdzTfJoCE.png)

![Uybud7FXZoYz.png](images/Uybud7FXZoYz.png)

改动点: 订单占用时，取消的订单产品 不用占库存。

占用后取消: 
   a.订单产品部分取消,如A*2, 取消一个。 订单产品会新增一条，同时变更之前的订单产品数量为1，A*1,A*1 is_cancel,配对关系只有之前的配对，少了新增的A*1 is_cancel的配对关系，同时库存仍占用2个。


![NmqPdlGkpo75.png](images/NmqPdlGkpo75.png)

改动点: 订单同步时，取消的订单产品新增一条配对记录，复制之前的，但不占库存，并且原有的库存占用要释放b部分取消的数量。 （新增 A*1 is_cancel的订单产品配对关系，释放取下的产品数量（调部分释放接口releaseStockForOrderItemPartialStock））  

b.订单产品有a*2,b*2,a全部取消了，配对不变，库存仍占用2个。

改动点: 订单同步时，将a*2 库存释放即可。（releaseStockByOrderStock）  

Shein : shein_order_item 2条，  orderItem分组。

amazon： A*2,  amazon_order_item 1条,order_item
              A*1 ,A*0  , amazon_order_item 2条。删掉之前的，新增新增的，

Amazon：

{
    "payload": {
        "OrderItems": [
            {
                "TaxCollection": {
                    "Model": "MarketplaceFacilitator",
                    "ResponsibleParty": "Amazon Services, Inc."
                },
                "ProductInfo": {
                    "NumberOfItems": "1"
                },
                "BuyerInfo": {

                },
                "ItemTax": {
                    "CurrencyCode": "USD",
                    "Amount": "1.53"
                },
                "QuantityShipped": 1,
                "ItemPrice": {
                    "CurrencyCode": "USD",
                    "Amount": "25.49"
                },
                "ASIN": "B096VYVWW3",
                "SellerSKU": "sjj7034-DCK-GS-2106-4g-8\"-Gold-FBA",
                "Title": "ADDGRACE Gold Shelf Brackets 4 Pcs Heavy Duty Wall Mounted with Lip Shelving Supports for DIY Floating Shelf 8 inch,brand",
                "IsGift": "false",
                "IsTransparency": false,
                "QuantityOrdered": 1,
                "PromotionDiscountTax": {
                    "CurrencyCode": "USD",
                    "Amount": "0.00"
                },
                "PromotionDiscount": {
                    "CurrencyCode": "USD",
                    "Amount": "0.00"
                },
                "OrderItemId": "150787064239561"
            },
            {
                "ProductInfo": {
                    "NumberOfItems": "1"
                },
                "IsGift": "false",
                "BuyerInfo": {

                },
                "QuantityShipped": 0,
                "IsTransparency": false,
                "QuantityOrdered": 0,
                "ASIN": "B096VYVWW3",
                "SellerSKU": "sjj7034-DCK-GS-2106-4g-8\"-Gold-FBA",
                "Title": "ADDGRACE Gold Shelf Brackets 4 Pcs Heavy Duty Wall Mounted with Lip Shelving Supports for DIY Floating Shelf 8 inch,brand",
                "OrderItemId": "150564512179561"
            }
        ],
        "AmazonOrderId": "112-9217324-4999465"
    }
}

描述：amazon订单产品 如果最开始有A*2，orderItemId是A1, 后面取消一个，订单产品会返回两条，一个是A*1,一个是A*0, orderItemId都会变。

问题：  订单orderItem表会新增，配对关系 要维护，但是因为orderItem变了，之前占的库存假如A*2,库存占用是和orderItem 的ID关联，要释放之前旧的orderItem,新增新的orderItem

影响操作: 未占用前/占用  的 【同步】，【手动占用】，【还原】，【更改配对关系】，【更改仓库】，关闭库存设置，订单已取消，订单状态改变， 搁置，移入历史，删除店铺

测试点： 包裹类型，库存部分释放，新增配对关系

