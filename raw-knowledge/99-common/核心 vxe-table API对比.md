# Vxe-table v3 vs v4 API 对比与替代文档（Table API）

## 总览结论（最影响迁移的变化）

### 1.1 Props / 配置层：v4 明显“配置对象化”

v4 相比 v3，更多原本的“顶层布尔/简单 prop”被迁移到更细的配置对象中（你上传文本里已经明确标注）：

- resizable → 已废弃，用 column-config.resizable（两边都标注已废弃，但 v4 更强调用 column-config）
- highlight-current-row → 已废弃，用 row-config.isCurrent
- highlight-hover-row → 已废弃，用 row-config.isHover
- highlight-current-column → 已废弃，用 column-config.isCurrent
- highlight-hover-column → 已废弃，用 column-config.isHover
- column-key → 已废弃，用 column-config.useKey
- row-key → 已废弃，用 row-config.useKey
- row-id → 已废弃，用 row-config.keyField
- scroll-x / scroll-y：v3 是虚拟滚动配置；v4 标注 已废弃，改用 virtual-x-config / virtual-y-config
v4 新增/强化的配置项（v3 文本中没有或不明显）：

- cell-config、header-cell-config、footer-cell-config
- current-column-config、current-row-config
- aggregate-config（并标注 row-group-config 已废弃，改用 aggregate）
- floating-filter-config
- scrollbar-config
- footer-data 在 v4 标注 vxe-table@4.5.22（v3 为 v3.7.10）
### 1.2 Slots：v4 新增多个插槽

v4 在 slots 里新增（v3 只有 empty、loading）：

- row-drag-icon
- column-drag-icon
- header-tooltip / tooltip / footer-tooltip（用于 show-*-overflow="tooltip" 时自定义提示内容）
### 1.3 Events：v4 新增“渲染生命周期/数据变化”事件与更多细分事件

v4 新增（v3 文本没有）：

- ready
- init-rendered（首次渲染完成）
- data-rendered（非首次渲染完成）
- columns-change、data-change、footer-data-change
- context-menu
- scroll-boundary
- clear-all-sort、clear-all-filter
- column-resizable-change（并标注 resizable-change 已废弃）
- checkbox-range-select（Shift 范围选择）
- custom-sort-change、custom-fixed-change、custom-visible-change、custom-visible-all
- 一组“区域选取/查找替换/复制粘贴/扩展填充”等事件更完整（你 v4 文本包含大量 area/fnr/clip 事件）
同时 v4 对“当前行/当前列”事件更清晰：

- current-change → 已废弃，使用 current-row-change
- 新增 current-row-disabled、current-column-change、current-column-disabled
### 1.4 Methods：v4 新增/替换方法较多，且存在命名废弃链

v4 在 methods 中新增或更推荐的内容（对 v3 迁移有直接影响）：

- 新增：
- getEl()
- setRow(rows, record)（v3 没看到）
- insertChild*（树结构子级插入：insertChild / insertChildAt / insertChildNextAt）
- getFullColumns()、getFullData()（v3 文本未出现）
- getEditCell()（并明确 getActiveRecord/getEditRecord 废弃）
- getScrollData()（并标注 getScroll() 已废弃）
- setSort / setSortByEvent
- setFilterByEvent
- clearSortByEvent / clearFilterByEvent
- resetFilter / resetFilterByEvent
- saveFilter / saveFilterByEvent
- resetFilterPanel* / saveFilterPanel*
- toggleCustom / getCustomVisible / cancelCustom / saveCustom / resetCustom / toggleCustomAllCheckbox / setCustomAllCheckbox
- setRadioRowKey / setCheckboxRowKey（按 key 操作）
- setColumnWidth 返回 Promise<{ status }>（更强调状态返回）
- setRowHeight* 系列（行高配置相关）
- moveColumnTo / moveRowTo
- scrollToStartRow / scrollToEndRow / scrollToStartColumn / scrollToEndColumn
- validateField / fullValidateField
- closeExport / closeImport / closePrint
- connectToolbar($toolbar)（v3 为 connect(toolbar)）
- 废弃/替换链（v4 文本明确写了“已废弃/即将废弃”）：
- reloadExpandContent → reloadRowExpand
- reloadTreeChilds → reloadTreeExpand
- getParentRow → getTreeParentRow
- getActiveRecord / getEditRecord → getEditCell
- isActiveByRow → isEditByRow
- clearActived → clearEdit
- getScroll() →（标注已废弃）建议看 getScrollData()
---

## API 对比表（按你上传文本可确认的“变更/替代”）

说明：以下表格只写“你上传文本里能直接确认”的映射；未出现在文本里的 API 不做推断。

### 2.1 Props（关键差异/替代）

[嵌入表格]

### 2.2 Events（关键差异/替代）

[嵌入表格]

### 2.3 Methods（关键差异/替代）

[嵌入表格]

---

## 迁移替代指南（按你们常用点给“怎么改”）

### 3.1 虚拟滚动：scroll-x/y → virtual-x/y-config

- v3： 
- :scroll-x="{ ... }"、:scroll-y="{ ... }"
- v4： 
- :virtual-x-config="{ ... }"、:virtual-y-config="{ ... }"
- 注意：v4 文本将 scroll-x/y 标为“已废弃”，不建议继续用兼容写法。
### 3.2 当前行/列高亮：旧 highlight 系列 → row-config/column-config

- v3/v4 都标注 highlight 系列已废弃
- 迁移目标： 
- :row-config="{ isCurrent: true, ... }"
- :column-config="{ isCurrent: true, ... }"
- 事件从 current-change（v3 有效）迁移到 current-row-change（v4 推荐）
### 3.3 列宽拖拽事件：resizable-change → column-resizable-change

- v3：监听 @resizable-change="..."
- v4：监听 @column-resizable-change="..."
- 若你们有旧事件处理逻辑，需同步调整事件参数字段名（v4 参数里新增 resizeColumn/resizeWidth 等）
### 3.4 工具栏连接：connect(toolbar) → connectToolbar($toolbar)

- v3：xTable.connect(xToolbar)
- v4：xTable.connectToolbar(xToolbar)
- 注意：v4 参数类型写的是 VxeToolbarConstructor | VxeToolbarInstance，确保你传的是 toolbar 组件 ref/实例。
### 3.5 编辑态获取：getEditRecord → getEditCell

- v3：const info = xTable.getEditRecord()
- v4：const { row, column } = xTable.getEditCell() || {}
- 若业务只需要行：取 row；需要字段：取 column.field
### 3.6 树表父级：getParentRow → getTreeParentRow

- v3：xTable.getParentRow(row)
- v4：xTable.getTreeParentRow(row)（旧方法在 v4 标注已废弃）
---

## “你们扫描脚本关键词”的 v3→v4 对照（可直接用于迁移清单）

[嵌入表格]

---

