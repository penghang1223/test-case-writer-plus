# 图片分析结果

> 分析时间: 2026-05-08
> 图片总数: 10 张
> 状态: 已完成AI视觉分析

---

## 图片总览

| 序号 | 文件名 | 类型 | 关键内容摘要 |
|------|--------|------|--------------|
| 1 | feishu/feishu_A2MXd5lEloKW.png | 系统截图 | DANFE发票显示采购发票与退票ICMS计算不一致问题 |
| 2 | feishu/feishu_AF63dfB3Gozn.png | UI界面 | 采购退票弹窗"其他信息补充"模块概览 |
| 3 | feishu/feishu_DFukdE6mooon.png | UI界面 | 订单详情页Consumidor final字段展示与编辑 |
| 4 | feishu/feishu_DRUqd5PH2ozF.png | 文档截图 | DANFE中OUTRAS DESPESAS字段展示 |
| 5 | feishu/feishu_FYyvd6ox8oZR.png | UI界面 | 创建/编辑手工单页面Consumidor final复选框 |
| 6 | feishu/feishu_OOSTdvPLco3k.png | XML/数据截图 | XML total节点下vOutro字段位置示意 |
| 7 | feishu/feishu_SHaMdeeLGoK4.png | 文档截图 | DANFE中Inf. Contribuinte（发票备注）字段详情 |
| 8 | feishu/feishu_SzGCduvQMoMQ.png | 文档截图 | infAdic节点下infCpl字段在DANFE中的展示 |
| 9 | feishu/feishu_TOtddfNAOoht.png | UI界面 | 销售终端字段详情：下拉选项"Consumidor final"/"Revenda ou Uso industrial" |
| 10 | feishu/feishu_VxdSdTpzbo1x.png | 流程图 | indFinal税务决策流程图（IPI是否计入ICMS税基） |

---

## 详细分析

### 1. feishu_VxdSdTpzbo1x.png — 税务决策流程图

**来源参考**: 背景介绍部分
**类型**: 流程图/决策树
**关键内容**:
- 展示indFinal字段如何决定税务计算逻辑
- **indFinal = 1（Final Consumer/最终消费者）**: IPI 计入 ICMS 税基计算
- **indFinal = 0（Resale or Industrial use/转售或工业用途）**: IPI 不计入 ICMS 税基
- 这是巴西税收规则的核心逻辑：避免对转售方双重征税
- 流程图中包含决策判断节点和对应的税务处理分支

**提取的业务规则**:
- indFinal=1 → IPI 计入 ICMS 基数（双重征税场景）
- indFinal=0 → IPI 不计入 ICMS 基数（避免双重征税）
- indFinal 是巴西 NF-e XML 中的关键字段

**测试含义**: 需要针对不同 indFinal 值设计ICMS计算验证用例

---

### 2. feishu_A2MXd5lEloKW.png — DANFE发票ICMS不一致问题

**来源参考**: 背景介绍部分
**类型**: 系统截图/DANFE文档
**关键内容**:
- 展示实际业务问题：采购发票与采购退票的ICMS计算不一致
- 采购发票的ICMS不包含IPI
- 但采购退票的ICMS却包含了IPI
- 这是用户反馈的真实bug场景
- 涉及公司使用simple税种退票时IPI纳入ICMS计算

**提取的业务规则**:
- 采购发票与退票的ICMS计算规则必须一致
- simple税种退票时IPI纳入ICMS计算是问题根源
- 需要增加"其他附加费用"编辑功能来修正此问题

**测试含义**: 需要验证采购发票与退票的ICMS计算一致性

---

### 3. feishu_DFukdE6mooon.png — 订单详情页Consumidor final字段

**来源参考**: 需求说明 - 订单增加"销售终端"设置
**类型**: UI界面截图
**关键内容**:
- 订单详情页面展示"Consumidor final"字段
- 字段值显示为: "Final Consumer" 或 "Resale or Industrial use"
- 字段旁边有编辑按钮（铅笔图标）
- 字段位于收件人地址信息区域
- 仅当"州税号（IE）"字段有值时才展示此字段

