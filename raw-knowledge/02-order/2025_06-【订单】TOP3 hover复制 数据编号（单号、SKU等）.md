# 需求背景

1.订单详情hover时不能直接复制单号，对于需要复制单号查订单的用户来说，需要手动选取复制，不太方便。

2.部分单号、SKU较长，手动复制，不能复制全，操作很不便。

3.可参考订单处理列表页的hover复制效果，用户希望在其他各处，加hover复制功能：

![UBYwdgDrookj.png](images/UBYwdgDrookj.png)

![CJ5hd0eozoTe.png](images/CJ5hd0eozoTe.png)

# 需求概述

在使用频率高的地方，增加hover时复制订单号、运单号、SKU等的操作。

1.商品列表（配对管理：店铺SKU配对、异常配对）: 店铺SKU、SKU

![M9YYd10OgogT.png](images/M9YYd10OgogT.png)

2.美客多catalog：sku

![RyPCdM4K9oES.png](images/RyPCdM4K9oES.png)

订单:

1.全部订单、订单处理（所有状态）：复制SKU

![RPgGdw129okG.png](images/RPgGdw129okG.png)

2.订单详情：sku

![KnHldVcK0oZa.png](images/KnHldVcK0oZa.png)

3.波次拣货-复制任务号：

![PP6XdQ4pHoAF.png](images/PP6XdQ4pHoAF.png)

4.发票管理 订单号

![AGOwdWgMYoFA.png](images/AGOwdWgMYoFA.png)

5.退换管理——SKU

![SxBbdLP2toRp.png](images/SxBbdLP2toRp.png)

6.运费管理：订单号

![QSjvdXFP6oNS.png](images/QSjvdXFP6oNS.png)

采购：

采购发票：复制发票key

![VJxKdJHvWoHT.png](images/VJxKdJHvWoHT.png)

库存：

库存流水：SKU

![S0IldiCLWoZ2.png](images/S0IldiCLWoZ2.png)

数据：

1.产品销量：SKU、父SKU

![ZSO7dS7Jao74.png](images/ZSO7dS7Jao74.png)

2.商品销量：SKU、SPU

![TDFad0Tp8orF.png](images/TDFad0Tp8orF.png)

3.出入库报表：SKU、SPU

![Pp6WdS6QDoNO.png](images/Pp6WdS6QDoNO.png)

财务：

1.订单利润：订单号

![JgsxdLWlkopr.png](images/JgsxdLWlkopr.png)

2.NCM销售报表：NCM

![N8gSduUmWoI5.png](images/N8gSduUmWoI5.png)

# 参考

可参考的交互形式：

1.较短的单号：hover对话框可直接显示[复制]：

2.较长的单号：hover对话框可展示完全该订单号后，显示[复制]  （如在订单利润，平台单号不能展示完全，可参考这种交互形式）：

# 非功能需求

[嵌入表格]

修改：

1.过长但展示完全 不加   2.高频    3.对应有场景

分隔线 以下不用看_________

# 需求说明

需要增加hover复制内容 的模块：

产品：

1.商品列表（配对管理：店铺SKU配对、异常配对）

![SB0YdSvm4oyy.png](images/SB0YdSvm4oyy.png)

2.美客多catalog：标题、catalog ID、 sku、产品id

![UHGQdAaHbo4f.png](images/UHGQdAaHbo4f.png)

3.美客多促销管理：产品标题、产品id

![BA1MdtFvXoEz.png](images/BA1MdtFvXoEz.png)

4.虾皮营销管理：活动id、店铺id

![XNBPdwNGToIW.png](images/XNBPdwNGToIW.png)

5.产品采集：原标题

![TeqIdRYuZo2k.png](images/TeqIdRYuZo2k.png)

6.产品搬家：产品标题、SKU、产品id

![IrpwdICm5o9k.png](images/IrpwdICm5o9k.png)

订单:

1.订单列表：复制SKU

![Nwfrd14maoVQ.png](images/Nwfrd14maoVQ.png)

2.订单详情（汇总）——复制订单号 、产品SKU、商品SKU、店铺名（注意：详情的两个入口：从订单处理进入 和 从任务处进入，都要加）

![FuwUd7nmSoqU.png](images/FuwUd7nmSoqU.png)

3.波次拣货-复制任务号：

![TfQvdDiMyoRA.png](images/TfQvdDiMyoRA.png)

4.发票管理 列表 的发票接收方、订单号

![UFYQdAuRQoEH.png](images/UFYQdAuRQoEH.png)

5.退换管理——退货单号、平台订单号、运单号

![Dr5sd4CjuoEb.png](images/Dr5sd4CjuoEb.png)

6.运费管理——订单号、运单号

![LRKZd2pWDorR.png](images/LRKZd2pWDorR.png)

采购：

1.采购单：运单号

![WvEbd9RH3o2G.png](images/WvEbd9RH3o2G.png)

2.采购发票：复制发票key、供应商、发票账号（公司名）

![RmLhd4Ti2oGH.png](images/RmLhd4Ti2oGH.png)

库存 ：

1.库存流水：SKU

![QDJpds5Lio9m.png](images/QDJpds5Lio9m.png)

客服：

1.评价管理：标题、产品id、单号

![C3JqdijY5oy3.png](images/C3JqdijY5oy3.png)

2.问答管理：产品id、产品标题

![JWDwdWnPFot7.png](images/JWDwdWnPFot7.png)

3.纠纷：订单号、纠纷id

![D2Mpd8nzGoD2.png](images/D2Mpd8nzGoD2.png)

数据：

1.销售业绩：店铺名

![OlDcdNBc5ocB.png](images/OlDcdNBc5ocB.png)

2.产品销量：标题、SKU、父SKU、产品id

![RmiKdzmYfo0t.png](images/RmiKdzmYfo0t.png)

3.客户分布：州/省名

![ZRXWdNatJowh.png](images/ZRXWdNatJowh.png)

4库存报表：商品销量——SPU、SKU、标题

![JFEHdDoGpoSp.png](images/JFEHdDoGpoSp.png)

5出入库报表：SKU、标题、SPU

![HNNcd2MKZotW.png](images/HNNcd2MKZotW.png)

6产品评价：标题、产品ID

![WtYDdxFDWoP6.png](images/WtYDdxFDWoP6.png)

7shopee分析店铺表现：店铺名

![ZGFZdoNEAofI.png](images/ZGFZdoNEAofI.png)

财务：

1.订单利润：单号、店铺名

![RmGUdwB8Vo29.png](images/RmGUdwB8Vo29.png)

2.店铺利润：店铺名

![QeABdKynKotn.png](images/QeABdKynKotn.png)

4.NF-e：公司汇总——发票账号（公司名）、CNPJ

![Wp4TdwruaooQ.png](images/Wp4TdwruaooQ.png)

5.NF-e：店铺汇总——店铺名

![MeOZdoIdJoRu.png](images/MeOZdoIdJoRu.png)

6.NCM销售报表：NCM、发票账号、CNPJ

![TJstdYdGoo4L.png](images/TJstdYdGoo4L.png)

# 参考

可参考的交互形式：

1.较短的单号：hover对话框可直接显示[复制]：

2.较长的单号：hover对话框可展示完全该订单号后显示[复制]  （如在订单利润，平台单号不能展示完全，可参考这种交互形式）：

# 非功能需求

[嵌入表格]

修改：

1.过长但展示完全 不加   2.高频    3.对应有场景

