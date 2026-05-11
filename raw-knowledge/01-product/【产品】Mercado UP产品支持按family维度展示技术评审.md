1.需求链接
https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001008242
2.功能点整理
1,单个同步
2,批量同步
3,family 列表页展示以及排序，高级筛选项
4,family 在线数量展示
5,family 产品状态数量展示
6,列表页 item 详情展示
7,列表页 up 详情页展示
8,列表页编辑价格
9,列表页编辑库存
10,编辑页
11,单个删除
12,批量删除
13,单个关闭
14,批量关闭
15,单个上下架
16,批量上下架
17,采集箱/商品认领
18,单个发布
19,批量发布
20,搬家，复制
21,family name修改
22,操作日志
3.改动点

- 一、数据同步功能
- 单个同步
- 同步时生成 family 表数据，将family列表及排序所需的 item 字段冗余至该表中。
- 批量同步
- 内部调用单个同步接口，新增进度条，以 item 维度在进度条上展示同步状态。
- 二、列表展示与筛选功能
- family 列表页展示、排序及高级筛选项
- 排序及列表页必展示字段直接从 family 表返回
- 筛选场景需先查询 item 表中 familyId，再回查 family 表进行分页展示
- family 在线数量展示
- 与列表页筛选条件一致，根据 family 状态回显。当 family 下 item 存在多个状态时，按 item 状态优先级【在线>已下架>审核中>已关闭>疑似删除】确定 family 的在线展示状态。
- family 产品状态数量展示
- 按 family 表中存储的产品状态，统计各状态的 family 数量。
- 三、详情与编辑功能
- 列表页 item 详情展示
- 查询对应 up 下所有 item 的信息。
- 列表页 up 详情展示
- 查询对应 family 下所有 up 的信息。
- 列表页编辑价格
- 按 item 维度回显并更新价格，展示 ml 和 ms的价格
- 列表页编辑库存
- 按 item 维度回显并更新库存，多仓场景需展示各仓库库存。
- 编辑页
- 复用原有 up 编辑页逻辑（需确认 up 编辑页与 family 编辑页的兼容性）。
- 四、数据操作功能
- 单个删除
- 删除 family 维度下所有 item
- 勾选 “平台删除” 时调用平台删除接口
- 批量删除
- 调用单个删除接口，显示进度条实时展示删除进度。
- 单个关闭
- 关闭 family 维度下所有 item
- 若 item 已删除则报错，已关闭的 item 直接标记为成功
- 批量关闭
- 调用单个关闭接口，进度条展示关闭进度。
- 单个上下架
- 对 family 维度下所有 item 执行上下架操作
- 若 item 原处于上架状态，再次执行上架操作直接标记为成功
- 下架同理
- 批量上下架
- 调用单个上下架接口，进度条展示操作进度。
- 五、发布与管理功能
- 采集箱 / 商品认领
- 多变种 / 单品生成 family 数据
- 生成单条family数据，变种数量和up数量，item数量一致
- 认领时按 family 维度进行分类和主题配对
- 单个发布
- 按 family 维度发布
- 发布成功后冗余 family 数据至相关表
- 批量发布
- 调用单个发布接口，进度条展示发布进度。
- 搬家 / 复制
- 搬家，复制时按 family 维度处理分类和主题配对
- family name 修改
- 编辑页判断：无销量时允许修改
- 调用 familyName更新接口接口进行修改
- 操作日志
- 记录敏感操作（如删除、上下架、发布等）的操作人、时间及内容。
4.表相关
ER图
表sql
新增表结构
CREATE TABLE t_mercado_product_family (
id bigint NOT NULL,
puid int DEFAULT '0' COMMENT '商户uid',
shop_id bigint DEFAULT '0' COMMENT '店铺ID',
site_id varchar(10) DEFAULT '' COMMENT '站点',
state enum('draft','publishing','fail','online') DEFAULT NULL COMMENT '产品状态,draft:草稿箱,publishing:发布中,fail:发布失败,online:在线',
product_status enum('active','paused','under_review','inactive','deleted') DEFAULT NULL COMMENT '产品状态(在线:active;暂停:paused;审核:under_review;关闭:inactive;删除:closed)',
has_variation tinyint(1) DEFAULT '0' COMMENT '0没有变种，1有变种',
family_name varchar(200) DEFAULT NULL COMMENT 'family_name',
family_code varchar(128) DEFAULT NULL COMMENT 'family_name+当前时间戳+puid+随机数生成的code，用于草稿箱关联item',
family_id bigint DEFAULT NULL COMMENT '平台family_id',
currency_id varchar(10) DEFAULT NULL COMMENT '币种',
currency_symbol varchar(10) DEFAULT NULL COMMENT '币种符号',
price decimal(20,2) DEFAULT NULL COMMENT 'ml最小价格',
max_price decimal(20,2) DEFAULT NULL COMMENT 'ml最大价格',
mshop_price decimal(20,2) DEFAULT NULL COMMENT 'mercado shop最小价格',
mshop_max_price decimal(20,2) DEFAULT NULL COMMENT 'mercado shop最大价格',
available_quantity int DEFAULT NULL COMMENT '可用库存',
sold_quantity int DEFAULT NULL COMMENT '已售库存',
visit int DEFAULT NULL COMMENT '浏览量',
question_count int DEFAULT NULL COMMENT '问答数量',
err_msg varchar(4000) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL COMMENT '错误信息',
create_time datetime(3) DEFAULT NULL COMMENT '创建时间',
update_time datetime(3) DEFAULT NULL COMMENT '更新时间',
PRIMARY KEY (id),
UNIQUE KEY uk_f_s_p (family_id,shop_id,puid)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='mercado family表'