**提取的业务规则**:
- Consumidor final字段在订单详情页可见
- 默认值为 Final Consumer
- 可通过编辑按钮修改
- 字段可见性依赖IE字段是否有值

**测试含义**: 需要验证字段展示条件、默认值、编辑功能

---

### 4. feishu_FYyvd6ox8oZR.png — 创建/编辑手工单页面Consumidor final复选框

**来源参考**: 需求说明 - 订单增加"销售终端"设置
**类型**: UI界面截图
**关键内容**:
- 创建/编辑手工单页面展示"Consumidor final"复选框
- 复选框默认勾选状态 → 对应 Final Consumer
- 取消勾选 → 对应 Resale or Industrial use
- 该选项仅在满足条件时出现：勾选"需要开票（NF-E）" 且 Tax number类型为CNPJ
- 收件人信息区域展示

**提取的业务规则**:
- Consumidor final以复选框形式出现在手工单页面
- 默认勾选 = Final Consumer
- 取消勾选 = Resale or Industrial use
- 显示条件：需要开票(NF-E)=勾选 AND Tax type=CNPJ

**测试含义**: 需要验证复选框的显示条件、默认状态、取消勾选的影响

---

### 5. feishu_AF63dfB3Gozn.png — 采购退票弹窗"其他信息补充"模块

**来源参考**: 需求说明 - 采购退票弹窗
**类型**: UI界面截图
**关键内容**:
- 采购退票弹窗中新增"其他信息补充"模块
- 包含3个字段：
  1. **销售终端**（必填）: 下拉选择，默认从采购发票indFinal继承
  2. **其他费用金额**（非必填）: 数值输入，默认0，最多13位整数+2位小数
  3. **发票备注**（非必填）: 文本输入，最多5000字
- 模块位于退票弹窗底部区域

**提取的业务规则**:
- 退票时允许用户补充/修改销售终端信息
- 其他费用金额会写入XML的vOutro字段
- 发票备注会写入XML的infCpl字段
- 销售终端默认值从原采购发票的indFinal继承

**测试含义**: 需要验证模块字段展示、默认值、输入校验、XML映射

---

### 6. feishu_TOtddfNAOoht.png — 销售终端字段详情

**来源参考**: 需求说明 - 退票弹窗字段说明
**类型**: UI界面截图/字段说明
**关键内容**:
- 销售终端下拉选项包含两个值：
  - "Consumidor final"（最终消费者）
  - "Revenda ou Uso industrial"（转售或工业用途）
- 该字段为必填项
- 默认值根据采购发票indFinal决定：
  - indFinal=0 → 默认"转售或工业用途"
  - indFinal=1 → 默认"最终消费者"
- 对应XML字段: indFinal

**提取的业务规则**:
- 销售终端只有两个枚举值
- 默认值由原采购发票indFinal自动映射
- 用户可手动修改

**测试含义**: 需要验证枚举值、默认值映射逻辑、用户修改后的影响

---

### 7. feishu_OOSTdvPLco3k.png — XML total节点vOutro字段

**来源参考**: 需求说明 - 其他费用金额字段说明
**类型**: XML结构/数据截图
**关键内容**:
- 展示XML中total节点下的vOutro字段位置
- vOutro字段用于存储"其他费用金额"
- 该字段会影响vNF（发票总额）的计算结果
- 对应DANFE中的"OUTRAS DESPESAS"字段

**提取的业务规则**:
- vOutro ∈ total 节点
- vOutro值会影响vNF计算公式
- 输入限制: 最多13位整数，2位小数

**测试含义**: 需要验证XML字段写入、vNF计算更新

---

### 8. feishu_DRUqd5PH2ozF.png — DANFE中OUTRAS DESPESAS字段

**来源参考**: 需求说明 - 其他费用金额字段说明
**类型**: DANFE文档截图
**关键内容**:
- DANFE（巴西电子发票辅助文档）中的OUTRAS DESPESAS字段
- 该字段对应XML中的vOutro值
- 展示在DANFE的金额汇总区域
- 用于显示其他附加费用金额

**提取的业务规则**:
- DANFE的OUTRAS DESPESAS = XML的vOutro
- 用户填写的其他费用金额会在DANFE中可见

