# 【发票-B+】订单添加"销售终端"选项

## 一、项目背景

### 背景介绍

目前有用户反馈了发票买家/接受方为CNPJ的时候，因为买家是转售方，IPI不应该计入ICMS的税基进行计算ICMS的税额。需要在系统中增加销售终端的选项，来判断买家是转售方还是最终消费者，以及对应的XML字段的变动相关规则。

**核心税务规则**：
- 转售方：IPI不计入ICMS税基（避免双重征税）
- 最终消费者：IPI计入ICMS税基

## 二、需求说明

### 2.1 订单增加"销售终端"设置（只有BR,US站点）

**订单详情页**：
- 当收件人地址中"州税号（IE）"字段有值时，下方展示消费终端字段及编辑按钮
- Consumidor final默认值为：Final Consumer
- 取消勾选或选择"Resale or Industrial use"时，值变为：Resale or Industrial use

**创建/编辑手工单页**：
- 勾选"需要开票（NF-E）"且Tax number类型选择CNPJ时，展示"Consumidor final"选项
- "Consumidor final"默认勾选 → Final Consumer
- 取消勾选 → Resale or Industrial use

### 2.2 不同的销售终端影响

**ICMSUFDest节点拼装条件（三合一）**：
- 跨州交易：idDest = 2 (Operação interestadual)
- 终端消费者：indFinal = 1 (Consumidor final)
- 非ICMS纳税人：indIEDest = 9 (Não Contribuinte)

**indFinal = 0 逻辑**：买家还会把商品再次销售，不需要替目的地州预扣税款。

### 2.3 simple发票的ICMS计算调整

- indFinal=0：IPI不计入ICMS税基
- indFinal=1：IPI计入ICMS税基

### 2.4 Normal发票的ICMS计算调整

- 同上规则

### 2.5 采购发票退票"其他信息补充"模块

退票弹窗中新增3个字段：

| 字段 | 必填 | 说明 | XML字段 |
|------|------|------|---------|
| 销售终端 | 必填 | 根据采购发票indFinal默认，允许修改 | indFinal |
| 其他费用金额 | 非必填 | 默认0，最多13位整数+2位小数 | vOutro |
| 发票备注 | 非必填 | 默认空，最多5000字 | infCpl |

### 2.6 历史数据处理

功能上线后：所有采购发票点击"退票"均展示"其他信息补充"模块

### 2.7 操作日志

| 功能 | 操作 | 日志格式 |
|------|------|----------|
| 创建手工单 | 创建 | 创建:[店铺:{store name};手工订单:{orderid};销售终端:{最终消费者/转售};创建成功] |
| 编辑手工单 | 编辑 | 编辑:[店铺:{store name};手工订单:{orderid};销售终端:{最终消费者/转售};编辑成功] |
| 订单详情 | 编辑 | 编辑:[订单:xxx;...;销售终端:{最终消费者/转售}] |

## 三、非功能需求

- 系统日志：是
- 统计需求：否
- 导入/导出字段变化：否
- 重跑数据/追溯数据：否
- 定时任务：否
- VIP功能限制：否
- 权限变更：否
