1.需求链接
【【产品】Temu刊登】
https://www.tapd.cn/66310825/prong/stories/view/1166310825001050240
2.发布流程图

![WhEDdOUkpop6.png](images/WhEDdOUkpop6.png)


3.第三方接口整理
数据定时同步：
bg.local.goods.size.element.get（获取尺码表信息）
bg.local.goods.cats.get（获取产品分类）
bg.local.goods.compliance.extra.template.get（查询说明书类合规信息）
bg.local.goods.template.get（查询分类下的属性）
bg.local.goods.brand.trademark.get（通过品牌id获取商标）
bg.local.goods.tax.code.get（get税码类型）
bg.freight.template.list.query（获取运费模版）

同步产品：

bg.local.goods.list.query（获取产品列表）

bg.local.goods.sku.list.query(获取SKU列表)

bg.local.goods.detail.query （获取产品详情信息）

草稿箱及发布：

bg.local.goods.category.recommend（推荐分类）

bg.local.goods.spec.id.get（创建和获取自定义变种值）

api/galerie/v1/store_video（上传视频，上传描述视频，产品视频等）

/api/galerie/general_file（上传文件，比如证书）

bg.local.goods.image.upload （上传图片，仅图片）

bg.local.goods.add（添加产品）

bg.local.goods.list.query（获取产品列表）

bg.local.goods.sku.list.query(获取SKU列表)

bg.local.goods.detail.query （获取产品详情信息）

在线以及更新相关：

api/galerie/v1/store_video（上传视频，上传描述视频，产品视频等）

/api/galerie/general_file（上传文件，比如证书）

bg.local.goods.image.upload （上传图片，仅图片）

bg.local.goods.compliance.edit(编辑认证信息)

bg.local.goods.update(全量更新产品信息)

bg.local.goods.stock.edit(更新库存)

bg.local.goods.sale.status.set（上下架产品）

4.表相关
ER图

![FRtadQGubo8k.png](images/FRtadQGubo8k.png)


