⽂档作者：杨尘立 评审时间：2024-08-28 参与评审：

## 相关文档

1. 产品设计：【【产品】Mercado User Product 刊登对接】
https://www.tapd.cn/66310825/markdown_wikis/show/#1166310825001007640
1. UI设计：无
1. 其它：无
## 需求概述

### 背景

需求背景，mercado上线新刊登模式的MVP，并强制要求我们对接这一功能。否则下架 铂金认证。 新模式当前仅针对阿根廷站点，其他站点会在后续开放。本次需求的目标是最快快速对接 Mercaodo UP刊登模式，开发MVP版本，满足Mercado审核需求。 mercado要求的对接功能清单:
1、创建单品
2、创建单品到不同销售信息
3、创建多变种
4、创建多变种到不同销售信息
5、更新family_name
6、UP维度展示
7、更改UP价格
8、更改Family中的UP信息
9、更改UPs中的销售数据
10、改UP库存
11、Webhook families改变
12、关联 尺码表
13、促销列表可以同步到新产品
14、新产品支持发布catalog
15、支持将旧模式增加数据转换的功能，打上可以转的标签
新模式说明：
mercado用新模式的目的是， 老模式的 多变种，不支持设置不同的价格， 刊登方式，物流等信息。 新模式 想要将 产品的 属性、条码、库存这些商品信息， 和 价格、分期方式、折扣等这些销售信息分开管理。已达到 一个商品可以关联多个 销售信息。方便用户灵活运营。

- 核心概念- item（销售信息维度）- 代表着，买家在平台上看到的产品
一个产品对应item_id
包含这个产品所有的信息
item仅支持单品，单变种， 不再支持创建多变种，发布时 含有 变种array会报错
- User Product(商品SKU维度)- 代表着卖家拥有的一个物理的商品
- 一个UP对应一个唯一值，user_product_id
- UP和item的关系是1对多 。在不同产品中，UP的价格，是否分期，分期方式可以不同
- 和item的区别是，- UP类似UpSeller的商品概念，主要负责于产品的 title, 分类，属性，图片，等。
- item重点在 存储了 产品的 销售信息， 如价格、销售渠道，分期方式， 物流配送方式 等
- family（SPU，产品维度，）- 一组UP的集合， 一个family对应多个UP
- 买家通过 family选择器，来选择变种规格。
- 同familiy共用尺码表
- 总结：- 原来的item数据，变成变种维度。 接口返回的item数据中包括了 销售信息和User product信息。
- User product 可以共用在不同item中， 当改动到一个item中UP数据时， 所有关联该up的item数据会对应改变。
![QmUbdodd2oXc.png](images/QmUbdodd2oXc.png)

### 涉及范围

1. Mercado店铺授权增加 User Product tag展示和同步
1. 产品模块“Mercado“导航”增加新增“User Product”入口
1. Mercado User Product 产品管理页面，新增“草稿箱”、“发布中”、“发布失败”、“在线产品”列表页面
1. 在线产品列表页面，支持对在线产品进行编辑、同步、上下架、删除等操作
1. 新增创建产品、编辑产品（在线、草稿箱、发布失败）页面，以及相关处理逻辑
## 技术方案

### 列表:

1. Mercado 店铺列表中存在 user_product tag 时，展示 User Product 导航
1. 列表页面数据只展示 user_product 店铺相关
1. 列表展示 Item 维度数据，Item 只有单品和单变种，没有多变种
1. 列表页面拆分为五部分：
1) List - SideMenu, 列表侧边栏
2) List - Table, 列表主体
3) List - TableHeader, 表格主体头部
4) List - header, 列表头部
5) List - Function, 列表功能组件, 按需加载, 比如一些 modal 等
1. 使用响应式api reactive 来实现页面状态管理
1. 统一在Function组件处理非页面渲染必要的功能, 按需加载
1. 列表300条使用虚拟滚动
### 编辑页:

1. 跟据页面结构, 编辑页拆分为8分,
1) 基础信息
![ZuPEd02UCos5.png](images/ZuPEd02UCos5.png)

1. 属性信息
![WE1pdyWnzoiz.png](images/WE1pdyWnzoiz.png)

1. 尺码表信息
![TfIHdIzFRoUj.png](images/TfIHdIzFRoUj.png)

1. 产品信息，包括单品和多变种
![TDAedzvdLojY.png](images/TDAedzvdLojY.png)

![NRfDd5pnLoW5.png](images/NRfDd5pnLoW5.png)

1. 媒体信息，包括单品和多变种
![Qik8dplCZo8o.png](images/Qik8dplCZo8o.png)

![MaFKdjmwYoVz.png](images/MaFKdjmwYoVz.png)

1. 销售信息，包括单品和多变种
![OfBHdBpvKoqZ.png](images/OfBHdBpvKoqZ.png)

![XN56d7tBlo2t.png](images/XN56d7tBlo2t.png)

1. 描述信息，包括单品和多变种
![RkZlddm1loWg.png](images/RkZlddm1loWg.png)

![DOZodClezom0.png](images/DOZodClezom0.png)

1. 物流信息，包括单品和多变种
![N78qdDtLHoKp.png](images/N78qdDtLHoKp.png)

1. 功能组件开发
1) 销售信息编辑表格开发，单个和批量编辑字段
2) 描述信息编辑表格开发，单个和批量编辑字段
3) 物流信息编辑表格开发，单个和批量编辑字段（注意每种物流的配置）
4) 单品和多变种共用一个表格，单品数据源为 options，多变种数据源根据变种列表生成 options，再合并相同的 UP
5) 使用 vuex-table来开发编辑表格，多变种时需要合并 UP 维度信息，同时需要注意大量数据场景页面性能，使用虚拟滚动来展示：
使用 span-method ，不能用于虚拟滚动、树形结构、展开行、固定列，合并的逻辑都是自行实现的
使用 merge-cells 临时合并,需要计算出所有需要合并的单元格，此方式可以使用虚拟滚动，暂定使用此方式
1. 状态管理和数据定义
1) 使用vuex维护编辑页数据，各模块组件产品数据共享
2) 产品详情数据，产品限制数据定义
3) 单品数据定义，需 options 来维护 Item 数据
4) 变种数据定义，变种数据下需要 options 来维护 Item 数据
1. 为了更好的性能和用户体验
1) BasicInfo模块优先加载, 其它在视口外的资源模块懒加载
1. 更好的开发体验及扩展
1) 各模块初始化自主完成等, 子组件与父组件的关系解耦, 转换为子组件与数据之间的关系
2) 按照功能尽量拆分组件, 逻辑清晰, 改动明确
### 接口数据相关:

1. 编辑页字段
1) 单品属性 ：attributes
2) 单品 options： options包含 渠道，ML、MS价格，刊登类型，ML、MS分期标签，产品状况，保修时间，预购时间，描述，物流信息
3) 多变种属性： attributes，
4) 多变种列表：variations，variations包含 变种属性（attrMap？），sku，条码，库存（Flex，Full），视频链接，options（同单品）
## 评估工作量

1. 列表 (3天/人)
1. 编辑页(4天/人)
## 非功能属性概要

1. 性能：列表, 编辑加载速度
1. 稳定性：无
1. 兼容性：无
1. SEO配置：无
## 上线方案

1. 权限配置：无
1. 前端版本：无
1. 上线顺序：无
1. 环境部署：无
## 回滚处理方案

1. 不涉及业务改动，无须回滚
1. 拿到线上最新tag号，在jenkins回滚
## 代办清单

1.xxx 于 时间：2023-11-06 完成

