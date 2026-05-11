# 相关文档：

需求地址：

权益方案：

# 推荐流程图：

[画板/思维导图]

# 多平台 AI 属性推荐服务

## 类图：

![H5c5dUTYNo1X.png](images/H5c5dUTYNo1X.png)

## 详细：

1. 业务层入口【AiAttributeRecommendService 】：接收请求参数、根据platform路由到对应平台推荐服务      
1. 抽象处理器【AbstractAiAttributeHandler】：处理通用流程、通用处理、Upcoins权益操作
1. 子类获取来源平台产品信息
1. 子类获取目标平台分类属性
1. 组装提示词：固定部分+平台动态提示词
1. 调用AI模型获取返回值
1. 执行权益扣减
1. 平台实现层【xxxAiAttributeHandler】：各平台具体服务类
1. 来源产品信息获取
1. 目标平台分类属性获取
1. 平台专属提示词生成
1. 公共服务层：
1. AiTitleRecordService：Upcoins使用记录管理
1. PublicChatUtilService：Upcoins积分扣减
# 函数梳理：

## 通用：

属性推荐抽象模板：推荐流程、权益操作

搬家产品来源信息解析：全平台产品属性检索+解析

模型调用：双模型调用、超时/异常处理、告警

采集产品来源信息：检索+解析

## 差异：

平台服务类：ML普通产品、ML-UP产品

# 各平台产品属性结构梳理：

## 采集：t_crawl_product表product_propertys

### Shopee：

[{"attribute_id":100070,"attribute_name":"Tipo de Mascota","attribute_value":"Perro"}]

### mercado:

[{"name":"Marca","value_name":"Wahl"},{"name":"Voltaje","value_name":"220V"},{"name":"Cantidad de velocidades","value_name":"1"},{"name":"Potencia","value_name":"9000 W"}]

### Falabella：

[{"attribute_id":"Tipo","attribute_name":"Otros accesorios"},{"attribute_id":"Material","attribute_name":"Otros"},{"attribute_id":"Conexión","attribute_name":"No aplica"},{"attribute_id":"Contenido","attribute_name":"Unitario"},{"attribute_id":"Garantía del proveedor","attribute_name":"1 año"},{"attribute_id":"Incluye micrófono","attribute_name":"No"},{"attribute_id":"Temporada","attribute_name":"Toda temporada"}]

### Shein：

[{"attribute_id":null,"attribute_name":"Cor","attribute_value":"Castanho"}]

### TK：

[{"attribute_name":"Brand","attribute_value":"OQQ"}]

### Temu：

[{"attribute_id":2050,"attribute_name":"con/sin círculo interior","attribute_value":"sin círculo interior"},{"attribute_id":2050,"attribute_name":"con/sin círculo interior","attribute_value":"sin círculo interior"},{"attribute_id":2050,"attribute_name":"con/sin círculo interior","attribute_value":"sin círculo interior"}]

### Nuvemshop：无属性记录

### Amazon：无属性记录

### Kwai：无属性记录

### Shopify：无属性记录

### Magula：无属性记录

### skyhub：无属性记录

## 搬家：153为例

### mercado：

SourceId：itemId MLB4449318021

table：t_mercado_product 分库分表

SELECT attributes   FROM upseller_b0.t_mercado_product_dc_dd WHERE puid=153 and item_id = 'MLB4449318021'

属性：attributes 需解压GZipUtils.decompressStr(str) 

### mercado-UP：

SourceId：shopId+FamilyId 217132|4863834619790901

table：t_mercado_family_product 分库分表->随机一个UP，拿attributes  无需解压

SELECT attributes   FROM upseller_b0.t_mercado_user_product_dc_dd WHERE puid=153 and shop_id = 217132 and family_id = '4863834619790901'

属性：

### shopee：

SourceId：itemId 15339951018

table:  t_shopee_product 分库分表 attributes

SELECT attributes FROM upseller_b0.t_shopee_product_dc_dd WHERE puid=153 and item_id = '15339951018'

属性：

### shein：

SourceId：shopId+itemId 44707|MM2306280551

table：t_shein_product 分库不分表

SELECT attributes FROM upseller_b0.t_shein_product_new_dc_dd WHERE puid=153 and shop_id =44707 and item_id ='MM2306280551'

属性：

### amazon：

SourceId：shopId+asin 114553|B09DT546V9

SELECT attributes FROM upseller_b0.t_amazon_product_dc_dd WHERE puid=153 and shop_id =114553 and asin  ='B09DT546V9'

### kwai：无分类属性

SourceId：shopId+itemId 89825|3619763999

### shopify：

SourceId：shopId+itemId 401756|7484709961794

table：t_shopify_product 分库分表

SELECT attributes FROM upseller_b0.t_shopify_product_dc_dd WHERE puid=153 and shop_id =401756 and item_id  ='7484709961794'

属性：

### magalu：

SourceId：shopId+itemId 201309|8100578288

table：SELECT attributes FROM upseller_b0.t_magalu_product WHERE puid=153 and shop_id =201309 and item_id  ='8100578288'

属性：

### tk：

SourceId：shopId+itemId 451388|1733978027814782591

SELECT attributes FROM upseller_b0.t_tiktok_product_dc_dd WHERE puid=153 and shop_id =451388 and item_id  ='1733978027814782591'

### nuvemshop：无属性

SourceId：shopId+itemId 394341|299278189

### temu：

SourceId：shopId+itemId 619478|604449183501170

SELECT id FROM upseller_b0.t_temu_product WHERE puid=153 and shop_id =619478 and item_id  ='604449183501170'

SELECT attributes FROM upseller_b0.t_temu_product_extend WHERE puid=153 and shop_id =619478 and id  =10514089345892

属性：

### falabella：

SourceId：shopId+sku

SELECT attributes FROM upseller_b0.t_falabella_product where puid = 5759 and shop_id =629240 and item_sku = 'NLLS31051038155'

属性：

# 前端接口：

地址：/api/ai/category/attribute

请求方式：POST

入参结构：

![JESWddYiKozw.png](images/JESWddYiKozw.png)

响应结构：uuid

缓存核心数据结构：json字符串，key和value待调试确认返回内容是ID还是直接的name

