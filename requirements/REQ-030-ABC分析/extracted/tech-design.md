【数据】ABC分析技术方案
一、系统概述
1.1 背景介绍
<阐述技术方案产生的原因，当前遇到的问题和瓶颈。可以链接上需求链接>
需求链接：2026/04-【数据】ABC分析
在既有统计能力基础上，新增 ABC 曲线分析能力，用于支持业务从销售贡献角度对 SKU 进行分层识别，输出分类汇总、分页报表以及导出结果
ABC分类规则
若 当前累计占比（含当前 SKU）<= 80%，归为 A 类
若 当前累计占比（含当前 SKU）> 80% 且 <= 95%，归为 B 类
若 当前累计占比（含当前 SKU）> 95%，归为 C 类
1.2 技术调研
<原则上A、S需求必须有，B+需求看情况，包括但不限于代码逻辑、数据接口、接口调用等等，以及问题分析和抽象>
产品销量表：t_product_statistics_summary
变种销量表：t_product_variation_statistics_summary
产品销量syncProductSaleStatJob统计时间：北京时间12:50执行，预计执行10分钟
变种销量syncVariationSaleStatJob统计时间：北京时间12:50执行，预计执行10分钟

针对目前有已知大数据量用户进行数据分析 26年
1.3 名词解释
<介绍技术方案中的术语、专业名词、缩略词>
产品维度分组口径
与现有产品统计列表保持一致：
shop_id
product_id
product_sku
排序字段：
指标值降序
shop_id 升序
product_id 升序
product_sku 升序

变种维度分组口径
与现有变种统计列表保持一致
shop_id
product_id
variation_id
variation_sku
排序字段：
指标值降序
shop_id 升序
product_id 升序
variation_id 升序
variation_sku 升序
展示用 SKU 采用 variation_sku 作为分类边界输出值。
二、设计目标
<阐述技术方案实施的目标、价值、意义，尽量量化>
支持 产品 与 变种 两个维度的 ABC 分析
支持两种统计口径：后端支持筛选订单类型
销售额维度：sales + sample_sales
销量维度：产品是units_sold + sample_units_sold 变种是product_sales + sample_product_sales
提供 6 个接口：
产品 ABC 汇总接口
产品 ABC 分页接口
产品 ABC 导出接口
变种 ABC 汇总接口
变种 ABC 分页接口
变种 ABC 导出接口
在大数据量场景下保证可用性与性能稳定性
保证排序、累计占比、分类结果在全量结果集上的语义一致性

三、总体设计
3.1 架构设计
<通过架构图描述涉及模块、系统边界、系统分层>

3.2 服务流程交互
<描述业务流程、用户场景（正向场景、逆向场景、异常场景等），包括服务流程图、用例图等等；说明技术方案的依赖和影响，比如前端与服务端、业务上下游等等>
3.3 扩展性设计
<业务流程和业务能力抽象，针对多场景、多渠道等变化的适应性设计，比如设计模式、流程编排、规则引擎/规范配置、松耦合等等>
销售额、销量 共享计算层
负责：
指标值统一计算
占比格式化
A/B/C 分类判断
汇总累计逻辑
分页当前页累计逻辑

沿用根据puid决定走tdsql或mysql查询表数据
筛选产品销量top50的puid以及对应的量

汇总接口自适应策略（待定）
数据量<=10w，采用 分页分批查询，每页按1W查，记录最末ID位移
先查聚合后总条数
再查总指标值
按稳定排序顺序分页分批读取数据，id、销售额、销量
在 Java 侧顺序累计
实时归类 A/B/C，汇总数量、占比、首尾 SKU
数据量>10w，采用 等频分桶+边界局部精准查询
先查聚合后总条数
查总指标值
按固定桶数（10）计算每桶理论行数
通过 SQL 探测每桶聚合指标总和及首尾 SKU
在桶级别先定位 80%、95% 落点大致位置
对边界桶数据做局部精确读取
合并桶级累计结果与边界精算结果，得到最终 A/B/C 汇总

分页接口、导出接口 计算ABC指标
查询总指标值
查询当前页聚合结果（按稳定全局排序）
查询当前页之前所有数据的前缀累计指标值
用“前缀累计值 + 当前页逐行值”计算当前页每一行的：
有效指标值
指标占比
累计占比
ABC 分类

产品自带产品图片，变种需要另外做产品链接关联

3.4 接口设计
<http接口定义、入参/出参、错误码、容量qps/预估qps，粘贴Yapi链接>
产品 ABC 汇总接口 
/statistics/product-abc-summary
入参：
puid
日期范围：beginDate、endDate
平台：platform
店铺：shopIdList
出参：
分类标识
SKU 个数
SKU 占比
指标总值（销售额 / 销量）
指标占比
该类首个 SKU
该类最后一个 SKU

