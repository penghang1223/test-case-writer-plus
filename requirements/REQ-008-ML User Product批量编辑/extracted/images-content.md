# 图片分析结果（ML User Product批量编辑）

> 分析时间: 2026-04-29
> 图片总数: 68张
> 详细分析: 24张（核心流程与关键字段）
> 概括分类: 44张（字段编辑样式、竞品截图、Bling截图等）

---

## 图片总览

| 序号 | 文件名 | 类型 | 关键内容摘要 |
|------|--------|------|--------------|
| 1 | feishu_EUR7dgjB2oPJ.png | 界面截图 | 草稿箱/发布失败批量编辑入口页面，展示产品列表与【批量编辑】按钮 |
| 2 | feishu_QXeqdjssPoH2.png | 界面截图 | 按钮触发说明：未勾选/跨站点/未配对等场景的toast报错提示 |
| 3 | feishu_VHPzdd7s6oay.png | 弹窗截图 | 未配对分类弹窗：提示"请先匹配类别"，展示4步流程（选择产品→分类匹配→编辑产品→保存&发布） |
| 4 | feishu_LOWNdN4sOoQk.png | 界面截图 | 分类匹配页面：来源信息（平台/分类/产品图）→匹配信息（平台/选择分类下拉）→操作（移除） |
| 5 | feishu_F4pDdI3DxoFb.png | 界面截图 | 批量编辑页面初始状态：顶部字段选择面板（Basic/Product/Sales Information）+ 下方产品表格 |
| 6 | feishu_MAeSdMIjHoVZ.png | 界面截图 | 字段选择面板：展示All/Basic Information/Product Information/Sales Information四列勾选框，含必填字段默认勾选 |
| 7 | feishu_K5v3dbmWOoB3.png | 界面截图 | 操作样式：【+添加】按钮，用于字段初始添加 |
| 8 | feishu_DExfdqCuioxT.png | 界面截图 | 编辑完成后样式：产品标题字段展示编辑/撤回/删除icon + 文本内容 |
| 9 | feishu_VdPjdxhKmoM0.png | 界面截图 | 在线产品批量编辑入口：产品列表页，展示在线/已下架/审核中等状态，支持批量编辑 |
| 10 | feishu_PrNndkNZFoPE.png | 弹窗截图 | 同步弹窗："请在编辑前先同步产品"，提供【跳过&编辑】和【同步&编辑】按钮 |
| 11 | feishu_BkZSd7SaEop3.png | 弹窗截图 | 进度条弹窗：Bulk Edit进度100%，展示Total/Success/Failed统计，Failed按Family维度聚合错误信息 |
| 12 | feishu_L7zjd2fO8opv.png | 界面截图 | 单个编辑错误页面：展示error alert（error1/error2）+ Basic Information表单 |
| 13 | feishu_CwhOdK5FAoTg.png | 字段截图 | Image字段：展示产品图片缩略图（含5张标记）+ 链接icon |
| 14 | feishu_IJGkdAdaCoCa.png | 字段截图 | Family Name字段：展示产品名称（Reebok Yoga Mat...）+ 店铺（Shopee.mx），含编辑/撤回/删除icon |
| 15 | feishu_YQH3dwuf0oDr.png | 弹窗截图 | 编辑产品标题弹窗：标题开头添加/标题结尾添加/移除内容/替换/删除字符（超出平台限制） |
| 16 | feishu_AMAHdqLcboSW.png | 字段截图 | Official Store字段：无官方店铺时显示"-"，含编辑/撤回icon |
| 17 | feishu_UGFTdHqVyolf.png | 字段截图 | Official Store编辑状态：Store1 |
| 18 | feishu_D8vddiVRzo3L.png | 字段截图 | 保修类型字段：展示"卖家保修 - 30天"，含编辑/撤回icon |
| 19 | feishu_RbH7dEO78o2N.png | 弹窗截图 | 官方店铺批量编辑：store.mx下拉选择，含store.br/store.co/store.cl等选项 |
| 20 | feishu_DXKzd5tirofo.png | 字段截图 | Inventory字段：展示Sandbox仓库库存0，含编辑/撤回/删除icon |
| 21 | feishu_Px7JdOyD0oQu.png | 字段截图 | 包裹重量字段：包裹重量(g)* = 2，含编辑/撤回/删除icon |
| 22 | feishu_Iae3du5jZosh.png | 字段截图 | 价格字段：ML 2.224,00，含编辑/撤回/删除icon |
| 23 | feishu_Tgp6da9fYojT.png | 弹窗截图 | 编辑价格弹窗：销售渠道（Mercado Libre/Mercado Shops）+ 新价格/现有价格选项 |
| 24 | feishu_NHH3d6YshoVY.png | 字段截图 | Shipping Methods字段：ME2/提供免费送货/支持买家上门取货/Flex物流 |
| 25-44 | 字段编辑样式截图 | 字段截图 | SKU、Barcode、Listing Type、Condition、Specification、Variants、Package Dimensions、Description、Pre-Order、Warranty Type等字段的展示与编辑弹窗样式 |
| 45-50 | Mercado竞品截图 | 竞品截图 | Mercado商家中心批量编辑页面：列表展示、字段编辑、Famliy维度编辑等 |
| 51-56 | Bling竞品截图 | 竞品截图 | Bling批量编辑页面：列表展示、字段编辑、Item维度编辑等 |
| 57-68 | 其他辅助截图 | 辅助截图 | 用户反馈表格图示、平台调研表格、非功能需求表格等 |

