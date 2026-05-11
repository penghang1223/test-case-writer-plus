1. Temu
现报错率：

(2025-10-01 ~ 2026-03-23)  BR:102721 （仅刊登 不包含更新） MX：35541

BR报错（6764） 报错率 =93%

MX（2032）报错率=94%

(2026-2-23 ~ 2026-03-23) BR：18914  MX：5142

BR报错（2293） 报错率 =89%

MX（1111）报错率=82%

# 前端尺码表问题

| The size chart parameters are abnormal | puid：43562
266952180643 |
The size chart parameters are abnormal

puid：

43562
266952

180643

# The size specification entry is not in one group.

原因

分类属性刷新不及时

解决方案

- 列表页报错替换文案 =>请进入编辑页面点击“同步属性”按钮，再重新发布，若仍有问题，请联系Upseller客服。
- 在Temu 草稿箱 编辑页面>属性卡片 右边 展示“... icon”，鼠标hover 展示“同步属性”，点击调用 Temu获取属性接口。 ps：同步属性包含尺码表各种跟属性有关的接口信息
![J4yidnrxdoLz.png](images/J4yidnrxdoLz.png)

# Variation information must not be duplicated or too similar across different SKUs

原因：

Temu平台 不同SKU之间的变种名称 不能太相似，相似的界定是：以英语语种为准，若用户输入其他语言的自定义变种名，Temu平台会自动翻译成英语，若翻译成英语单词都一样，则会报以上错误。

![JHFMdLyLLowm.png](images/JHFMdLyLLowm.png)

解决方案：

- 发布失败列表页报错替换文案 =>该语言对应的英语翻译一致，因此Temu平台将其视为重复的SKU，请检查后重新发布。 
# Invalid Request Parameters [skuList]

原因

搬家或采集产品，自动分类配对时，配对上分类但未配对正确主题，导致缺乏SKU。用户直接发布时，出现SKU无效提示

解决方案

- 用户点击发布，不调平台发布接口，后端先拦截刊登入参，产品移入发布失败列表里，报错提醒。
- 发布失败列表页报错替换文案 =>请保持失败记录，及时联系Upseller客服，技术进行排查。短期解决方案：请检查 销售信息>变种主题 是否填写。
# 

原因

搬家产品，分类配对后，颜色主题的变种值未映射到可选值，将原变种值数值赋值为颜色的自定义变种值。导致发布失败

解决方案

- 用户手动更改，报错文案
- 发布失败列表页报错替换文案 =>请检查销售信息>变种主题名 是否填写准确。
# Attribute or Specification Error: There are undefined attributes by the template

原因：待Temu确认

# The product is missing tax code information.（MX）

原因：待Temu确认

# The size chart parameters are abnormal

尺码表问题，当尺码表中没有填写body相关信息，前端传参不要传bodyMeta

解决方法：此问题已建单，已优化，测试同学可以进行测试验证4、The size chart parameters are abnormal

| BR报错 | 计数 |  | 问题原因 | puid | 开发建议 |  | 855 | 尺码表传值不对 |  |  | 已修改一版本，需要产品调研卖家中心，尺码表填值后如何传递尺码表，要拿到F12请求的JSON T |  | 160 | 仍有该问题，刷新分类属性，然后重试 |  | 18090694920146429 | 分类属性刷新不及时，是否考虑提供编辑页分类属性刷新功能，或后台-分类属性刷新功能。1、后台是否要加，直接刷分类属性+尺码表2、编辑页，提供给用户刷新。 待产品定夺 | Invalid Request Parameters [images] | 113 | 仍有该问题。搬家或复制等渠道，图片是否处理了。或者图片是否合法。 |  |  | 目前复现易出错，报错数据直接发布成功了。该问题需下次发生时，请求用户保留现场数据，进行排查。如有用户反馈该问题，请用户保留现场，开发及时介入。该问题属于优先不紧急 | Variation information must not be duplicated or too similar across different SKUs | 100 | 仍有该问题。用户自定义变种值语义过于相似，平台拦截，Upseller无法得知用户会填什么相似变种值 |  |  | 无法优化，只能基于此问题，整理成FAQ，让客户自我识别相似的自定义变种值可以跟平台沟通，语义识别的逻辑。 | SKU duplicated | 72 | 待排查 |  |  | 这个问题已经优化上线了近期数据，未找到有效用户数据。可以跟平台沟通，sku唯一性维度。目前是同用户同店铺，在线产品唯一。 | The keyword attribute [Material] is required, please fill in accurately and appropriately | 62 | 搬家产品，分类属性值的id映射不正确，待开发排查 |  |  | 已优化，待上线 4.2号上线1、产品搬家时，在线产品的分类属性平台未更新为最新的属性信息，同分类的属性已刷新，导致搬家后产品发布属性ID映射错误2、发布后产品的属性数据结构与发布接口的属性数据结构不一致，搬家时未做数据结构兼容 | Attribute or Specification Error: Please reset the variants template and enter the required variants: Size. | 54 | 疑似：来源的产品直接发布，用户没填新分类属性下的尺码属性信息 |  |  | 搬家产品，分类配对后，颜色主题的变种值未映射到可选值，将原变种值数值赋值为颜色的自定义变种值。导致发布失败用户手动修改 | Attribute or Specification Error: Invalid input, text can be at most 15 characters long. | 52 | 具体看什么属性长度超长 |  |  | 自定义变种值 长度最大只有15？ 目前我们这边是50，要与平台沟通 | Attribute or Specification Error: There are undefined attributes by the template. | 48 | 待排查 |  |  | 不清楚具体是什么模板数据缺失，需与平台沟通出问题要及时反馈，保留现场。如果没有用户反馈，那这个问题无法优化。 | Invalid Request Parameters [skuList] | 40 | 分类配对配对了分类 没配对主题，直接发布 |  |  | 业务侧：拦截刊登入参，没有SKU维度数据，提醒用户去重新配对。给一个友好文案 |
BR报错

