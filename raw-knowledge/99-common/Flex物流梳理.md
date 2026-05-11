## 刊登：

### 入参：

运输方式数据，在item维度中，shipping字段记录的是json。self_service类型代表flex物流；

flexShipping代表是否当天送货？当天送货1，非当天送货2。支持flex 0为支持,1为提供,2为不提供

### 流程：

[画板/思维导图]

### 数据结构：

目前只支持单一物流类型，限定了logisticsType，如果flex要单独拿出来，涉及到shipping的json存储改变。影响logisticsType，以及检索相关功能。

## 产品同步：同步的处理同addOrUpdateProduct

### flex物流同步：更新flex标识未null或0，支持flex 0为支持,1为提供,2为不提供

0和2是一个含义，表示可以支持开启，但是未开启。是否会展示flex是通过get-logistics-info 信息来的

支持的物流方式：get-logistics-info 已有

setFreeShipping：只设置免运费 无需修改

setProductLogisticsType：设置logisticType物流类型，那flex是作为新的标识检索，还是仍旧放到这个类型中呢？要考虑兼容性

改造：

完全用flexShipping来处理flex，发布改为发布成功后，调用flex接口实现开启和关闭

logisticsType不再包含flex，作为单独的产品属性存储，并提供检索

判断是否要处理草稿、发布失败的产品。不需要管理logisticsType的话，就是检索会无效。要处理的话，需要提供默认的type，并赋值flexShipping字段的值

同步，增加self_service_available的判断，也是不提供

