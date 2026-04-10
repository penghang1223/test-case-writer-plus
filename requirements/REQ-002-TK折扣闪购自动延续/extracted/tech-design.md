=== 段落内容 ===
1、tiktok折扣活动自动延续
一、技术设计
1. 数据库
1.1 相关库表
1.1.1 tiktok活动表
说明：
（1）目前只对接了活动类型：FIXED_PRICE（固定价格），DIRECT_DISCOUNT（按百分比），FLASHSALE（闪购）的活动
（2）产品维度目前只对接了：产品维度：PRODUCT(产品)， VARIATION（变种）
产品维度：PRODUCT(产品)：产品下的所有变种，共用一个折扣
变种维度： VARIATION（变种）：产品下的变种可以设置不同的折扣
（3）有效时间类型：目前都是NORMAL(时间必填)
1.1.2 tiktok活动产品表
1.2 库表设计
1.2.1 tk折扣活动延续权益
待加
1.2.2 tk活动表改动
说明：注意字符集、字段长度
1.2.3 tk活动产品表改动
1.2.4 tk折扣活动延续任务表
1.2.5 tk折扣活动延续记录表
1.2.6 tiktok折扣活动添加失败的产品表
1.2.7 发号器相关表
注意：代码里还没加主键库的配置
2. Redis
3. MQ
（1）新增topic
（2）新增group
二、落地实现
2.1 整体架构
2.2 功能点
2.3 核心逻辑实现
2.3.1 查看延续使用情况
2.3.2 创建活动并开启自动延续
同步接口超限问题
2.3.3 定时任务生成创建活动消息
定时任务每 20 分钟扫描一次，根据以下条件查询任务，构建消息发送
条件：（1）任务状态 = 进行中 （2）执行状态 = 未执行（3）next_trigger_time ≤ 当前时间
消息体：puid + 店铺id + 平台活动id + 任务id
2.3.4 消费者创建活动
参考架构图。
存在的问题：同步接口超限，创建完之后走同步超限，这种情况怎么处理，自己组装数据？？？
2.3.5 停用活动延续逻辑处理
1、调用平台停用接口
2、终止延续任务
仅当：
活动为任务当前游标
任务状态为进行中
任务执行状态为未执行
才会终止自动延续任务
3、更新活动的延续状态
2.3.6 编辑自动延续
2.3.7 同步活动处理延续任务
2.3.8 兜底处理发送时间超长的异常任务 
2.3.9 定时任务兜底处理执行时间超长的异常任务
参考shopee兜底处理
2.4 抽象设计
1、查询层
2、通知层
3、执行层
4、任务控制层
三、执行计划
四、数据治理
五、定时任务
六、相关分支
6.1 SDK分支
6.2 APP分支
feature/wip-tiktokPromotionRenew-lcj
6.3 后台管理分支
6.4 webhook分支
七、合并请求
7.1 SDK合并请求
7.2 APP合并请求
7.3 后台管理合并请求
7.4 webhook合并请求
八、总结
九、参考
2026/02-【产品】TK 折扣/闪购 新增 自动延续
【产品】Tiktok折扣活动技术调研

=== 表格内容 ===

