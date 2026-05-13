# 图片AI视觉分析结果（降级模式 - 基于PRD文本描述推断）

> **说明**：AI视觉分析服务不可用，采用降级模式。以下分析基于PRD文档中对图片的文字描述和字段说明推断。

## 图片分类总览表

| 序号 | 文件名 | 来源 | 类型 | 状态 |
|------|--------|------|------|------|
| 1 | feishu_VxdSdTpzbo1x.png | 飞书 | 界面截图/税务说明 | 降级分析 |
| 2 | feishu_A2MXd5lEloKW.png | 飞书 | 界面截图（采购退票问题） | 降级分析 |
| 3 | feishu_DFukdE6mooon.png | 飞书 | 界面截图（订单详情-销售终端） | 降级分析 |
| 4 | feishu_FYyvd6ox8oZR.png | 飞书 | 界面截图（手工单创建页-Consumidor final） | 降级分析 |
| 5 | feishu_AF63dfB3Gozn.png | 飞书 | 界面截图（退票弹窗-其他信息补充） | 降级分析 |
| 6 | feishu_TOtddfNAOoht.png | 飞书 | 界面截图（销售终端字段说明） | 降级分析 |
| 7 | feishu_OOSTdvPLco3k.png | 飞书 | 界面截图（其他费用金额字段说明） | 降级分析 |
| 8 | feishu_DRUqd5PH2ozF.png | 飞书 | 界面截图（Danfe-OUTRAS DESPESAS） | 降级分析 |
| 9 | feishu_SzGCduvQMoMQ.png | 飞书 | 界面截图（发票备注字段说明） | 降级分析 |
| 10 | feishu_SHaMdeeLGoK4.png | 飞书 | 界面截图（Danfe-Inf. Contribuinte） | 降级分析 |

---

## 图片1：税务规则说明图（feishu_VxdSdTpzbo1x.png）

**类型**：税务规则说明/界面截图
**用途**：说明IPI是否计入ICMS税基的规则

**核心元素**：
- 展示两种场景：买家为转售方 vs 最终消费者
- 转售方：IPI不计入ICMS税基
- 最终消费者：IPI计入ICMS税基

**测试场景**：
- CNPJ类型买家的ICMS计算差异
- indFinal=0 vs indFinal=1的税额计算

---

## 图片2：采购退票问题截图（feishu_A2MXd5lEloKW.png）

**类型**：问题复现截图
**用途**：展示当前采购退票中ICMS计算错误的问题

**核心元素**：
- 采购发票key: 35260305388725000384550110003576561681581304
- 采购退票key: 42260359995566000143550030000057871699073101
- simple税种退票时IPI纳入ICMS计算的问题

**测试场景**：
- simple税种退票的ICMS计算验证
- 其他附加费用手动编辑

---

## 图片3：订单详情-销售终端展示（feishu_DFukdE6mooon.png）

**类型**：界面截图
**用途**：订单详情中销售终端字段展示

**核心元素**：
- 收件人地址区域
- 州税号（IE）字段
- 消费终端字段
- 编辑按钮
- Consumidor final值：Final Consumer 或 Resale or Industrial use

**测试场景**：
- IE字段有值时展示消费终端
- 默认值Final Consumer
- 编辑切换为Resale or Industrial use

---

## 图片4：手工单创建页-Consumidor final选项（feishu_FYyvd6ox8oZR.png）

**类型**：界面截图
**用途**：创建/编辑手工单页面中Consumidor final选项

**核心元素**：
- 需要开票（NF-E）勾选框
- Tax number类型选择（CNPJ）
- Consumidor final选项（默认勾选）
- 勾选状态与字段值映射关系

**测试场景**：
- NF-E勾选 + CNPJ类型 → 展示Consumidor final
- 默认勾选 → Final Consumer
- 取消勾选 → Resale or Industrial use

---

## 图片5：采购退票弹窗-其他信息补充（feishu_AF63dfB3Gozn.png）

**类型**：界面截图
**用途**：退票弹窗中新增的"其他信息补充"模块

**核心元素**：
- 销售终端（必填）
- 其他费用金额（非必填，默认0）
- 发票备注（非必填，默认空）

**测试场景**：
- 退票弹窗展示三个字段
- 销售终端默认值根据采购发票indFinal
- 其他费用金额格式校验
- 发票备注长度校验

---

## 图片6：销售终端字段说明（feishu_TOtddfNAOoht.png）

**类型**：字段说明截图
**用途**：销售终端字段的详细解释

**核心元素**：
- 必填字段
- 对应xml字段：indFinal
- indFinal=0 → 转售或工业化交易
- indFinal=1 → 销售最终消费者

**测试场景**：
- indFinal默认值映射
- 允许用户修改

---

## 图片7：其他费用金额字段说明（feishu_OOSTdvPLco3k.png）

**类型**：字段说明截图
**用途**：其他费用金额字段说明

**核心元素**：
- 非必填，默认0
- 最多13位整数，小数位2个
- 对应xml字段：vOutro
- 影响vNF计算结果
- Danfe中OUTRAS DESPESAS字段

**测试场景**：
- 边界值测试：13位整数 + 2位小数
- 未填写默认0
- XML中vOutro字段验证

---

## 图片8：Danfe OUTRAS DESPESAS展示（feishu_DRUqd5PH2ozF.png）

**类型**：Danfe截图
**用途**：展示Danfe中OUTRAS DESPESAS字段

**测试场景**：
- Danfe中正确显示OUTRAS DESPESAS值

---

## 图片9：发票备注字段说明（feishu_SzGCduvQMoMQ.png）

**类型**：字段说明截图
**用途**：发票备注字段说明

**核心元素**：
- 非必填，默认空
- 最多5000字
- 对应xml字段：infCpl（infAdic节点下）
- Danfe中Inf. Contribuinte字段
- 与现有税种备注的展示顺序

**测试场景**：
- 5000字长度边界
- 未填写时不展示
- XML中infCpl字段验证

---

## 图片10：Danfe Inf. Contribuinte展示（feishu_SHaMdeeLGoK4.png）

**类型**：Danfe截图
**用途**：展示Danfe中Inf. Contribuinte字段

**测试场景**：
- Danfe中正确显示备注内容

---

## 关键UI断言总结

| UI断言 | 映射场景 |
|--------|----------|
| 订单详情IE字段有值 → 展示消费终端字段 | 图片3 |
| 手工单NF-E + CNPJ → 展示Consumidor final选项 | 图片4 |
| Consumidor final默认勾选 → Final Consumer | 图片4 |
| 取消勾选Consumidor final → Resale or Industrial use | 图片3,4 |
| 退票弹窗展示"其他信息补充"模块 | 图片5 |
| 销售终端根据indFinal默认选择 | 图片6 |
| 其他费用金额格式：最多13位整数+2位小数 | 图片7 |
| 发票备注最多5000字 | 图片9 |
| XML中vOutro字段更新 | 图片7 |
| XML中infCpl字段更新 | 图片9 |
| Danfe中OUTRAS DESPESAS展示 | 图片8 |
| Danfe中Inf. Contribuinte展示 | 图片10 |
