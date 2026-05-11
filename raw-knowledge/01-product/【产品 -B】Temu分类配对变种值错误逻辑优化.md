[嵌入表格]

# 一、项目背景

产品角度：

![L9xrd9sdjoj1.png](images/L9xrd9sdjoj1.png)

用户在发布过程中，发布失败，显示报错；

当时解决方案是：让用户在发布失败-编辑，将自定义变种值取消掉，选择预设的，即可发布。

# 技术角度：

我们之前的分类主题判断逻辑有问题，需要通过分类属性的inputMaxSpecNum（bg.local.goods.template.get）去判断是否支持创建自定义变种值，这个改动涉及到编辑页，分类配对等。

# 二、项目概述

# 三、需求说明

改动位置：

1.创建页

1.用户选择分类，查询 bg.local.goods.cats.get，判断是否为叶子分类：【"leaf": true】，拿到catid

2.传catid，调用local.goods.template.get，通过返回值，

1）查if inputMaxSpecNum>0,可自定义变种主题，前端需要显示：“+ 自定义变种主题”

若inputMaxSpecNum=0，不可以自定义变种主题；

    2）查isSale ，if issale=true，为销售属性，

查isSale ，if issale=true，为销售属性，且controlType=0，可自定义，前端显示：“添加变种值”；controlType=1，隐藏“添加变种值”；controlType=3，展示预选值和“添加变种值”按钮。

    当用户添加自定义变种值时，在local.goods.template.get查询销售属性对应的parentSpecId值，再调bg.1oca1.goods.spec.id.get接口，生成自定义变种值名对应的id。

![TJfCdFFrLoIj.png](images/TJfCdFFrLoIj.png)

2.分类匹配

1.根据目标分类，查询 bg.local.goods.cats.get，判断是否为叶子分类：【"leaf": true】，拿到catid

1. 传catid，调用local.goods.template.get，通过返回值，
1）查isSale ，if issale=true，为销售属性；

2）

①如果来源变种主题>目标变种主题，目标变种主题对应的controlType=1，按用户选择的变种主题一一对应，多出的变种主题会舍弃掉；

  如果来源变种主题的变种值>目标变种主题的变种值，多出的变种值会舍弃掉；

   一一对应的变种值根据英文名称匹配，匹配上了会对应上specId，如果未匹配上，按照目标变种值列表顺序进行填充；

②如果来源变种主题>目标变种主题，目标变种主题对应的controlType=3，按用户选择的变种主题一一对应，多出的变种主题会依次向上进行筛选controlType=3的变种主题，如果存在，与相应的变种主题合并，比如下图，假设color变种值为red、blue；Memória RAM变种值为M、S，现color变种主题查询controlType=3，Memória interna查询controlType=1，Memória RAM会与color变种主题合并，合并后的变种主题为color，变种值为red+M，red+S，blue+M，blue+S。

![IjcTdUI5DoSF.png](images/IjcTdUI5DoSF.png)

新增重新配对功能

1.入口

![VsSWdMxYXofE.png](images/VsSWdMxYXofE.png)

说明：针对草稿箱中来源为“采集”的数据，且来源信息还存在表中未被清空时。 sale information 回显 Re-mapping Variant按钮（重新配对变种）。点击该按钮，打开全页弹层，用户可以在该弹层中重新对应变种值。

# 

2.作用

重新配对功能：会将来源主题对应的变种值的库存、价格对应配对过来。

3.功能说明

同shein原理，在该页面只能修改变种主题和变种值。

![X0xGdgSx7o66.png](images/X0xGdgSx7o66.png)

①变种主题根据分类，可确定目标变种主题类型，步骤1可以重新修改，点击确认后，步骤2变种主题和变种值会按照用户选中的主题变化；

②若未匹配上，变种值为空，用户选择对应变种值；

③Temu最多只能选择2个变种主题，如果来源变种主题>目标变种主题，同分类配对逻辑一样；

如果来源变种主题=目标变种主题 , 点击“确认”按钮，

1）校验必填的来源变种主题变种对应的目标主题变种是否填写，若无，toast提示：带有 * 标识的变种主题为必填，配对要选择带有 * 标识的变种主题。

2）校验必填的来源变种主题变种对应的目标主题变种是否为必填选项，若不是，toast提示：选择至少一个带有 * 标识的变种主题。

如果来源变种主题<目标变种主题 , 点击“确认”按钮，选择至少一个必填的变种主题，配对保存后，剩下的必填变种主题在编辑页可继续添加。

④字段说明

步骤1：

1）商品标题：

图片，hover，可放大；

标题/分类回显，按站点语言显示。

2）配对变种：

来源变种主题名称，取平台+站点+变种主题拼接展示；

步骤2：

1）颜色/尺寸：用户选择的变种主题值；

2）来源变种值：取 来源变种主题的所有变种值；

3）Temu变种值：展示输入框, 默认展示 choose。 下拉框展示所有选中的shein主题下的可选变种值，变种值按多语言展示，中文用户展示站点语言+（中文）。下拉框中底部选项为自定义变种值（前提是 inputMaxSpecNum>0）， 该选项冻结在最下方。当用户勾选custom value时。 右侧回显输入框，输入框支持输入100个字符。 输入框自动填入origin variant value的对应变种值。当下拉框被改为别的值时， 右侧输入框隐藏。

4）批量填入自定义变种值(前提是 inputMaxSpecNum>0)：点击Bulk custom value右侧回显问号icon，hover展示文案“将未选择的变种值，一键转为自定义变种值”，点击后，变种值第一个下拉框显示”自定义变种值“，第二个输入框回显来源变种值的信息，可修改。

5）当下拉框有值时，hover下拉框 v icon，变为x号。点击清空框中值，如果未选择”自定义变种值“，清空即可；若选择”自定义变种值“，清空后面的输入框自动消失。

![O0WUdngkvocx.png](images/O0WUdngkvocx.png)

7）顶部操作，x号， 点击弹出提示弹层： 关闭弹层，文案提示，本次所有操作将不会保持。确认后，关闭弹层，返回产品编辑页

![ASa3dU6m3osh.png](images/ASa3dU6m3osh.png)

新增Temu草稿箱增加丢失变种标签

1.入口

![FmJrdwF92oOU.png](images/FmJrdwF92oOU.png)

舍弃的情况：

1）如果来源变种主题>目标变种主题，目标变种主题对应的 inputMaxSpecNum=0，按用户选择的变种主题一一对应，多出的变种主题会舍弃掉；

2）一一对应的变种值根据目标变种主题的singleSpecValueNum来判断，如果来源变种主题的变种值>目标变种主题的变种值，多出的变种值会舍弃掉；

说明：

1.此时会展示变种丢失标签，hover标签，显示文案： 检测到该产品在选择分类后，有{num} 变种因未对应上，导致被丢弃。点击 重新配对变种 手动配对丢弃的变种。 {num}为丢失的变种数。

2.点击重新配对变种，打开编辑页，并同时打开重新配对变种弹层。用户在重新配对变种弹层中保存后，返回编辑页。 点击保存或发布成功后，清空来源数据，当来源数据为空时，不展示 丢失变种标签。

# 四、参考资料

API文档：https://partner.temu.com/documentation?menu_code=38e79b35d2cb463d85619c1c786dd303&sub_menu_code=c1bf67656f404183997c74675c635087

# 五、非功能需求

[嵌入表格]

