## 背景

配合公司去挖掘现有AI开发工具对开发效率的提升程度，所以本次实践是通过需求+Cursor开发实践，来获取提效数据

## 目标

最大程度交由Cursor自主识别和开发整个需求内容，记录完成度和提效比例

## 实践内容

### plan+skill和agent+skill生成方法效果对比

plan+skill（product-doc-to-code）弱于agent+skill（product-doc-to-code）：需求如下

![WsYgdJ8TioFx.png](images/WsYgdJ8TioFx.png)

plan+skill效果

![Ff3NdTcNyo9h.png](images/Ff3NdTcNyo9h.png)

生成的货号后面带了括号，其实这里只是标识用productNumber这个翻译，这里是不准确的

![BMvSdbZgIoE1.png](images/BMvSdbZgIoE1.png)

agent+skill很标准的完成需求诉求

![Q6AbdOCUdoON.png](images/Q6AbdOCUdoON.png)

#### 总结

效果准确度、智能程度、生成速度等方面-agent模式优于plan模式。plan模式更是具体分步骤需要决策得事项，

### 需求整体内容+Cursor生成

实践流程：

需求块截图+修改路径（加快识别路径）+需求文字描述+agent+skill（product-doc-to-code）=一键生成

#### 修改配对商品弹窗+按钮连锁任务

![CZkqdoqJdoS0.png](images/CZkqdoqJdoS0.png)

![KaqJdY5dBoTG.png](images/KaqJdY5dBoTG.png)

![Z7yRdzl9OoAf.png](images/Z7yRdzl9OoAf.png)

##### Cursor生成

![DaSSdJR6AoOb.png](images/DaSSdJR6AoOb.png)

##### 实现效果

数据对比：内容准确率90%，人工介入10%调优，提效：100%（分钟内完成）

![D63ndPTxxoma.png](images/D63ndPTxxoma.png)

![VMcEdv0b5ouY.png](images/VMcEdv0b5ouY.png)

#### 订单详情页中添加“追加赠品”功能

![FUfBd6eJbocC.png](images/FUfBd6eJbocC.png)

![PMXadHFiwoe3.png](images/PMXadHFiwoe3.png)

![MsTRdwScpopX.png](images/MsTRdwScpopX.png)

##### Cursor

超长需求业务任务实现

![ZItzdLnSSo2A.png](images/ZItzdLnSSo2A.png)

##### 实现效果

数据对比：内容准确率90%，人工介入10%调优，提效：100%（分钟内完成）

![BNBTdbnuco6x.png](images/BNBTdbnuco6x.png)

![ADi0d0awYoxy.png](images/ADi0d0awYoxy.png)

#### 订单列表筛选和导出添加“是否赠品”字段

![K2JidWGwhouz.png](images/K2JidWGwhouz.png)

![Ukb2dvCBFoUC.png](images/Ukb2dvCBFoUC.png)

![Lmr6dblCeokm.png](images/Lmr6dblCeokm.png)

##### Cursor生成

![Yebmdm1x4oBZ.png](images/Yebmdm1x4oBZ.png)

##### 实现效果

数据对比：内容准确率100%，人工介入0%，提效：100%（分钟内完成）

![W7QJdQPzRoBa.png](images/W7QJdQPzRoBa.png)

![PMNJdJGTjo1U.png](images/PMNJdJGTjo1U.png)

![D7E6dqrL7oee.png](images/D7E6dqrL7oee.png)

![AOY6dmIJ6oZZ.png](images/AOY6dmIJ6oZZ.png)

#### 扫描发货，扫描验货增加赠品标识

![Sue1dz38wodU.png](images/Sue1dz38wodU.png)

![WDItdRgH8oyU.png](images/WDItdRgH8oyU.png)

##### Cursor生成

![DAgmdaWieojS.png](images/DAgmdaWieojS.png)

##### 实现效果

数据对比：内容准确率95%，人工介入5%，提效：100%（分钟内完成）

![A4z9duJp7opB.png](images/A4z9duJp7opB.png)

### 需求细节+Cursor生成

#### 弹窗表格没有采用mytable实现，需要重新调整

原因：可能限制路径，或者没有描述没有明确优先采用项目组件，后续可以追加描述进行开发

![NEeAdI7xlodx.png](images/NEeAdI7xlodx.png)

tab联想提示-极大提高批量替换，上下文逻辑编码得速度

![VrzJdoylNoyE.png](images/VrzJdoylNoyE.png)

![AOnEdk4XIopm.png](images/AOnEdk4XIopm.png)

### 总结

本需求是A级需求-前端开发（排除联调时间）原开发时间-3d

由Cursor介入开发，2d生成+调优完善-1d

提效：66%

准确率：80+%，主要是样式会存在偏差，或深层嵌套逻辑无法明确

问题攻克率：90+%，问题解决率很高（合理准确提示词下），能够结合项目，提供合理得方案

参考文档：

vscode迁移cursor

https://github.com/LessUp/awesome-cursorrules-zh

Cursor Rules 完全指南：让 AI 生成符合规范的代码（附实战配置）

