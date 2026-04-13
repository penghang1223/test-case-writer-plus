【后台】CRM一期技术评审
一、系统概述
1.1 背景介绍
2026/03 - 【CRM】CRM一期建设-用户任务跟进线上化
运营在「套餐到期未续费」「注册未授权」两类场景下，跟进流程以人工为主，协同与留痕成本高。
本期在统一模块内完成 人群包管理 → 任务创建与分配 → 跟进与触达记录 → 归因期内的状态更新与到期处理，并与现有用户、套餐、交易、授权等数据打通，为后续扩展更多任务类型、触达渠道与运营策略打基础
1.2 技术调研
点击图片可查看完整电子表格
1.3 名词解释
整理为两列表格如下（术语 | 说明）：
点击图片可查看完整电子表格
二、设计目标
业务闭环：实现“人群包生成 -> 任务/子任务创建 -> 触达发送（短信/邮件/电话/人工） -> 历史记录查询 -> 每日归因更新 -> 归因窗冻结与运营手动修正”的完整链路。
运营效率：减少运营手工建表、核对与记录时间；目标是把“每天核对 + 记录跟进”的工作流标准化为系统自动化+少量人工修正。
性能与稳定性：管理端接口在常见并发下（运营批量操作）保持可用响应时间；触达发送走限流与分批，避免第三方/发送服务被打满。
可观测与可回溯：定时任务、触达发送、归因更新均需可追踪（表记录 + 日志/告警）。
扩展性：后续若新增任务目标/渠道/跟进方式，只需扩展“任务类型策略 + 触达通道实现 + 达成数据提供者”，避免大改动。
三、总体设计
3.1 架构设计
边界：浏览器 → 管理后台API → upseller-mgmt（CRM 模块）→ MySQL（t_crm_* + 现有业务表只读）→  XXL-Job、邮件/短信服务。
分层：MVC
3.2 服务流程交互

| flowchart TB   subgraph 人群包["1. 人群包"]     A[运营：筛选条件 或 邮箱导入] --> B{预估人数}     B --> C{单包 > 5000？}     C -->|是| D[拆成多包并自动加序号后缀]     C -->|否| E[单个人群包]     D --> F[人群包可用]     E --> F     F --> F1[可选：添加用户 / 查看 / 导出 / 移除用户]   end    subgraph 主任务["2. 主任务（文档称「任务」）"]     F --> G[新建任务]     G --> H[选人群包 + 负责人 + 归因窗口/周期]     H --> I{人群包创建时间距现在 > 24h？}     I -->|是| J[提示去人群包管理确认是否更新]     I -->|否| K[确认创建]     J --> K     K --> L[系统按包内用户批量生成子任务并写入快照字段]   end    subgraph 子任务["3. 子任务与跟进闭环"]     L --> M[子任务列表：进度状态 / 达成状态 / 负责人等]     M --> N[查看详情 / 历史跟进记录]     M --> O[单个或批量跟进]     O --> P[选跟进方式；短信和邮件可选模板并发送]     P --> M     M --> Q{仍在归因窗口内？}     Q -->|是| R[定时任务日更达成状态\n进度可：未开始→跟进中→已完成]     R --> M     Q -->|否| S[字段冻结；未达成目标则达成状态=失败]   end |
|---|

正向：
运营在「用户筛选」配置条件 → 预估人数 → 生成人群包（可能拆包）→ 写 t_crm_audience_package / _snapshot / _member（成员字段为入包快照列，邮箱手机明文存库，脱敏仅前端）。
创建主任务 → 选成员包→ 异步生成子任务（展示进度条） → 写 t_crm_follow_task / t_crm_follow_subtask。
运营列表筛选、单条/批量跟进 → 写 t_crm_follow_record，根据不同跟进类型 调模板发短信/邮件。
归因窗口内 每日任务 刷新续费/授权达成 → 更新子任务 / 主任务聚合计数；窗口外 frozen=1 不再更新。
逆向/异常：
生成子任务失败 → 失败名单下载（部分成功）。
批量跟进失败 → 失败 Excel（部分成功）。
导入邮箱错误 → 错误文件下载（部分成功）。
下游短信/邮件失败 → 限流措施、确认是否需要/能否进行记录，可重试策略后续迭代（本期先不做）。
3.3 扩展性设计
任务类型与业务策略：task_type 枚举 + 策略接口（不同场景子任务快照字段、达成判定不同实现类）。
筛选条件：筛选、导入生成快照 非结构化存储，存 JSON（filter_payload、import_payload）
触达渠道：模板表按 channel_type 扩展；发送适配器接口隔离第三方实现。
配置：归因默认天数、单包上限等使用配置文件或数据库控制，避免改代码。
3.4 接口设计

