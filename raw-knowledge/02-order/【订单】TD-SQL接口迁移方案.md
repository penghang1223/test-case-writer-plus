# 【订单】TD-SQL接口迁移方案

需求链接：

### 一、项目概述

1. 背景与目标
     - 业务背景：我们目前有很多多个表的查询语句，单列查询的语句。这些mysql查询比较耗时严重。如：订单首页需要反复查询多个表，以及部分列统计业务。

     - 目标：

             1. 将后台列表查询迁移到查询td-sql只读引擎。

![UPYsduKXOow6.png](images/UPYsduKXOow6.png)

### 二、需求分析

选择该技术作为异构有如下核心原因：

1. td-sql对mysql语法基本兼容，迁移和学习成本低。
1. td-sql内部支持对mysql表的数据同步，时延极低。无需再次实现迁移。
     1. https://cloud.tencent.com/document/product/571/58688 

1. 基于列式存储所以对列聚合计算以及单列查询性能非常好。
1. 多表聚合性能好，主要体现在如下方面：
     - 并行计算

     - CPU命令集优化，采用**SIMD** 指令能批量计算，排序。

     - Runtime Filter 核心思想是先找出区分度最高的表，在join区分度低的表。降低查询数据。 https://cloud.tencent.com/document/product/1003/109598 

参考：https://cloud.tencent.com/document/product/1003/109578 

### 三、技术方案

![FzaAdf8uboSK.png](images/FzaAdf8uboSK.png)

方案1和方案2对比：

| 属性/方案 | 方案1 | 方案2 | 价格 | 高 | 低 | 可维护性 | 高 | 低 | 对点读支持 | 支持 | 不支持(但是可以在代码层面自己做处理) | 故障影响 | 影响1节点 | 影响所有 | 前期场景较少，可方案2。后续接入频繁后，在切换到方案1，只需要配置分库规则，数据同步即可。 |  |  |
属性/方案

方案1

方案2

价格

高

低

可维护性

高

低

对点读支持

支持

不支持(但是可以在代码层面自己做处理)

故障影响

影响1节点

影响所有

前期场景较少，可方案2。后续接入频繁后，在切换到方案1，只需要配置分库规则，数据同步即可。

库表合并能力

https://cloud.tencent.com/document/product/1003/122411 

### 四、数据模型与接口设计

### 五、部署与运维方案

td-sql：8C32G * 1

mysql：8C16G * 8

### 六、风险评估与应对

1. 技术风险
     1. 走只读引擎的时候force index 失效

     2. 添加了索引后会变成小写。

### 七、性能测试

#### bigseller使用

bigseller是因为有很多查询条件，不好针对每个条件低频查询建立索引，所以考虑td-sql。

他们针对无法优化的sql使用td-sql进行测试，性能是有提升，进行过压测，压测效果不理想。所以决定迁移部分用户，部分场景。可以理解为如下2场景。

总结他们的优化措施如下：

1：代码层面优化，先查询id在通过id查询数据。

2：应用层，只针对部分用户路由到td-sql，不是全网的用户。测试测试2套逻辑。

3：针对大数据量查询场景优化。

4：分库分表

配置如下：

mysql ：4C8G

td-sql：16C64G

#### 极风使用

针对耗时sql进行了优化，如count(*)，group by等。主页没有迁移td-sql。使用的是分库分表。

#### 场景

