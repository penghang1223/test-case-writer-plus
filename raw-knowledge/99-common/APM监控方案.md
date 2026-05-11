# Upseller 系统 APM 监控方案（链路追踪）

本文档合并了 APM 选型说明、SkyWalking 接入方案与实操步骤；第六章含自建（SkyWalking/Elastic APM）与腾讯云 APM 的成本比对便于方案选型；文末单独说明 requestId 的局限性及采用 SkyWalking TraceId 的优势。

---

## 一、当前系统版本分析

### 1.1 核心版本（来自 parent myj-parent:1.1.14 与 dependency tree）

| 类别 | 版本 | 说明 | JDK | 1.8 | 项目明确要求不可改动（maven.compiler.source/target=1.8） | Spring Boot | 2.4.13 | 主体依赖均为 2.4.13 | Spring Cloud | 3.0.6 / 3.0.7 | bootstrap、config、openfeign | Spring Cloud Alibaba | 2021.0.4.0 | Nacos Config、Sentinel |
类别

版本

说明

JDK

1.8

项目明确要求不可改动（maven.compiler.source/target=1.8）

Spring Boot

2.4.13

主体依赖均为 2.4.13

Spring Cloud

3.0.6 / 3.0.7

bootstrap、config、openfeign

Spring Cloud Alibaba

2021.0.4.0

Nacos Config、Sentinel

### 1.2 主要第三方依赖版本

| 依赖 | 版本 | 与 APM 的关系 | MyBatis Spring Boot Starter | 2.1.4 | 需支持 SQL 与 Mapper 追踪 | ShardingSphere JDBC | 5.0.0 | 需支持分库分表场景下的 SQL 追踪 | Druid | 1.2.12 | 数据源层可配合 Agent 做 SQL 统计 | MySQL Connector | 8.0.29 | Agent 支持 MySQL 协议追踪 | Redisson | 3.15.6 | 需支持 Redis 调用追踪 | Spring Kafka | 2.6.12 | 需支持消息生产/消费链路 | OpenFeign | 3.0.7 | 需支持 HTTP 跨服务调用链路 | Log4j2 | (Spring Boot 2.4) | 需与 Agent 的日志输出兼容 | Nacos / Sentinel | 已使用 | 与 APM 无冲突，可并存 |
依赖

版本

与 APM 的关系

MyBatis Spring Boot Starter

2.1.4

需支持 SQL 与 Mapper 追踪

ShardingSphere JDBC

5.0.0

需支持分库分表场景下的 SQL 追踪

Druid

1.2.12

数据源层可配合 Agent 做 SQL 统计

MySQL Connector

8.0.29

Agent 支持 MySQL 协议追踪

Redisson

3.15.6

需支持 Redis 调用追踪

Spring Kafka

2.6.12

需支持消息生产/消费链路

OpenFeign

3.0.7

需支持 HTTP 跨服务调用链路

Log4j2

(Spring Boot 2.4)

需与 Agent 的日志输出兼容

Nacos / Sentinel

已使用

与 APM 无冲突，可并存

注意：spring-boot-starter-validation 在 pom 中使用了 RELEASE，实际解析到了 4.1.0-M2，建议在 parent 或本项目中固定为 2.4.x 与整体一致。

---

## 二、SkyWalking 方案（推荐）

### 2.1 版本兼容性结论

- JDK 8：仅支持 SkyWalking Java Agent 8.x（9.x Agent 要求 JDK 11+）。
- Spring Boot 2.4.x：SkyWalking 8.x Agent 对 Spring Boot 2.x、Tomcat、Feign、Kafka、Redis、MyBatis、JDBC、Druid 等均有官方插件支持。
- 推荐版本：
- Java Agent：apache-skywalking-java-agent-8.18.0 或 8.16.x（兼容 JDK 8 + Spring Boot 2.x）。
- OAP Server + UI：9.0.0 或 8.16.0（OAP 9.x 可接收 8.x Agent 上报数据）。
### 2.2 架构示意

### 2.3 部署方式建议

| 环境 | OAP + UI 部署方式 | 存储 | 开发/测试 | Docker Compose 一键启动 OAP + UI，OAP 使用 H2 | H2 | 生产 | K8s 或虚拟机部署 OAP 集群 + 已有 ES/MySQL | Elasticsearch 7.x 或 MySQL |
环境

OAP + UI 部署方式

存储

开发/测试

Docker Compose 一键启动 OAP + UI，OAP 使用 H2

H2

生产

K8s 或虚拟机部署 OAP 集群 + 已有 ES/MySQL

Elasticsearch 7.x 或 MySQL

### 2.4 与现有技术栈的兼容点

- Nacos / Sentinel：仅做配置与限流，与 SkyWalking 无冲突；Agent 的 service_name 建议与注册到 Nacos 的名称一致或可区分。
- Log4j2：使用 Log4j2 时，通过 toolkit 在 pattern 中输出 %traceId，无需替换日志框架。
- ShardingSphere：Agent 对 JDBC/MyBatis 的追踪在 ShardingSphere 下层仍有效，可按 SQL 维度查看。
- Kafka 模块：本项目中 kafka 模块不是单独进程，仅是依赖包，定义消息消费与生产的规范；消费者与生产者随 frontend 等主应用同一进程启动，挂载 Agent 后 Kafka 的收发链路会与主应用一起在 SkyWalking UI 中展示。
### 2.5 能力清单（链路追踪 + 基础 APM）

