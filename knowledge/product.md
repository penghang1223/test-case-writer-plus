---
module: product
updated_at: 2026-05-11
source_files:
  - knowledgebase/01-业务实体/Product.md
  - knowledgebase/01-业务实体/实体关系图谱.md
  - knowledgebase/_distilled/knowledge-core.md
  - knowledgebase/05-缺陷根因/defect-root-causes.md
  - knowledgebase/_raw/tech_knowledge/03-产品/【产品】Mercado User Product.md
  - knowledgebase/_raw/business_knowledge/03-产品/ML User Product相关业务.md
  - knowledgebase/_raw/tech_knowledge/03-产品/【产品】Mercado+User+Product技术评审.md
  - knowledgebase/_raw/tech_knowledge/03-产品/【复盘】UserProductId更新产品失败.md
  - knowledgebase/_raw/business_knowledge/03-产品/2026_04-【产品】Mercado产品(UP_Catalog_普通在线产品)合并搜索优化.md
  - knowledgebase/_raw/business_knowledge/03-产品/2025_12-【产品-C】ML Catalog产品支持按条码搜索.md
  - knowledgebase/_raw/business_knowledge/03-产品/2025_12-【产品】Catalog产品批量操作新增SKU_预购天数_当天送货_保修_关闭等操作.md
  - knowledgebase/_raw/business_knowledge/03-产品/2025_12-【产品】Mercado Catalog产品支持复制和搬家.md
  - raw-knowledge/01-product/Product.md
  - raw-knowledge/01-product/sku-formats.md
  - raw-knowledge/01-product/新增-Mercado自动调价锁定.md
  - raw-knowledge/01-product/新增-Mercado批发价含税不含税.md
  - raw-knowledge/01-product/新增-Shopee包裹信息变种维度.md
  - raw-knowledge/01-product/新增-Shopee3PF店铺限制.md
  - raw-knowledge/01-product/新增-Mercado店铺声誉等级.md
  - raw-knowledge/01-product/新增-ML更新产品新增变种价格传递.md
  - raw-knowledge/01-product/新增-MercadoFlex物流.md
  - raw-knowledge/01-product/新增-Falabella高危操作安全校验.md
  - raw-knowledge/01-product/新增-Shopee导入更新价格.md
  - raw-knowledge/01-product/新增-Catalog产品未获取分类.md
  - raw-knowledge/01-product/新增-UP产品检测支持Family列表.md
  - raw-knowledge/01-product/新增-Shopee折扣自动延续.md
  - raw-knowledge/01-product/新增-Walmart新平台对接.md
  - raw-knowledge/01-product/新增-搬家认领到Shopee保留折扣价.md
version: 1.2
tags:
  - knowledge/product
  - module/erp
  - knowledge/mercado-libre
  - knowledge/shopee
  - knowledge/catalog
aliases:
  - 产品模块
  - Product
  - 商品管理
  - SKU
  - 美客多
  - 刊登管理
---

# Product 模块知识

> **核心原则：Product（产品）与 SKU（商品）必须严格区分。**
> Product 是商品的抽象概念，描述一类商品的基本属性，不随销售渠道变化。
> SKU 是可销售的最小单元，对应销售层面的 Item/SKU 实体，关注价格、库存、销售渠道等销售属性。

## 1. 实体定义

### 1.1 Product（产品）

**定义**：产品是商品的抽象概念，描述一类商品的基本属性。在 UpSeller 中对应 Product/UP 实体。

**核心属性**：
- 关注产品本身的固有属性（分类、品牌、规格、属性）
- 不随销售渠道变化
- 一个 Product 下可以有多个 SKU（变体/变种）

**各平台产品结构**：

| 平台 | 产品层 | 说明 |
|------|--------|------|
| 美客多 (Mercado Libre) | Family → UP | Family 为产品家族，UP 为具体产品信息（含 SKU 编码） |
| 虾皮 (Shopee) | Product | 产品层，包含分类、属性、图片等 |
| 亚马逊 (Amazon) | ASIN / Product | 以 ASIN 标识产品 |
| 沃尔玛 (Walmart) | Item / Product | 2026-02 新增在线产品对接 |

### 1.2 SKU（商品）

**定义**：SKU 是可销售的最小单元，对应 Item/SKU 实体。

**与 Product 的关系**：
- 一个 Product 下有多个 SKU（变体/变种）
- SKU 关注销售属性（价格、库存、变体规格、销售渠道）
- 变体维度决定 SKU 数量（如颜色 × 尺码 = N 个 SKU）

**各平台 SKU 结构**：

| 平台 | SKU 层 | 标识 |
|------|--------|------|
| 美客多 | Item | SKU + 价格 + 库存 + 运输方式 + 保修 |
| 虾皮 | SKU Model | SKU + 价格 + 库存 + 变体属性 |
| 亚马逊 | SKU (Seller SKU) | Seller SKU + FBA 标识 + 价格 + 库存 |
| 沃尔玛 | SKU | SKU + 价格 + 库存 + 运输方式 |

### 1.3 美客多完整字段结构（从 Product.md 迁移）

#### 1.3.1 Family 维度（Basic Information）

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| Family Name | string | Y | 产品家族名称。有销量时不可修改 |
| 变种主题（Variants） | string | Y | 变种配置主题，不可编辑 |
| 分类（category） | string | Y | 商品分类，暂不支持修改。有销量时不可修改 |
| 产品属性（Specification） | object | Y | 产品规格属性 |
| 状况（Condition） | enum | Y | 全新/二手/未指定。时尚/体育类别只支持全新 |
| 官方店铺（Official Store） | boolean | N | 是否官方店铺 |
| Domain ID | string | Y | 域名ID，决定产品必须填写的属性（如 CBT-SNEAKERS 决定必须填写鞋子品牌、性别、鞋码、材质等） |
| Family ID | string | Y | Family 唯一标识，变更时通过 webhook 返回 |

**同一 Family 的聚合条件**：
- Family Name 相同
- Domain ID 相同
- User ID（店铺ID）相同
- 属性要求相同：
  - PARENT_PK（value 值必须相同）
  - CHILD_PK（允许 value 值不同）
  - 自定义属性（允许 value 值不同）
  - 物品状况相同