---

## 详细分析

### 1. 批量编辑入口与流程

**关键界面元素**
- 入口位置：草稿箱/发布失败/在线产品列表页顶部【批量操作】下拉菜单中选择【批量编辑】
- 产品展示维度：按Family Name展示 / 按产品展示
- 勾选限制：草稿箱最多100个，在线产品最多300个
- 状态过滤：在线产品批量编辑时，需过滤掉审核中、已关闭、疑似删除状态

**测试场景建议**
- TC-IMG-001: 未勾选产品点击批量编辑 → toast报错"至少选择一个产品"
- TC-IMG-002: 勾选不同站点产品 → toast报错"请选择同一个站点产品"
- TC-IMG-003: 草稿箱勾选>100个产品 → 验证是否限制或报错
- TC-IMG-004: 在线产品勾选审核中/已关闭/疑似删除状态 → 验证是否被过滤
- TC-IMG-005: 在线产品点击批量编辑 → 同步弹窗展示（跳过&编辑 / 同步&编辑）

### 2. 分类匹配页面

**关键界面元素**
- 来源信息：平台（Shopee.mx）、分类（Unknown category）、产品图片
- 匹配信息：平台（mercado.br）、选择分类下拉框
- 操作按钮：关闭、保存&下一步、移除
- 步骤指示：选择产品(✓) → 分类匹配(2) → 编辑产品(3) → 保存&发布(4)

**测试场景建议**
- TC-IMG-006: 点击【关闭】→ 关闭当前页面，原列表刷新
- TC-IMG-007: 未选择分类点击【保存&下一步】→ 报错提示
- TC-IMG-008: 已配对分类 → 自动跳过分类匹配页面
- TC-IMG-009: 未配对分类&变种主题 → 弹窗提示是否分类配对

### 3. 批量编辑页面

**关键界面元素**
- 顶部字段选择面板：
  - All（全选）
  - Basic Information: Family Name*, Official Store*, Variants, Category, Specification, Condition
  - Product Information: Variations, SKU, Barcode, Inventory, Parcel Weight, Package Dimensions
  - Sales Information: Price*, Listing Type*, Shipping Methods*, Warranty Type, Pre-Order, Description
- 必填字段默认勾选，不可取消勾选（标*字段）
- 特殊情况：部分分类必填/部分非必填的字段，用户不勾选时前端校验
- 悬浮功能：图片、Family Name、Official Store部分、Action部分支持滑动悬浮
- 操作按钮：Remove（移除）、+Add（添加）、编辑icon、撤回icon、删除icon

**测试场景建议**
- TC-IMG-010: 必填字段默认勾选且不可取消 → 验证禁用态
- TC-IMG-011: 滑动页面验证悬浮功能 → Family Name/Official Store/Action列悬浮
- TC-IMG-012: 点击【+Add】→ 展示编辑输入框
- TC-IMG-013: 鼠标hover已填写字段 → 展示编辑icon
- TC-IMG-014: 必填字段编辑后设为空 → 验证不允许为空报错
- TC-IMG-015: 记录用户上次勾选字段 → 下次进入默认展示上次勾选

### 4. 字段编辑样式汇总

