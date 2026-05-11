## 1、背景

每天定时任务同步Mercado平台账单前（BILL、CREDIT_NOTE），都需要调用Mercado账单日的接口获取账单日，然后在根据账单日同步账单数据。获取平台账单日的接口有限制，目前代码中是每个实例启动线程池（线程数可配置），多个线程并发获取店铺账单日，导致大量请求超限，每天有2.5W店铺无法获取账单日（图一）仅有486个店铺能正常获取账单日，进行账单同步

![TLrZd97YVod2.png](images/TLrZd97YVod2.png)

![D0eGdoX0noY0.png](images/D0eGdoX0noY0.png)

## 2、改动点

2.1、降低店铺同步账单日的频率：

 Mercado同步账单日接口：https://developers.mercadolibre.com.ar/es_ar/reportes-de-facturacion

![L8eodFp2ToH1.png](images/L8eodFp2ToH1.png)

Mercado接口文档说明，账单日为月份的第一天，因此对一个店铺而言，我们不用每天都调用接口获取账单日，每次将同步的账单日记录在数据库中，同步账单的时候直接用即可，并且将同步账单的日的频率降低，如每七天同步一次

2.2、将同步账单接口的分页参数作为可配置，可动态调整

Mercado批量同步账单接口：https://developers.mercadolibre.com.ar/es_ar/conciliaciones

![L5qId1bfEoJK.png](images/L5qId1bfEoJK.png)

Mercado批量同步账单的接口，目前代码中固定每次同步200条数据，而文档说明每次最大能够同步1000条数据。将分页参数改造为配置，支持动态调整，适当调大单次获取的数据量，降低调用次数

2.3、调用Mercado接口做流控

Mercado平台对同步账单日和同步账单的接口都有限流机制，定时任务是多线程并发调用接口，失败后重试，没有流控机制（30次/分），导致大量的接口调用失败。调用接口需要有一个流控机制，可动态调整每分钟调用的接口次数，避免大量无效的调用

![RJQjd03o6oDa.png](images/RJQjd03o6oDa.png)