- 链路追踪：HTTP、Feign、Kafka、Redis、JDBC/MyBatis、Druid 等自动埋点，跨服务 TraceId 串联。
- 拓扑：服务依赖关系自动生成。
- 指标：接口响应时间、吞吐、错误率等（OAP 聚合后可在 UI 查看）。
- 日志关联：日志中输出 TraceId（%traceId），与 UI 中的 Trace 一一对应。
---

## 三、应用侧接入（无代码侵入）

### 3.1 依赖与 Log4j2 配置

- Toolkit 依赖：在 common 模块（或主应用所在模块）的 pom.xml 中已添加 apm-toolkit-log4j-2.x（版本与 Agent 一致，如 8.16.0），与 Agent 配合后可在 Log4j2 的 pattern 中使用 %traceId 输出 SkyWalking 的 TraceId。
- Log4j2 pattern：在 log4j2-console.xml、log4j2-files.xml 中使用 %traceId（SkyWalking 提供的 PatternConverter，会输出形如 TID: xxx.xxx.xxx）。不要使用 tid:%traceId 以免出现 tid:TID: 重复；未挂载 Agent 时 %traceId 为空，不影响 requestId 等字段。
- requestId：保留 requestId:%X{requestId}，与 %traceId 同时存在，分别用于业务标识与链路查询。
### 3.2 弃用项目自维护的 TraceContext

- 接入 SkyWalking 后，不再使用 com.meiyunji.upseller.common.util.TraceContext 的 setTraceId / generateTraceId / removeTraceId 作为链路 TraceId。
- 若需在异步/线程池中传递链路，依赖 SkyWalking Agent 的跨线程传播，或仅保留 requestId（RequestLogContextHolder）用于业务侧请求关联。
### 3.3 关键 Agent 配置项

可在 agent/config/agent.config 中写死，或通过环境变量/启动参数覆盖：

| 配置项 | 建议值 | 说明 | agent.service_name | upseller-frontend / upseller-kafka | 服务名，多实例可加后缀如 _pod1 | collector.backend_service | OAP 地址:11800 | OAP gRPC 端口，默认 11800 | logging.level | INFO | Agent 自身日志级别 | plugin.springmvc.collect_http_params | false | 生产建议关闭，避免敏感参数上报 | plugin.jdbc.trace_sql_parameters | false | 生产建议关闭，避免 SQL 参数泄露 |
配置项

建议值

说明

agent.service_name

upseller-frontend / upseller-kafka

服务名，多实例可加后缀如 _pod1

collector.backend_service

OAP 地址:11800

OAP gRPC 端口，默认 11800

logging.level

INFO

Agent 自身日志级别

plugin.springmvc.collect_http_params

false

生产建议关闭，避免敏感参数上报

plugin.jdbc.trace_sql_parameters

false

生产建议关闭，避免 SQL 参数泄露

---

## 四、实操步骤：下载 Agent、配置与挂载

### 4.1 版本要求

- JDK：1.8（当前项目固定）
- SkyWalking Java Agent：8.x（推荐 8.18.0 或 8.16.x），与 Spring Boot 2.4.x 兼容
- OAP Server：8.16+ 或 9.x
### 4.2 下载 Agent

从 Apache SkyWalking 归档 下载 apache-skywalking-java-agent-8.18.0.tgz（或 8.16.x），解压到目录，例如：

- Windows: D:\skywalking\agent
- Linux: /opt/skywalking\agent
### 4.3 使用本目录配置（可选）

将 deploy/skywalking/agent.config 中需要的项合并到 Agent 解压目录下的 config/agent.config，或通过 JVM 参数覆盖，例如：

### 4.4 在项目中挂载 Agent

Upseller 主应用为 frontend 模块。Agent 需单独下载，与 OAP 安装目录无关；OAP 需先启动（如 D:\develop\apache-skywalking-apm-bin\bin\startup.bat），Agent 上报地址默认为 127.0.0.1:11800。

#### 方式一：命令行运行已打好的 jar（推荐生产/联调）

在项目根目录执行 mvn package -DskipTests 后：

#### 方式二：Maven 启动（开发时）

在项目根目录执行，通过 MAVEN_OPTS 传入 Agent（PowerShell 示例）：

#### 方式三：IDEA 中运行

1. 打开 Run/Debug Configurations，选择或新建 Application，Main class 为 com.meiyunji.upseller.frontend.UpsellerApplication，Module 选 frontend。
1. 在 VM options 中增加（路径按本机 Agent 实际位置修改）：
1. 应用并运行。若 VM options 被折叠，可勾选 “Add VM options” 或 “Modify options” → “Add VM options”。
说明：kafka 模块为依赖包（Spring Kafka 2.6.12），消息消费与生产随主应用（如 frontend）同一进程运行，无需单独挂载 Agent 或单独设置 service_name。

### 4.5 启动 OAP + UI（本地联调）

可使用官方 Docker 方式快速启动：

- UI 默认访问：http://127.0.0.1:8080
- OAP gRPC 默认端口：11800
### 4.6 在 SkyWalking UI 中按 TraceId 排查

- 从应用日志中复制 TraceId（%traceId 输出，形如 TID: xxx.xxx.xxx），在 SkyWalking UI 的「Trace」或「Log」中按该 ID 搜索，即可定位完整调用链。
---

## 五、接入 SkyWalking Agent 对应用的影响与调优