--- 表格 1 ---
| SQL 分库：是 分表：否 CREATE TABLE `t_tiktok_promotion_activity` (     `id`                        bigint(20) NOT NULL COMMENT '主键ID',     `puid`                      int(11) NOT NULL COMMENT '用户ID',     `shop_id`                   bigint(20) NOT NULL COMMENT '店铺ID',     `activity_id`               varchar(128) NOT NULL COMMENT '活动ID',     `activity_title`            varchar(255) CHARACTER SET utf8mb4 DEFAULT NULL COMMENT '活动名称',      `activity_type`             varchar(64) DEFAULT NULL COMMENT '活动类型：FIXED_PRICE（固定价格），DIRECT_DISCOUNT（按百分比），FLASHSALE（闪购），SHIPPING_DISCOUNT（运费折扣），BUY_MORE_SAVE_MORE（买多折多）',     `activity_status`           varchar(64) DEFAULT NULL COMMENT '活动状态：DRAFT（草稿），NOT_START（未开始），ONGOING（进行中），EXPIRED（已过期），DEACTIVATED（已停用），NOT_EFFECTIVE（已失效）',     `product_level`             varchar(64) DEFAULT NULL COMMENT '产品维度：PRODUCT(产品)，     VARIATION（变种），SHOP（店铺）',     `duration_type`             varchar(64) DEFAULT NULL COMMENT '有效时间类型：NORMAL(时间必填)，     INDEFINITE（长期活动，时间非必填）',      `begin_timestamp`           bigint(20) DEFAULT NULL COMMENT '活动开始时间戳',     `end_timestamp`             bigint(20) DEFAULT NULL COMMENT '活动结束时间戳',     `begin_time`                datetime DEFAULT NULL COMMENT '活动开始时间',     `end_time`                  datetime DEFAULT NULL COMMENT '活动结束时间',      `participation_limit`       varchar(255) DEFAULT NULL COMMENT '活动参加限制（json）:BUYER_NO_LIMIT（买家无限制,默认值）,BUYER_LIMIT_ONLY_ONE（买家限一次）',     `activity_commands`         varchar(255) DEFAULT NULL COMMENT '适用命令（json）：IMMUTABLE（该活动不可编辑或停用）',      `platform_create_timestamp` bigint(20) DEFAULT NULL COMMENT '活动创建时间戳',     `platform_update_timestamp` bigint(20) DEFAULT NULL COMMENT '活动更新时间戳',     `platform_create_time`      datetime DEFAULT NULL COMMENT '活动创建时间',     `platform_update_time`      datetime DEFAULT NULL COMMENT '活动更新时间',      `product_quantity`          int(11) DEFAULT '0' COMMENT '产品数量',     `create_source`             smallint(6) DEFAULT '0' COMMENT '创建来源：0-未知，1-UP，2-第三方',      `create_time`               timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',     `update_time`               timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',      PRIMARY KEY (`id`) USING BTREE,     UNIQUE KEY `uk_p_s_a` (`puid`, `shop_id`, `activity_id`),     KEY `idx_p_at_s` (`puid`, `activity_title`, `shop_id`) ) ENGINE=InnoDB   DEFAULT CHARSET=utf8   COMMENT='tiktok促销活动表'; |

--- 表格 2 ---
| SQL 分库：是 分表：否 CREATE TABLE `t_tiktok_promotion_product` (     `id`                          bigint(20) NOT NULL,     `puid`                        int(11) NOT NULL COMMENT '用户ID',     `shop_id`                     bigint(20) NOT NULL COMMENT '店铺ID',     `promotion_activity_id`       bigint(20) NOT NULL COMMENT '促销活动主键ID',      `item_id`                     varchar(128) DEFAULT NULL COMMENT '平台产品ID',     `variation_id`                varchar(128) DEFAULT NULL COMMENT '平台变种ID',      `activity_price_amount`       decimal(20,6) DEFAULT NULL COMMENT '活动价格金额',     `activity_price_currency`     varchar(16) DEFAULT NULL COMMENT '活动价格币种',     `discount`                    varchar(32) DEFAULT NULL COMMENT '折扣值,若商品打9折（即优惠10%），则该值为10',      `item_quantity_limit`         int(11) DEFAULT NULL COMMENT '产品维度-产品数量限制,范围为 [1,99]，若为-1则表示无限制',     `item_quantity_per_user`      int(11) DEFAULT NULL COMMENT '产品维度-每位买家的商品购买限制,范围为 [1,99]，若为-1则表示无限制',      `variation_quantity_limit`    int(11) DEFAULT NULL COMMENT '变种维度-产品数量限制,范围为 [1,99]，若为-1则表示无限制',     `variation_quantity_per_user` int(11) DEFAULT NULL COMMENT '变种维度-每位买家的商品购买限制,范围为 [1,99]，若为-1则表示无限制',      `create_time`                 timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',     `update_time`                 timestamp(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',      PRIMARY KEY (`id`) USING BTREE,     KEY `idx_p_s_i` (`puid`, `shop_id`, `item_id`),     KEY `idx_p_p_i_v` (`puid`, `promotion_activity_id`, `item_id`, `variation_id`),     KEY `idx_p_i_p_s` (`puid`, `item_id`, `promotion_activity_id`, `shop_id`) ) ENGINE=InnoDB   DEFAULT CHARSET=utf8   COMMENT='tiktok促销产品表'; |