#### 1.3.2 UP 维度（Product Information）

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| User Product ID | string | Y | 唯一标识，同 family 下不同 UP 的 ID 相同（实际不同UP的ID是不同的） |
| SKU | string | Y | 商品 SKU 编码 |
| 库存(Inventory) | integer | Y | 可用库存数量 |
| 变种属性值（Variations） | object | N | 各变种的具体属性值，不可编辑 |
| 变种图片（Image） | array | N | 变种对应图片，最多 10 张 |
| 条码（Barcode） | string | N | EAN/UPC/GTIN |
| 尺码表（Size Chart） | object | N | 与变种主题关联，同 Family 共用，暂不支持编辑 |
| 包裹重量（Parcel Weight） | decimal | N | 包裹重量 |
| 包裹尺寸（Package Dimensions） | object | N | 长/宽/高 |
| Name | string | Y | UP 名称，同 family 下不同 UP 的 name 不同 |
| Site ID | string | Y | 站点 ID（如 MLB、MLA、MLM） |
| Catalog Product ID | string | N | Catalog 产品 ID，支持 UP 与 Catalog 互相转换 |
| Bundle | boolean | N | 是否为 Kit 捆绑产品 |
| Tags | array | N | 产品标签，含 Primary 标识 |
| Main Features | array | N | 主要特性 |
| Commingling | object | N | 混仓信息 |

#### 1.3.3 Item 维度（Sales Information）

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| Item ID | string | Y | Item 唯一标识 |
| 价格（Price） | decimal | Y | 销售价格 |
| Base Price | decimal | N | 原价 |
| Original Price | decimal | N | 划线价 |
| 刊登类型（Listing Type） | enum | Y | 经典（gold_special/gold_pro）/ 优质 / 免费（free） |
| 运输方式（Shipping Methods） | enum | Y | 配送方式配置（ME1/ME2/Flex/Turbo/Full 等） |
| 保修类型（Warranty Type） | enum | N | 二手商品必须填写 WARRANTY_TYPE 和 WARRANTY_TIME |
| 预购期（Pre-Order） | integer | N | 预购等待天数 |
| 描述（Description） | text | N | 商品描述，纯文字，不可格式化 |
| 分期付款 | boolean | N | AR 站点，根据店铺+分类决定 |
| 亲自取货 | boolean | N | 买家上门取货，根据配送方式出现 |
| Buying Modes | enum | N | 立即购买 / 预售 |
| Local Pick Up | boolean | N | 是否支持买家自提 |
| Free Shipping | boolean | N | 是否包邮 |
| Logistic Type | enum | N | 物流履约类型（ful/cross_docking/self_service/drop_shipping） |
| Store Pick Up | boolean | N | 是否支持店铺自提 |

**Item 状态**：
- 草稿箱数量限制：5000
- 发布中产品数据限制：300
- 支持的状态：在线、已下架、审核中、已关闭、疑似删除

**编辑限制（Mercado 平台规则）**：
- 当商品**有销量**（sold_quantity > 0）时，**不可修改**：
  - Family Name
  - 分类（category）
  - 标题（title）
  - 购买模式（buying_modes）
  - Mercado Pago 支付方式
- 当商品**无销量**（sold_quantity = 0）时，**可修改**标题
- 帖子类型（Listing Type）**只能更改一次**
- 修改 Item 的 familyName 时：
  - 会将 UP 移至其他 Family 下，或创建新的 Family
  - 有销量的 Item **不支持**修改 familyName

### 1.4 Catalog 产品

**定义**：Catalog 产品是平台标准产品目录，UP 产品可以与 Catalog 产品互转。

**与 UP 产品的区别**：
- Catalog 产品是平台标准化的产品，属性由平台定义
- UP 产品是卖家自定义的产品
- 支持 UP → Catalog 和 Catalog → UP 互相转换

**Catalog 产品特有规则**：
- 支持按条码搜索
- 支持复制和搬家
- 批量操作新增：SKU、预购天数、当天送货、保修、关闭等操作
- 与 UP 产品、普通在线产品合并搜索优化（2026-04 需求）

**Catalog 未获取分类处理**：
- 用户可手动选择域内分类
- 不展示属性模块，不校验必填属性
- AR 站点展示分期付款字段

### 1.5 普通在线产品

**定义**：传统的在线产品（非 UP 非 Catalog），与 UP 产品、Catalog 产品在不同页面展示。

**合并搜索优化（2026-04）**：
- 支持跨产品类型搜索：产品标题、SKU、条码搜索时，同时搜索普通在线、Catalog、UP 三种类型
- 支持 ID 格式识别：自动识别 Item ID / Family ID / User Product ID / Catalog ID
- 跨页引导：当前页无结果时，引导跳转到其他产品类型的列表页

### 1.6 Mercado Libre 运输方式详情

| 运输方式 | 代码 | 说明 |
|----------|------|------|
| 卖家自有物流 | ME1 | 卖家使用自有物流或第三方服务 |
| 美客多官方物流 | ME2 | 所有物流通过邮局、代理机构等多种方式管理 |
| 邮政直送 | Drop_off | 卖家自行将包裹送到邮局或指定物流点 |
| 上门取件 | Cross Docking | 快递上门，包裹先到平台中转仓（HUB），再分配合适物流商 |
| 合作点交付 | XD_drop_off | 卖家送至合作代理点（便利店、Pickit点等），物流商统一取走 |
| Flex 极速配送 | self_service | 当日达/次日达，卖家自主管理，必须遵守时效要求 |
| Turbo 超高速配送 | Turbo | 下单后 3 小时内送达，必须先激活 Flex |
| 平台仓储代发 | Full | 卖家将商品库存送至美客多仓库，平台全权负责仓储、拣货、打包、配送 |
| 定制运费 | custom | 卖家上传每个地区的运费表，并负责物流 |
| 未指定 | unspecified | 卖家不指定任何运费，必须联系买家协调发货 |

### 1.7 多仓（Multi-Warehouse）业务规则

**仓库类型**：
- `meli_facility` = Full 仓
- `selling_address` = 单仓（适用于 AR、CL）
- `seller_warehouse` = 多仓

**约束**：
- 同一用户仓库类型最多只能有 2 种：
  - `selling_address` 和 `meli_facility` = 单仓 & Full 仓
  - `seller_warehouse` 和 `meli_facility` = 多仓 & Full 仓
- 巴西限制：无法在不同州设立仓库，卖家只能在与 CNPJ 相同的州创建仓库