挂载 SkyWalking Java Agent 后，会在运行时对字节码进行增强并上报数据，对应用存在一定资源占用与性能影响。在保证可观测性的前提下，可通过配置与调优将影响控制在可接受范围内。

### 5.1 对应用的影响（CPU、内存、I/O）

| 维度 | 影响说明 | 主要来源 | CPU | Agent 在方法入口/出口插桩、上下文传递、序列化等会带来额外 CPU 开销；高 QPS 时占比更明显，通常约 3%～10%（视采样与插件数量而定）。 | 字节码增强执行、Trace 构建与序列化、定时心跳与上报。 | 内存 | 每个 Trace/Span 会占用堆内存；未采样的请求也会在入口处做判断。Agent 自身及缓冲队列会占用一定非堆/堆外内存。 | Span 上下文、缓冲队列、类增强后的元数据。 | I/O（网络） | Agent 通过 gRPC 将 Trace、JVM 指标等上报到 OAP，会产生额外网络 I/O；OAP 不可达或网络抖动时会重试或缓冲。 | 与 OAP 的 gRPC 长连接、批量上报。 | 启动与加载 | 启动时加载 Agent 及大量插件会略增加 JVM 启动时间；首次请求可能触发懒加载的类增强。 | Agent 与插件初始化、类转换。 |
维度

影响说明

主要来源

CPU

Agent 在方法入口/出口插桩、上下文传递、序列化等会带来额外 CPU 开销；高 QPS 时占比更明显，通常约 3%～10%（视采样与插件数量而定）。

字节码增强执行、Trace 构建与序列化、定时心跳与上报。

内存

每个 Trace/Span 会占用堆内存；未采样的请求也会在入口处做判断。Agent 自身及缓冲队列会占用一定非堆/堆外内存。

Span 上下文、缓冲队列、类增强后的元数据。

I/O（网络）

Agent 通过 gRPC 将 Trace、JVM 指标等上报到 OAP，会产生额外网络 I/O；OAP 不可达或网络抖动时会重试或缓冲。

与 OAP 的 gRPC 长连接、批量上报。

启动与加载

启动时加载 Agent 及大量插件会略增加 JVM 启动时间；首次请求可能触发懒加载的类增强。

Agent 与插件初始化、类转换。

上述影响在默认配置、中等 QPS 下多数应用可接受；高并发或资源敏感场景需结合下文进行调优。

### 5.2 在保证不影响应用的前提下如何调优

| 调优方向 | 建议配置/做法 | 说明 | 采样率 | 配置 agent.sample_n_per_3_secs（如 -1 表示不限制，可改为正整数限制每秒采样条数）；高 QPS 场景可适当降低采样率。 | 减少上报的 Trace 数量，直接降低 CPU、内存与网络 I/O，对排查影响较小（仍可看拓扑与部分链路）。 | 关闭非必要插件 | 在 agent/config/agent.config 中通过 plugin.exclude_plugins 排除不使用的中间件插件（如不用的 MQ、不用的 HTTP 客户端）。 | 减少插桩点与类增强范围，降低 CPU 与内存占用。 | 关闭敏感数据采集 | 生产环境设置 plugin.springmvc.collect_http_params=false、plugin.jdbc.trace_sql_parameters=false。 | 减少序列化与上报数据量，兼顾安全与 I/O。 | 缓冲与异步 | Agent 默认异步批量上报，可关注 agent.buffer_size 等（一般默认即可）；避免 OAP 不可达时缓冲无限增长。 | 控制内存与网络峰值，避免阻塞业务线程。 | OAP 可用性与网络 | 保证 OAP 地址稳定、网络延迟低；部署在同一可用区或专线可降低上报延迟与重试。 | 减少连接重建与重试，降低 I/O 与 CPU 抖动。 | JVM 资源 | 若对内存敏感，可适当增加堆或限制 Agent 相关缓冲；监控应用本身 GC 与 CPU 曲线，对比挂载前后。 | 为 Agent 预留合理资源，避免与业务争抢。 | 分阶段上线 | 先在单实例或低流量环境挂载，观察 CPU、内存、RT 等指标，再逐步全量。 | 验证影响在可接受范围内再推广。 |
调优方向

建议配置/做法

说明

采样率

配置 agent.sample_n_per_3_secs（如 -1 表示不限制，可改为正整数限制每秒采样条数）；高 QPS 场景可适当降低采样率。

减少上报的 Trace 数量，直接降低 CPU、内存与网络 I/O，对排查影响较小（仍可看拓扑与部分链路）。

关闭非必要插件

在 agent/config/agent.config 中通过 plugin.exclude_plugins 排除不使用的中间件插件（如不用的 MQ、不用的 HTTP 客户端）。

减少插桩点与类增强范围，降低 CPU 与内存占用。

关闭敏感数据采集

生产环境设置 plugin.springmvc.collect_http_params=false、plugin.jdbc.trace_sql_parameters=false。

减少序列化与上报数据量，兼顾安全与 I/O。

缓冲与异步

Agent 默认异步批量上报，可关注 agent.buffer_size 等（一般默认即可）；避免 OAP 不可达时缓冲无限增长。

控制内存与网络峰值，避免阻塞业务线程。

OAP 可用性与网络

保证 OAP 地址稳定、网络延迟低；部署在同一可用区或专线可降低上报延迟与重试。

