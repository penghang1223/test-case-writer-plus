1.需求链接
【【产品-S】Nuvemshop 产品刊登对接】
https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001050244
2.发布流程图

![Qk9ddsZudox8.png](images/Qk9ddsZudox8.png)


3.更新产品流程图

![PET3dtvjtoWT.png](images/PET3dtvjtoWT.png)


3.第三方接口整理
定时同步数据：
分类同步
GET /categories
仓库
GET /locations

同步产品：
获取产品
GET /products

发布产品：
发布产品
POST /products
上传图片
POST /products/{product_id}/images

更新产品：
更新产品
PUT /products
上传图片
POST /products/{product_id}/images
删除图片
DELETE /products/{product_id}/images/{id}
上传变种
POST /products/{product_id}/variants
更新变种
PUT /products/{product_id}/variants/{id}

4.表相关
ER图
表sql

CREATE TABLE t_nuvemshop_product (
id bigint NOT NULL COMMENT 'id',
puid int DEFAULT NULL COMMENT 'puid',
shop_id bigint DEFAULT NULL COMMENT '店铺id',
site_id varchar(10) DEFAULT NULL COMMENT '站点',
item_id varchar(50) DEFAULT NULL COMMENT '平台id',
state enum('draft','publishing','fail','online') DEFAULT NULL COMMENT '产品状态',
product_status enum('active','inactive','deleted') DEFAULT NULL COMMENT '在线产品状态',
category_id varchar(50) DEFAULT NULL COMMENT '分类id',
title varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '标题',
description text CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '描述',
seo_title varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT 'SEO 标题',
seo_description text CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT 'SEO 描述',
brand varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '品牌',
tags varchar(100) DEFAULT NULL COMMENT '标签',
canonical_url varchar(200) DEFAULT NULL COMMENT '产品链接',
main_image varchar(300) DEFAULT NULL COMMENT '产品主图',
images varchar(500) DEFAULT NULL COMMENT '图片集合',
variationTheme varchar(100) DEFAULT NULL COMMENT '产品主题',
has_variation smallint DEFAULT '0' COMMENT '0没有变种，1有变种',
currency varchar(10) DEFAULT NULL COMMENT '币种',
price double DEFAULT NULL COMMENT '原价',
max_price double DEFAULT NULL COMMENT '最大价格',
sale_price double DEFAULT NULL COMMENT '销售价',
max_sale_price double DEFAULT NULL COMMENT '最大销售价',
cost_price double DEFAULT NULL COMMENT '成本价',
max_cost_price double DEFAULT NULL COMMENT '最大成本价',
quantity int DEFAULT NULL COMMENT '库存',
min_variation_stock int DEFAULT NULL COMMENT '最小变种库存',
stock_status smallint DEFAULT NULL COMMENT '缺货状态：0-有货，1-缺货，2-部分缺货',
free_shipping int DEFAULT NULL COMMENT '是否支持免费配送',
err_msg varchar(3000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '报错信息',
source_url varchar(2000) DEFAULT NULL COMMENT '采集过来的产品的源网址',
create_source int DEFAULT NULL COMMENT '创建的来源(0:手动,1:平台,2:采集,3:搬家,4:复制,5:导入)',
source_img_url mediumtext COMMENT '采集图片url，中间以|分隔',
source_platform varchar(20) DEFAULT NULL COMMENT '来源平台，采集中心',
source_id varchar(500) DEFAULT NULL COMMENT '来源id，采集中心记录主键id，平台产品记录平台id',
create_name varchar(50) DEFAULT NULL COMMENT '创建人名称',
create_id int DEFAULT NULL COMMENT '创建人ID',
update_name varchar(50) DEFAULT NULL COMMENT '修改人名称',
update_id int DEFAULT NULL COMMENT '修改人ID',
move_state smallint DEFAULT '0' COMMENT '搬家状态0未搬，1已搬',
move_time datetime(3) DEFAULT NULL COMMENT '搬家时间',
publish_time datetime(3) DEFAULT NULL COMMENT '发布时间',
platform_create_time datetime(3) DEFAULT NULL COMMENT '平台创建时间',
platform_update_time datetime(3) DEFAULT NULL COMMENT '平台更新时间',
create_time datetime(3) DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time datetime(3) DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id),
UNIQUE KEY uk_p_i_s (puid,item_id,shop_id) COMMENT 'puid+平台产品id+店铺id唯一索引',
KEY idx_p_s_s_p (puid,shop_id,state,product_status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 comment 'nuvemshop产品表'

CREATE TABLE t_nuvemshop_variation (
id bigint NOT NULL COMMENT 'id',
puid int DEFAULT NULL COMMENT 'puid',
shop_id bigint DEFAULT NULL COMMENT '店铺id',
product_id bigint DEFAULT NULL COMMENT '产品id',
status smallint(1) DEFAULT NULL COMMENT '产品状态',
variant_id varchar(30) DEFAULT NULL COMMENT '变种id',
sku varchar(30) DEFAULT NULL COMMENT 'sku',
image_id varchar(30) DEFAULT NULL COMMENT '图片id',
position int DEFAULT NULL COMMENT '变种顺序',
price double DEFAULT NULL COMMENT '原价',
sale_price double DEFAULT NULL COMMENT '销售价',
cost_price double DEFAULT NULL COMMENT '成本价',
stock_management smallint(1) DEFAULT NULL COMMENT '是否为无限库存0否1是',
stock int DEFAULT NULL COMMENT '库存',
height double DEFAULT NULL COMMENT '高',
width double DEFAULT NULL COMMENT '宽',
length double DEFAULT NULL COMMENT '长',
weight double DEFAULT NULL COMMENT '重量',
variation_attr varchar(1000) DEFAULT NULL COMMENT '变种信息',
barcode varchar(50) DEFAULT NULL COMMENT '条码',
mpn varchar(50) DEFAULT NULL COMMENT 'mpn',
age_group varchar(50) DEFAULT NULL COMMENT '年龄组',
gender varchar(50) DEFAULT NULL COMMENT '性别',
visible smallint(1) DEFAULT NULL COMMENT '是否可见',
inventory_levels varchar(500) DEFAULT NULL COMMENT '仓库信息',
create_time datetime(3) DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time datetime(3) DEFAULT CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id),
KEY idx_p_p (puid, product_id),
KEY idx_p_p_v (puid, product_id, variant_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 comment 'nuvemshop变种表';

CREATE TABLE t_nuvemshop_category (
id bigint NOT NULL COMMENT '主键ID',
parent bigint DEFAULT '0' COMMENT '父级分类ID',
subcategories json DEFAULT NULL COMMENT '子分类列表(JSON数组)',
google_shopping_category varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT 'Google Shopping分类',
visibility varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '可见状态(visible/hidden)',
visibility_updated_at datetime(3) DEFAULT NULL COMMENT '可见状态更新时间',
name varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '分类名称(多语言JSON，如{"pt":"名称"})',
handle varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '分类句柄(多语言JSON，如{"pt":"url-slug"})',
description varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '分类描述(多语言JSON)',
seo_title varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT 'SEO标题(多语言JSON)',
seo_description varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT 'SEO描述(多语言JSON)',
created_at datetime(3) DEFAULT NULL COMMENT '创建时间',
updated_at datetime(3) DEFAULT NULL COMMENT '更新时间',
PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='nuvemshop产品分类表'
CREATE TABLE t_nuvemshop_location (
id bigint NOT NULL,
location_id varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL COMMENT '仓库ID',
store_id varchar(500) DEFAULT NULL COMMENT '店铺ID',
name varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '仓库名字',
priority int DEFAULT NULL COMMENT '优先级',
default_flag tinyint(1) DEFAULT '0' COMMENT '是否默认仓库0-非默认 1默认',
address varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '仓库地址',
tags varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '仓库标签',
create_time datetime(3) DEFAULT NULL COMMENT '创建时间',
update_time datetime(3) DEFAULT NULL COMMENT '修改时间',
PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='nuvemshop仓库地址'