计数

问题原因

puid

开发建议

855

尺码表传值不对

已修改一版本，需要产品调研卖家中心，尺码表填值后如何传递尺码表，要拿到F12请求的JSON 

T

160

![JFO8dfNOXoAu.png](images/JFO8dfNOXoAu.png)

仍有该问题，刷新分类属性，然后重试

180906

94920

146429

分类属性刷新不及时，是否考虑提供编辑页分类属性刷新功能，或后台-分类属性刷新功能。

1、后台是否要加，直接刷分类属性+尺码表

2、编辑页，提供给用户刷新。

 待产品定夺

Invalid Request Parameters [images]

113

![RTJFd9O3NozK.png](images/RTJFd9O3NozK.png)

仍有该问题。搬家或复制等渠道，图片是否处理了。或者图片是否合法。

目前复现易出错，报错数据直接发布成功了。该问题需下次发生时，请求用户保留现场数据，进行排查。

如有用户反馈该问题，请用户保留现场，开发及时介入。该问题属于优先不紧急

Variation information must not be duplicated or too similar across different SKUs

100

![XHrBdLdbJowO.png](images/XHrBdLdbJowO.png)

仍有该问题。用户自定义变种值语义过于相似，平台拦截，Upseller无法得知用户会填什么相似变种值

无法优化，只能基于此问题，整理成FAQ，让客户自我识别相似的自定义变种值

可以跟平台沟通，语义识别的逻辑。

![D0Sbdxck9oEs.png](images/D0Sbdxck9oEs.png)

SKU duplicated

72

![Tch0dDheLovQ.png](images/Tch0dDheLovQ.png)

待排查

这个问题已经优化上线了

近期数据，未找到有效用户数据。可以跟平台沟通，sku唯一性维度。目前是同用户同店铺，在线产品唯一。

The keyword attribute [Material] is required, please fill in accurately and appropriately

62

搬家产品，分类属性值的id映射不正确，待开发排查

已优化，待上线 4.2号上线

1、产品搬家时，在线产品的分类属性平台未更新为最新的属性信息，同分类的属性已刷新，导致搬家后产品发布属性ID映射错误

2、发布后产品的属性数据结构与发布接口的属性数据结构不一致，搬家时未做数据结构兼容

Attribute or Specification Error: Please reset the variants template and enter the required variants: Size.

54

疑似：来源的产品直接发布，用户没填新分类属性下的尺码属性信息

搬家产品，分类配对后，颜色主题的变种值未映射到可选值，将原变种值数值赋值为颜色的自定义变种值。导致发布失败

用户手动修改

Attribute or Specification Error: Invalid input, text can be at most 15 characters long.

52

| MX报错 | 计数 |  |  | The product is missing tax code information. | 621 | 待排查 | 产品缺少税码信息，产品税码目前在Upseller是非必填与平台对齐，什么情况下必填 | System error, please try again later | 149 | 系统繁忙，要跟temu沟通 | 要沟通 | The keyword attribute [Applicable Age Group] is required, please fill in accurately and appropriately | 42 | 疑似：分类属性没刷新，或用户没填 | 分类属性已过期，未刷新分类属性，导致发布时必填属性被拦截。提供手动按钮 | The size chart parameters are abnormal | 38 |  | 同上 | The keyword attribute [Plug Type] is required, please fill in accurately and appropriately | 35 |  | 属性过期，同上 | The keyword attribute [Material] is required, please fill in accurately and appropriately | 24 |  | 同上。4.2号上线 | The input goodsTrademark-trademarkId:111001059012 is incorrect, please modify it. | 23 | 看平台如何校验 | 跟平台沟通 | Invalid Request Parameters [images] | 21 |  | 同上 |
MX报错

