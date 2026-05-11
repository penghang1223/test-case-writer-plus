# 一、需求背景

针对部分normal公司， 在跨州交易时， 需要缴纳 目的州， 或 ST费用。 针对这部分费用缴纳， 需要开具 并支付缴费单 GNRE， 在运输出州时， 路政会进行检查。 若未缴纳 GNRE会面临 被罚款的 风险。 因此用户提出在UpSeller处理GNRE 的需求。 由于GNRE， 需要对接 州维度的 API, 并提供支付能力。 本期需要将需求范围降低至， 识别需要 开具GNRE的 发票。 

已知一下情况， 需要开具GNRE

发票 total下， 以下任意字段有值时， 代表需要开具GNRE：vICMSUFDest、vST、vFCPST、vFCPUFDest

![NT0CdgIxFotn.png](images/NT0CdgIxFotn.png)

## 用户当前操作

![ZErHdfUrSod8.png](images/ZErHdfUrSod8.png)

总结： 导出所有发票XML， 让会计师， 对应出需要开具GNRE的。 然后由会计时区税局上开具GNRE， 卖家再进行支付。 操作流程属于， 半月一次操作。 

![C5NzdErCVoXq.png](images/C5NzdErCVoXq.png)

总结： 用户存在针对部分州的发票进行统计的场景（目的州）

# 二、功能概述

1、在近期发票，历史发票 增加需开GNRE发票高级筛选

2、在近期发票、历史发票，平台仓发票， 增加 目的州 筛选

2、在近期发票，增加 按筛选 导出

# 三、需求描述

## 3.1 近期发票，历史发票增加 GNRE发票高级筛选

![TcMYdOG6Wo8Q.png](images/TcMYdOG6Wo8Q.png)

说明： 

- 在高级筛选处， 增加新筛选项。 Require issued GNRE， 选项包括 all, yes, no。 
- Require issued GNRE 含义： 当发票中vICMSUFDest、vST、vFCPSST、vFCPUFDest任意金额大于0时， 记作需要开具 GNRE。 
- 筛选选择all, yes后，点击confirms.  将vICMSUFDest、vST、vFCPSST、vFCPUFDest任意一项大于0的发票筛选出来
## 3.2 在近期发票、历史发票，平台仓发票， 增加 目的州 筛选

![Do6Yd2ySYoo8.png](images/Do6Yd2ySYoo8.png)

说明：

增加下拉多选：下拉展示 巴西所有州二字码，

## 3.3 近期发票，历史发票，按月导出， excel导出增加按筛选导出

说明：

在近期发票和 历史发票中， 点击“按月导出”“excel导出”时， 弹出的弹框，下发增加白色按钮， export by filter， 该按钮必填校验 和 export一致， 校验 invoice account， 和 日期必填， 校验是否有数据。 通过校验后， 按页面当前的筛选条件， 进行筛选后再生成导出任务。 

![EgyZdpqULoLL.png](images/EgyZdpqULoLL.png)

![FZDjd4wQ5oKs.png](images/FZDjd4wQ5oKs.png)

![Cf1bdCGr9o7Q.png](images/Cf1bdCGr9o7Q.png)


3.4 用户