--- 表格 3 ---
| HTTP ALTER TABLE t_tiktok_promotion_activity ADD COLUMN `enable_auto_renew` TINYINT  DEFAULT 0 COMMENT '是否开启自动延续：0否，1是' AFTER create_source, ADD COLUMN `renew_status` TINYINT  DEFAULT NULL COMMENT '当前活动的延续状态：1:生效中 2:延续结束 3:延续失败' AFTER create_source, ADD COLUMN `renew_task_id` BIGINT DEFAULT NULL COMMENT '关联自动延续任务ID（为空表示非自动续期活动）' AFTER create_source, ADD COLUMN `is_auto_generated` INT DEFAULT 0 COMMENT '是否为系统自动生成的活动：0否，1是' AFTER create_source, ADD COLUMN `renew_parent_activity_id` BIGINT DEFAULT NULL COMMENT '延续活动的父活动id（为空表示非自动续期活动）' AFTER create_source, ADD COLUMN `renew_parent_platform_activity_id` varchar(128) DEFAULT NULL COMMENT '延续活动的父平台活动id（为空表示非自动续期活动）' AFTER create_source, ADD COLUMN `renew_display_name` VARCHAR(255)  CHARACTER SET utf8mb4  DEFAULT NULL COMMENT '用于生成延续活动的名称' AFTER create_source, ADD COLUMN `renew_record_count` INT DEFAULT NULL COMMENT '自动延续记录数量' AFTER create_source, ADD COLUMN `renew_error_msg` varchar(1000) DEFAULT NULL COMMENT '延续错误信息' AFTER create_source;  ALTER TABLE t_tiktok_promotion_activity ADD INDEX idx_p_e (puid, enable_auto_renew), ADD INDEX idx_p_s_e (puid, shop_id, enable_auto_renew), ADD INDEX idx_p_r (puid, renew_status), ADD INDEX idx_p_s_r (puid, shop_id, renew_status);  ALTER TABLE t_tiktok_promotion_activity ADD UNIQUE INDEX  uk_rpp_s_p(renew_parent_platform_activity_id, shop_id, puid);  -- fail_count 目前不需要，先不加 ADD COLUMN `fail_count` INT DEFAULT 0 COMMENT '添加失败的所有单品和变种数量' AFTER create_source, |