### 1.8 出版类型（Listing Type）

| 类型 | 说明 |
|------|------|
| free（免费） | 基础刊登，功能受限 |
| gold_special（优质） | 高级刊登，获得更多曝光 |
| gold_pro（专业） | 最高级别刊登 |

**出版物可选项与以下信息有关**：
1. Site ID
2. Site ID + 出版物 → 决定广告类型规范（库存最大值、图片上传要求等）
3. User ID
4. User ID + Category ID → 决定能否使用该出版物
5. 已存在商品能否升/降出版物

### 1.9 分类规则

- 分类由平台 API 定义，支持层级结构（path_from_root）
- 每个分类定义了：属性类型、图片数量上限、价格上下限、变体最大数量、描述最大长度等
- 末级分类（Children categories）才是实际可发布的分类
- 同一个商品在不同销售渠道下可以有不同的发布规则（channels_settings）

### 1.10 发布规则

| 规则 | 说明 |
|------|------|
| 描述格式 | 必须纯文字，不可更改字体/大小/粗体，只能使用 \n 换行 |
| 图片格式 | JPG/JPEG/PNG，最多 10MB，建议 1200×1200 |
| 图片数量 | 取决于不同分类 |
| 视频 | 可上传 YouTube 视频链接，Item 维度 |
| 状况 | 必填，枚举：全新/二手/未指定 |
| 产品标识符 | GTIN/EAN/UPC |

## 2. 状态机

详见 [[state-machines/product-states|产品状态机]]

**Product 核心状态**：草稿 → 待审核 → 已上架（在线） → 已下架 → 已删除

**Mercado UP Item 状态**：
- 草稿箱（Draft）
- 发布中（Publishing）
- 发布失败（Publish Failed）
- 在线产品（Active）
- 已下架（Inactive）
- 审核中（Under Review）
- 已关闭（Closed）
- 疑似删除（Suspected Deleted）

**状态流转约束**：
- 草稿箱 → 发布中 → 在线产品（正常流程）
- 发布中 → 发布失败（异常流程，可重新编辑再发布）
- 在线产品 → 已下架（手动下架或平台下架）
- 已下架 → 在线产品（重新上架）
- 任何状态 → 已删除

## 3. 历史业务规则

### 3.1 Mercado 批量编辑规则

- **[PROD-ML-001]** Mercado 批量编辑限制：
  - **可批量编辑**：Family Name、库存、价格、SKU、条码、包裹重量、包裹尺寸、描述、刊登类型、保修类型、预购期
  - **不可批量编辑**：变种主题、分类、尺码表、变种属性值、变种图片
  - **草稿箱/发布失败**：最多可勾选 100 个产品进行批量编辑
  - **在线产品**：最多可勾选 300 个产品进行批量编辑
  - 同一站点校验：勾选的产品必须属于同一站点
  - 在线产品过滤：审核中、已关闭、疑似删除状态的产品不可带入批量编辑页面

### 3.2 商品有销量时的编辑限制

- **[PROD-SOLD-001]** 商品有销量时不可修改：Family Name、分类、标题、购买模式、Mercado Pago 支付方式
- **[PROD-SOLD-002]** 帖子类型（Listing Type）只能更改一次
- **[PROD-SOLD-003]** 无销量时可修改标题

### 3.3 产品搜索规则

- **[PROD-SEARCH-001]** 支持跨产品类型搜索：产品标题、SKU、条码搜索时，同时搜索普通在线、Catalog、UP 三种类型
- **[PROD-SEARCH-002]** 支持 ID 格式识别：自动识别 Item ID / Family ID / User Product ID / Catalog ID
- **[PROD-SEARCH-003]** 跨页引导：当前页无结果时，引导跳转到其他产品类型的列表页

### 3.4 产品配对规则

- **[PROD-PAIR-001]** 一个 SKU 必须配对到一个产品，配对关系变更时触发库存同步
- **[PROD-PAIR-002]** 未配对产品在批量编辑时弹出配对引导

### 3.5 产品同步规则

- **[PROD-SYNC-001]** 产品同步失败时保持本地数据不变，记录错误日志
- **[PROD-SYNC-002]** Webhook Family 变更时，通过 Family ID 获取所有 UP，同步到对应 Item

### 3.6 Family 变更规则

- **[PROD-FAMILY-001]** 修改 Item 的 familyName 时，会将 UP 移至其他 Family 或创建新 Family
- **[PROD-FAMILY-002]** Family ID 会根据用户更改部分信息而变更，变更通过 webhook 返回
- **[PROD-FAMILY-003]** 有销量的 Item 不支持修改 familyName

### 3.7 编辑权限规则

- **[PROD-EDIT-001]** 产品编辑权限校验：已上架产品编辑需校验权限
- **[PROD-EDIT-002]** 在线产品批量编辑需要进度条展示，以 Item 维度展示进度
- **[PROD-EDIT-003]** 编辑页字段初始展示必填属性，记录用户最新勾选字段

### 3.8 Catalog 产品规则

- **[PROD-CATALOG-001]** 支持 UP 产品与 Catalog 产品互相转换
- **[PROD-CATALOG-002]** Catalog 产品支持按条码搜索
- **[PROD-CATALOG-003]** Catalog 产品支持复制和搬家
- **[PROD-CATALOG-004]** 批量操作新增：SKU、预购天数、当天送货、保修、关闭等操作
- **[PROD-CATALOG-005]** Catalog 未获取分类时：用户可手动选择域内分类，不展示属性模块，不校验必填属性；AR 站点展示分期付款字段

### 3.9 数量限制规则

- **[PROD-LIMIT-001]** Item 草稿箱数量限制：5000
- **[PROD-LIMIT-002]** 发布中产品数据限制：300
- **[PROD-LIMIT-003]** 批量编辑草稿箱/发布失败：最多 100 个
- **[PROD-LIMIT-004]** 批量编辑在线产品：最多 300 个

## 4. 新增业务规则（v1.2）

### 4.1 Mercado 自动调价锁定

- **[PROD-AUTO-PRICE-001]** 开启自动调价后，列表页/编辑页/批量编辑页的价格字段均置灰不可编辑
- **[PROD-AUTO-PRICE-002]** 需先关闭自动调价才能修改价格
- **[PROD-AUTO-PRICE-003]** rule_id 区分：
  - `INT_EXT` — 普通产品（UP）的自动调价规则
  - `INT` — Catalog 产品的自动调价规则