表sql
CREATE TABLE t_temu_product (
id bigint NOT NULL,
puid int DEFAULT NULL COMMENT '商户uid',
shop_id bigint DEFAULT NULL COMMENT '店铺ID',
site varchar(10) DEFAULT NULL COMMENT '站点',
item_id varchar(100) DEFAULT NULL COMMENT 'temu的产品id',
item_title varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '标题',
item_sku varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '产品sku(outSkuSn)',
category_id varchar(50) DEFAULT NULL COMMENT '分类id',
is_relation smallint DEFAULT '0' COMMENT '分类配对状态0未配对1只配对分类，2配对完成',
state varchar(20) DEFAULT NULL COMMENT '产品状态,draft:草稿箱,publishing:发布中,fail:发布失败,online:在线',
product_status varchar(50) DEFAULT NULL COMMENT '产品状态(active(在售),inactive(下架),incomplete(未完成),deleted(删除))',
platform_active_status varchar(50) DEFAULT NULL COMMENT '平台产品状态：',
has_variation smallint DEFAULT '0' COMMENT '0没有变种，1有变种',
brand_info varchar(500) DEFAULT NULL COMMENT '商标-品牌信息goodsTrademark',
main_image varchar(500) DEFAULT NULL COMMENT '主图片URL',
description_video varchar(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '描述视频',
currency varchar(20) DEFAULT NULL COMMENT '币种',
price decimal(20,2) DEFAULT NULL COMMENT '平台销售价格(retailPrice)',
max_price decimal(20,2) DEFAULT NULL COMMENT '最大销售价格',
supplier_price decimal(20,2) DEFAULT NULL COMMENT '供货价(supplier_price)用户和temu结算价格',
max_supplier_price decimal(20,2) DEFAULT NULL COMMENT '供货最大价格',
list_price decimal(20,2) DEFAULT NULL COMMENT '价格(listPrice)',
max_list_price decimal(20,2) DEFAULT NULL COMMENT '最大listPrice价格',
stock int DEFAULT NULL COMMENT '当前库存量',
product_types varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '组合产品',
package_weight double DEFAULT NULL COMMENT '重量',
weight_unit varchar(20) DEFAULT NULL COMMENT '重量单位',
package_length int DEFAULT NULL COMMENT '长',
package_width int DEFAULT NULL COMMENT '宽',
package_height int DEFAULT NULL COMMENT '高',
package_unit varchar(20) DEFAULT NULL COMMENT '包裹单位',
variation_theme_id varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '变种主题id',
variation_theme varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '变种主题',
customized_flag smallint DEFAULT '0' COMMENT '平台属性定制产品customized',
external_product_id varchar(100) DEFAULT NULL COMMENT '外部产品ID external_product_id，暂定',
platform_create_time datetime(3) DEFAULT NULL COMMENT '平台创建时间',
platform_update_time datetime(3) DEFAULT NULL COMMENT '平台更新时间',
publish_time datetime(3) DEFAULT NULL COMMENT '发布时间',
create_source smallint DEFAULT '0' COMMENT '创建的来源(0:手动,1:平台,2:采集,3:搬家,4:复制,5:导入)',
source_url varchar(2000) DEFAULT NULL COMMENT '采集过来的产品的源网址',
source_platform varchar(20) DEFAULT NULL COMMENT '来源平台，采集中心',
source_id varchar(500) DEFAULT NULL COMMENT '来源id，采集中心记录主键id，平台产品记录平台id',
stock_status smallint DEFAULT '0' COMMENT '缺货状态：0-有货，1-缺货，2-部分缺货',
min_variation_stock int DEFAULT '0' COMMENT '最小变种库存',
review_status smallint DEFAULT NULL COMMENT '审核状态：0.审核中 1.审批成功 2.审批失败',
create_id int DEFAULT NULL COMMENT '创建人id',
update_id int DEFAULT NULL COMMENT '修改人id',
move_time datetime(3) DEFAULT NULL COMMENT '搬家时间',
move_state smallint DEFAULT '0' COMMENT '搬家状态 New（0:未认领）、Used（1:已认领）',
create_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id) USING BTREE,
UNIQUE KEY udx_p_s_i (puid,shop_id,item_id),
KEY idx_p_s_s_s (puid,shop_id,state,product_status) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='temu产品表';

CREATE TABLE t_temu_product_extend (

id BIGINT NOT NULL COMMENT 't_temu_product 表的主键id',

bullet_points TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '五点描述',

description_images MEDIUMTEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '描述图片s',

img_url TEXT COMMENT '图片url，中间以|分隔',

file_url TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '文件url',

video_url TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '媒体文件url',

attributes TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '平台属性goodsProperties',

goods_gallery TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '平台属性goodsGallery',

item_tax_code TEXT COMMENT '平台属性税务itemTaxCode',

goods_service_promise TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '平台属性商户服务信息goodsServicePromise',

source_site_info TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '平台目标站点产品 IDsourceSiteInfo',

goods_origin_info TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '平台属性货物原产信息goodsOriginInfo',

err_msg TEXT COMMENT '错误信息',

size_chart TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci COMMENT '尺码表json对象',

source_img_url MEDIUMTEXT COMMENT '采集图片url，中间以|分隔',

create_time TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',

update_time TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',

PRIMARY KEY (id)

) ENGINE=INNODB DEFAULT CHARSET=utf8 COMMENT='temu产品扩展表';

CREATE TABLE t_temu_category (
id int NOT NULL AUTO_INCREMENT,
site_id varchar(10) DEFAULT NULL COMMENT '站点:BR',
category_id varchar(30) NOT NULL COMMENT '类目id',
category_type varchar(30) NOT NULL COMMENT '类目type:0 - 服装，1 - 其他',
category_parent_id varchar(30) DEFAULT NULL COMMENT '父类目id；顶级父类id为0',
category_name varchar(200) DEFAULT NULL COMMENT '类目名称',
cn_category_name varchar(500) DEFAULT NULL COMMENT '中文分类名称',
node_path varchar(1000) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL COMMENT '完整节点路径 ',
node_path_id varchar(500) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL COMMENT '完整节点路径Id ',
cn_node_path varchar(1000) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL COMMENT '中文节点路径',
level smallint DEFAULT '0' COMMENT '层级：1,2,3,4,5',
leaf_category smallint DEFAULT '0' COMMENT '是否是叶子节点,0否，1是',
del_flag smallint DEFAULT '0' COMMENT '是否删除',
create_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id),
UNIQUE KEY uk_s_n_p (site_id,node_path_id),
KEY idx_s_c (site_id,category_id),
KEY idx_n_p (site_id,node_path),
KEY idx_s_p (site_id,category_parent_id),
KEY idx_s_n (site_id,category_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='temu产品类目';

EATE TABLE t_temu_category_attribute (
id int NOT NULL AUTO_INCREMENT,
site varchar(10) DEFAULT NULL COMMENT '站点:MX / BR',
category_id varchar(30) NOT NULL COMMENT '类目id',
attribute_id varchar(30) NOT NULL COMMENT '属性id(pid)',
template_pid varchar(30) NOT NULL COMMENT 'templatePid',
ref_pid varchar(30) NOT NULL COMMENT 'refPid',
attr_name varchar(100) DEFAULT NULL COMMENT '属性名',
cn_name varchar(100) DEFAULT NULL COMMENT '中文属性名',
attribute_type varchar(100) DEFAULT NULL COMMENT '属性类型',
required_flag smallint DEFAULT '0' COMMENT '是否必填',
attribute_values mediumtext COMMENT '属性值',
reference_type varchar(30) DEFAULT NULL COMMENT 'referenceType属性值引用类型：0普通，1外部品牌库',
property_value_type varchar(100) DEFAULT NULL COMMENT 'propertyValueType:如果required=True，则属性必须被定义',
min_value varchar(30) DEFAULT NULL COMMENT 'minValue',
feature varchar(30) DEFAULT NULL COMMENT 'feature:是否分组、0-General、1-color、2-size、3-phone 型号',
value_rule varchar(30) DEFAULT NULL COMMENT 'valueRule:常用属性，输入 1-sum of value 等于 100 时的前端验证，2 - 仅允许输入字母 数字 特殊字符',
property_choose_title varchar(30) DEFAULT NULL COMMENT 'propertyChooseTitle',
show_type varchar(30) DEFAULT NULL COMMENT 'showType',
parent_template_pid varchar(30) DEFAULT NULL COMMENT 'parentTemplatePid',
main_sale varchar(30) DEFAULT NULL COMMENT '是否是主要销售属性（即属性：颜色）',
template_module_id varchar(30) DEFAULT NULL COMMENT 'templateModuleId',
parent_spec_id varchar(30) DEFAULT NULL COMMENT 'parentSpecId',
max_value varchar(30) DEFAULT NULL COMMENT 'maxValue',
choose_max_num int DEFAULT NULL COMMENT '选择项目的最大数量',
show_condition varchar(30) DEFAULT NULL COMMENT 'showCondition',
value_precision int DEFAULT NULL COMMENT '允许的最大小数精度。0 表示不允许小数',
control_type int DEFAULT NULL COMMENT '控件类型，只有 0 输入，1 可选，3 输入和可选，16 属性选择和数字输入',
value_unit_list varchar(30) DEFAULT NULL COMMENT 'valueUnitList',
sale_flag smallint DEFAULT NULL COMMENT '是否是销售属性（作为基本部分差异）',
number_input_title varchar(100) DEFAULT NULL COMMENT 'numberInputTitle',
template_property_value_parentList varchar(500) DEFAULT NULL COMMENT 'templatePropertyValueParentList ',
input_max_spec_num int DEFAULT NULL COMMENT '允许的自定义父规范的最大数量',
single_spec_value_num int DEFAULT NULL COMMENT '单个父规范下自定义规范值的上限',
user_input_parent_spec_list mediumtext COMMENT '自定义规格列表',
create_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id),
UNIQUE KEY idx_s_c_a (site,category_id,attribute_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='temu类目新接口属性';

CREATE TABLE t_temu_size_chart (
id int NOT NULL AUTO_INCREMENT COMMENT '主键id',
puid int NOT NULL COMMENT '用户id',
shop_id bigint NOT NULL COMMENT '店铺id',
cat_id bigint DEFAULT NULL COMMENT '分类id',
business_id bigint DEFAULT NULL COMMENT '模板id',
name varchar(100) DEFAULT NULL COMMENT '模板名称',
content_vo text COMMENT '内容: {"records":[{"values":{"mapKey":"string"}}],"meta":{"elementsBody":[{"name":"string","id":1024}],"elements":[{"name":"string","id":1024}],"groups":[{"name":"string","id":1024}]}}',
mapping_status int DEFAULT NULL COMMENT '状态:1-生效,2-草稿,3-失效',
creator varchar(50) DEFAULT NULL COMMENT '创建人',
supplier_id bigint DEFAULT NULL,
cat_id_list varchar(1000) DEFAULT NULL COMMENT '叶子类目 ID 列表(OMS 使用)',
create_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id),
KEY idx_puid_shop_cat_id (puid,shop_id,cat_id)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8 COMMENT='temu尺码表'

CREATE TABLE t_temu_ship_template (
id bigint NOT NULL COMMENT '主键id',
puid int NOT NULL COMMENT '用户id',
shop_id bigint NOT NULL COMMENT '店铺id',
site_id int NOT NULL DEFAULT '100' COMMENT '站点id',
freight_template_id varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '模板id',
template_name varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '模板名称',
create_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='temu运输模板表'

CREATE TABLE t_temu_brand (
id bigint NOT NULL COMMENT '主键id',
puid int NOT NULL COMMENT '用户id',
shop_id bigint NOT NULL COMMENT '店铺id',
vid varchar(30) DEFAULT NULL COMMENT '属性值id',
brand_id varchar(30) DEFAULT NULL COMMENT '品牌id',
brand_name_en varchar(100) DEFAULT NULL COMMENT '品牌英文名',
pid varchar(30) DEFAULT NULL COMMENT '基础属性值id',
reg_serial_code varchar(50) DEFAULT NULL COMMENT '注册序列号',
create_time datetime DEFAULT NULL COMMENT '创建时间',
update_time datetime DEFAULT NULL COMMENT '更新时间',
PRIMARY KEY (id),
KEY idx_p_s (puid,shop_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='temu品牌表';

CREATE TABLE t_temu_variation (
id bigint NOT NULL,
puid int DEFAULT NULL COMMENT '商户puid',
shop_id bigint DEFAULT NULL COMMENT '店铺ID',
product_id bigint DEFAULT NULL COMMENT '我们的产品ID',
variation_id varchar(100) DEFAULT NULL COMMENT '平台变种ID/skuId',
variation_sku varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '变种sku(outSkuSn)',
attr_map varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '变种属性值(key:val)',
price decimal(20,2) DEFAULT NULL COMMENT '平台销售价格(retailPrice)',
supplier_price decimal(20,2) DEFAULT NULL COMMENT '供货价(supplier_price)用户和temu结算价格',
list_price decimal(20,2) DEFAULT NULL COMMENT '价格(listPrice)',
image_url text COMMENT '图片url,多个',
stock int DEFAULT NULL COMMENT '当前库存数量',
barcode_type varchar(10) DEFAULT NULL COMMENT '条码类型:upc/ean/isbn',
barcode varchar(20) DEFAULT NULL COMMENT '条码',
package_weight double DEFAULT NULL COMMENT '重量',
weight_unit varchar(20) DEFAULT NULL COMMENT '重量单位',
package_length int DEFAULT NULL COMMENT '长',
package_width int DEFAULT NULL COMMENT '宽',
package_height int DEFAULT NULL COMMENT '高',
package_unit varchar(20) DEFAULT NULL COMMENT '包裹单位',
create_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY (id) USING BTREE,
KEY idx_p_p (puid,product_id) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='temu产品变种表';