--- 表格 4 ---
| Go 分库：是 分表：否  CREATE TABLE `t_tiktok_promotion_renew_task` (     `id`                           bigint(20)  NOT NULL COMMENT '任务表主键id',     `puid`                         int(11)     NOT NULL COMMENT '商户id',     `shop_id`                      bigint(20)  NOT NULL COMMENT '店铺id',     `site`                         varchar(32) DEFAULT NULL COMMENT '站点',          `source_promotion_id`          bigint(20)  NOT NULL COMMENT '自动延续源活动ID（最初活动）',     `source_platform_promotion_id` varchar(128)  DEFAULT NULL COMMENT '自动延续源平台活动ID（最初活动）',     `source_renew_display_name_prefix` varchar(255) CHARACTER SET utf8mb4 DEFAULT NULL COMMENT '用于生成延续活动的名称',      `current_promotion_id`             bigint(20)  DEFAULT NULL COMMENT '当前upseller活动ID（系统内）',     `current_platform_promotion_id`    varchar(128)  DEFAULT NULL COMMENT '当前平台活动ID',     `current_start_time`               datetime    DEFAULT NULL COMMENT '当前活动开始时间',     `current_end_time`                 datetime    DEFAULT NULL COMMENT '当前活动结束时间',      `renew_end_time`               datetime    DEFAULT NULL COMMENT '延续截止时间',     `renew_num`                    int(11)     DEFAULT '0' COMMENT '已延续次数',     `next_trigger_time`            datetime    DEFAULT NULL COMMENT '下一次延续触发时间',      `duration_ms`                  bigint(20)  DEFAULT NULL COMMENT '每次创建活动的持续时长（毫秒）因为有可能不是完整的一天',      `status`                       tinyint(4)  DEFAULT '0' COMMENT '任务状态：1进行中，2正常结束，3失败结束 4手动结束',      `last_renew_exection_time`     datetime    DEFAULT NULL COMMENT '记录任务最新一次延续执行完成时间',      `exec_state`                   tinyint(4)  DEFAULT '0' COMMENT '执行状态 0空闲，1执行中，2发送中',     `exec_start_time`              datetime    DEFAULT NULL COMMENT '执行开始时间，用于超时自动释放',      `send_time`                    datetime    DEFAULT NULL COMMENT '消息发送时间',      `create_time`                  datetime    NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',     `update_time`                  datetime    NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',      PRIMARY KEY (`id`),      KEY `idx_p_s_s_e_nt`(`puid`, `shop_id`, `status`, `exec_state`, `next_trigger_time`),      KEY `idx_s_p`(`status`, `puid`),      KEY `idx_p_st`(`puid`, `status`),      KEY `idx_p_s_s_e_st`(`puid`, `shop_id`, `status`, `exec_state`, `send_time`) ) ENGINE=InnoDB COMMENT='tiktok活动自动延续任务表'; |

--- 表格 5 ---
| Go 分库：是 分表：是  CREATE TABLE `t_tiktok_promotion_renew_record_%s` (     `id`                           bigint(20)  NOT NULL COMMENT '主键ID',     `puid`                         int(11)     NOT NULL COMMENT '商户ID',     `shop_id`                      bigint(20)  NOT NULL COMMENT '店铺ID',     `renew_task_id`                bigint(20)  NOT NULL COMMENT '关联自动延续任务ID',     `current_step`                 varchar(50) DEFAULT NULL COMMENT '当前延续步骤',       `promotion_id`                 bigint(20)  DEFAULT NULL COMMENT '系统活动ID',     `platform_promotion_id`        varchar(128)  DEFAULT NULL COMMENT '平台活动ID',     `promotion_name`               varchar(255) CHARACTER SET utf8mb4 DEFAULT NULL COMMENT '生成活动名称',     `is_auto_generated`            tinyint(4)  DEFAULT '0' COMMENT '是否为系统自动生成的活动：0否，1是',      `success_product_count`        int(11)     DEFAULT NULL COMMENT '成功添加的产品数量',     `fail_product_count`           int(11)     DEFAULT NULL COMMENT '添加失败的产品数量',     `has_fail`                     smallint(6) DEFAULT '0' COMMENT '是否有添加失败的产品',     `parent_promotion_id`          bigint(20)  DEFAULT NULL COMMENT '父活动系统ID（上一代）',     `parent_platform_promotion_id` varchar(128)  DEFAULT NULL COMMENT '父活动平台ID',     `parent_promotion_name`        varchar(255) CHARACTER SET utf8mb4 DEFAULT NULL COMMENT '父活动名称',      `source_promotion_id`          bigint(20)  DEFAULT NULL COMMENT '延续链最初的活动ID',     `source_platform_promotion_id` varchar(128)  DEFAULT NULL COMMENT '延续链最初的平台活动ID（最初活动）',      `start_time`                   datetime    DEFAULT NULL COMMENT '活动开始时间',     `end_time`                     datetime    DEFAULT NULL COMMENT '活动结束时间',     `renew_exection_time`          datetime    DEFAULT NULL COMMENT '延续执行时间（程序执行时间）',      `status`                       tinyint(4)  DEFAULT NULL COMMENT '延续状态 0失败 1成功',     `error_msg`                    varchar(2000) DEFAULT NULL COMMENT '失败错误信息',         `create_time`                  datetime    NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',     `update_time`                  datetime    NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',      PRIMARY KEY (`id`),      UNIQUE KEY `uk_pp_rt_p`(`parent_platform_promotion_id`, `renew_task_id`, `puid`),      KEY `idx_p_s_h_r`(`puid`, `status`, `has_fail`, `renew_exection_time`),      KEY `idx_p_s_r` (`puid`, `status`, `renew_exection_time`),      KEY `idx_r_p`(`renew_task_id`, `puid`) ) ENGINE=InnoDB COMMENT='tiktok活动自动延续记录表'; |