| 字段 | 单个操作 | 批量操作 | 编辑弹窗内容 |
|------|----------|----------|--------------|
| Family Name | 最多展示2行，超出... | 批量编辑/撤回/删除 | - |
| Official Store | 无则"-"，有则展示 | 下拉选择store.mx/br/co/cl | 店铺选择下拉 |
| Category | 不支持编辑 | 不支持编辑 | - |
| Variants | 不支持编辑 | 不支持编辑 | - |
| Image | 缩略图+链接icon | - | - |
| SKU | 文本展示 | 批量编辑/撤回/删除 | 文本输入 |
| Barcode | 文本展示 | 批量编辑（不支持填写原因选择）/撤回/删除 | 文本输入 |
| Inventory | 仓库+数量展示 | 批量编辑/撤回/删除 | 数量输入 |
| Price | ML前缀+金额 | 批量编辑/撤回/删除 | 销售渠道勾选 + 新价格/现有价格 |
| Parcel Weight | 数值(g) | 批量编辑/撤回/删除 | 数值输入 |
| Package Dimensions | 数值 | 批量编辑/撤回/删除 | 输入框 |
| Listing Type | 文本展示 | 批量编辑 | 单选/下拉 |
| Shipping Methods | ME2/Flex等文本 | 批量编辑 | 多选/下拉 |
| Condition | 文本展示 | 批量编辑 | 单选（New/Used） |
| Warranty Type | 文本展示 | 批量编辑 | 单选/下拉 |
| Pre-Order | 文本展示 | 批量编辑 | 单选/输入 |
| Description | 文本展示 | 批量编辑/撤回/删除 | 富文本/换行设置 |
| Specification | 属性列表 | - | - |

### 5. 进度条与失败处理

**关键界面元素**
- Bulk Edit弹窗：进度条百分比
- 统计：Total / Success(green) / Failed(red)
- 失败信息按Family维度聚合
- 点击Family id → 新开链接进入单个编辑页面查看失败原因

**测试场景建议**
- TC-IMG-016: 全部成功 → 进度100%，Success=Total
- TC-IMG-017: 部分失败 → Failed红色展示，点击Family id可查看详情
- TC-IMG-018: 失败原因展开/收起 → 验证交互
- TC-IMG-019: 点击Close关闭进度弹窗 → 验证页面状态

### 6. 在线产品特殊限制

**关键界面元素**
- 无销量时不可编辑：分类(category)
- 有销量时不可编辑：Family Name、分类(category)
- 进度条以item维度展示，失败信息按Family维度聚合

**测试场景建议**
- TC-IMG-020: 无销量产品编辑Category → 验证是否禁用或报错
- TC-IMG-021: 有销量产品编辑Family Name → 验证是否禁用或报错
- TC-IMG-022: 有销量产品编辑Category → 验证是否禁用或报错

---

## 补充图片分类概要

### 字段编辑样式截图（25-44，约20张）
涵盖SKU、Barcode、Listing Type、Condition、Specification、Variants、Package Dimensions、Description、Pre-Order、Warranty Type、Size Chart等字段的初始展示、hover状态、编辑弹窗、批量编辑弹窗样式。所有字段均支持编辑/撤回/删除操作，部分字段（Category/Variants）不支持编辑。

### 竞品截图（45-56，约12张）
- Mercado商家中心：展示Family维度/Item维度列表、批量编辑入口、字段编辑交互
- Bling：展示列表页、批量编辑功能、编辑交互

### 辅助截图（57-68，约12张）
用户反馈表格中的图示、平台调研维度表格、非功能需求表格等，用于辅助理解需求背景。

---

## 图片分析总结

### 关键发现
1. **复杂表格交互**：批量编辑页面是一个大型数据表格，包含20+字段，需要验证每个字段的展示、编辑、批量编辑、撤回、删除操作
2. **状态机复杂**：草稿箱→分类匹配→批量编辑→保存发布，以及在线产品的同步弹窗分支
3. **权限/限制场景多**：有销量/无销量产品的字段编辑限制不同，必填字段不可取消勾选
4. **进度与失败处理**：批量操作涉及异步进度条，失败信息需按Family聚合并可下钻查看
5. **竞品参考充分**：PRD中包含Mercado和Bling的竞品截图，可作为功能对比验证依据

### 建议补充用例数量
- P0: 25条（核心流程、状态机、字段限制、并发）
- P1: 35条（边界场景、异常处理、批量操作）
- P2: 30条（UI交互细节、字段校验、进度条）
- P3: 20条（边缘场景、性能、兼容性）
