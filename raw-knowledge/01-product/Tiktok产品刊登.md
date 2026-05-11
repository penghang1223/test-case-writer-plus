- 后端：
      1、表结构变动（责任人：周立伟）：t_tiktok_product_00_00  产品表

      t_tiktok_variation_00_00  变种表

      t_tiktok_brand  店铺品牌表

      t_tiktok_shop_category_rule  店铺分类规则表

      t_tiktok_category_history   店铺常用发布分类记录表

      t_tiktok_product_seq

      t_tiktok_category  分类表

      t_tiktok_category_attribute   分类属性表

      t_tiktok_push_message  推送消息表

      t_tiktok_size_chart   店铺尺码表表

      t_tiktok_warehouse  店铺仓库表

      （已完成）

      2、分库分表：           t_tiktok_product_00_00  产品表

           t_tiktok_variation_00_00  变种表

       分库不分表：

           t_tiktok_brand  店铺品牌表

          t_tiktok_shop_category_rule  店铺分类规则表

          t_tiktok_category_history   店铺常用发布分类记录表

      3、是否需要重新部署管理平台：无

      4、是否需要重新部署alpha0：是

      5、jar包：tiktok-api-sdk  7.0.1  已完成

      6、配置文件    有改动

            服务： app/定时/upseller-webhook-server

      7、影响范围 ：tiktok列表页/发布更新，分类配对，认领到草稿箱

      8、历史数据（是否兼容处理，否则给出跑数据时间）：无

      9、定时任务：(未完成)

           tiktokCategoryJob   分类同步 一周执行一次  不分片

          tiktokCategoryShopRelationJob   店铺分类规则关系   一周执行一次 分片

          tiktokCategoryAttributeJob    分类属性   不分片

          tiktokPublishProductJob   发布中 检测    10分钟一次，分片

          tiktokProductAuditJob   tiktok推送消息记录  10分钟一次，分片

      10、审代码 （责任人：各小组负责人）：2024-12-25 11:00(赵强)   已完成

      11、合并代码（如果为分支则给出分支名。责任人：雯彬）已完成

      12、主干发车（若为分支上线需注明）（责任人：测试）：2024-12-26 10:00(张超)  已完成

      13、主干上alpha（责任人：测试）：2024-12-26 10:30(张超)   已完成

      14、线上测试数据改动做还原处理（若有改动线上数据如：价格、库存、上下架等）（责任人：QA）：张超

      15、灰度方案（责任人：待定）：无

      16、主干上线（责任人：测试）：2024-12-26 14:30(张超)  已完成

      17、回滚方案（责任人：周立伟）：代码回滚至上一版本

      18、回滚后产生的新数据处理方案（责任人：开发）：赵强

      19、应用发布顺序：web端，定时任务，alpha0 ，upseller-webhook-server 已完成

- 前端（若有较大变动）：
      1、是否改动到公共组件：否

      2、是否需要提示前端版本更新：否

      3、是否需要进行前端压力测试：否

      4、其他变动情况：无

