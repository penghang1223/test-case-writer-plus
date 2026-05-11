Walmart订单技评

需求地址：

# 数据统计规格

非货到付款订单，按照订单的付款时间统计：t_order.is_cod = 0 and t_order.order_pay_time

货到付款订单，按照平台订单的创建时间统计：t_order.is_cod = 1 and t_order.order_create_time

# 一、今日销量

前端添加Walmart平台的筛选

![KkEndPKkColE.png](images/KkEndPKkColE.png)

TABLE：t_order_data_dashboard_summary

有效订单量（valid_orders）：select count(id) from t_order where forbidden_state != 2

有效销售额（valid_sales）：select sum(order_amount) from t_order where forbidden_state != 2

# 二、销售业绩

![MTSAdAMkuoCU.png](images/MTSAdAMkuoCU.png)

TABLE: t_order_statistics_summary

总订单数量（order_count）：select count(id) from t_order

总销售额（amount）：select sum(order_amount) from t_order

已付款订单数（paid_order_count）：select count(id) from t_order

已付款销售额（paid_amount）：select sum(order_amount) from t_order

有效订单量（valid_orders）：select count(id) from t_order where forbidden_state != 2

有效销售额（valid_sales）：select sum(order_amount) from t_order where forbidden_state != 2

取消订单量（canceled_orders）：select count(id) from t_order where forbidden_state = 2

取消销售额（canceled_sales）：select sum(order_amount) from t_order where forbidden_state = 2

客户数（customers）：select count(DISTINCT buyer_id) from t_walmart_order where order_id in (t_order.order_id)

客单价（sales_per_customer）：总销售额 ÷ 客户数

# 三、客户分布

![E0PkdzA3Goxb.png](images/E0PkdzA3Goxb.png)

TABLE：t_order_customer_statistics

国家二字码（country）：select  country From t_walmart_order_shipping where order_id in (t_order.id)

州（省）名称（state）：select  stateFrom t_walmart_order_shipping where order_id in (t_order.id)

州（省）编码（state_code）：select code from t_country_state where state = t_walmart_order_shipping.state

产品销量（units_sold）：select sum(product_count) from t_order_item

总订单数量（order_count）：select count(id) from t_order

总销售额（amount）：select sum(order_amount) from t_order

已付款订单数（paid_order_count）：select count(id) from t_order

已付款销售额（paid_amount）：select sum(order_amount) from t_order

有效订单量（valid_orders）：select count(id) from t_order where forbidden_state != 2

有效销售额（valid_sales）：select sum(order_amount) from t_order where forbidden_state != 2

取消订单量（canceled_orders）：select count(id) from t_order where forbidden_state = 2

取消销售额（canceled_sales）：select sum(order_amount) from t_order where forbidden_state = 2

客户数（customers）：select count(DISTINCT buyer_id) from t_walmart_order where order_id in (t_order.order_id)

客单价（sales_per_customer）：总销售额 ÷ 客户数

# 四、产品销量

![RuDfdAmyAojF.png](images/RuDfdAmyAojF.png)

TABLE：t_product_statistics_summary

KEY：product_id + product_sku

产品ID（product_id）: t_walmart_order_item.variant_group_id

产品名称（product_name）：t_walmart_order_item.product_name

产品SKU（product_sku）:t_walmart_order_item.sku

产品图片（product_img）：t_walmart_order_item.image_url

有效订单量（valid_orders）：select count(id) from t_order where forbidden_state != 2

有效销售额（sales）：select sum(order_amount) from t_order where forbidden_state != 2

产品销量（units_sold）：select sum(product_count) from t_order_item

平均售价（average_price）：有效销售额 ÷ 产品销量

平台产品编码（platform_product_no）：t_walmart_order_item.prime_line_number

# 五、变种销量

![L015dQLNro9c.png](images/L015dQLNro9c.png)

TABLE：t_product_variation_statistics_summary

KEY：product_id + product_sku + variation_id + variation_sku

产品ID（product_id）: t_walmart_order_item.variant_group_id

产品名称（product_name）：t_walmart_order_item.product_name

产品SKU（product_sku）:t_walmart_order_item.sku

变种ID（variation_id ）：t_walmart_order_item.wpid

变种SKU（variation_sku）:t_walmart_order_item.sku

产品图片（product_img）：t_walmart_order_item.image_url

有效订单量（valid_orders）：select count(id) from t_order where forbidden_state != 2

有效销售额（sales）：select sum(order_amount) from t_order where forbidden_state != 2

产品销量（product_sales）：select sum(product_count) from t_order_item

平均售价（average_price）：有效销售额 ÷ 产品销量

平台产品编码（platform_product_no）：t_walmart_order_item.prime_line_number

注：

1、点击产品、变种调整到平台产品Listening，连接怎么取 （先不做）

2、同一个产品（variant_group_id 相同），在一天内产生了多条SKU数据（sku1,sku2），销量页面展示几条数据？

3、产品信息取值确认？

产品ID（product_id）: t_walmart_order_item.variant_group_id

产品名称（product_name）：t_walmart_order_item.product_name

产品SKU（product_sku）:t_walmart_order_item.sku

变种ID（variation_id ）：t_walmart_order_item.wpid

变种SKU（variation_sku）：t_walmart_order_item.sku

![RC65dRrQaoNF.png](images/RC65dRrQaoNF.png)

![NZHldzIuLo0U.png](images/NZHldzIuLo0U.png)

产品销量按照产品ID维度统计

变种销量按照产品ID+变种ID统计