**测试含义**: 需要验证DANFE字段展示与XML值的对应关系

---

### 9. feishu_SzGCduvQMoMQ.png — infAdic节点infCpl字段

**来源参考**: 需求说明 - 发票备注字段说明
**类型**: XML结构/文档截图
**关键内容**:
- 展示XML中infAdic节点下的infCpl字段位置
- infCpl字段用于存储"发票备注"内容
- 该字段对应DANFE中的"Inf. Contribuinte"字段
- 备注与现有税种备注的展示优先级：先展示用户填写的备注内容

**提取的业务规则**:
- infCpl ∈ infAdic 节点
- 最多5000字符，不限制文字格式
- 备注展示优先级：用户备注 > 税种备注

**测试含义**: 需要验证备注字段写入XML、DANFE展示、备注优先级

---

### 10. feishu_SHaMdeeLGoK4.png — DANFE中Inf. Contribuinte字段详情

**来源参考**: 需求说明 - 发票备注字段说明
**类型**: DANFE文档截图
**关键内容**:
- DANFE中Inf. Contribuinte字段的详细展示
- 对应XML的infAdic.infCpl字段
- 用于展示发票备注内容
- 展示位置在DANFE底部附加信息区域

**提取的业务规则**:
- DANFE的Inf. Contribuinte = XML的infCpl
- 用户填写的备注会在DANFE中展示

**测试含义**: 需要验证DANFE备注字段展示与XML值的对应关系

---

## 关键测试场景汇总

### UI测试场景（~8个）
| # | 场景 | 关联图片 | 优先级 |
|---|------|----------|--------|
| 1 | 订单详情页：IE字段有值时展示Consumidor final字段及编辑按钮 | #3 | P0 |
| 2 | 订单详情页：IE字段为空时不展示Consumidor final字段 | #3 | P1 |
| 3 | 创建手工单：NF-E勾选+CNPJ时展示Consumidor final复选框 | #4 | P0 |
| 4 | 创建手工单：不满足条件时不展示Consumidor final复选框 | #4 | P1 |
| 5 | 创建手工单：Consumidor final复选框默认勾选 | #4 | P0 |
| 6 | 采购退票弹窗："其他信息补充"模块展示（3个字段） | #5 | P0 |
| 7 | 销售终端下拉：两个枚举值正确展示 | #6 | P0 |
| 8 | 非BR/US站点不展示销售终端相关字段 | - | P1 |

### 数据/XML测试场景（~7个）
| # | 场景 | 关联图片 | 优先级 |
|---|------|----------|--------|
| 1 | indFinal=1 → XML中正确设置indFinal=1 | #1, #6 | P0 |
| 2 | indFinal=0 → XML中正确设置indFinal=0 | #1, #6 | P0 |
| 3 | vOutro字段正确写入XML total节点 | #7 | P0 |
| 4 | vOutro影响vNF计算结果 | #7 | P0 |
| 5 | infCpl字段正确写入XML infAdic节点 | #9 | P0 |
| 6 | DANFE中OUTRAS DESPESAS展示vOutro值 | #8 | P1 |
| 7 | DANFE中Inf. Contribuinte展示infCpl值 | #10 | P1 |

### 业务逻辑测试场景（~5个）
| # | 场景 | 关联图片 | 优先级 |
|---|------|----------|--------|
| 1 | indFinal=1 → IPI计入ICMS税基 | #1 | P0 |
| 2 | indFinal=0 → IPI不计入ICMS税基 | #1 | P0 |
| 3 | ICMSUFDest三合一条件拼装规则 | #1 | P0 |
| 4 | 退票销售终端默认值从采购发票indFinal继承 | #5, #6 | P0 |
| 5 | 采购发票与退票ICMS计算一致性验证 | #2 | P0 |

### 边界/异常测试场景（~3个）
| # | 场景 | 关联图片 | 优先级 |
|---|------|----------|--------|
| 1 | 其他费用金额：最大13位整数+2位小数边界值 | #7 | P1 |
| 2 | 发票备注：5000字符上限边界值 | #9 | P1 |
| 3 | 历史数据：上线前采购发票退票弹窗展示新模块 | #5 | P1 |

**总计: ~23个测试场景**