- **测试要点**：开启自动调价→确认价格字段置灰→关闭→确认可编辑→批量编辑场景验证

### 4.2 Mercado 批发价含税/不含税

- **[PROD-WHOLESALE-001]** 含税和不含税二选一，互斥关系
- **[PROD-WHOLESALE-002]** 不含税批发价仅支持 BR 站点，需同时满足：
  - 店铺 tags 含 `"business"`
  - eligibility 接口返回 `true`
- **[PROD-WHOLESALE-003]** 最多 5 个价格区间
- **[PROD-WHOLESALE-004]** 默认价格节点（最小购买量 = 1）不可编辑、不可删除
- **[PROD-WHOLESALE-005]** 首个区间默认回填产品价格
- **测试要点**：含税/不含税互斥切换、BR以外站点不含税不可选、eligibility=false时不可选、5个区间上限、默认节点锁定、首区间回填

### 4.3 Shopee 包裹信息变种维度

- **[PROD-SHPEE-PKG-001]** 包裹信息支持两种维度设置："按产品设置"或"按变种设置"
- **[PROD-SHPEE-PKG-002]** 当所有变种包裹信息相同时，自动合并为产品维度
- **[PROD-SHPEE-PKG-003]** 编辑回显规则：任意一个变种有包裹信息则回显为"按变种设置"
- **测试要点**：产品维度设置、变种维度设置、相同信息自动合并、编辑回显逻辑、创建/更新产品含包裹信息参数

### 4.4 Shopee 3PF 店铺限制

- **[PROD-3PF-001]** 3PF 店铺（全球商店子店铺）不支持发布产品
- **[PROD-3PF-002]** 创建/认领/搬家时需过滤 3PF 店铺
- **[PROD-3PF-003]** 在线产品编辑按钮置灰
- **测试要点**：3PF 店铺在产品创建入口不可选、认领目标不含 3PF、搬家目标不含 3PF、在线列表编辑按钮置灰

### 4.5 Mercado Flex 物流组合

- **[PROD-FLEX-001]** Flex 可与 ME2 同时勾选
- **[PROD-FLEX-002]** ME2 非 Flex 时默认提供 Flex 可取消；Flex 时不可取消
- **[PROD-FLEX-003]** 发布成功后平台可能自动启用 Flex
- **测试要点**：Flex+ME2 组合勾选、ME2非Flex时取消Flex、ME2为Flex时不可取消、发布后平台自动启用Flex处理

### 4.6 Falabella 高危操作安全校验

- **[PROD-SECURE-001]** 删除产品、价格检测、折扣价检测需安全校验（密码 + 邮件验证码）
- **[PROD-SECURE-002]** 15 分钟内只发送一次邮件验证码
- **[PROD-SECURE-003]** 5 分钟内输错 5 次强制退出登录
- **测试要点**：删除操作触发安全校验、15分钟限流、5次错误强制退出、验证码正确通过

### 4.7 Shopee 导入更新价格

- **[PROD-IMPORT-PRICE-001]** 最多导入 1000 个产品
- **[PROD-IMPORT-PRICE-002]** 价格涨幅 > 100% 或降幅 > 50% 不允许导入
- **[PROD-IMPORT-PRICE-003]** 在折扣活动中的产品不支持导入修改原价
- **[PROD-IMPORT-PRICE-004]** 本地校验一个变种失败则整个产品失败
- **[PROD-IMPORT-PRICE-005]** 各站点价格格式差异：
  - BR/AR/PE：逗号做小数点（如 `1.299,99`）
  - CO/CL：通常不用小数（如 `12999`）
  - MX：点做小数点（如 `1299.99`）
- **测试要点**：1000个上限+1拦截、涨幅>100%拦截、降幅>50%拦截、折扣中原价修改拦截、单变种失败整产品失败、各站点格式差异

### 4.8 Mercado 店铺声誉等级

- **[PROD-REPUTATION-001]** 5 级声誉：`1_red` / `2_orange` / `3_yellow` / `4_light_green` / `5_green`
- **[PROD-REPUTATION-002]** 橙色（2_orange）和黄色（3_yellow）声誉店铺也可创建产品折扣和活动
- **测试要点**：各级声誉店铺创建折扣、低声誉店铺限制验证

### 4.9 ML 更新产品新增变种价格传递

- **[PROD-ML-VARIANT-PRICE-001]** 有价格修改→所有变种都传价格
- **[PROD-ML-VARIANT-PRICE-002]** 无价格修改但有新增变种→新变种传价格，旧变种不传价格
- **测试要点**：修改价格+新增变种→全传、仅新增变种→仅新变种传、多变种部分有修改

### 4.10 UP 产品检测支持 Family 列表

- **[PROD-FAMILY-CHECK-001]** 筛选"缺少条码/属性/SKU"时，Family 下任意一个缺少即认为 Family 缺少
- **测试要点**：Family下全部变种有条码→不显示、任一变种缺少→Family显示缺少

### 4.11 Shopee 折扣自动延续

- **[PROD-DISCOUNT-AUTO-001]** 创建活动时开启自动延续，延续截止最长 3 年
- **[PROD-DISCOUNT-AUTO-002]** 活动结束前 1.5 小时内不可开启/关闭自动延续
- **[PROD-DISCOUNT-AUTO-003]** 延续失败邮件通知（巴西时间每晚 12 点）
- **[PROD-DISCOUNT-AUTO-004]** VIP 使用量梯度：免费 0 / VIP1:3 / VIP2:10 / VIP3:30 / VIP4:100 / VIP5:200
- **测试要点**：开启自动延续→延续成功→截止3年、结束前1.5h内操作拦截、延续失败通知、各VIP等级用量限制

### 4.12 搬家/认领到 Shopee 保留折扣价

- **[PROD-MOVE-DISCOUNT-001]** 同平台认领时折扣价一起搬
- **[PROD-MOVE-DISCOUNT-002]** 草稿箱回显折扣价但无活动时，折扣价字段置灰 + 感叹号提示
- **测试要点**：同平台认领折扣价保留、草稿箱回显置灰、感叹号提示文案

### 4.13 Walmart 在线产品对接

- **[PROD-WALMART-001]** 2026-02 新增 Walmart 平台在线产品对接
- **[PROD-WALMART-002]** 支持产品同步、编辑、上下架基础操作
- **测试要点**：Walmart 产品同步、编辑、上下架、与已有平台差异对比

