1.需求链接
https://www.tapd.cn/66310825/prong/stories/view/1166310825001050887
2.库存同步流程图

![FILadam7TorW.png](images/FILadam7TorW.png)


3.涉及点

- 库存设置，库存同步规则，库存同步页面平台搜索，都需要前端加上tiktok平台，后端没有校验，不用动；
- 查找配对关系，需要加上TK平台
- 新建topic ，新建消费者组，新建消费者
- 增加TK平台，查找在线产品信息，数据封装方法
- 新增TK同步详情数据封装，生成库存同步记录和库存同步详情
- 新增TK平台刷新店铺授权
- 新增TK平台库存同步方法
- 新增Tk平台异步更新产品方法
- 库存同步页面错误替换新增 Tk平台
4.表相关
无表结构变化,无新增索引
新增sql:

已有索引：

![Ge6hdRTAhome.png](images/Ge6hdRTAhome.png)

执行计划:

![TTDwdUmfSozc.png](images/TTDwdUmfSozc.png)

explain SELECT * FROM upseller_00.t_tiktok_product_bc_bd WHERE puid=89297 AND shop_id = '292718' and item_id in ('1731728123664894734',"1731728123664894736")

![LfxhdvCoOoey.png](images/LfxhdvCoOoey.png)


5.备注

- tk产品 不管是单品还是多变种，item_id都是tiktok平台的productId，也都在多变种表存在数据，且多变种表的variation_id是tiktok平台的skuId（skuId永远不等productId）
- 订单配对产生的配对关系，根据orderItem.variationId是否有值，因为都是tiktok的平台skuId，所以无论单品还是多变种，都会认为是多变种存入到配对关系表去。
- 其他地方配对的产生配对关系表数据也需要都默认 是多变种，且配对关系的product_id对应tiktok的product_id，配对关系的variation_id对应tiktok的skuId，永远不相等。
- 库存同步，产品那边允许最大库存数是99999，所以，如果库存数大于99999，就传99999过去。
- tk库存同步接口中的仓库,优先取变种表的inventory_item里面的warehouse_id，如果有多个，就取店铺下的默认仓库id.
![FRXUdN21qoGt.png](images/FRXUdN21qoGt.png)

![QnkDdKXaGoJ7.png](images/QnkDdKXaGoJ7.png)

![SZY9d4PD7ozO.png](images/SZY9d4PD7ozO.png)

