2026/5-【采购-S】采购建议技术评审
需求描述
当仓库SKU可用库存触发补货点时，系统自动生成补货建议，补充库存到目标值。
基础概念
补货点
当库存可用库存低于这个值时，就触发采购/补货行为。
库存下限 = 日均销量 * （备货天数 +安全天数）--待讨论
当  可用库存 + 在途库存 <= 库存下限时，触发补货
补货量
库存上限 = 日均销量 * （备货天数 +安全天数+ 采购间隔天数）
补货量 = Math.Max(0, 库存上限 + 缺货数量 - 在途数量 - 可用库存);
日均销量
查询用户时区下指定日期范围的库存清单的销售出库类型库存流水的操作数之和，再按区间天数均值计算。
可用库存
数据来源：库存清单表可用字段

<!-- Table 1 -->
| SQL
select available from  upseller_40.t_warehouse_sku;
select available from  upseller_40.t_tpl_warehouse_sku; |
|---|

<!-- End Table 1 -->

在途库存
数据来源：库存清单表在途库存字段

<!-- Table 2 -->
| SQL
select transit_num from  upseller_40.t_warehouse_sku;
select transit_num from  upseller_40.t_tpl_warehouse_sku; |
|---|

<!-- End Table 2 -->

缺货数量
订单状态=待分配，订单备用状态=待开票或待发货，库存状态=缺货/未配对 的订单所需要的库存数量，不区分搁置状态 订单库存快照为开启库存占用
整体流程
定期补货流程
核心功能
供货关系
功能点
供货关系基础管理：新增供货关系表，维护商品与供应商多对多关联关系
供货关系批量导入：支持批量导入商品与供应商供货关联关系
供货关系批量导出：支持导出供货关系列表数据
供货关系列表查询
供货关系编辑：列表页支持对已有供货关系进行编辑维护
供货关系解绑：列表页支持解除商品与供应商的供货关联
供货关系总数统计：提供供货关系总数量查询统计
历史采购价查询：根据商品 + 供应商维度，查询历史采购价格
商品关联供应商：新增商品时可关联绑定对应供应商
供货关系状态变更：新增 / 解绑供货关系时，同步更新商品表「是否关联供应商」标识字段
删除商品、供应商，删除供货关系。
重点事项
默认供货关系删除逻辑：删除默认供货关系后，新的默认供货商如何指定？ -- 默认供货关系不支持删除
供货关系最小起订量 MOQ、起订倍数的规则。 --@张露
按商品 + 供应商维度，查询最近已完成采购单，自动回写供货关系最新采购单价、采购完成时间。 -- 查询默认供应商的完成****
供货关系删除隔离：删除供货关系仅解除关联，不影响历史采购单及其他现有业务流程。
供应商删除逻辑确认@陆朝基
平均采购成本：预留字段，计算公式是什么样子的？@张露
采购次数：预留字段，统计该商品与供应商的有效采购单据总次数 -- 不做@袁敏
最后一次采购时间和最后一次采购单价从采购单查询 展示采购单
DDL