## 5. 历史缺陷与坑

### 5.1 缺陷根因映射（来自 defect-root-causes.md）

- **[RC-001 边界值未覆盖]** 字段长度超长：商品描述字段长度超长 1000 个字符校验；Falabella 搬家到 Mercado 采集图片设置到 sourceUrl 导致字段超长；Mercado 同步审核信息的违规原因字段超长
- **[RC-002 UP侧异常未覆盖]** 商品编码生成空指针；库存清单根据缺货状态查询空指针；在线产品生成商品时库存流水空指针；用户无店铺商品列表报错
- **[RC-003 第三方依赖异常]** Shopee 库存同步失败，全球产品信息缺失；Shopee 图片 API 错误，重试也失败；第三方仓未找到仓库
- **[RC-004 逆向操作未覆盖]** 重复点击、顺序反转场景
- **[RC-005 数据多样性未覆盖]** 多变种重复、跨平台数据差异
- **[RC-006 状态流转未覆盖]** 多种群商品第二次编辑时条码和 SKU 别名校验报错；商品配对关系变更未触发库存同步初始化
- **[RC-007 数据兼容未覆盖]** 历史数据 + 新逻辑兼容问题
- **[RC-008 并发幂等未覆盖]** 库存同步重试优化问题；保存并入库按钮多次点击生成多个入库单
- **[RC-009 回归资产缺失]** 同类问题反复出现

### 5.2 历史事故复盘

- **[INCIDENT-001] 2025-07-07 Mercado User Product 改版上线延期**
  - 根因：开发周期评估不足，需求变更未及时调整排期
  - 教训：重大项目需预留 Buffer 时间

- **[INCIDENT-002] 2024-10-21 Mercado 回显 UserProductId 导致更新产品失败**
  - 根因：修改 Item 中信息时，同步更新了该 UP 下的所有 Item 数据，但回显逻辑有问题
  - 影响：通过 User Product ID 更新产品失败
  - 教训：修改 Item 信息时需严格区分哪些字段需要同步到同 UP 的其他 Item

### 5.3 常见坑

- 产品配对变更后库存未及时同步导致超卖（见 RC-006 状态流转未覆盖）
- 多变种产品批量编辑时部分变种的 SKU 编码丢失（见 RC-005 数据多样性未覆盖）
- 产品从平台同步后某些必填属性缺失，导致前端展示异常（见 RC-002 UP 侧异常未覆盖）
- UP 产品与 Catalog 产品互相转换时数据丢失
- 修改 Item 的 Family Name 时，需同步更新该 UP 下每个 Item 中的数据
- 描述字段只支持纯文本 + \n 换行，不支持富文本格式
- 图片上传大小限制 10MB，格式仅支持 JPG/JPEG/PNG
- 时尚/体育类别中使用的商品只能创建价值数量=1的商品，成交后商品将变为状态：已关闭

### 5.4 新增缺陷根因（v1.2）

- **[RC-010]** 批量编辑变种属性错乱：主题和属性拆开遍历与平台规则不一致，导致变种属性错位
  - 根因：批量编辑时变种主题和属性分开遍历，与平台遍历规则不一致
  - 修复：统一遍历逻辑，按平台规则顺序处理
- **[RC-011]** 更新产品添加变种价格为空：新增变种因 price=null 导致平台报错
  - 根因：新增变种时未回填价格，默认为 null
  - 修复：新增变种时必须回填价格，默认取产品价格

## 6. API 列表

### 6.1 UpSeller 内部 API

| 接口 | 方法 | 说明 | 关键参数 |
|------|------|------|----------|
| GET /api/product/list | GET | 产品列表查询 | page, size, keywords, platform, product_type |
| POST /api/product/pair | POST | 产品配对 | skuId, productId |
| POST /api/product/update | POST | 更新产品信息 | productId, fields |
| POST /api/product/batchUpdate | POST | 批量更新 | productIds, fields |
| POST /api/product/sync | POST | 从平台同步产品 | platform, storeId |
| GET /api/product/detail | GET | 产品详情 | productId |
| POST /api/product/convert | POST | UP↔Catalog 转换 | productId, targetType |
| POST /api/product/publish | POST | 发布产品 | productId, platform |
| POST /api/product/listing/on | POST | 上架 | productIds |
| POST /api/product/listing/off | POST | 下架 | productIds |
| POST /api/product/delete | POST | 删除产品 | productIds |
| GET /api/product/count | GET | 产品数量统计 | status, platform |
| GET /api/product/export | GET | 产品导出 | filters, fields |

### 6.2 Mercado Libre 第三方 API

| 接口 | 方法 | 说明 |
|------|------|------|
| GET /user-products/$USER_PRODUCT_ID | GET | 同步 User Product 产品 |
| GET /items/$ITEM_ID | GET | 同步 Item 产品 |
| GET /sites/$SITE_ID/user-products-families/$FAMILY_ID | GET | 获取同 Family ID 下的所有 User Product ID |
| GET /users/$SELLER_ID/items/search?user_product_id=$USER_PRODUCT_ID | GET | 获取同 User Product ID 下的所有 Item ID |
| POST /user-products/$USER_PRODUCT_ID/items | POST | 为 User Product 产品添加销售条件 |
| GET /user-products/$USER_PRODUCT_ID/stock | GET | 通过 User Product ID 获取库存信息 |
| GET /users/$USER_ID | GET | 获取多仓卖家信息 |
| GET /sites/$SITE_ID/listing_types | GET | 通过 Site ID 获取广告类型 |
| GET /sites/$SITE_ID/categories | GET | 通过站点获取分类 |
| GET /categories/$CATEGORY_ID | GET | 通过分类获取属性 |
| GET /sites/$SITE_ID/domain_discovery/search?q=$Q | GET | 通过站点和关键词获取分类和属性 |
| GET /users/$USER_ID/classifieds/promotion/packs | GET | ML不含税批发价 eligibility 判断 |
| POST /users/$USER_ID/classifieds/promotion/packs | POST | ML不含税批发价设置 |
| GET /items/$ITEM_ID/compatibility | GET | ML汽配位置限制查询 |

### 6.3 Shopee API

