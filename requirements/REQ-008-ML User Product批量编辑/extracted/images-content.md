# PRD 图片分析结果

> 生成日期: 2026-04-21
> 图片总数: 67
> 分析方式: AI视觉分析

---

## 图片分类统计

| 类型 | 数量 | 说明 |
|------|------|------|
| 界面截图 | ~40 | 批量编辑页面、弹窗、字段编辑态 |
| 流程图 | ~8 | 业务流程、接口调用流程 |
| 表格截图 | ~12 | 字段定义表、限制规则表、埋点表 |
| 竞品截图 | ~5 | Mercado商家中心、Bling批量编辑 |
| 其他 | ~2 | 图标、示意图 |

---

## 关键界面截图分析

### prd_image_001.png - 版本变更确认弹窗
**类型**: 界面截图
**内容**:
- 弹窗标题: 提示信息
- 提示文案: "此信息将在您产品的4个版本中的产品中出现"
- 按钮: 保存(蓝色)、取消(灰色)
- 背景: Mercado批量编辑页面

**测试用例关联**:
- TC-ONLINE-006: 同步&编辑确认流程
- 弹窗触发时机: 编辑影响多版本产品时

---

### prd_image_005.png - 批量编辑初始页面（完整界面）
**类型**: 界面截图
**关键元素**:

#### 1. 字段选择面板（顶部）
分组结构:
- **All**: 全选/取消全选
- **Basic Information**:
  - Family Name* (勾选)
  - Official Store* (勾选)
  - Variants (未勾选)
  - Category (未勾选)
  - Specification (未勾选)
  - Condition (未勾选)
- **Product Information**:
  - Variants (勾选)
  - SKU (未勾选)
  - Barcode (未勾选)
  - Inventory (勾选)
  - Size Chart (未勾选)
- **Sales Information**:
  - Price (勾选)
  - Listing Type (勾选)
  - Shipping Methods (未勾选)
  - Warranty Type (未勾选)
  - Pre-Order (未勾选)
  - Description (未勾选)

#### 2. 数据编辑表格（下方）
列结构（从左到右）:
- Image* (产品图片)
- Family Name* (家族名称，带编辑icon)
- Official Store* (官方店铺)
- Category* (分类)
- Specification (产品属性)
- Condition (状况)
- Variants* (变种主题)
- Variations (变种属性值)
- SKU (带编辑/撤回/删除icon)
- Barcode (条码)
- Inventory (库存，带操作icon)
- Option (选项列)
- Description (描述)
- Price (价格，带操作icon)
- Listing Type (刊登类型)
- Shipping Methods (运输方式)
- Warranty Type (保修类型)
- Pre-Order (预购期)
- Action: Remove (移除操作)

**示例数据**:
- Family: Reebok Yoga Mat RAYG-1122
- SKU: SKU001/SKU002
- Price: 999.99
- Inventory: 999
- Shipping: ME2-提供免费送货/支持买家上门取货/Flex物流

**测试用例关联**:
- TC-DRAFT-011: Family维度展示
- TC-EDIT-001~024: 各字段编辑场景
- TC-UI-001: 滑动悬浮固定

---

### prd_image_007.png - 草稿箱产品列表页面
**类型**: 界面截图
**关键元素**:
- 页面路径: 草稿箱 → 按产品名(Family Name)
- 顶部筛选: 产品名(Family...)、全部店铺、全部销售渠道
- 操作按钮: 批量发布、批量操作下拉
- 列表列: 产品标题、SKU/User Product ID
- 勾选框: 每行产品前有checkbox
- 产品示例: Sartén Antiadherente Ultrachef 28 Cm、Minifigure Toy Story等
- 标注: "批量编辑"按钮位置（红色箭头标注）

**测试用例关联**:
- TC-DRAFT-001~005: 草稿箱批量编辑入口

---

### prd_image_012.png - "添加"按钮
**类型**: 界面元素
**内容**: 蓝色"+ 添加"文字链接
**用例关联**: TC-EDIT-011 包裹尺寸添加操作

---

### prd_image_015.png - 编辑图片弹窗
**类型**: 界面截图
**关键元素**:
- 弹窗标题: 编辑图片
- 顶部操作: 批量裁剪、编辑图片（下拉菜单）
  - 批量编辑
  - 图片白底
  - 清空审核图片
  - 清空所有图片
- 图片列表: 每组展示3张图片(800×1200)
- 图片计数: (3/10) 表示当前3张，上限10张
- 分组: Azul-aço/P、Azul-aço/M
- 操作: 添加图片、复制图片到
- 底部按钮: 取消、确定

**测试用例关联**:
- TC-EDIT-009: 变种图片批量编辑
- 边界: 图片数量上限10张

---

### prd_image_020.png - 官方店铺下拉选择
**类型**: 界面元素
**内容**:
- 下拉框选项: store.mx、store.br、store.co、store.cl
- 多站点选择

**测试用例关联**:
- TC-EDIT-002: 官方店铺选择
- TC-DRAFT-004: 不同站点拦截

---

