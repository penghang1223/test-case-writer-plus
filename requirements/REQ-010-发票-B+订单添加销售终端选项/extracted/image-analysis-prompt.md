# 图片AI视觉分析任务

> 需求目录: C:\Users\admin\Desktop\test-case-writer-plus\requirements\REQ-010-Upseller需求
> 生成时间: 2026-05-08T09:39:46.177536
> 待分析图片: 10 张

## 执行指令

请按以下步骤为当前需求完成图片AI视觉分析：

### Step 1: 读取关键图片

按优先级分组读取图片文件（使用 Read 工具）：

**界面截图（弹窗/表单/设置页）** — 优先分析包含输入字段、按钮、表单的界面截图

**列表页截图** — 优先分析包含数据列表、筛选条件、分页的截图

**流程图/状态机** — 分析流程步骤、决策分支、异常路径

**文档模板（如DACE）** — 分析模板字段布局、条形码、QR CODE区域

**技术方案截图** — 分析接口定义、表结构、架构图

**其他截图** — 补充分析剩余图片

### Step 2: 生成 images-content.md

将分析结果写入文件: `C:\Users\admin\Desktop\test-case-writer-plus\requirements\REQ-010-Upseller需求\extracted\images-content.md`

文件必须包含以下结构：

```markdown
# 图片分析结果（{需求名称}）

> 分析时间: YYYY-MM-DD
> 图片总数: N张

---

## 图片总览

| 序号 | 文件名 | 类型 | 关键内容摘要 |
|------|--------|------|--------------|
| 1 | feishu_xxx.png | 界面截图 | 添加账号弹窗，含字段A/B/C |
| ... | ... | ... | ... |

## 详细分析

### 1. {图片用途}（{文件名}）

**图片信息**
- 类型：界面截图/流程图/表格/文档模板
- 来源：PRD第X页 / 技术方案第Y页

**识别的界面元素**
- 输入字段：[{名称}, {类型}, {placeholder}, {约束}]
- 按钮：[{文案}, {状态}]
- 提示信息：{关键文案}

**测试场景建议**
- TC-IMG-001: {基于图片元素建议的测试场景}
- TC-IMG-002: {边界条件或异常场景}

## 补充图片分类概要

剩余图片按类别概括...

## 图片分析总结

### 关键发现
1. {原用例未覆盖的UI/布局风险}
2. {DACE模板/导出/套餐额度等专项缺失}

### 建议补充用例数量
- P0: N条
- P1: N条
- P2: N条
- P3: N条
```

### Step 3: 补充测试用例

基于 images-content.md 的分析结果，在测试用例文件中补充 UI 验证用例：

1. 读取现有测试用例文件（`output/test-cases/*.md`）
2. 在'UI交互细节'章节中补充用例，覆盖：
   - Tab切换、字段校验、按钮状态
   - 列表筛选/分页/空状态/状态标签颜色
   - 弹窗交互（中文拦截、字数限制、禁用态）
   - 打印模板字段完整性、条形码、QR CODE
   - 导出功能选项完整性
   - 套餐额度用量展示与超限提示
3. 更新 4项强制校验结果 的统计数字

---

## 待分析图片清单

1. `images\feishu\feishu_A2MXd5lEloKW.png` (428.5 KB)
2. `images\feishu\feishu_AF63dfB3Gozn.png` (301.2 KB)
3. `images\feishu\feishu_DFukdE6mooon.png` (905.3 KB)
4. `images\feishu\feishu_DRUqd5PH2ozF.png` (556.5 KB)
5. `images\feishu\feishu_FYyvd6ox8oZR.png` (280.7 KB)
6. `images\feishu\feishu_OOSTdvPLco3k.png` (41.0 KB)
7. `images\feishu\feishu_SHaMdeeLGoK4.png` (129.9 KB)
8. `images\feishu\feishu_SzGCduvQMoMQ.png` (39.9 KB)
9. `images\feishu\feishu_TOtddfNAOoht.png` (38.7 KB)
10. `images\feishu\feishu_VxdSdTpzbo1x.png` (37.6 KB)