减少连接重建与重试，降低 I/O 与 CPU 抖动。

JVM 资源

若对内存敏感，可适当增加堆或限制 Agent 相关缓冲；监控应用本身 GC 与 CPU 曲线，对比挂载前后。

为 Agent 预留合理资源，避免与业务争抢。

分阶段上线

先在单实例或低流量环境挂载，观察 CPU、内存、RT 等指标，再逐步全量。

验证影响在可接受范围内再推广。

结论：通过采样率、排除不需要的插件、关闭参数采集及保证 OAP 稳定，可在不影响业务的前提下将 Agent 对 CPU、内存、I/O 的影响控制在较低水平；高 QPS 场景优先考虑采样与插件精简。

---

## 六、其他 APM 方案简要对比（SkyWalking / Elastic APM / Pinpoint）

在 JDK 8 + Spring Boot 2.4 前提下，重点对 SkyWalking、Elastic APM、Pinpoint 三者做对比，便于选型。

### 6.1 三者对比总览

| 维度 | SkyWalking | Elastic APM | Pinpoint | 接入方式 | Java Agent，无代码侵入 | Java Agent 或 SDK，Agent 无侵入 | Java Agent，无代码侵入 | 对应用影响 | 轻量～中等，可调采样与插件 | 轻量，与 ELK 栈集成时需考虑整体资源 | 较重，Agent 与 Collector 资源占用相对高 | 存储与后端 | 自建 OAP + 可选 H2/ES/MySQL 等 | 上报至 Elasticsearch，与 Kibana/ELK 天然集成 | 自建 Collector + HBase（或可选其他存储） | UI 与拓扑 | 自带 UI，拓扑、Trace、日志关联完善 | Kibana APM 界面，与 ES 日志/指标统一 | 自带 UI，调用链与拓扑细致，界面较重 | 社区与生态 | Apache 顶级项目，中文社区活跃，插件丰富 | Elastic 官方，与 ELK/ECK 生态统一 | 开源社区，文档与插件相对少 | JDK 8 支持 | 8.x Agent 对 JDK 8 支持完善 | Java Agent 支持 JDK 8 | 对 JDK 8 友好 | 跨服务与协议 | 支持 HTTP/gRPC/Feign/Kafka/JDBC/Redis 等 | 支持常见 HTTP、DB、消息等 | 支持多种协议，插件粒度细 | TraceId 与日志 | 提供 toolkit，Log4j2 等可用 %traceId 与 UI 联动 | 支持在日志中关联 trace id | 支持在日志中关联 trace |
维度

SkyWalking

Elastic APM

Pinpoint

接入方式

Java Agent，无代码侵入

Java Agent 或 SDK，Agent 无侵入

Java Agent，无代码侵入

对应用影响

轻量～中等，可调采样与插件

轻量，与 ELK 栈集成时需考虑整体资源

较重，Agent 与 Collector 资源占用相对高

存储与后端

自建 OAP + 可选 H2/ES/MySQL 等

上报至 Elasticsearch，与 Kibana/ELK 天然集成

自建 Collector + HBase（或可选其他存储）

UI 与拓扑

自带 UI，拓扑、Trace、日志关联完善

Kibana APM 界面，与 ES 日志/指标统一

自带 UI，调用链与拓扑细致，界面较重

社区与生态

Apache 顶级项目，中文社区活跃，插件丰富

Elastic 官方，与 ELK/ECK 生态统一

开源社区，文档与插件相对少

JDK 8 支持

8.x Agent 对 JDK 8 支持完善

Java Agent 支持 JDK 8

对 JDK 8 友好

跨服务与协议

支持 HTTP/gRPC/Feign/Kafka/JDBC/Redis 等

支持常见 HTTP、DB、消息等

支持多种协议，插件粒度细

TraceId 与日志

提供 toolkit，Log4j2 等可用 %traceId 与 UI 联动

支持在日志中关联 trace id

支持在日志中关联 trace

### 6.2 SkyWalking 与 Elastic APM 专项对比（使用方式与对业务影响）

二者均为 Java Agent 无侵入接入，但在使用习惯和对业务的影响上存在差异，选型时可重点参考下表。

#### 6.2.1 使用方式对比

| 维度 | SkyWalking | Elastic APM | Agent 挂载 | 仅需 -javaagent 指定 skywalking-agent.jar，通过 agent.config 或 JVM 参数配置服务名、OAP 地址。 | 同样 -javaagent 指定 elastic-apm-agent.jar，需配置 service_name、APM Server URL（含认证 token）。 | 后端与 UI | 自带 OAP + 独立 Web UI（SkyWalking UI），与存储解耦；可接 H2/ES/MySQL，UI 仅连 OAP。 | 数据上报到 APM Server 再写入 Elasticsearch，需自建或使用 Elastic Cloud；查看链路、指标、日志均在 Kibana 的 APM 应用内完成。 | 配置与运维 | OAP 与存储（如 ES）需自行部署、扩缩容与监控；配置项以 agent.config + 环境变量为主，中文文档与社区较多。 | 若已有 ELK/ECK，只需部署 APM Server 并配置 ES 与 Kibana；配置与 Elastic 生态统一（YAML、Kibana 等），英文为主。 | TraceId 与日志 | 通过 apm-toolkit-log4j-2 在 Log4j2 的 pattern 中直接使用 %traceId，与 SkyWalking UI 中的 Trace 一一对应，无需改业务代码。 | 通过 apm-agent-logging 或 MDC 将 trace_id 注入日志；在 Kibana 中可用 trace id 关联 APM 与日志索引，需在 Kibana 侧配置日志数据源与关联。 | 与现有技术栈 | 与 Nacos、Sentinel、Log4j2、ShardingSphere 等无冲突；插件按组件自动生效（Feign、Kafka、Redis、JDBC 等）。 | 与 Spring Boot / Nacos 等兼容；若已用 Filebeat + ES 打日志，易与 APM 在 Kibana 内做「链路 + 日志」联动。 | 排查习惯 | 从日志拿 TraceId → 在 SkyWalking UI「Trace」中搜索 → 看完整调用链与 Span 耗时。 | 从日志拿 trace_id → 在 Kibana APM 中按 trace 查询；或从 APM 错误/慢事务下钻到对应日志。 |
维度