产品 ABC 分页接口
/statistics/product-abc-page
入参：
puid
日期范围：beginDate、endDate
平台：platform
店铺：shopIdList
出参：在保留现有产品/变种列表字段的基础上，新增：
有效指标值
单 SKU 指标占比
累计指标占比
ABC 分类

产品 ABC 导出接口
/statistics/product-abc-export
沿用约束：
单次导出记录数 不得超过 20000
导出采用 流式读取 + 流式写出
在保留现有产品/变种列表字段的基础上，新增：
有效指标值
单 SKU 指标占比
累计指标占比
ABC 分类

变种 ABC 汇总接口
/statistics/variation-abc-summary
入参：
puid
日期范围：beginDate、endDate
平台：platform
店铺：shopIdList
出参：
分类标识
SKU 个数
SKU 占比
指标总值（销售额 / 销量）
指标占比
该类首个 SKU
该类最后一个 SKU

变种 ABC 分页接口
/statistics/variation-abc-page
入参：
puid
日期范围：beginDate、endDate
平台：platform
店铺：shopIdList
出参：在保留现有产品/变种列表字段的基础上，新增：
有效指标值
单 SKU 指标占比
累计指标占比
ABC 分类

变种 ABC 导出接口
/statistics/variation-abc-export
沿用约束：
单次导出记录数 不得超过 20000
导出采用 
在保留现有产品/变种列表字段的基础上，新增：
有效指标值
单 SKU 指标占比
累计指标占比
ABC 分类

3.5 Kafka设计
<包括所属服务、topic、group、topic、实体，说明使用原因>

3.6 Mysql设计
<Mysql存储层的设计，包括ER图、表结构，说明原因>

3.7 数据清洗
<历史数据清洗的内容、规则，说明使用原因>

3.8 Redis设计
<Redis等存储层的设计，包括使用的集群、key定义、数据类型、过期时间，说明使用原因>

四、预期风险
<描述技术方案的风险点及预案，如果没有可以忽略>
问题记录
大数据量测试响应速度
五、部署方案
5.1 上线方案
<补充上线方案链接，上线方案>

5.2 降级方案
<说明上线后出现问题或者故障的回滚方案，比如回滚代码、关闭开关等等>

5.3 灰度方案
<说明上线的灰度方案，比如平台、用户等等>
采用灰度放量读数据的形式，本次流量直接对接数仓
业务信息维度
针对puid维度进行白名单优先，配置上想要体验本次功能的用户
流量维度：使用puid进行流量比例控制 [0, ratio）
前端展示入口灰度
GET /api/statistics/grayscale/abc-analysis，响应是否可见true/false
nacos配置文件 涉及相关配置文件app服务
供参考


PS：适用范围，A、S级需求必须有，B+灵活把控

puid | 产品销量 | 变种销量
19410  | 2.9w | 3.7w
141033 | 5k | 6k
2484 | 85w | 95w
26983 | 1.5w | 2.7w
22668 | 6k | 7k
flowchart TD
    Start([开始]) --> Job1[定时任务: syncProductSaleStatJob]
    Start --> Job2[定时任务: syncVariationSaleStatJob]
    
    Job1 --> Table1[(生成表: t_product_statistics_summary)]
    Job2 --> Table2[(生成表: t_product_variation_statistics_summary)]
    
    Table1 --> Merge[根据入参查询两个表]
    Table2 --> Merge
    
    Merge --> Output[输出最终数据]
    Output --> Stop([结束])
Java
// 流量维度控制伪代码
public boolean shouldRouteToGray(long puid, int ratio) {
    if (ratio <= 0) return false;
    if (ratio >= 100) return true;
    // 使用Hash保证同一个ID的请求一致性，避免业务混乱
    int bucket = Math.abs(Hashing.murmur3_128().hashLong(id).asInt()) % 100;
    return bucket < ratio;
}
YAML
# 配置灰度
gray:
    common:
        abc-analysis: 
            # 灰度总开关
            enable: true
            # 灰度白名单puid
            whitelist: 2484
            # 灰度放量比例
            ratio: 10 
            
SQL
# 产品销量10w以上的用户
2484
13116
50231
45614
43915
19803
66159
32298
40066
95323
6379
33209
4608
66964
44390
8493
94461
200970
55266
131254
51423
7965
46536
42519
44080
19185
17590
104721
25163
45876
40649
64429
109707
17429