<!-- Table 3 -->
| SQL
SKU供货关系表
CREATE TABLE `t_sku_supplier_relation`
(
    `id`                  bigint                                                        NOT NULL COMMENT '逐渐ID',
    `puid`                int                                                           NOT NULL COMMENT '用户PUID',
    `sku_id`              bigint                                                        NOT NULL COMMENT '商品ID',
    `sku`                 varchar(512) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '商品SKU',
    `supplier_id`         bigint                                                        NOT NULL COMMENT '供应商ID',
    `moq`                 int                                                                    DEFAULT NULL COMMENT '最小采购量',
    `order_multiple`      int                                                                    DEFAULT NULL COMMENT '起订倍数',
    `last_purchase_time`  datetime(3)                                                            DEFAULT NULL COMMENT '最后一次采购时间',
    `last_purchase_price` decimal(20, 6)                                                         DEFAULT NULL COMMENT '最后一次采购单价',
    `avg_purchase_price`  decimal(20, 6)                                                         DEFAULT NULL COMMENT '平均采购价格',
    `currency`            varchar(32)                                                            DEFAULT NULL COMMENT '币种',
    `is_default`          smallint                                                      NOT NULL DEFAULT '0' COMMENT '是否默认：1-是，0-否',
    `create_id`           int                                                                    DEFAULT NULL COMMENT '创建人ID',
    `update_id`           int                                                                    DEFAULT NULL COMMENT '修改人ID',
    `create_time`         timestamp(3)                                                  NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
    `update_time`         timestamp(3)                                                  NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_p_s_s` (`puid`, `sku_id`, `supplier_id`)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8 COMMENT ='SKU供货关系表'; |
|---|

<!-- End Table 3 -->


<!-- Table 4 -->
| SQL
-- 发号器
CREATE TABLE `t_sku_supplier_relation_seq `
(
    `id`   bigint unsigned                                        NOT NULL AUTO_INCREMENT,
    `stub` char(1) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL DEFAULT '',
    PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB
  DEFAULT CHARSET = latin1; |
|---|

<!-- End Table 4 -->

补货策略
优先级
仓库SKU维度 > 仓库维度
功能点
仓库维度补货策略配置
仓库维度补货策略查询
SKU 维度补货策略单独配置
SKU 维度补货策略批量配置
单个 SKU 补货策略信息查询
库存上下限管控定时任务改造优化
库存清单新增库存上下限展示字段
库存上下限设置取消
DDL
库存清单表新增字段

<!-- Table 5 -->
| SQL
-- OWN库存清单表
ALTER TABLE upseller_40.t_warehouse_sku
    ADD COLUMN has_max_stock_setting smallint DEFAULT 0 COMMENT '是否按SKU设置库存上限:1-是，0-否' AFTER low_stock_value,
    ADD COLUMN max_stock             int      DEFAULT 0 COMMENT '库存上限值' AFTER has_max_stock_setting;

-- 3PL库存清单表
ALTER TABLE upseller_40.t_tpl_warehouse_sku
    ADD COLUMN has_max_stock_setting smallint DEFAULT 0 COMMENT '是否按SKU设置库存上限:1-是，0-否' AFTER low_stock_value,
    ADD COLUMN max_stock             int      DEFAULT 0 COMMENT '库存上限值' AFTER has_max_stock_setting;
    
-- 库存上/下限设置
ALTER TABLE upseller_40.t_warehouse_sku_low_stock_setting
    ADD COLUMN max_stock_type         smallint DEFAULT null COMMENT '库存上限设置类型: 1-按固定值，2-按备货天数' AFTER min_warning_value,
    ADD COLUMN max_stock              int      DEFAULT null COMMENT '按固定值设置库存上限时的值' AFTER max_stock_type,
    ADD COLUMN safety_days            int      DEFAULT 0 COMMENT '安全天数' AFTER max_stock,
    ADD COLUMN purchase_interval_days int      DEFAULT 0 COMMENT '采购间隔天数' AFTER safety_days; |
|---|

<!-- End Table 5 -->

低库存设置新增字段
采购建议
功能点
采购建议列表查询  puid +仓库ID+商品ID唯一@袁敏
SKU支持单个或者多个，单个模糊，多个精准
条码支持单个或者多个，单个精准，多个精准
商品标题 模糊
仓库 单个
分类 精准 多个
供应商 多个 精准
销售状态
缺货状态
采购建议状态
采购建议数据导出
采购建议库存需求重算：按勾选, 按全部本期不做@袁敏
单个采购建议生成采购单
多采购建议批量生成采购单
采购建议标记为暂不处理
采购建议编辑：供货商、采购价、采购数量
暂不处理的采购建议还原  被标记暂不处理的采购件的SKU不进行采购建议处理@袁敏
定时清除采购建议 -- 本期不做@袁敏
采购建议关键操作的操作日志@张露
采购建议合并回显采购单信息
记录全局的最近一次的采购时间@袁敏
建议采购量 = 补货量 - 待采购的采购单采购的数量@袁敏
原采购建议待处理，现最新无需补货，则删除原采购建议@袁敏
DDL

<!-- Table 6 -->
| SQL
--采购单新增创建来源
ALTER TABLE upseller_40.t_warehouse_procure
    ADD COLUMN create_source smallint DEFAULT 0 COMMENT '创建来源 0-手动，1-采购建议' after deal_time; |
|---|

<!-- End Table 6 -->


<!-- Table 7 -->
| SQL
-- 采购建议
CREATE TABLE `t_warehouse_purchase_suggestion `
(
    `id`                  bigint                                                        NOT NULL COMMENT '逐渐ID',
    `puid`                int                                                           NOT NULL COMMENT '用户PUID',
    `sku_id`              bigint                                                        NOT NULL COMMENT '商品ID',
    `sku`                 varchar(512) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '商品SKU',
    `warehouse_id`        bigint                                                        NOT NULL COMMENT '仓库ID',
    `warehouse_type`      smallint                                                               DEFAULT 0 NOT NULL COMMENT '仓库类型：0-自有，1-3PL',
    `supplier_id`         bigint                                                                 DEFAULT NULL COMMENT '供应商ID',
    `suggest_qty`         int                                                                    DEFAULT NULL COMMENT '建议采购数量',
    `reorder_point`       int                                                                    DEFAULT NULL COMMENT '补货点（低库存）',
    `target_stock`        int                                                                    DEFAULT NULL COMMENT '目标库存',
    `in_transit_qty`      int                                                                    DEFAULT NULL COMMENT '在途库存',
    `available_qty`       int                                                                    DEFAULT NULL COMMENT '可用库存',
    `out_stock_qty `      int                                                                    DEFAULT NULL COMMENT '缺货数量',
    `sell_days`           int                                                                    DEFAULT NULL COMMENT '剩余可售天数',
    `total_sales_qty`     int                                                                    DEFAULT NULL COMMENT '总销量',
    `avg_daily_sales_qty` varchar(512)                                                           DEFAULT NULL COMMENT '日均销量（json）',
    `suggest_status`      varchar(32)                                                   NOT NULL COMMENT '采购建议状态',
    `remark`              varchar(512) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci          DEFAULT NULL COMMENT '备注',
    `procure_id`          bigint                                                                 DEFAULT NULL COMMENT '采购单ID',
    `purchase_qty`        int                                                                    DEFAULT NULL COMMENT '采购数量',
    `purchase_price`      decimal(20, 6)                                                         DEFAULT NULL COMMENT '采购价格',
    `currency`            varchar(32)                                                            DEFAULT NULL COMMENT '币种',
    `raw_suggest_qty`     int                                                                    DEFAULT NULL COMMENT '修正前建议采购量（快照）',
    `moq`                 int                                                                    DEFAULT NULL COMMENT '最小起订量（快照）',
    `order_multiple`      int                                                                    DEFAULT NULL COMMENT '起订倍数（快照）',
    `generate_time`       datetime(3)                                                            DEFAULT NULL COMMENT '最新计算时间',
    `create_time`         timestamp(3)                                                  NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
    `update_time`         timestamp(3)                                                  NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_p_s_w` (`puid`, `sku_id`, `warehouse_id`)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8 COMMENT ='采购建议表'; |
|---|

<!-- End Table 7 -->


<!-- Table 8 -->
| SQL
-- 发号器
CREATE TABLE `t_warehouse_purchase_suggestion_seq `
(
    `id`   bigint unsigned                                        NOT NULL AUTO_INCREMENT,
    `stub` char(1) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL DEFAULT '',
    PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB
  DEFAULT CHARSET = latin1; |
|---|

<!-- End Table 8 -->

其他改动点
功能点
商品列表页查询新增筛选是否绑定供应商
商品添加绑定供应商
单个SKU详情支持供货关系查询
商品编辑支持保存供货关系
删除库存清单要删除采购建议、库存上下限设置
历史的库存上下限设置数据，如果库存清单删除了，对应的设置数据也需要清理掉
DDL
商品表新增【是否存在供货关系】字段：

<!-- Table 9 -->
| SQL
ALTER TABLE upseller_40.t_sku ADD COLUMN has_supply_relation smallint DEFAULT 0 COMMENT '是否存在供货关系:1-是，0-否' AFTER mapping_status; |
|---|

<!-- End Table 9 -->

讨论点
当库存下限设置为0，是否需要触发补货？
库存下限和上限使用的备货天数和安全天数是同一个吗？
供货关系未绑定供应商的SKU进行绑定供应商时的入口？
采购建议状态枚举有哪些？
采购建议按哪几个页签展示？
采购建议的仓库区分是否和库存清单的保持一致，功能菜单分为三方仓和自有仓
生成采购建议的用户范围
对于已有待采购状态的采购建议，生成新的采购建议时，直接进行状态更新吗？ -- 是
对于同一puid+仓库ID+商品ID的采购建议，待采购的只能有1条，已处理和暂不处理的有多条？
暂不处理的采购建议，具体的操作逻辑是什么？按最新的进行重算，触发补货，更新采购建议到待采购？
新增采购建议，没有，则新增，有且补货量大于0，更新覆盖； 有但补货量为0，则删除当前补货建议？
定时清除采购建议的场景范围？仓库不存在，商品不存在，商品停售（需要讨论）
邮件功能本次做不做，需要做则需要提供邮件模版
列表排序的字段有哪些，除了创建时间，采购数量，当前库存
采购建议操作日志的格式和内容。生成采购建议不需要操作日志吧，只是采购建议生成采购单时才需要吧
采购建议重算按勾选和按全部的交互UI
采购建议中需求中的采购单（待采购）和建议补货量区别，实际采购的数量也要保存吗
采购建议中同一SKU原采购建议有供货商，后面最新生成的没有，也走最新覆盖逻辑吗？
采购建议生成采购单后，需在采购建议表回写关联采购单 ID；若后续用户删除已生成的采购单，采购建议表保留原有关联 ID，不做清空及其他数据变更处理。
是否需要在采购建议表中加2个时间字段：暂不处理操作时间和已处理操作时间