--- 表格 6 ---
| SQL 分库：是 分表：否  CREATE TABLE `t_tiktok_promotion_fail_product` (     `id`                    bigint(20)  NOT NULL,     `puid`                  int(11)     DEFAULT '0' COMMENT '用户puid',     `shop_id`               bigint(20)  DEFAULT '0' COMMENT '店铺ID',     `promotion_id`          bigint(20)  DEFAULT NULL COMMENT '(upseller)活动id',          `has_variation`         tinyint(1)  DEFAULT '0' COMMENT '0没有变种，1有变种',     `item_id`                     varchar(128) DEFAULT NULL COMMENT '平台产品ID',     `variation_id`                varchar(128) DEFAULT NULL COMMENT '平台变种ID',         -- 冗余活动产品表的数据     `activity_price_amount`       decimal(20,6) DEFAULT NULL COMMENT '活动价格金额',     `activity_price_currency`     varchar(16) DEFAULT NULL COMMENT '活动价格币种',     `discount`                    varchar(32) DEFAULT NULL COMMENT '折扣值,若商品打9折（即优惠10%），则该值为10',      `item_quantity_limit`         int(11) DEFAULT NULL COMMENT '产品维度-产品数量限制,范围为 [1,99]，若为-1则表示无限制',     `item_quantity_per_user`      int(11) DEFAULT NULL COMMENT '产品维度-每位买家的商品购买限制,范围为 [1,99]，若为-1则表示无限制',          `variation_quantity_limit`    int(11) DEFAULT NULL COMMENT '变种维度-产品数量限制,范围为 [1,99]，若为-1则表示无限制',     `variation_quantity_per_user` int(11) DEFAULT NULL COMMENT '变种维度-每位买家的商品购买限制,范围为 [1,99]，若为-1则表示无限制',     -- 冗余活动产品表的数据      `err_msg`               varchar(1000) DEFAULT NULL COMMENT '错误信息',     `create_time`           datetime(3) DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',     `update_time`           datetime(3) DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间',      PRIMARY KEY(`id`),     KEY `idx_p_p`(`puid`, `promotion_id`) ) ENGINE=InnoDB COMMENT='tiktok活动发布失败产品表'; |

--- 表格 7 ---
| SQL 分库：否（主键库：us-prod-seq） 分表：否 CREATE TABLE t_tiktok_promotion_renew_task_seq (   `id` bigint unsigned NOT NULL AUTO_INCREMENT,   `stub` char(1) NOT NULL DEFAULT '',   PRIMARY KEY (`id`) ) ENGINE=InnoDB; |

--- 表格 8 ---
| SQL 分库：否（主键库：us-prod-seq） 分表：否 CREATE TABLE t_tiktok_promotion_renew_record_seq (   `id` bigint unsigned NOT NULL AUTO_INCREMENT,   `stub` char(1) NOT NULL DEFAULT '',   PRIMARY KEY (`id`) ) ENGINE=InnoDB; |