| 接口 | 方法 | 说明 |
|------|------|------|
| POST /product/create_product | POST | 创建产品（含包裹信息参数） |
| POST /product/update_product | POST | 更新产品（含包裹信息参数） |
| POST /product/add_item | POST | 创建变种（含包裹信息参数） |
| POST /advertisement/create_campaign | POST | Shopee 创建广告活动 |
| POST /advertisement/update_campaign | POST | Shopee 更新广告活动 |
| GET /advertisement/get_campaign_list | GET | Shopee 获取广告列表 |
| POST /advertisement/create_ad | POST | Shopee 创建广告 |
| POST /advertisement/update_ad | POST | Shopee 更新广告 |
| GET /advertisement/get_ad_list | GET | Shopee 获取广告列表 |

### 6.4 Webhook

| 事件 | 说明 |
|------|------|
| family-changed | Family 变更时触发，同步所有相关 UP 和 Item 信息 |

## 7. 模块间交互

| 关联模块 | 交互说明 |
|----------|----------|
| Inventory | 产品配对变更 → 触发库存同步；产品编辑库存/价格 → 更新对应 SKU 库存；多仓库存同步 |
| Order | 订单明细引用 Product SKU；订单创建时校验产品状态；订单金额/商品数量/配对关系 |
| Procurement | 产品缺货 → 触发采购流程 |
| Promotion | 产品参与促销活动 → 产品价格/库存受活动约束；折扣价仅回显不参与编辑；Shopee折扣自动延续关联VIP用量 |
| Catalog | UP 产品与 Catalog 产品互相转换；转换时需校验数据完整性；未获取分类时用户手动选择 |
| Platform Sync | 从平台同步产品 → 校验必填属性完整性；同步失败保持本地数据不变 |
| Move/Copy | 产品搬家/复制 → 需处理 SKU 编码变更、图片迁移、属性映射；同平台认领保留折扣价 |
| Security | Falabella 高危操作 → 触发安全校验（密码+验证码） |
| Import | Shopee 导入更新价格 → 价格格式校验、涨幅降幅限制、站点格式差异 |

## 8. 平台差异矩阵

| 规则 | 美客多 (Mercado Libre) | 虾皮 (Shopee) | 亚马逊 (Amazon) | 沃尔玛 (Walmart) |
|------|------------------------|---------------|-----------------|-----------------|
| 产品结构 | Family/UP/Item 三维 | Product/SKU 两层 | ASIN/SKU | Item/Product |
| 批量编辑 | 部分字段可编辑（草稿箱 100 个/在线 300 个） | 支持批量 | 有限支持 | 基础支持 |
| 变种 | 支持多变种，最多取决于分类限制 | 支持多变种 | 支持变体 | 支持变体 |
| SKU 编码 | 自定义 + 条码 | 自定义 | Seller SKU | SKU |
| 描述格式 | 纯文字 + \n 换行 | 支持富文本 | 支持 HTML | 支持 HTML |
| 图片格式 | JPG/JPEG/PNG，≤10MB | 多种格式 | 多种格式 | 多种格式 |
| 图片数量 | 取决于分类，标题图建议 1200×1200 | 取决于分类 | 取决于分类 | 取决于分类 |
| 状况 | 全新/二手/未指定 | 全新/二手 | 全新/二手/翻新 | 全新/二手/翻新 |
| 刊登类型 | free/gold_special/gold_pro | 正常/优选 | 标准/高级 | 标准/高级 |
| 运输方式 | ME1/ME2/Flex/Turbo/Full 等 | 多种标准物流 | FBA/FBM | WFS/Seller |
| 编辑限制 | 有销量时不可改标题/分类/Family Name | 相对灵活 | 有销售时部分不可改 | 部分字段限制 |
| 产品状态 | 草稿/发布中/发布失败/在线/已下架/审核中/已关闭/疑似删除 | 草稿/在线/已下架 | 草稿/在售/停售 | 草稿/在售/停售 |
| 草稿箱限制 | 5000 个 Item | 无明确限制 | 无明确限制 | 无明确限制 |
| 发布中限制 | 300 个产品 | 无明确限制 | 无明确限制 | 无明确限制 |
| Family 变更 | 修改 familyName 会移动 UP 到新 Family | 不适用 | 变体主题变更会拆分变体 | 不适用 |
| Catalog 支持 | 支持 UP ↔ Catalog 互转 | 不支持 | 支持变体合并 | 不支持 |
| 自动调价 | 支持（开启后价格字段置灰） | 不支持 | 不支持 | 不支持 |
| 批发价 | 支持含税/不含税（BR站点不含税） | 不支持 | 不支持 | 不支持 |
| 包裹信息维度 | — | 按产品/按变种 | — | — |
| 3PF 店铺限制 | — | 不支持发布 | — | — |
| Flex 物流 | 支持（可与ME2组合） | — | — | — |
| 安全校验 | — | — | — | —（Falabella特有） |
| 导入价格限制 | — | 涨幅>100%/降幅>50%拦截 | — | — |
| 折扣自动延续 | — | 支持（最长3年） | — | — |
| 店铺声誉等级 | 5级（红/橙/黄/浅绿/绿） | — | — | — |

## 9. 数据库表结构（技术参考）

### 9.1 t_mercado_product 表

原 Mercado 产品表，新增字段：
- `family_name` — Family 名称
- `family_code` — Family 编码
- `family_id` — Family ID
- `item_type` — Item 类型标识

### 9.2 t_mercado_user_product 表

新增表，保存 UP 数据：
- `user_product_id` — UP ID（主键）
- `family_id` — 关联 Family ID
- `sku` — SKU 编码
- `inventory` — 库存数量
- `non_full_inventory` — 非 Full 库存总数
- `full_inventory` — Full 库存总数
- `name` — UP 名称
- `site_id` — 站点 ID
- `catalog_product_id` — Catalog 产品 ID

## 10. 不变性约束

