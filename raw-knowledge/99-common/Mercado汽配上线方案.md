- 后端：
      1、表结构变动（责任人：周立伟）：

[嵌入表格]

新增字段

ALTER TABLE t_mercado_product

ADD COLUMN compatibilities TEXT NULL COMMENT '汽配信息' AFTER ms_permalink, 

ADD COLUMN compatibilities_state SMALLINT(1) DEFAULT 0  COMMENT '汽配信息状态' AFTER compatibilities;待执行

        2、分库不分表：

[嵌入表格]

        3、是否需要重新部署管理平台：无

        4、是否需要重新部署alpha0：是

        5、jar包：mercado-api-sdk（1.1.183） 已完成

        6、配置文件、服务：新增t_mercado_vehicle_template_seq，t_mercado_vehicle_template，t_mercado_vehicle_template_detail表的相关配置文件

        7、影响范围 ：mercado列表页，mercado搬家列表页，mercado发布，更新，同步

        8、历史数据（是否兼容处理，否则给出跑数据时间）：无

        9、定时任务：mercadoVehicleJob 汽配信息同步 一周执行一次 不分片

        10、审代码 （责任人：各小组负责人）：2025-1-08 10:30(赵强，周立伟)

        11、合并代码（如果为分支则给出分支名。责任人：周立伟）

        12、主干发车（若为分支上线需注明）（责任人：测试）：2025-01-09 13:30(张超)

        13、主干上alpha（责任人：测试）：2025-01-09 14:40(张超)

        14、线上测试数据改动做还原处理（若有改动线上数据如：价格、库存、上下架等）（责任人：QA）：张超

        15、灰度方案（责任人：待定）：无

        16、主干上线（责任人：测试）：2025-01-09 16:30(张超)

        17、回滚方案（责任人：周立伟）：代码回滚至上一版本

        18、回滚后产生的新数据处理方案（责任人：开发）：康谱华

        19、应用发布顺序：web端，定时任务，alpha0 

- 前端（若有较大变动）：
      1、是否改动到公共组件：否

      2、是否需要提示前端版本更新：否

      3、是否需要进行前端压力测试：否

      4、其他变动情况：无