--- 表格 9 ---
| SQL 分库：否（主键库：us-prod-seq） 分表：否 CREATE TABLE `t_tiktok_promotion_fail_product_seq` (   `id` bigint unsigned NOT NULL AUTO_INCREMENT,   `stub` char(1) NOT NULL DEFAULT '',   PRIMARY KEY (`id`) ) ENGINE=InnoDB; |

--- 表格 10 ---
| HTTP tiktok.promotion.renew.msg |

--- 表格 11 ---
| HTTP tiktok-promotion-renew-group |

--- 表格 12 ---
| HTTP  1、查询自动延续使用情况 2、创建活动并开启自动延续 3、定时任务生成创建活动消息  4、消费者创建活动 （1）校验 （2）同步活动以及产品 （3）创建活动 （4）添加活动产品 （5）记录添加失败产品（如果有的话） （6）生成延续记录 （7）推进延续任务 5、停用活动延续逻辑处理  6、编辑-开启自动延续 7、编辑-取消自动延续 8、同步活动处理延续任务   10、延续记录列表页  11、折扣活动列表页  12、折扣活动统计查询   13、获取当前延续活动执行状态的接口  14、延续活动添加失败的产品列表接口  15、延续情况邮件提醒  16、定时任务兜底处理执行时间超长的异常任务  17、定时任务兜底处理发送时间超长的异常任务  |

--- 表格 13 ---
| HTTP （1）统计进行中的tiktok延续任务作为已使用 （2）获取用户tiktok延续总权限 |

--- 表格 14 ---
| HTTP 1、校验 （1）延续截止时间必须 >= 当前活动结束时间 （2）开启自动延续时间 > 当前活动结束时间 - 1.5h （3）套餐权益校验 注：无需校验产品数量 2、创建活动 3、记录用户操作日志 4、同步获取活动详情 5、活动入库 6、创建自动延续任务 7、关联自动延续任务到当前活动 |

--- 表格 15 ---
| HTTP 1、基础校验 （1）活动名称唯一性校验 （2）活动时间范围校验     活动时长必须大于10分钟并小于365天  （3）子账号店铺权限校验 （4）店铺授权是否过期校验  2、确定用户操作 （1）首次开启/关闭后开启 （2）关闭 （3）修改开启时间  3、校验自动延续相关 （1）首次开启 --》 走创建自动延续校验 （2）关闭    --》 （1）离活动结束1.5h不允许关闭 （2）延续任务执行中不允许关闭  （3）修改活动时间 --》无  4、调用平台接口更新活动 （1）更新活动时间 （2）更新活动名称  5、处理自动延续相关 （1）首次开启 --》 创建延续任务，并更新活动状态 （2）关闭后开启 --》 创建/更新自动延续任务，并更新活动状态 （3）关闭 --》 更新延续任务状态为手动结束（执行中的任务无法关闭） （4）修改活动时间 --》 更新延续任务相关时间（执行中的任务无法更新）  6、记录用户操作日志  7、异步同步活动和活动产品 |

--- 表格 16 ---
| HTTP 补充同步活动更新活动时间，如果活动开启自动延续，延续任务未执行的话，更新延续任务的相关时间 |

--- 表格 17 ---
| HTTP 查询发送了超过25分钟，但是还没被消费的消息，手动执行消费者逻辑 |

--- 表格 18 ---
|  序号 | 情况  | 处理方案 |
| 1 | 消费者获取消息，活动还没创建，服务挂了 | 重新创建活动 |
| 2 | 消费者获取消息，活动已创建，但产品没添加，服务挂了 | 不重新创建产品，重新更新添加成功产品数量和延续记录 |
| 3 | 消费者获取消息，活动已创建，部分产品没添加，服务挂了 | 不重新创建产品，重新更新添加成功产品数量和延续记录 |
| 4 | 消费者获取消息，活动创建并添加产品，任务未推进，服务挂了 | exec_state 超时回收，通过定时任务修复“假死”任务 |

