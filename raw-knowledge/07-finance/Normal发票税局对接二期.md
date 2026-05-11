⽂档作者：胡雯彬

评审时间：2023-09-18

参与评审：胡海金、张露、李赛辉、王通明、胡雯彬

1. 需求概述
1.1 背景
根据产品规划，对接二期
1.2 需求⽂档
/https://www.tapd.cn/66310825/markdown_wikis/show/?qy_private_corpid=#1166310825001007079/

1.3 TAPD链接
【【订单】Normal发票税局对接二期】
/https://www.tapd.cn/66310825/prong/stories/view/1166310825001038145/

1.4 影响范围

税种更新、开票、巴西税局重新开票/退票、FCP管理、打印发票

1. 技术⽅案
2.1 涉及技术和服务
技术：Java、XXL-Job、MySQL、Redis等
服务：app、定时
第三⽅：巴西税局
2.2 架构图/流程图/思维导图等

![TEeNddvL2ok3.png](images/TEeNddvL2ok3.png)

2.3 数据库ER图

2.4 数据库表设计
ALTER TABLE upseller_00.t_user_fcp_tax
ADD COLUMN fcp_st_custom_tax double NULL COMMENT 'FCP-ST自定义税率' AFTER is_fcp,
ADD COLUMN has_fcp_st_custom SMALLINT(1) NULL COMMENT '是否自定义FCP-ST' AFTER fcp_st_custom_tax,
ADD COLUMN has_fcp_st SMALLINT(1) NULL COMMENT '是否开启FCP-ST' AFTER has_fcp_st_custom;

2.5 性能评估

目前查询的表较多,处理逻辑复杂，对开票时间有一定的影响

2.6 灰度⽅案
灰度⽤⼾: normal 一期切换用户16709、14277、6379、22578、17416、16236、7427、14220、17429
二期用户待定
灰度⽅案：手动切换用户开票账号类型
配置项：InvoiceAccountService类
增加INVOICE_BR_NORMAL_ACCOUNT_ID 的发票账号id
public static final List<Long> INVOICE_BR_NORMAL_ACCOUNT_ID = Lists.newArrayList(1161L);

1. 接⼝设计
3.1 主项⽬接⼝
无新增
3.2 XXX服务接⼝
内部的服务接⼝，包括其他业务线的接⼝
3.3 第三⽅接⼝
Webmaniabr
更新公司
https://webmaniabr.com/api/nfe/empresa/
POST
更新税种信息
/https://webmaniabr.com/api//nfe/classe-imposto//
POST

巴西税局
http://www.portalfiscal.inf.br/nfe

1. 数据处理
4.1 初始化数据

t_fcp_tax

4.2 历史数据

无

4.3 定时任务

1. 开发周期
5.1 ⼈⼒和排期
[嵌入表格]

1. 上线⽅案
注：可在开发完成后补充！
6.1 新增/修改数据库表

⻅上⾯数据库表设计，如果没有可填：⽆

6.2 权限配置

6.3 上线服务和顺序

先上app再上定时

6.4 定时任务

⽆

上线后增加XXL-Job定时任务，配置如下：

[嵌入表格]

6.5 执⾏脚本

⽆

1. 待办清单
可⽤于记录开发过程中遇到的问题和待办事项，防⽌遗忘，并标记待处理⼈和处理状态。
