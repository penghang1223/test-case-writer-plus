| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 边缘 |  |  |  | 2026-01-26 |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

边缘

2026-01-26

# 一、项目背景

## 背景介绍

目前48460用户在导入采购发票之后进行采购退票，由于开采购退票的公司使用simple税种退票IPI是纳入ICMS计算并且不能单独列IPI税费，此时采购发票的ICMS是不包含IPI，但是采购退票的退票中ICMS是包含IPI，需要增加一个其他附加费用的编辑展示，并且退票的时候选择销售终端为0，允许用户手动编辑其他附加费（把IPI纳入其他附加费用）用并备注说明

采购发票的key35260305388725000384550110003576561681581304
XML文件：

[附件: 35260305388725000384550110003576561681581304-NFe.xml]

开具的采购退票的key：42260359995566000143550030000057871699073101
XML文件：

[附件: 42260359995566000143550030000057871699073101.xml]

![RgfOdLmSJoMN.png](images/RgfOdLmSJoMN.png)

正确的退票文件

[附件: Leandro发票 Gmail - Chamado nº_ #0326-009764 ref. Customer Success - SAC - Lojista - Clique e Resolve - Buba e Buba Care.pdf]

![ULtedzDLyodJ.png](images/ULtedzDLyodJ.png)

![IJHTdudrVofq.png](images/IJHTdudrVofq.png)

价值：

适配当前销售终端为B端并希望IPI不要纳入ICMS的用户诉求，开放其他金额字段进行填写并补充手动填写发票备注满足税局的审核

# 二、需求说明

在采购发票点击退票的弹窗中增加“其他信息补充”模块

其中包含：销售终端，其他费用金额，发票备注3个字段，具体解释内容如下

![Nt7Hd64Cmoda.png](images/Nt7Hd64Cmoda.png)

| 字段 | 说明 | 对应xml字段 | 图片说明 | 销售终端 | 必填，根据采购发票的indFinal的值，默认选择对应的选项，允许用户修改例如采购发票的indFinal=0，则退票的销售终端默认选择“转售或工业化交易”采购发票的indFinal=1，则退票的销售终端默认选择“销售最终消费者” | indFinal |  | 其他费用金额 | 非必填，未填写默认为0，填写最多13位整数，小数位2个填写的值会展示在xml的total节点下vOutro字段中，并更新vNF值的计算结果Danfe中OUTRAS DESPESAS字段 | vOutro |  | 发票备注 | 非必填，未填写默认为空，不展示此字段填写最多5000字，不限制填文字格式填写的值会展示在infAdic节点下infCpl字段中Danfe中Inf. Contribuinte字段备注与现有税种备注，先展示此处填写的内容 | infCpl |  |
字段

说明

对应xml字段

图片说明

销售终端

- 必填，根据采购发票的indFinal的值，默认选择对应的选项，允许用户修改
- 例如采购发票的indFinal=0，则退票的销售终端默认选择“转售或工业化交易”
- 采购发票的indFinal=1，则退票的销售终端默认选择“销售最终消费者”
indFinal

![OEZodsk0zo5P.png](images/OEZodsk0zo5P.png)

其他费用金额

- 非必填，未填写默认为0，
- 填写最多13位整数，小数位2个
- 填写的值会展示在xml的total节点下vOutro字段中，并更新vNF值的计算结果
- Danfe中OUTRAS DESPESAS字段
vOutro

![Z2yDdb6p9ob6.png](images/Z2yDdb6p9ob6.png)

![NmtUdkz4eoJY.png](images/NmtUdkz4eoJY.png)

发票备注

- 非必填，未填写默认为空，不展示此字段
- 填写最多5000字，不限制填文字格式
- 填写的值会展示在infAdic节点下infCpl字段中
- Danfe中Inf. Contribuinte字段
- 备注与现有税种备注，先展示此处填写的内容
infCpl

![GqdJdtFuboCU.png](images/GqdJdtFuboCU.png)

![VxhSdNOvco7h.png](images/VxhSdNOvco7h.png)

历史数据：

功能上线后：当前所有采购发票中—已导入的发票点击“退票”操作后的弹窗均展示新增的“其他信息补充”模块

# 三、非功能需求

请按表格填写

| 需求项 | 是/否 | 具体说明 | 系统日志 | 是 |  | 统计需求 | 否 |  | 导入/导出字段变化 | 否 |  | 重跑数据/追溯数据 | 否 |  | 定时任务 | 否 |  | VIP功能限制 | 否 |  | 权限变更 | 否 |  | 店铺授权范围变更 | 否 |  | 撰写帮助文档 | 否 |  | 资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收 | 否 |  | 运营推广 | 否 |  | 灰度测试 | 否 |  |
需求项

是/否

具体说明

系统日志

是

统计需求

否

导入/导出字段变化

否

重跑数据/追溯数据

否

定时任务

否

VIP功能限制

否

权限变更

否

店铺授权范围变更

否

撰写帮助文档

否

资损场景，上线前提前通知运营关注用户&产品alpha 找用户验收

否

运营推广

否

灰度测试

否