SkyWalking

Elastic APM

Agent 挂载

仅需 -javaagent 指定 skywalking-agent.jar，通过 agent.config 或 JVM 参数配置服务名、OAP 地址。

同样 -javaagent 指定 elastic-apm-agent.jar，需配置 service_name、APM Server URL（含认证 token）。

后端与 UI

自带 OAP + 独立 Web UI（SkyWalking UI），与存储解耦；可接 H2/ES/MySQL，UI 仅连 OAP。

数据上报到 APM Server 再写入 Elasticsearch，需自建或使用 Elastic Cloud；查看链路、指标、日志均在 Kibana 的 APM 应用内完成。

配置与运维

OAP 与存储（如 ES）需自行部署、扩缩容与监控；配置项以 agent.config + 环境变量为主，中文文档与社区较多。

若已有 ELK/ECK，只需部署 APM Server 并配置 ES 与 Kibana；配置与 Elastic 生态统一（YAML、Kibana 等），英文为主。

TraceId 与日志

通过 apm-toolkit-log4j-2 在 Log4j2 的 pattern 中直接使用 %traceId，与 SkyWalking UI 中的 Trace 一一对应，无需改业务代码。

通过 apm-agent-logging 或 MDC 将 trace_id 注入日志；在 Kibana 中可用 trace id 关联 APM 与日志索引，需在 Kibana 侧配置日志数据源与关联。

与现有技术栈

与 Nacos、Sentinel、Log4j2、ShardingSphere 等无冲突；插件按组件自动生效（Feign、Kafka、Redis、JDBC 等）。

与 Spring Boot / Nacos 等兼容；若已用 Filebeat + ES 打日志，易与 APM 在 Kibana 内做「链路 + 日志」联动。

排查习惯

从日志拿 TraceId → 在 SkyWalking UI「Trace」中搜索 → 看完整调用链与 Span 耗时。

从日志拿 trace_id → 在 Kibana APM 中按 trace 查询；或从 APM 错误/慢事务下钻到对应日志。

总结：SkyWalking 是「独立 UI + OAP + 自选存储」，链路与日志关联靠 %traceId 与 UI 搜索；Elastic APM 是「Kibana 内 APM + ES 存储」，适合已有 ELK 时把链路、指标、日志统一在一套控制台内使用。

#### 6.2.2 对业务的影响对比

| 维度 | SkyWalking | Elastic APM | Agent 开销 | 插桩点较多（Tomcat/Feign/Kafka/JDBC/Redis/MyBatis 等），默认全量采样时 CPU/内存占用中等（约 3%～10%，视 QPS 与插件数）；可通过 采样率（如 agent.sample_n_per_3_secs）和 排除不需要的插件 明显降低。 | Agent 相对克制，默认采样与插件数量适中，同等 QPS 下 CPU/内存占用通常略低于 SkyWalking 全插件；同样支持采样率与关闭部分 instrumentation 控制开销。 | 采样与限流 | 支持「每 3 秒 N 条」等限流采样，未采样请求仍会做入口判断（有少量开销）；可配合 plugin.exclude_plugins 减少不必要插桩。 | 支持采样率、按错误/慢事务采样等，策略在 agent 或 server 侧可配；未采样请求开销较小。 | 启动与类加载 | 启动时加载 Agent 及大量插件会略增 JVM 启动时间；首次调用某类时触发字节码增强，可能有首请求略慢现象。 | 插件相对精简，启动与首次请求的额外耗时一般略小；具体视开启的 instrumentation 数量而定。 | 网络与依赖 | 通过 gRPC 上报 OAP；OAP 不可达时会重试与缓冲，需注意缓冲上限与网络稳定性，避免长时间不可达导致内存或阻塞。 | 通过 HTTP 上报 APM Server；同样有缓冲与重试，需保证 APM Server 与 ES 可用性。 | 对 GC / 堆外内存 | Span 与缓冲会占用堆与堆外内存；高 QPS 全量采样时需关注 GC 与 metaspace，调低采样或排除插件后可显著缓解。 | 整体占用通常略低，但在高 QPS、高采样率下也需关注堆与 GC。 | 可调优程度 | 采样、插件开关、HTTP/JDBC 参数采集开关等均可配，对「控制对业务影响」的可调空间大。 | 采样与部分 instrumentation 可关，调优项相对集中，满足大部分场景。 |
维度

SkyWalking

Elastic APM

Agent 开销