计数

The product is missing tax code information.

621

待排查

产品缺少税码信息，产品税码目前在Upseller是非必填

与平台对齐，什么情况下必填

System error, please try again later

149

系统繁忙，要跟temu沟通

要沟通

The keyword attribute [Applicable Age Group] is required, please fill in accurately and appropriately

42

疑似：分类属性没刷新，或用户没填

分类属性已过期，未刷新分类属性，导致发布时必填属性被拦截。

提供手动按钮

The size chart parameters are abnormal

38

同上

The keyword attribute [Plug Type] is required, please fill in accurately and appropriately

35

属性过期，同上

The keyword attribute [Material] is required, please fill in accurately and appropriately

24

同上。4.2号上线

The input goodsTrademark-trademarkId:111001059012 is incorrect, please modify it.

23

看平台如何校验

跟平台沟通

Invalid Request Parameters [images]

21

同上

[附件: Temu刊登报错导出_26-03-23 .xlsx]

1、The size specification entry is not in one group：

原因：分类属性、尺码表未刷新，定时同步任务每周一次，平台数据与本地数据不一致。

解决方法：提供手动刷新按钮，再进行重写填写。并提供解决方案到FAQ。

可调研：平台是否有数据更新的回调接口

2、SKU duplicated:

已有sku校验规则：同Puid同店铺中，在线产品不允许sku重复【过滤掉疑似删除】

解决方法：暂未获取到有痕迹的用户数据，需要与平台沟通具体的唯一性规则

3、Variation information must not be duplicated or too similar across different SKUs

原因：用户自定义的变种主题下的变种值，与变种主题本身提供的变种值，语义相似。常见为颜色的主题下，rose是粉色。用户会自定义一个pink，pink也是粉色，平台会认为两个颜色语义是一致的。

解决方法：添加此类报错解决方案到FAQ

4、The size chart parameters are abnormal

尺码表问题，当尺码表中没有填写body相关信息，前端传参不要传bodyMeta

解决方法：此问题已建单，已优化，测试同学可以进行测试验证

5、The product is missing tax code information.

问题：产品缺少税码信息，产品税码目前在Upseller是非必填

解决方法：需要调研平台接口，或与平台沟通，税码必填规则

6、System error, please try again later：

问题：平台问题，要与平台沟通。

7、Invalid Request Parameters [images]：

问题：图片上传到temu失败，返回了空图片路径，发布时报错。

解决方案：目前复现易出错，报错数据直接发布成功了。该问题需下次发生时，请求用户保留现场数据，进行排查。

短期优化：刊登拦截，对图片发布失败为空的产品，不调用刊登接口。Upseller提前拦截并返回错误文案

8、The keyword attribute [Material] is required, please fill in accurately and appropriately：

问题：产品搬家时，在线产品的分类属性平台未更新为最新的属性信息，同分类的属性已刷新，导致搬家后产品发布属性ID映射错误

进度：已解决

9、Invalid Request Parameters [skuList]：

问题：搬家或采集产品，自动分类配对时，配对上分类但未配对正确主题，导致缺乏SKU。用户直接发布时，出现SKU无效提示

解决方案：增加SKU数据结构校验，无该结构提醒用户检查产品信息，可通过重新配对来完成分类配对。

10、Attribute or Specification Error: There are undefined attributes by the template.：

问题：不清楚具体是什么模板数据缺失，需与平台沟通

11、The keyword attribute [Applicable Age Group] is required, please fill in accurately and appropriately：

问题：分类属性已过期，未刷新分类属性，导致发布时必填属性被拦截。

解决方案：提供手动刷新分类属性按钮

12、Attribute or Specification Error: Please reset the variants template and enter the required variants: Size.

问题：搬家产品，分类配对后，颜色主题的变种值未映射到可选值，将原变种值数值赋值为颜色的自定义变种值。导致发布失败

![Fk3YdoFpAo0C.png](images/Fk3YdoFpAo0C.png)

解决方法：暂无，需用户手动修改。

13、Attribute or Specification Error: Invalid input, text can be at most 15 characters long.

原因：疑似自定义变种值大小要在15个字符以内，目前Upseller限制是50，需要与平台沟通确认。