| 约束 | 规则 | 违规后果 |
|------|------|----------|
| 库存非负 | availableQty >= 0，occupiedQty >= 0 | 超卖、资损 |
| 库存恒等式 | totalQty = availableQty + occupiedQty | 数据不一致 |
| 产品状态合法性 | 只有在线状态的产品可参与订单/促销 | 业务异常 |
| 编辑权限 | 已上架产品编辑需权限校验 | 越权操作 |
| 配对唯一性 | 一个 SKU 只能配对到一个 Product | 库存同步错乱 |
| 有销量不可改 | sold_quantity > 0 时不可改 Family Name/分类/标题 | 数据不一致 |
| Listing Type 单次变更 | 帖子类型只能更改一次 | 平台报错 |
| 批发价含税/不含税互斥 | 含税和不含税二选一 | 数据冲突 |
| 自动调价锁定 | 开启自动调价时不可手动改价 | 平台报错 |
| 3PF 店铺不发布 | 3PF 店铺不可发布产品 | 平台报错 |
| Flex + ME2 约束 | ME2 为 Flex 时不可取消 Flex | 物流配置错误 |
| 导入价格限幅 | 涨幅>100%或降幅>50%不可导入 | 数据异常 |

## 11. 测试场景矩阵

### 11.1 Product 基础操作

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 创建单品 | P0 | 必填字段校验、分类属性校验 |
| 创建多变种 | P0 | 变种主题配置、SKU 生成 |
| 创建单品到不同销售信息 | P1 | 多 Item 关联同一 UP |
| 创建多变种到不同销售信息 | P1 | 多变种 + 多销售条件组合 |
| 产品编辑 | P0 | 各维度字段编辑、保存、回显 |
| 产品删除 | P1 | 草稿/在线/已下架状态删除 |
| 产品复制 | P1 | SKU 重新生成、图片复制 |

### 11.2 Mercado 批量编辑

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 草稿箱批量编辑（≤100 个） | P0 | 可编辑/不可编辑字段校验 |
| 在线产品批量编辑（≤300 个） | P0 | 进度条展示、失败信息聚合 |
| 跨站点产品批量编辑 | P1 | 拦截提示"请选择同一站点产品" |
| 未勾选产品批量编辑 | P1 | Toast 报错"至少选择一个产品" |
| 批量编辑 - 分类匹配 | P1 | 必填变种校验、保存&下一步跳转 |
| 有销量产品批量编辑 | P0 | Family Name/分类/标题不可编辑 |
| 批量编辑撤回/删除操作 | P1 | 操作回退验证 |

### 11.3 产品同步

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 从 Mercado 同步 UP 产品 | P0 | 字段映射完整性、必填属性校验 |
| 从 Mercado 同步 Item 产品 | P0 | 销售信息同步、多 Item 处理 |
| Webhook Family 变更同步 | P0 | Family ID 变更触发所有 UP/Item 同步 |
| 同步失败重试 | P1 | 本地数据不变、错误日志记录 |
| 多仓库存同步 | P0 | 单仓/Full仓/多仓库存同步 |
| Shopee 库存同步 | P1 | 接口异常处理、重试逻辑 |
| Walmart 产品同步 | P1 | 2026-02 新增对接验证 |

### 11.4 跨类型搜索

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 产品标题跨类型搜索 | P0 | 普通在线+Catalog+UP 同时搜索 |
| SKU 跨类型搜索 | P0 | 完全匹配/开头是/包含三种模式 |
| ID 格式识别引导 | P0 | Item ID/Family ID/UP ID/Catalog ID 自动识别 |
| 跨页跳转引导 | P0 | 当前页无结果时引导跳转到其他类型页面 |
| 条码跨类型搜索 | P1 | 同标题搜索逻辑 |
| Family Name 转标题搜索 | P1 | UP 页面无结果时转为标题搜索其他类型 |

### 11.5 UP ↔ Catalog 转换

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| UP 转 Catalog | P0 | 数据完整性校验、属性映射 |
| Catalog 转 UP | P0 | 自定义属性补充、SKU 生成 |
| 转换后数据一致性 | P0 | 关键字段不丢失 |
| Catalog 未获取分类手动选择 | P1 | 用户手动选择域内分类、不展示属性模块、AR站点分期付款 |

### 11.6 产品配对

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| SKU 配对到 Product | P0 | 配对关系建立 |
| 配对关系变更 | P0 | 库存同步触发 |
| 配对变更后库存未同步 | P0 | RC-006 状态流转覆盖 |
| 未配对产品批量编辑引导 | P1 | 弹窗引导分类配对 |

### 11.7 边界值与异常

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 描述字段超长 1000/1500 字符 | P0 | RC-001 边界值覆盖 |
| 批量编辑 101/301 个产品 | P0 | 数量上限+1 拦截 |
| 草稿箱 5001 个 Item | P0 | 草稿箱上限拦截 |
| 发布中 301 个产品 | P1 | 发布中上限拦截 |
| 图片上传 > 10MB | P0 | 图片大小拦截 |
| 用户无店铺商品列表查询 | P0 | RC-002 空指针覆盖 |
| 商品编码生成空值 | P0 | RC-002 空指针覆盖 |
| 商品第二次编辑条码/SKU 校验 | P0 | RC-006 状态流转覆盖 |

### 11.8 并发与幂等

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 批量发布产品并发 | P0 | RC-008 并发幂等覆盖 |
| 库存同步重试并发 | P0 | RC-008 数据一致性 |
| 保存并入库按钮多次点击 | P0 | RC-008 幂等拦截 |
| Webhook 并发触发同步 | P1 | 重复同步防护 |

### 11.9 自动调价锁定

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 开启自动调价后列表页价格置灰 | P0 | PROD-AUTO-PRICE-001 |
| 开启自动调价后编辑页价格置灰 | P0 | PROD-AUTO-PRICE-001 |
| 开启自动调价后批量编辑页价格置灰 | P0 | PROD-AUTO-PRICE-001 |
| 关闭自动调价后价格可编辑 | P0 | PROD-AUTO-PRICE-002 |
| 普通产品 rule_id=INT_EXT | P1 | PROD-AUTO-PRICE-003 |
| Catalog 产品 rule_id=INT | P1 | PROD-AUTO-PRICE-003 |

### 11.10 批发价含税/不含税

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 含税/不含税互斥切换 | P0 | PROD-WHOLESALE-001 |
| BR站点不含税可用 | P0 | PROD-WHOLESALE-002 |
| 非BR站点不含税不可选 | P0 | PROD-WHOLESALE-002 |
| eligibility=false不可选不含税 | P0 | PROD-WHOLESALE-002 |
| 最多5个价格区间 | P1 | PROD-WHOLESALE-003 |
| 默认节点不可编辑删除 | P0 | PROD-WHOLESALE-004 |
| 首个区间默认回填产品价格 | P1 | PROD-WHOLESALE-005 |