插桩点较多（Tomcat/Feign/Kafka/JDBC/Redis/MyBatis 等），默认全量采样时 CPU/内存占用中等（约 3%～10%，视 QPS 与插件数）；可通过 采样率（如 agent.sample_n_per_3_secs）和 排除不需要的插件 明显降低。

Agent 相对克制，默认采样与插件数量适中，同等 QPS 下 CPU/内存占用通常略低于 SkyWalking 全插件；同样支持采样率与关闭部分 instrumentation 控制开销。

采样与限流

支持「每 3 秒 N 条」等限流采样，未采样请求仍会做入口判断（有少量开销）；可配合 plugin.exclude_plugins 减少不必要插桩。

支持采样率、按错误/慢事务采样等，策略在 agent 或 server 侧可配；未采样请求开销较小。

启动与类加载

启动时加载 Agent 及大量插件会略增 JVM 启动时间；首次调用某类时触发字节码增强，可能有首请求略慢现象。

插件相对精简，启动与首次请求的额外耗时一般略小；具体视开启的 instrumentation 数量而定。

网络与依赖

通过 gRPC 上报 OAP；OAP 不可达时会重试与缓冲，需注意缓冲上限与网络稳定性，避免长时间不可达导致内存或阻塞。

通过 HTTP 上报 APM Server；同样有缓冲与重试，需保证 APM Server 与 ES 可用性。

对 GC / 堆外内存

Span 与缓冲会占用堆与堆外内存；高 QPS 全量采样时需关注 GC 与 metaspace，调低采样或排除插件后可显著缓解。

整体占用通常略低，但在高 QPS、高采样率下也需关注堆与 GC。

可调优程度

采样、插件开关、HTTP/JDBC 参数采集开关等均可配，对「控制对业务影响」的可调空间大。

采样与部分 instrumentation 可关，调优项相对集中，满足大部分场景。

结论：对业务的影响上，二者在「可调、可控」前提下都能做到轻量；Elastic APM 默认往往略轻一些，SkyWalking 通过采样与插件裁剪后也能达到相当水平，选型时更取决于是否已有 ELK、是否希望用独立 SkyWalking UI 以及团队对两种生态的熟悉程度。

### 6.3 优缺点与适用场景

| 方案 | 优点 | 缺点 | 适用场景 | SkyWalking | 无侵入、插件全、中文友好、自带 UI 与拓扑、对应用影响可调（采样/插件）、TraceId 与 Log4j2 易集成 | 需自建或维护 OAP 与存储 | 首选：需要完整链路+拓扑+指标，且希望控制 Agent 对应用影响 | Elastic APM | 与 Elasticsearch/Kibana 深度集成，日志+指标+链路统一、Agent 较轻量 | 强依赖 ES 生态，存储与许可成本需考虑；自建 OAP 场景不适用 | 已有 ELK/ECK 栈，希望 APM 与日志/指标统一在 Kibana | Pinpoint | 无侵入、调用链与拓扑非常细致、可定制性强 | Agent 与 Collector 资源占用较高、HBase 等部署复杂、社区与文档相对少 | 已有 Pinpoint 或对调用链细粒度要求极高、可接受较高资源占用 |
方案

优点

缺点

适用场景

SkyWalking

无侵入、插件全、中文友好、自带 UI 与拓扑、对应用影响可调（采样/插件）、TraceId 与 Log4j2 易集成

需自建或维护 OAP 与存储

首选：需要完整链路+拓扑+指标，且希望控制 Agent 对应用影响

Elastic APM

与 Elasticsearch/Kibana 深度集成，日志+指标+链路统一、Agent 较轻量

强依赖 ES 生态，存储与许可成本需考虑；自建 OAP 场景不适用

已有 ELK/ECK 栈，希望 APM 与日志/指标统一在 Kibana

Pinpoint

无侵入、调用链与拓扑非常细致、可定制性强

Agent 与 Collector 资源占用较高、HBase 等部署复杂、社区与文档相对少

已有 Pinpoint 或对调用链细粒度要求极高、可接受较高资源占用

### 6.4 成本比对（利于方案选型）

以下按生产环境自建与云厂商套餐两种模式，对 SkyWalking、Elastic APM、腾讯云 APM 做成本对比：

- Elasticsearch：8C16G、200G、2 节点，折前 3736 元/月，按约 3 折计算折后 1120.8 元/月；
- OAP Server：8C16G，折后 404.10 元/月；
- 腾讯云 APM：按官网套餐年付 7 折计。
在此基础上，有：

| 方案 | 部署/计费方式 | 资源构成 | 月成本（元） | 年成本（元） | 说明 | SkyWalking | 自建，按云服务器付费 | 1 台 OAP Server（8C16G）+ ES 集群（8C16G 200G × 2 节点） | 1120.8（ES）+ 404.10（OAP）≈ 1524.9 | 1524.9 × 12 ≈ 18,298.8 | 需自行部署、运维 OAP 与 ES；存储与扩展可自行控制。 | Elastic APM | 自建，按云服务器付费 | 1 台 APM Server（8C16G）+ ES 集群（8C16G 200G × 2 节点） | 1120.8（ES）+ 404.10（APM Server）≈ 1524.9 | 1524.9 × 12 ≈ 18,298.8 | 与 SkyWalking 资源规格接近，需自建 ES 与 Kibana/APM Server。 | 腾讯云 APM | 按套餐付费（SaaS） | 无需自建服务器，按套餐额度计费 | 约 15,96（年付摊分） | 原价 273,600，年付 7 折 28728原价41010 | 免运维、开箱即用；成本与套餐档位与采样量相关。 |
方案

