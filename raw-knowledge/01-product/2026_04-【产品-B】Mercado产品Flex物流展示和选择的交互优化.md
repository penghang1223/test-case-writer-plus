| 文档版本 | 产品 | 研发 | 测试 | 修改内容 | 修改时间 | 1.0 | 黄承武 |  |  | 新建需求 | 2026-04-01 |  |  |  |  |  |  |
文档版本

产品 

研发 

测试

修改内容

修改时间

1.0 

黄承武 

新建需求

2026-04-01

# 一、项目背景

![L6tkdNZ8ZoZV.png](images/L6tkdNZ8ZoZV.png)

线上用户反馈，在Mercado后台，设置产品的物流的时候，是可以"平台物流"（ME2物流-邮局/揽收点）后，支持勾选"是否提供Flex物流"(即当天或明天发货)的选项的。

但是在UpSeller这边，就只能选择 其他"物流"(送到揽收点或邮政上门取货)，或"Flex"。其实在卖家后台是分开设置的。如下图所示：

![MxqcdrGe4odU.png](images/MxqcdrGe4odU.png)

ME2的Flex物流，与ME1、自定义物流，不能同时选择

![HqV7dyAgZotm.png](images/HqV7dyAgZotm.png)

另外线上还有一个问题就是 发布产品后，如果平台检测该产品是符合 "Flex物流"条件的，会自动启用"Felx物流"。所以也需要在设置 "Flex物流"时，添加相关的提示说明

![VnbQdHPE4oJJ.png](images/VnbQdHPE4oJJ.png)

# 二、需求描述

## 涉及修改范围： 

- ML普通产品、Catalog产品、User Product产品 创建产品/编辑产品页；
- ML普通产品、User Product产品 产品列表页，草稿和发布失败页面 批量"编辑物流"；
- ML普通产品 批量编辑页，"编辑物流"；【无】
其他影响范围：产品导出，物流方式的导出

## 2.1、Mercado创建产品/编辑产品页

仅针对创建产品、编辑草稿/发布失败产品

1、针对 创建或编辑草稿和发布失败 的产品 ，根据产品选择的"店铺"返回物流类型是否支持 "self_service"(flex物流)，来判断是否要展示 "当天或次日送货"(Envios Flex (同城快送)物流)字段。

- 如店铺支持，则展示 "当天或次日送货"(Envios Flex (同城快送)物流) 字段。选项与当前线上一样，选项为"提供同城快送(Envios Flex)"和"不提供同城快送(Envios Flex)"，默认选择"提供同城快送(Envios Flex)"。如下图所示：
- 鼠标hover到 "当天或次日送货" 问号icon 时，展示说明文案"1. 在某些情况下，你是不符合使用当天或次日送货(Envios Flex)的条件。主要取决于店铺和分类是否启用当天或次日送货物流。2. 产品发布成功后，平台检测到产品符合相关要求后，会自动启用当天或次日送货(Envios Flex)。主要取决于覆盖区域以及包裹尺寸和重量。"（Once the listing is published, if the platform determines that the item meets the required conditions, it will automatically enable same-day delivery (Envios Flex). This depends primarily on the coverage area, as well as the package’s dimensions and weight.）
- 普通ML产品的样式：
![T5jRdT2Alolg.png](images/T5jRdT2Alolg.png)

- User Product产品的样式：
![G95SdMsjXoE5.png](images/G95SdMsjXoE5.png)

- 具体"当天或次日送货"展示和选项逻辑：
- 物流方式：选择 "ME2"，就回显 "当天或次日送货" 字段；
- 物流类型：选择 "Mercado Envios Flex (同城快送)"Flex 时，
- 当天或次日送货：默认选择"提供同城快送(Envios Flex)"；且不可修改；
- 物流类型：非Flex 时，
- 当天或次日送货：默认选择"提供同城快送(Envios Flex)"；支持修改，选项为"提供同城快送(Envios Flex)"和"不提供同城快送(Envios Flex)"
- 判断是否展示"Envios Flex (同城快送)"的依据：【线上已有逻辑】
- 获取"店铺"支持物流类型：
- 店铺的"物流偏好"中，"ME2"物流的type中有返回 "self_service"且是"active"状态，即代表该"店铺"是支持设置（Flex物流）的。
![B9nxdvZazoAO.png](images/B9nxdvZazoAO.png)

2、针对 "发布产品" 时，如产品设置了 "提供同城快送(Envios Flex)"，则在发布产品成功之后，需要调用 "启用Flex"物流的接口，开启产品的Flex物流。

![GM0pdF067oe0.png](images/GM0pdF067oe0.png)

## 2.2、批量编辑物流交互

整体逻辑与编辑产品页一样

针对 草稿和发布失败 的产品，批量"编辑物流"的弹窗中，当选择"运输方式"为"ME2"后，根据产品选择 的 "店铺" 是否支持 "self_service"(flex物流)，来判断是否要展示 "当天或次日送货"(Envios Flex (同城快送)物流)字段。如下图所示：

整体逻辑与"产品编辑页"一样

![Nh1ndDQ83oXz.png](images/Nh1ndDQ83oXz.png)

- 具体"当天或次日送货"展示和选项逻辑：
- 物流方式：选择 "ME2"，就回显 "当天或次日送货" 字段；
- 物流类型：选择 "Mercado Envios Flex (同城快送)"Flex 时，
- 当天或次日送货：默认选择"提供同城快送(Envios Flex)"；且不可修改；
- 物流类型：非Flex 时，
- 当天或次日送货：默认选择"提供同城快送(Envios Flex)"；支持修改，选项为"提供同城快送(Envios Flex)"和"不提供同城快送(Envios Flex)"