### 11.11 Shopee 包裹信息变种维度

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 按产品设置包裹信息 | P0 | PROD-SHPEE-PKG-001 |
| 按变种设置包裹信息 | P0 | PROD-SHPEE-PKG-001 |
| 全部变种相同自动合并为产品维度 | P1 | PROD-SHPEE-PKG-002 |
| 编辑回显（任意变种有信息→按变种回显） | P0 | PROD-SHPEE-PKG-003 |
| 创建产品含包裹信息参数 | P0 | Shopee API 参数 |
| 更新产品含包裹信息参数 | P0 | Shopee API 参数 |

### 11.12 Shopee 3PF 店铺限制

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 3PF店铺创建产品入口过滤 | P0 | PROD-3PF-002 |
| 3PF店铺认领目标过滤 | P0 | PROD-3PF-002 |
| 3PF店铺搬家目标过滤 | P0 | PROD-3PF-002 |
| 3PF店铺在线产品编辑按钮置灰 | P0 | PROD-3PF-003 |

### 11.13 Flex 物流组合

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| Flex + ME2 同时勾选 | P0 | PROD-FLEX-001 |
| ME2非Flex时取消Flex | P1 | PROD-FLEX-002 |
| ME2为Flex时不可取消 | P0 | PROD-FLEX-002 |
| 发布后平台自动启用Flex处理 | P1 | PROD-FLEX-003 |

### 11.14 Falabella 高危操作安全校验

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 删除产品触发安全校验 | P0 | PROD-SECURE-001 |
| 价格检测触发安全校验 | P0 | PROD-SECURE-001 |
| 折扣价检测触发安全校验 | P0 | PROD-SECURE-001 |
| 15分钟限流 | P1 | PROD-SECURE-002 |
| 5分钟内5次错误强制退出 | P0 | PROD-SECURE-003 |

### 11.15 Shopee 导入更新价格

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 1000个产品上限 | P0 | PROD-IMPORT-PRICE-001 |
| 价格涨幅>100%拦截 | P0 | PROD-IMPORT-PRICE-002 |
| 价格降幅>50%拦截 | P0 | PROD-IMPORT-PRICE-002 |
| 折扣中原价修改拦截 | P0 | PROD-IMPORT-PRICE-003 |
| 单变种失败整产品失败 | P0 | PROD-IMPORT-PRICE-004 |
| BR/AR/PE逗号小数点格式 | P1 | PROD-IMPORT-PRICE-005 |
| CO/CL不用小数格式 | P1 | PROD-IMPORT-PRICE-005 |
| MX点小数点格式 | P1 | PROD-IMPORT-PRICE-005 |

### 11.16 折扣自动延续

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 开启自动延续→延续成功→截止3年 | P0 | PROD-DISCOUNT-AUTO-001 |
| 结束前1.5h内不可开启/关闭 | P0 | PROD-DISCOUNT-AUTO-002 |
| 延续失败邮件通知 | P1 | PROD-DISCOUNT-AUTO-003 |
| 各VIP等级用量限制 | P1 | PROD-DISCOUNT-AUTO-004 |

### 11.17 搬家/认领保留折扣价

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 同平台认领折扣价保留 | P0 | PROD-MOVE-DISCOUNT-001 |
| 草稿箱回显折扣价无活动时置灰+感叹号 | P0 | PROD-MOVE-DISCOUNT-002 |

### 11.18 批量编辑变种属性错乱

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 批量编辑变种属性不乱序 | P0 | RC-010 主题和属性统一遍历 |
| 新增变种价格非空 | P0 | RC-011 price=null 修复验证 |

## 12. SKU 编码格式

### 12.1 标准 SKU 格式

| 格式类型 | 示例 | 说明 | 适用场景 |
|----------|------|------|----------|
| 标准格式 | SKU-0001-0001 | 系统内部SKU | UpSeller内部管理 |
| 平台格式 | PRD-2024-A001 | 平台产品编码 | Mercado/Shopee等 |
| FBM格式 | FBM-123456 | FBM发货编码 | FBM仓库管理 |
| 变种格式 | SKU-0001-RED-L | 颜色尺寸组合 | 多变种商品 |

### 12.2 字段组成

```yaml
标准SKU:
  pattern: "SKU-{仓库码}-{流水号}"
  示例: SKU-0001-0001
  组成:
    - 前缀: SKU (固定)
    - 仓库码: 4位数字
    - 流水号: 4位数字

平台SKU:
  pattern: "{平台码}-{年份}-{编码}"
  示例: PRD-2024-A001
  组成:
    - 平台码: PRD/MCR/SHP/WMR等
    - 年份: 4位年份
    - 编码: 字母+数字
```

### 12.3 测试数据样本

**正常 SKU**:
- 系统SKU: `SKU-0001-0001`, `SKU-0001-0002`, `SKU-0002-0001`, `SKU-9999-9999`
- 平台SKU: `PRD-2024-A001`, `MCR-2024-B002`, `SHP-2024-C003`, `AMZ-2024-D004`, `WMR-2026-E005`
- FBM SKU: `FBM-123456`, `FBM-999999`

**边界值 SKU**:
- 最短: `SKU-0001-1` (可能不合法)
- 超长: `SKU-9999-99999999`, `PRD-2024-ABCDEFGH`
- 含字母: `SKU-0001-000A`, `PRD-2024-0001`

**异常 SKU**:
- 空字符串: `""`
- 缺少编号: `"SKU"`, `"SKU-0001"`
- 错误前缀: `"ABC-0001-0001"`
- 长度不足: `"SKU-01-01"`
- 特殊字符: `"SKU 0001 0001"`, `"SKU#0001#0001"`
- SQL注入: `"SKU-0001-0001' OR '1'='1"`

### 12.4 SKU 编码测试场景

| 场景 | 优先级 | 测试要点 |
|------|--------|----------|
| 正常系统SKU创建 | P0 | 格式校验通过 |
| 正常平台SKU创建 | P0 | 各平台编码规则 |
| 最短SKU边界 | P1 | 系统对边界长度的处理 |
| 超长SKU拦截 | P0 | 长度上限校验 |
| 特殊字符SKU拦截 | P0 | 非法字符过滤 |
| SQL注入SKU拦截 | P0 | 安全注入防护 |
| 空SKU拦截 | P0 | 必填校验 |