部署/计费方式

资源构成

月成本（元）

年成本（元）

说明

SkyWalking

自建，按云服务器付费

1 台 OAP Server（8C16G）+ ES 集群（8C16G 200G × 2 节点）

1120.8（ES）+ 404.10（OAP）≈ 1524.9

1524.9 × 12 ≈ 18,298.8

需自行部署、运维 OAP 与 ES；存储与扩展可自行控制。

Elastic APM

自建，按云服务器付费

1 台 APM Server（8C16G）+ ES 集群（8C16G 200G × 2 节点）

1120.8（ES）+ 404.10（APM Server）≈ 1524.9

1524.9 × 12 ≈ 18,298.8

与 SkyWalking 资源规格接近，需自建 ES 与 Kibana/APM Server。

腾讯云 APM

按套餐付费（SaaS）

无需自建服务器，按套餐额度计费

约 15,96（年付摊分）

原价 273,600，年付 7 折 28728

原价41010

免运维、开箱即用；成本与套餐档位与采样量相关。

对比结论：

- 自建方案（SkyWalking / Elastic APM）：月均约 1,525 元，年约 1.83 万元；需投入部署与运维，但总成本可控，且数据与扩展策略完全自主。
- 腾讯云 APM（套餐年付 7 折）：年 19.15 万元，月均约 1.60 万元；无运维负担、接入快，适合对运维人力敏感或已有腾讯云统一采购的场景；总支出显著高于自建，选型时需结合预算与运维成本综合权衡。
选型时除技术栈、运维能力外，可结合上表年/月成本与运维投入做决策：预算有限且可接受自建运维时，优先自建（SkyWalking 或 Elastic APM）；优先省心与快速落地且预算充足时，可考虑腾讯云 APM。

### 6.5 综合建议

- 若目标是 尽快落地链路追踪 + 拓扑 + 基础 APM，且尽量少改代码、控制对应用影响，优先选 SkyWalking（Java Agent 8.x + OAP + UI），并按本文「五、接入 SkyWalking Agent 对应用的影响与调优」进行配置；选型时还可参考上文「6.2 SkyWalking 与 Elastic APM 专项对比」与「6.4 成本比对」。
- 若已有 Elasticsearch/Kibana 且希望 APM 与日志、指标统一，可评估 Elastic APM。
- 若已有 Pinpoint 或对单请求的调用链细粒度有极高要求，可继续使用 Pinpoint，并关注资源与部署成本。
---

## 七、附录：Agent 配置文件示例（含调优相关项）

可将以下内容放到 skywalking-agent/config/agent.config（或通过环境变量覆盖），按环境修改 collector.backend_service 和 agent.service_name。高 QPS 或对资源敏感时，可增加采样与插件排除等（见本文「五、接入 SkyWalking Agent 对应用的影响与调优」）。

以上方案在 JDK 1.8 + Spring Boot 2.4.13 + 现有第三方依赖 下均可兼容；若后续升级 JDK 或 Spring Boot，可再评估升级到 SkyWalking 9.x Agent。
调优相关：采样率（如 agent.sample_n_per_3_secs）、plugin.exclude_plugins、plugin.springmvc.collect_http_params、plugin.jdbc.trace_sql_parameters 等可参考本文「五、接入 SkyWalking Agent 对应用的影响与调优」。

---

## 八、已改造点

项目内已完成、与 SkyWalking 接入相关的改造如下，便于与方案对照与后续维护。

| 改造项 | 说明 | common 模块依赖 | 在 common/pom.xml 中增加 apm-toolkit-log4j-2.x（版本与 Agent 一致，如 8.16.0），供主应用通过依赖链带入 classpath；kafka 模块仅为依赖包（定义消费/生产规范），不单独进程启动。 | Log4j2 输出 TraceId | 在 log4j2-console.xml、log4j2-files.xml 的 pattern 中使用 %traceId（SkyWalking toolkit 提供的 PatternConverter），输出形如 TID: xxx.xxx.xxx；未挂载 Agent 时为空。 | requestId 保留 | 继续在 pattern 中保留 requestId:%X{requestId}，由 RequestLogContextHolder 与 RequestIdInterceptor 设置；与 %traceId 并存，分别用于业务标识与链路查询。 | 无 Agent 时 tid 兜底 | 在 RequestLogContextHolder.setRequestId / setRequestIdIfNoExist 中，当 MDC 内尚无 tid 时，将 tid 设为当前 requestId，便于未挂载 Agent 时日志仍有一致可用的追踪 ID。 | 弃用自维护 TraceId | 不再使用 TraceContext.setTraceId / generateTraceId 作为链路 TraceId；若需异步/线程池传递链路，依赖 SkyWalking Agent 的跨线程传播或仅用 requestId。 | deploy/skywalking | 提供 agent.config 示例与 README 快速参考，完整说明见本文档。 |
改造项

说明

common 模块依赖

在 common/pom.xml 中增加 apm-toolkit-log4j-2.x（版本与 Agent 一致，如 8.16.0），供主应用通过依赖链带入 classpath；kafka 模块仅为依赖包（定义消费/生产规范），不单独进程启动。

Log4j2 输出 TraceId

