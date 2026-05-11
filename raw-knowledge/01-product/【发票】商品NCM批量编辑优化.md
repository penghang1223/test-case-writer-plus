# 一、需求背景

用户在编辑商品NCM时， 存在批量修改的场景， 当前 NCM批量编辑， 仅支持 批量粘贴逻辑， 并不满足用户一件填充所有NCM的场景。 需要追加交互， 以满足按用户一件编辑NCM， 按变种类型批量编辑NCM。

# 二、功能概述

多变种编辑页， 税务信息管理增加 操作交互

# 三、需求描述

![ONIRdtpYgosW.png](images/ONIRdtpYgosW.png)

在商品 多变种管理编辑页 税务信息表格尾部字段，增加action字段。 action操作位 copy NCM to。 复制NCM到。 Hover copy ncm to时， 回显 all variants,  variants with the same[变种主体1]， variants with the same[变种主体2]，

按钮：

|  |  | copy ncm to | 交互： 回 |
copy ncm to

交互： 回

1、当当前商品， 仅有一个变种时， 该按钮为置灰不可交互

2、当至少有俩个变种时， 支持hover， hover展示选项， 

- 选项1： all variant，（常在按钮）
- 选项其他： 根据用户选择的 变种主体来回显。 如： 用户选择了三个变种主题： color, size,  vision。 则下拉选项有四个： 分别为 all variant, Variants with the same[color]、Variants with the same[Size]、Variants with the same[Vision]
- 当用户选择variant with the same[color]， 更具选择的变种 主题， 引用该变种的ncm， 到所有该变种主题下， 想通变种值的 变种中。 例子： 点击变种 【color】黑+【size】小的变种， copy ncm to 汇总 variant with the same [color]时， 将该变种的NCM应用到所有， 同为 color = 黑的变种中去。 （覆盖逻辑， 仅前端操作）操作成功时， toast提示【操作成功】， 
