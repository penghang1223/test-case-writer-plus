1.需求链接
【【产品-B+】Magalu产品发布/更新等接口更新】
https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001057850
2.发布产品流程图

![KUhKd84W1ocI.png](images/KUhKd84W1ocI.png)


3.更新产品流程图

![ZLb2deRFlo1H.png](images/ZLb2deRFlo1H.png)


4.影响点整理
1，单个同步，整店同步
2，发布，更新
3，采集认领，复制，搬家
4，产品上下架
5，单个编辑库存，价格，
6，批量编辑价格，库存
7，批量编辑包裹尺寸，批量编辑条码，
8，在线产品导出
5.表相关
表sql
ALTER TABLE t_magalu_product
ADD COLUMN condition VARCHAR(10) NULL COMMENT '产品状况' AFTER warranty_time,
ADD COLUMN datasheet TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL COMMENT '规格' AFTER attributes,
ADD COLUMN videos VARCHAR(1000) NULL COMMENT '视频链接' AFTER datasheet;

ALTER TABLE t_magalu_variation
ADD COLUMN has_ean SMALLINT(0) DEFAULT 0 COMMENT '0否1是' AFTER ean,
ADD COLUMN dimensions VARCHAR(500) NULL COMMENT '包裹信息' AFTER image_url,
ADD COLUMN url_marketplace VARCHAR(500) NULL COMMENT '平台链接' AFTER dimensions,
ADD COLUMN platform_create_time DATETIME(3) NULL COMMENT '平台创建时间' AFTER err_msg,
ADD COLUMN platform_update_time DATETIME(3) NULL COMMENT '平台更新时间' AFTER platform_create_time;

