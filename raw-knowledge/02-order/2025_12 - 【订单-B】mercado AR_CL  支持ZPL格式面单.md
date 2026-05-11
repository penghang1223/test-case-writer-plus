# 一、需求背景

近期AR用户增长趋势增加，新用户习惯是用Zebra打印机，按ZPL格式打印面单；

Zebra打印机，PDF格式只能安装打印插件才行，同时打印效果用户反馈模糊；

![EFspdxNYmox2.png](images/EFspdxNYmox2.png)

预期目标：

提升西语国家新用户留存，针对Mercado 支持获取ZPL格式面单（目前Mercado FLex 物流支持ZPL格式）

# 二、需求描述

1、范围：CL，AR mercado 全渠道物流

![VTuSdxz2goDQ.png](images/VTuSdxz2goDQ.png)

3、订单获取面单

1、平台 = mercado，站点 = CL/AR, 查询用户物流设置，若是ZPL格式，获取面单接口传参zpl , 保障正常缓存面单数据，可正常打印（现有逻辑）,

接口：https://developers.mercadolivre.com.br/pt_br/mercado-envios-2

2、范围：

- 1、订单正常处理，移入【获取面单中】；
- 2、订单直接进入【待揽收】后，也会定时任务获取面单
- 3、订单移入【待揽收】，若未拿到面单，用户可点击单个【获取面单】
![YsDsdxHFto12.png](images/YsDsdxHFto12.png)

问题：若数据打印有问题，是否可切换到PDF，后台清空面单数据，重新获取最新面单？

