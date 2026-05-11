# 一、Sql案例：

1、分库分表使用字段puid进行查询，不能使用 puid in（123） 的方式，不然分库分表效果不生效,从而导致查询到多条重复的数据，应当使用 where puid = 123 进行查询

2、后台统计发票的消耗额度， 在进行的数量统计时，，使用查询了当前截止时间之前的所有数据，由于数据量达到30万条，导致堆空间溢出，服务器重启；统计查询数据，避免查询数据过多，应当使用count(*)进行统计

3、MySQL的默认排序规则

1.如果查询条件无索引列，默认按主键正序排序。

2.查询条件中有索引列，默认顺序为：主键 > 唯一索引 > 普通索引，如果在SQL中查询条件同时存在有多个，那么按照索引最先创建的顺序进行正序排序。

4、待继续补充....

# 二、并发案例：

1、订单重复打单

        问题：用户在进行订单状态操作，订单在打完单后状态已变为了待揽收，同时订单的同步任务也在进行中（该订单状态还是“待打单”），将订单的状态又更新回了"待打单"状态，导致用户重复打单

        解决：更新订单信息时，设置原始状态orderState进行更新

# 三、空指针问题案例

1. 三元表达式如果有null情况，需要'：'前后的数据类型都能支持null类型
![F8vqd3Lmwo9K.png](images/F8vqd3Lmwo9K.png)

反例：

Order order = orderDao.getById(orderId, puid);

Long warehouseId = order != null ? order.getWarehouseId() : 0;

正例：

Order order = orderDao.getById(orderId, puid);

Long warehouseId = order != null && order.getWarehouseId()!=null? order.getWarehouseId() : 0;

2、stream转为toMap，key和value的值不能为空，以及key不能重复

反例：

freeMap = amazonOrderItemList.stream().filter(item -> item.getOrderItemId() != null).collect(Collectors.toMap(AmazonOrderItem::getOrderItemId, AmazonOrderItem::getShippingPrice);

正例：

freeMap = amazonOrderItemList.stream().filter(item -> item.getOrderItemId() != null && item.getShippingPrice() != null).collect(Collectors.toMap(AmazonOrderItem::getOrderItemId, AmazonOrderItem::getShippingPrice, (key1, key2) -> key1));

# 四、 日志输出问题

//打印简单描述信息

log.error("文件读取错误, {}", e.getMessage());    

//打印详细堆栈信息

log.error("文件读取错误", e);

//生产环境禁止出现

e.printStackTrace();

# 五、 精度丢失问题

1、BigDecimal  new double类型会精度丢失，使用BigDecimal.valueOf或new字符串

反例：

BigDecimal a = new BigDecimal(0.01); 

正例：

BigDecimal b = BigDecimal.valueOf(0.01);  

2、BigDecimal需要注意除不尽的情况，限定小数位

BigDecimal a = new BigDecimal("1.0");

BigDecimal b = new BigDecimal("3.0");

反例：

a.divide(b);

正例：

BigDecimal c = a.divide(b, 2,RoundingMode.HALF_UP);

3、Double的直接加减乘除都会造成精度丢失，使用DoubleUtil 工具类

# 六、前端list传值超长问题

默认支持255，超出使用注解处理，目前项目支持1024

@InitBinder

protected void initBinder(WebDataBinder binder) {

    binder.setAutoGrowCollectionLimit(AUTO_GROW_COLLECTION_LIMIT);

}

# 七、http 链接超时读取超时问题

反例：

URL url = new URL(uri);

conn = (HttpURLConnection) url.openConnection();

in = conn.getInputStream();

反例：

URL url = new URL(uri);

conn = (HttpURLConnection) url.openConnection();

一定要设置

conn.setConnectTimeout(30000);

conn.setReadTimeout(30000);

in = conn.getInputStream();

# 八、使用 List.subList 进行切片操作会导致 OOM

  private static List<List<Integer>> data = new ArrayList<>();

        for (int i = 0; i < 1000; i++) {

            List<Integer> rawList = IntStream.rangeClosed(1, 100000).boxed().collect(Collectors.toList());

            data.add(rawList.subList(0, 1));

        }

SubList 相当于原始 List 的视图

//方式一：

List<Integer> subList = new ArrayList<>(list.subList(1, 4));

//方式二：

List<Integer> subList = list.stream().skip(1).limit(3).collect(Collectors.toList());

# 九、参数提交方式导致参数类型转换报错

        一旦使用或者继承订单列表筛选对象OrderSearchVo，只能使用表单方式提交参数；

        因为目前筛选条件多选（比如选择多个店铺）时候，前端传参是字符串拼接，如下图

![LVWYd60kzovh.png](images/LVWYd60kzovh.png)

        后端如果用post请求的body接收，会报错String无法转换为List<Long>，

        而用表单提交，spring boot本身会用英文逗号分隔转为List

