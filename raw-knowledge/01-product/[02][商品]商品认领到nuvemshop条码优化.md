### 需求文档

bug链接：

https://dianxiaomi.feishu.cn/record/GB8RrHN4pe6Qe5cNv2Mcu3Hanic

### 技术方案

改动范围、影响，涉及接口，数据库、表，开发提供

#### PS：

认领就是在三方店铺创建一个草稿品，可以认领多次，每次都是独立创建一个品，

认领之前把商品第一个条码删除，新的草稿品就会取最新的条码的第一个

### 测试用例

### 测试环境

http://192.168.42.91/

### 测试数据

条码=barcode ---detail-single

![K1MRdYbcdotX.png](images/K1MRdYbcdotX.png)

##### 涉及表

产品表：

t_nuvemshop_variation

产品变种表

t_nuvemshop_product

主键关系

t_nuvemshop_id=t_nuvemshop_variation.product_id

条码表

t_sku_barcode

主键关系

t_sku.id=t_sku_barcode.sku_id

### 测试记录

#### 功能测试

##### 多变种认领

![AgxLdoJ92onW.png](images/AgxLdoJ92onW.png)

![SWWhd5AHco2S.png](images/SWWhd5AHco2S.png)

![Az20d9LZroLA.png](images/Az20d9LZroLA.png)

![HyLydWKkjoQF.png](images/HyLydWKkjoQF.png)

##### 批量认领

![O1qQdJNv7oSu.png](images/O1qQdJNv7oSu.png)

![GHsqdszqSotJ.png](images/GHsqdszqSotJ.png)

![ULcxdR9B2ojk.png](images/ULcxdR9B2ojk.png)

![MWvwdfG1CoWr.png](images/MWvwdfG1CoWr.png)

##### 创建时填写超量条码

###### 创建后认领正常

![IqJSdqdiMoST.png](images/IqJSdqdiMoST.png)

![A5Hhd3PYcoHP.png](images/A5Hhd3PYcoHP.png)

###### 认领落库正常

select *  from upseller_40.t_nuvemshop_variation  order by create_time  desc;

![AjZ8dyts7oQq.png](images/AjZ8dyts7oQq.png)

##### 创建时填写少量条码

![KPH0dqawgo3V.png](images/KPH0dqawgo3V.png)

###### 创建正常

![XuvKdwRQFoSZ.png](images/XuvKdwRQFoSZ.png)

###### 落sku库正常

select *  from upseller_40.t_sku_barcode where sku_id ='1168231482188'  order by create_time  desc;

![Baw0d9iyWooO.png](images/Baw0d9iyWooO.png)

###### 单品认领

![IifFd3Iq2oeC.png](images/IifFd3Iq2oeC.png)

####### 只取第一个条码

![ETMTd3dpeofO.png](images/ETMTd3dpeofO.png)

####### 认领落库正常

select *  from upseller_40.t_nuvemshop_variation  order by create_time  desc;

![UTZTdaOdLotq.png](images/UTZTdaOdLotq.png)

##### 创建时不填条码

##### 编辑单品条码

编辑单品效果只作用于新的草稿品

###### 减少条码

####### 删除第一条条码

![TJSTdcPBroWG.png](images/TJSTdcPBroWG.png)

数据不会实时变更

![X6MCdFN8zoA1.png](images/X6MCdFN8zoA1.png)

####### 再次认领

创建新的草稿品 条码为最新的

![XdKudpfTXosm.png](images/XdKudpfTXosm.png)

##### 编辑草稿品条码

![WxStd51G6ozz.png](images/WxStd51G6ozz.png)

![Los4dimvmoEx.png](images/Los4dimvmoEx.png)

店铺授权过期无法验证更新

![FFyfdKlbXoji.png](images/FFyfdKlbXoji.png)

##### 其他三方店铺认领

![TaQNdERjLozp.png](images/TaQNdERjLozp.png)

#### 接口测试

### 需求相关人员 & 上线排期计划

|  | 产品 | 前端 | 后端 | 测试 | 相关人员 |  |  | 陆朝基 | 彭航 | 排期 |  |  | 1.19 | 1.19 |
产品

前端

后端

测试

相关人员

陆朝基

彭航

排期

1.19

1.19