| 以下为逻辑分组；正式环境请补充 YApi 链接、错误码表、QPS 预估。 |
|---|

YAPI待补充@曾嘉梁
人群包管理能力
人群包筛选生成
支持拆分规则：单包上限 5000，超出则按运营填写的名称后追加序号。
按邮箱导入
含邮箱合法性校验，并对“找不到注册用户”或“非主账号”等错误进行拦截，支持导出错误邮箱文件。
添加用户到指定人群包
生成快照，脱敏展示。
人群包内用户列表查询与导出
跟进任务能力（父任务 + 子任务）
任务管理
新建任务、任务列表、子任务列表（异常数据导出 / 含进度状态 / 达成状态筛选）。
子任务详情
支持查看子任务详情及历史跟进记录。
跟进子任务
支持短信 / 邮件模板触达，以及”电话联系“、“人工联系”等跟进方式。
任务状态管理
运营可手动将子任务，跟进状态修正为”跟进中“、“已完成”，并对归因窗到期后的冻结逻辑生效。
归因窗到期后的每日达成更新（定时任务）
归因窗内
每天跑数据更新达成状态 / 进度状态。
归因窗外
剩余子任务全部记录为 "失败"。
结果口径
支持“自动成功 / 人工成功 / 失败”等结果口径。
模板管理
邮件模板由运营创建（用于邮件发送内容渲染，对齐接口规范）
短信模板对接第三方（AWS）
短信模板由运营创建（用于邮件发送内容渲染，对齐接口规范）
短信模板对接第三方（国外颂量、国内aliyun）
非功能/安全/一致性
幂等：避免重复生成人群包/重复创建子任务/重复发送  (前端做好幂等@赖长宽)
数据一致性：归因窗冻结后不可被任务自动更新覆盖（需冲突策略）
安全与合规：快照脱敏、避免导出明文敏感字段（@赖长宽）参考发票模板
可靠性：定时任务可追踪、可回滚/可降级（可通过 XXL-Job 与开关控制）
3.5 Kafka 设计
无
3.6 MySQL 设计