在 log4j2-console.xml、log4j2-files.xml 的 pattern 中使用 %traceId（SkyWalking toolkit 提供的 PatternConverter），输出形如 TID: xxx.xxx.xxx；未挂载 Agent 时为空。

requestId 保留

继续在 pattern 中保留 requestId:%X{requestId}，由 RequestLogContextHolder 与 RequestIdInterceptor 设置；与 %traceId 并存，分别用于业务标识与链路查询。

无 Agent 时 tid 兜底

在 RequestLogContextHolder.setRequestId / setRequestIdIfNoExist 中，当 MDC 内尚无 tid 时，将 tid 设为当前 requestId，便于未挂载 Agent 时日志仍有一致可用的追踪 ID。

弃用自维护 TraceId

不再使用 TraceContext.setTraceId / generateTraceId 作为链路 TraceId；若需异步/线程池传递链路，依赖 SkyWalking Agent 的跨线程传播或仅用 requestId。

deploy/skywalking

提供 agent.config 示例与 README 快速参考，完整说明见本文档。

---

## 九、requestId 的局限性与 SkyWalking TraceId 的优势

### 9.1 当前 requestId 的局限性

项目通过 RequestLogContextHolder 与 HTTP 头 X-Request-ID 维护 requestId，用于单次请求内的日志关联与跨系统透传，存在以下局限：

| 维度 | 说明 | 作用范围 | 仅在本应用内或显式透传的调用链中有效（如手动在 Feign/Kafka 等请求头里带 X-Request-ID），下游未透传则链路断裂。 | 跨服务 | 各服务若各自生成 requestId，无法在全局唯一串联一次业务请求的完整调用链，难以做跨服务、跨进程的端到端排查。 | 与中间件的关系 | 对 HTTP/Feign 需业务代码或拦截器透传；对 Kafka、定时任务、MQ 等需自行在消息体/Header 中携带并解析，易遗漏且无法自动关联。 | 与 APM 的关系 | requestId 是业务维度的请求标识，与 APM 的 Span、Trace 无绑定关系，无法在 SkyWalking 等平台上按「一次 trace」反查日志或做性能分析。 | 线程/异步 | 异步线程、线程池、@Async 等场景需自行通过 TTL、包装 Runnable 等方式传递 requestId，否则子线程日志无法与主请求关联。 |
维度

说明

作用范围

仅在本应用内或显式透传的调用链中有效（如手动在 Feign/Kafka 等请求头里带 X-Request-ID），下游未透传则链路断裂。

跨服务

各服务若各自生成 requestId，无法在全局唯一串联一次业务请求的完整调用链，难以做跨服务、跨进程的端到端排查。

与中间件的关系

对 HTTP/Feign 需业务代码或拦截器透传；对 Kafka、定时任务、MQ 等需自行在消息体/Header 中携带并解析，易遗漏且无法自动关联。

与 APM 的关系

requestId 是业务维度的请求标识，与 APM 的 Span、Trace 无绑定关系，无法在 SkyWalking 等平台上按「一次 trace」反查日志或做性能分析。

线程/异步

异步线程、线程池、@Async 等场景需自行通过 TTL、包装 Runnable 等方式传递 requestId，否则子线程日志无法与主请求关联。

因此，requestId 适合做 业务侧请求标识与跨系统透传，不适合作为 全链路可观测性的唯一依据。

### 9.2 使用 SkyWalking TraceId 的优势

采用 SkyWalking 后，由 Java Agent 自动注入的 TraceId 与 UI 中的 Trace 一一对应，具备以下优势：

| 维度 | 说明 | 全链路唯一 | 一次请求（含跨服务、跨进程）共享同一 TraceId，在 SkyWalking UI 的「Trace」中可看到完整调用链与耗时分布。 | 无侵入透传 | Agent 对 Tomcat、Feign、Kafka、Redis、JDBC 等自动埋点并透传上下文，无需业务代码传递 requestId，下游服务自动接入同一 trace。 | 与 UI 联动 | 日志中打印的 TraceId 可直接在 SkyWalking UI 的「Trace」「Log」中搜索，从日志反查链路或从链路下钻到日志。 | 与 Span 对应 | TraceId + SegmentId + SpanId 形成完整层级，便于做性能分析与依赖分析，不依赖业务自定义 ID。 | 异步/线程池 | Agent 支持跨线程上下文传播（如 TTL），子线程、线程池中的 span 与日志仍可归属到同一 trace。 |
维度

说明

全链路唯一

一次请求（含跨服务、跨进程）共享同一 TraceId，在 SkyWalking UI 的「Trace」中可看到完整调用链与耗时分布。

无侵入透传

Agent 对 Tomcat、Feign、Kafka、Redis、JDBC 等自动埋点并透传上下文，无需业务代码传递 requestId，下游服务自动接入同一 trace。

与 UI 联动

日志中打印的 TraceId 可直接在 SkyWalking UI 的「Trace」「Log」中搜索，从日志反查链路或从链路下钻到日志。

与 Span 对应

TraceId + SegmentId + SpanId 形成完整层级，便于做性能分析与依赖分析，不依赖业务自定义 ID。

异步/线程池

Agent 支持跨线程上下文传播（如 TTL），子线程、线程池中的 span 与日志仍可归属到同一 trace。

结论：requestId 保留用于业务标识与跨系统透传（如 X-Request-ID）；链路追踪与可观测性统一使用 SkyWalking 的 TraceId，二者在日志中可同时存在（如 requestId:xxx %traceId）。