1. 根据PUID查询
1. 测试SQL 
1. 主页sql，puid20。 最好的是持平。
1. select       id     , puid, shop_id, order_number, order_id, extended_id, order_index, order_amount,     order_amount_usd, order_unit, platform, buyer_name, buyer_account, buyer_country,     buyer_detail, buyer_select_provider, order_state, order_state_platform, order_create_time,     order_pay_time, order_timeout_time, forbidden_state, provider_name, provider_id,     auth_id,shipment_id, tracking_number, forward_order_id, has_delivery, delivery_type, arrange_status,     invoice_status, invoice_time, invoice_issuing_time, upload_invoice_time, invoice_key,     invoice_uuid, to_ship_time, arranging_time, tracking_time, process_time, label_status,     label_created, label_time, label_print_time, is_print_label, is_print_pick_list,     pick_list_print_time, to_pickup_time, shipped_time, voided_time, is_voided, is_invoice,     is_our_invoice, is_cod, is_our_ship, is_deal, deal_time, has_platform_comment, has_platform_msg,     comment_content, msg_content, comment_content_time, has_order_comment, fulfill_by_platform,     pickup_time, has_cache, pre_order, pre_days, product_type, product_sku, error_msg, create_time, update_time   from upseller_90.t_order_84_85 where puid = 20  and is_voided = 0   order by order_create_time     DESC  LIMIT 50 ;
1. 20测试结果
1. 已发货单测试
1. 时间限定：mysql 400ms td-sql 580ms
1. 订单号查询：：mysql 4ms td-sql 273ms
1. 其他 mysql  25ms ，td-sql 700ms
1. 2484 测试结果（三方仓也可以）
1. 已发货单测试
1. 时间限定：mysql 5s td-sql 1.3s
1. 订单号查询：mysql 5ms td-sql 800ms~1.2s
1. 揽收直接查询：mysql  25ms  td-sql 700ms
1. 无PUID查询
1. 测试SQL
1. select   *  from t_order_readonly where order_id =#{param}  order by create_time limit 1
1. 测试结果
1. td-sql  70s
1. mysql 
1. 模糊查询
1. 测试SQL
1. select       id     , puid, shop_id, order_number, order_id, extended_id, order_index, order_amount,     order_amount_usd, order_unit, platform, buyer_name, buyer_account, buyer_country,     buyer_detail, buyer_select_provider, order_state, order_state_platform, order_create_time,     order_pay_time, order_timeout_time, forbidden_state, provider_name, provider_id,     auth_id,shipment_id, tracking_number, forward_order_id, has_delivery, delivery_type, arrange_status,     invoice_status, invoice_time, invoice_issuing_time, upload_invoice_time, invoice_key,     invoice_uuid, to_ship_time, arranging_time, tracking_time, process_time, label_status,     label_created, label_time, label_print_time, is_print_label, is_print_pick_list,     pick_list_print_time, to_pickup_time, shipped_time, voided_time, is_voided, is_invoice,     is_our_invoice, is_cod, is_our_ship, is_deal, deal_time, has_platform_comment, has_platform_msg,     comment_content, msg_content, comment_content_time, has_order_comment, fulfill_by_platform,     pickup_time, has_cache, pre_order, pre_days, product_type, product_sku, error_msg, create_time, update_time   from upseller_90.t_order_84_85 where puid = 20  and is_voided = 0 and tracking_number like CONCAT('%',#{searchValue},'%')  order by order_create_time     DESC  LIMIT 50 ;
1. 20 测试结果
1. 已发货
1. sku开头匹配 ：mysql 78ms  td-sql 388ms
1. 收件人包含：mysql 1s   td-sql 200ms
1. 其他场景：
1. sku包含：mysql 39ms td-sql350ms
1. 2484 测试结果
1. 已发货
1. sku完全匹配 ：mysql  500ms  td-sql 3s
1. sku开头匹配 ：mysql 100ms  td-sql 3s
1. 收件人包含：mysql 14s   td-sql 800ms
1. 其他场景：
1. sku包含：mysql 366ms td-sql14s
1. 复杂报表查询
1. 测试SQL
1. select order_state,count(1) from  upseller_90.t_order_84_85  where puid = 20 group by order_state;
select shop_id,count(1) from  upseller_90.t_order_84_85  where puid = 20 group by shop_id;
select   *  from upseller_90.t_order_84_85 where 
id IN (
  SELECT id FROM ( select   id  from upseller_90.t_order_84_85 where order_id =2000009747286569  order by create_time limit 1 ) AS temp 
);

select order_state,count(1) from upseller_b0.t_order_1e_1f  where puid = 2484 group by order_state;
select shop_id,count(1) from   upseller_b0.t_order_1e_1f  where puid = 2484 group by shop_id;

select   *  from  upseller_b0.t_order_1e_1f where 
id IN (
  SELECT id FROM ( select   id  from  upseller_b0.t_order_1e_1f where order_id =580942944234604457  order by create_time limit 1 ) AS temp 
);
1. 测试结果
1. 20测试结果
1. td-sql: 0.05s 
1. mysql: 0.04s 
1. 2484
1. td-sql: 0.12s
1. mysql: 0.59s
我们目前进行了如下场景测试，效果都不好。

1. 交给td-sql分库分表查询。
1. 上层使用sharding-jdbc分库分表查询。
1. 不通过puid查询。
1. 通过puid查询
1. 统计单列数据
1. 查询订单数据
1. mysql耗时top语句查询
#### 总结

1：小数据量，没有puid，mysql能直接命中索引的查询性能不如mysql。

2：对于普通查询：在大数据量情况下（如已发货这个场景），td-sql查询快。（除了puid和订单号等联合索引直接命中数据的情况）

3：对于模糊查询：在大数据量情况下，前缀包含不如mysql，中间包含td-sql超过mysql5倍。

4：对于统计：大数据量情况下，td-sql超过mysql约4倍。

### 八、上线