### prd_image_030.png - 生成SKU弹窗
**类型**: 界面截图
**关键元素**:
- 标签页: 生成SKU、修改SKU
- 输入字段:
  - 前缀 (eg: GX)
  - 起始值 (eg: 0001)
  - 后缀 (eg: US)
  - 预览父SKU: GX0001US
- 说明: 格式：父SKU - 变种属性值1 - 变种属性值2
- 按钮: 取消、确定

**测试用例关联**:
- TC-EDIT-006: SKU批量编辑

---

### prd_image_040.png - 编辑包裹重量弹窗
**类型**: 界面截图
**关键元素**:
- 弹窗标题: 编辑包裹重量
- 选项:
  - 固定值 (输入框, eg: 1)
  - 按现有重量 (下拉选择 + 输入框)
- 按钮: 取消、确定

**测试用例关联**:
- TC-EDIT-010: 包裹重量批量编辑

---

### prd_image_050.png - 运输方式展示（编辑态）
**类型**: 界面截图
**内容**:
- 字段: Shipping Methods
- 操作icon: 编辑(铅笔)、撤回(↩)
- 展示内容:
  - ME2
  - 提供免费送货
  - 支持买家上门取货
  - Flex物流

**测试用例关联**:
- TC-EDIT-015: 运输方式批量编辑

---

### prd_image_060.png - 编辑描述弹窗
**类型**: 界面截图
**关键元素**:
- 弹窗标题: 编辑描述
- 操作选项:
  - 描述开头添加 (单独一行输入框)
  - 描述结尾添加 (单独一行输入框)
  - 移除内容 (文本域, placeholder: 当有多个字符需要移除时，请使用"Enter"换行)
  - 描述中的 [输入框] 替换为 [输入框]
  - 删除字符: 复选框 "删除描述中超出平台限制的字符"
- 按钮: 取消、确定
- 右侧标注: "单独一行"(红色文字)

**测试用例关联**:
- TC-EDIT-018: 描述批量编辑
- 支持操作: 开头添加、结尾添加、移除内容、替换、删除超限字符

---

### prd_image_067.png - Mercado商家中心批量编辑页面（竞品）
**类型**: 竞品截图
**内容**:
- 平台: Mercado Libre商家中心
- 页面: 大众编辑/批量编辑
- 展示维度: 以Item维度展示
- 列: 标题、价格、广告类型、配送方式、运费
- 每行一个产品，展示编辑态

**测试用例关联**:
- 参考竞品设计，验证本功能对齐度

---

## 流程图分析

### 批量编辑保存流程
**来源**: 技术方案文档中的流程图
**步骤**:
1. 前端调用批量编辑保存接口
2. 后端校验权限、参数合法性
3. 按Family维度分组，创建多线程任务
4. 每个Family执行更新逻辑:
   - 更新Family维度字段
   - 更新UserProduct维度字段
   - 更新Item维度字段
5. 调用Mercado API同步
6. 返回保存结果（成功/失败）
7. 前端展示进度条

### 在线产品批量编辑接口调用流程
**来源**: 技术方案文档
**步骤**:
1. 勾选在线产品 → 点击批量编辑
2. 弹出同步弹窗（同步&编辑 / 跳过&编辑）
3. 点击同步 → 调用Mercado同步接口
4. 展示同步进度条
5. 同步完成 → 检查分类配对状态
6. 全部配对 → 跳转批量编辑页面
7. 未完全配对 → 弹出分类配对提示

---

## 表格截图分析

### 字段编辑权限表
**来源**: PRD中的表格截图
**关键规则**:
- 无销量商品: 分类、状况等字段不可编辑
- 有销量商品: 更多字段受限（具体字段需查看表格）

### 埋点定义表
**来源**: PRD中的表格
**埋点列表**:
- Bulk_Edit_Click_Unpublished: 草稿箱/发布失败点击批量编辑
- Bulk_Edit_Valid_Unpublished: 进入分类匹配/批量编辑页面
- Bulk_Edit_Click_Active: 在线产品点击批量编辑
- Bulk_Edit_Valid_Active: 在线产品进入编辑页面

### 字段维度对照表
**来源**: PRD Table 3/4
**三层维度**:
- Family维度: Family Name、Variants、Category、Specification、Condition、Official Store
- UP维度: SKU、Inventory、Barcode、Image、Variations、Size Chart、Parcel Weight、Package Dimensions
- Item维度: Price、Listing Type、Shipping Methods、Warranty Type、Pre-Order、Description、分期付款

---

## 测试用例补充建议（基于图片分析）

1. **图片编辑边界**: 编辑图片弹窗显示上限为10张，需补充"图片数量=10时继续添加"的边界用例
2. **描述编辑格式**: 描述弹窗支持开头/结尾添加、替换、删除超限字符，需补充格式相关用例
3. **SKU生成规则**: SKU弹窗展示"父SKU-变种属性值1-变种属性值2"格式，需验证生成规则
4. **包裹重量选项**: 支持"固定值"和"按现有重量"两种方式，需分别覆盖
5. **竞品对齐度**: 与Mercado商家中心批量编辑功能对比，确认字段覆盖完整性