--- 表格 19 ---
| HTTP 1、查询自动延续使用情况（可抽象）    shopee的接口：/api/shopee/promotion/renew-usage 2、创建活动并开启自动延续    （1）校验逻辑 （2）创建延续任务      这两个可以抽离      3、定时任务生成创建活动消息（可抽象）  4、消费者创建活动 （流程编排，模板方法，策略模式。是否使用责任链待定？？？） （1）校验 （2）同步活动以及产品 （3）创建活动 （4）添加活动产品 （5）记录添加失败产品（如果有的话） （6）生成延续记录 （7）推进延续任务 5、停用活动延续逻辑处理  6、编辑-开启自动延续   （1）校验抽离    （2）首次开启：可以复用创建延续任务    （3）关闭后再次开启：抽离创建/更新逻辑 7、编辑-取消自动延续  （1）校验抽离   （2）抽离关闭延续任务逻辑  8、同步活动处理延续任务   （1）抽离更新自动自动延续任务的逻辑  10、延续记录列表页 （可用模板方法，策略模式） 11、折扣活动列表页  12、折扣活动统计查询   13、获取当前延续活动执行状态的接口 （可用模板方法，策略模式） 14、延续活动添加失败的产品列表接口 （可用模板方法，策略模式）  15、延续情况邮件提醒  （可用模板方法，策略模式） 16、定时任务兜底处理执行时间超长的异常任务  （可用模板方法，策略模式） 17、定时任务兜底处理发送时间超长的异常任务  （可用模板方法，策略模式） |

--- 表格 20 ---
| HTTP 消费者创建活动  1、幂等性处理 2、基础校验（校验不通过，执行延续失败处理的逻辑） 3、同步活动以及产品（如果报错，执行延续失败处理的逻辑） 4、获取同步结果 (1)获取同步成功的产品 (2)获取同步失败的产品 5、同步后的校验（校验不通过，执行延续失败处理的逻辑） 6、构建延续的活动对象 7、创建延续的活动（如果报错，执行延续失败处理的逻辑） 8、更新父活动为延续成功 9、记录同步失败的产品到延续失败产品 10、添加延续活动产品 11、记录添加失败的产品到延续失败产品 12、生成延续成功的自动延续记录 13、推进延续任务  延续失败处理的逻辑 （1）更新任务为失败结束，执行状态为空闲 （2）更新当前活动为延续失败 （3）生成失败的延续记录  (4) 更新延续记录数    要求：  进行流程编排抽象，延续失败处理的逻辑，可以随时加在某个子流程，也可以不加。可扩展 |

--- 表格 21 ---
| HTTP 1、查询自动延续使用情况（可抽象） 10、延续记录列表页 （可用模板方法，策略模式） 13、获取当前延续活动执行状态的接口 （可用模板方法，策略模式） 14、延续活动添加失败的产品列表接口 （可用模板方法，策略模式） |

--- 表格 22 ---
| HTTP 15 邮件提醒 |

--- 表格 23 ---
| HTTP 3、定时任务生成创建活动消息（可抽象）     4 消费者创建活动（完整链路） （1）校验 （2）同步活动以及产品 （3）创建活动 （4）添加活动产品 （5）记录添加失败产品（如果有的话） （6）生成延续记录 （7）推进延续任务 （调用任务控制层的方法，更新状态或触发下一步） 16、定时任务兜底处理执行时间超长的异常任务  （可用模板方法，策略模式） 17、定时任务兜底处理发送时间超长的异常任务  （可用模板方法，策略模式） |

--- 表格 24 ---
| HTTP 2、创建活动并开启自动延续    （1）校验逻辑 （2）创建延续任务      这两个可以抽离         5、停用活动延续逻辑处理  6、编辑-开启自动延续   （1）校验抽离    （2）首次开启：可以复用创建延续任务    （3）关闭后再次开启：抽离创建/更新逻辑 7、编辑-取消自动延续  （1）校验抽离   （2）抽离关闭延续任务逻辑  8、同步活动处理延续任务   （1）抽离更新自动自动延续任务的逻辑     |