| SQL DDL -- 1. 人群包主表 CREATE TABLE t_crm_audience_package (   id INT NOT NULL AUTO_INCREMENT PRIMARY KEY COMMENT '主键',   package_name VARCHAR(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '人群包名称，拆包时为原名加序号',   package_group_key VARCHAR(64) NOT NULL COMMENT '同一批拆分人群包的分组键',   split_seq INT NULL COMMENT '同一分组内拆包序号',   member_count INT NOT NULL DEFAULT 0 COMMENT '当前成员人数',   max_capacity INT NOT NULL DEFAULT 5000 COMMENT '单包人数上限',   creator_id INT NOT NULL COMMENT '创建人后台用户ID',   source_type TINYINT NOT NULL COMMENT '来源类型：0筛选生成 1邮箱导入',   filter_payload JSON NULL COMMENT '筛选条件快照JSON',   import_payload varchar(256) NULL COMMENT '导入URL',   creator_name varchar(20) NOT NULL COMMENT '创建人后台用户名字',   create_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',   update_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间' ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='CRM人群包';  drop table upseller.t_crm_audience_package_member  -- 2. 人群包成员表 CREATE TABLE t_crm_audience_package_member (   id INT NOT NULL AUTO_INCREMENT PRIMARY KEY COMMENT '主键',   package_id INT NOT NULL COMMENT '人群包ID',   source_type TINYINT NOT NULL DEFAULT 0 COMMENT '来源类型：0筛选生成 1邮箱导入 2手动添加',   puid INT NOT NULL COMMENT '用户PUID',   email varchar(100) DEFAULT NULL COMMENT '邮箱，明文存储，展示脱敏由前端处理',   phone varchar(50) DEFAULT NULL COMMENT '手机号，明文存储，展示脱敏由前端处理',   country VARCHAR(10) NULL COMMENT '国家二字码',   last_login_time DATETIME(3) NULL COMMENT '最近登录时间',   has_auth_shop smallint NULL COMMENT '是否已授权店铺：0否 1是',   auth_shop_count INT NULL COMMENT '授权店铺数，不含手工店铺',   period_type varchar(20) null comment '套餐周期',   resource_type varchar(10) NULL COMMENT '来源类型，例如：free、gift、pay、transfer',   package_level varchar(20) NULL COMMENT '套餐等级',   expired_package_level varchar(20) NULL COMMENT '过期套餐等级',   order_count INT NULL COMMENT '套餐过期前一个月(31天)订单量',   last_paid_time DATETIME(3) NULL COMMENT '最新套餐支付时间',   last_trade_status varchar(100) DEFAULT NULL COMMENT '最新套餐交易状态,agoing:进行中,finish:已完成,failed:已失败,cancel:已取消,EX',   currency varchar(10) DEFAULT NULL COMMENT '国家币种',   create_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',   update_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间' ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='人群包成员';  -- 3. 跟进主任务表 CREATE TABLE t_crm_follow_task (   id INT NOT NULL AUTO_INCREMENT PRIMARY KEY COMMENT '主键',   task_name VARCHAR(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '任务名称',   task_type smallint NOT NULL COMMENT '任务类型：0-套餐未续费 1-注册未授权等编码',   audience_package_id INT NOT NULL COMMENT '关联人群包ID',   package_created_at_snapshot DATETIME(3) NULL COMMENT '选人包时记录的人群包创建时间，用于24小时过期提示',   attribution_window_days INT NOT NULL DEFAULT 7 COMMENT '归因窗口天数',   responsor_id INT NULL COMMENT '责任人ID',   creator_id INT NOT NULL COMMENT '创建人ID',   sub_total INT NOT NULL DEFAULT 0 COMMENT '子任务总数',   sub_not_started INT NOT NULL DEFAULT 0 COMMENT '未开始子任务数',   sub_following INT NOT NULL DEFAULT 0 COMMENT '跟进中子任务数',   sub_completed INT NOT NULL DEFAULT 0 COMMENT '已完成子任务数',   sub_success_auto INT NOT NULL DEFAULT 0 COMMENT '成功自动子任务数',   sub_success_manual INT NOT NULL DEFAULT 0 COMMENT '成功人工跟进子任务数',   sub_failed INT NOT NULL DEFAULT 0 COMMENT '失败子任务数',   create_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',   update_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间' ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='CRM跟进主任务';  -- 4. 跟进子任务表 CREATE TABLE t_crm_follow_subtask (   id INT NOT NULL AUTO_INCREMENT PRIMARY KEY COMMENT '主键',   task_id INT NOT NULL COMMENT '主任务ID',   puid INT NOT NULL COMMENT '用户PUID',   responsor_id INT NULL COMMENT '子任务责任人后台用户ID',   progress_id INT NULL COMMENT '子任务跟进人后台用户ID',      contact_method_type smallint NULL COMMENT '跟进方式：0-邮件 1-短信 2-电话 3-人工',   progress_status smallint default 0 COMMENT '进度状态：0-未开始 1-跟进中 2-已完成 3-取消',   outcome_status smallint NULL COMMENT '达成状态：0-自动成功 1-人工成功 2-失败',   follow_tag VARCHAR(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '跟进标签',   remark VARCHAR(512) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '备注',   subtask_start_time DATETIME(3) NULL COMMENT '子任务首次进入跟进时间，用于区分自动成功与人工成功',   task_deadline_time DATETIME(3) NOT NULL COMMENT '归因截止时间',   frozen TINYINT NOT NULL DEFAULT 0 COMMENT '是否已冻结：1超过归因窗口不再更新',    register_time DATETIME(3) NULL COMMENT '注册时间',   last_login_time DATETIME(3) NULL COMMENT '最近登录时间',   country VARCHAR(10) NULL COMMENT '国家',      before_package_level VARCHAR(32) NULL COMMENT '任务前套餐等级',   package_expire_time DATETIME(3) NULL COMMENT '任务前套餐到期日',   package_expire_days INT NULL COMMENT '套餐已过期天数',   after_package_level VARCHAR(32) NULL COMMENT '任务后首次续费套餐等级',   after_renew_time DATETIME(3) NULL COMMENT '任务后首次续费时间',      before_auth_shop_count INT NULL COMMENT '授权店铺数，注册未授权场景',   after_auth_shop_time DATETIME(3) NULL COMMENT '跟进后首次授权店铺日期',    create_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',   update_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间' ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='CRM跟进子任务';  drop table upseller.t_crm_follow_record  -- 5. 跟进记录表 CREATE TABLE t_crm_follow_record (   id INT NOT NULL AUTO_INCREMENT PRIMARY KEY COMMENT '主键',   task_id INT NOT NULL COMMENT '主任务ID',   subtask_id INT NOT NULL COMMENT '子任务ID',   task_name VARCHAR(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '任务名称',   puid INT NOT NULL COMMENT '用户PUID',   follow_time DATETIME(3) NOT NULL COMMENT '运营填写的跟进发生时间',   responsor_id INT NULL COMMENT '子任务责任人后台用户ID',    follower_id INT NOT NULL COMMENT '跟进人后台用户ID',   contact_method_type smallint NOT NULL COMMENT '跟进方式：0-邮件 1-短信 2-电话 3-人工',   template_id INT NULL COMMENT '使用的短信或邮件模板ID',   progress_status smallint NOT NULL COMMENT '提交时的进度状态：0-未开始 1-跟进中 2-已完成 3-取消',   follow_tag VARCHAR(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '跟进标签',   remark VARCHAR(512) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '备注',   create_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '录入时间',   update_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间' ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='CRM跟进记录';  -- 6. 消息模板表 CREATE TABLE t_crm_message_template (   id INT NOT NULL AUTO_INCREMENT PRIMARY KEY COMMENT '主键',   language varchar(32) DEFAULT NULL COMMENT '语言',   channel_type VARCHAR(16) NOT NULL COMMENT '渠道：0-邮件 1-短信',   name VARCHAR(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '模板名称',   third_party_code VARCHAR(128) NULL COMMENT '短信第三方模板编码',   subject VARCHAR(1000) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '邮件主题',   body MEDIUMTEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '邮件正文或模板内容说明',   status TINYINT NOT NULL DEFAULT 1 COMMENT '状态： 0停用 1启用',   creator_id INT NULL COMMENT '创建人后台用户ID',   create_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',   update_time DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3) ON UPDATE CURRENT_TIMESTAMP(3) COMMENT '更新时间' ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COMMENT='CRM短信邮件模板'; |
|---|

ER 关系（逻辑）：
t_crm_audience_package 1 — N t_crm_audience_package_member
t_crm_audience_package 1 — N t_crm_follow_task（业务上多任务可引用历史包，以产品规则为准）
t_crm_follow_task 1 — N t_crm_follow_subtask
t_crm_follow_subtask 1 — N t_crm_follow_record
t_crm_message_template 独立，跟进记录可选 template_id
表结构：以已定稿 DDL 为准（6 张表：t_crm_audience_package、t_crm_audience_package_snapshot、t_crm_audience_package_member、t_crm_follow_task、t_crm_follow_subtask、t_crm_follow_record、t_crm_message_template）。
表默认 utf8，敏感长文本列 utf8mb4；create_time / update_time。
选型说明：业务表与 CRM 表分离，便于权限与备份策略；快照列化便于列表筛选与索引；不加外键以利于分片与批量导入。
3.7 数据清洗
无
3.8 Redis 设计
可选：
分布式锁：人群生成、批量子任务创建防重入（key 示例：crm:audience:gen:{operatorId}，TTL 分钟级）。
四、预期风险
点击图片可查看完整电子表格
五、部署方案
5.1 上线方案
待开发@曾嘉梁@赖长宽补充
5.2 降级方案
代码回滚到上一版本；
5.3 灰度方案
无
开发时间：
后端：5天。4.3~4.9
前端：5天。4.3~4.9
联调：1.5天。4.10~4.13
测试：5天。4.15~4.20
上线：4.21

| flowchart TD     A[POST /api/crm-clue-data/save<br/>CrmDataExportSaveVo] --> B{RIGHT_91 权限}     B -->|否| Z[返回无权限]     B -->|是| C[组装 CrmDataExport<br/>列表字段转逗号串]     C --> D[dealCrmClueDataBaseUserData]     D --> D1[时间补全 语言规范化]     D1 --> D2{平台 / hasShop?}     D2 -->|是| D2a[shopDao 查 shopPuidList<br/>必要时提前空结果返回]     D2 -->|否| D3     D2a --> D3{invoiceType?}     D3 -->|是| D3a[开票 DAO 取 invoicePuidList<br/>必要时提前空结果返回]     D3 -->|否| D4     D3a --> D4[国家 unknown / noLogin / 套餐等拆 List]     D4 --> E[userDao.findUserList<br/>UserMapper 动态 SQL]     E --> F{有 User?}     F -->|否| G[返回空列表 → save 返回 数据不存在]     F -->|是| H[查店铺 / IP / 备注<br/>组装 CrmClueExportUserVo]     H --> I{shopMin 且 shopMax 都有?}     I -->|是| I1[按 shopNum 内存过滤]     I -->|否| J     I1 --> J{importNum 非空?}     J -->|是| J1[limit N]     J -->|否| K     J1 --> K[返回用户列表给 save]     K --> L{IAM 审批提交成功?}     L -->|否| M[抛 ServiceException]     L -->|是| N[insert CrmDataExport<br/>企微通知]     N --> O[成功] |
|---|
