# 图片提取与分析指南

## 概述

本文档定义从PRD/技术方案文档中提取和分析图片的强制流程。

**关键原则**：
- 图片处理是**强制步骤**，不可跳过
- 必须进行AI视觉分析，不能仅保存图片文件
- 分析结果必须整合到测试用例生成中

---

## 强制检查清单

```yaml
image_processing_checklist:
  pre_extraction:
    - "检查源文档类型（Word/PDF/PPT）"
    - "确认文档中包含图片（查看文件大小、页数、内容描述）"

  extraction:
    - "从源文档提取所有内嵌图片"
    - "保存到 extracted/images/ 目录"
    - "保持原始文件名或按顺序重命名"

  analysis:
    - "对每个图片进行AI视觉分析"
    - "识别界面元素、流程步骤、数据字段"
    - "输出结构化结果到 images-content.md"

  output:
    - "确保图片可在 output/images/ 访问"
    - "在prd.md中添加图片引用"
    - "测试用例生成时参考图片分析结果"
```

---

## 图片提取流程

### 步骤1：从Word文档提取图片

```python
# 使用 python-docx 提取图片
from docx import Document
import os

def extract_images_from_docx(docx_path, output_dir):
    """从Word文档提取所有内嵌图片"""
    doc = Document(docx_path)
    image_count = 0

    # 遍历所有关系（图片是关系的一部分）
    rels = doc.part.rels
    for rel in rels.values():
        if "image" in rel.target_ref:
            image = rel.target_part.blob
            image_count += 1
            ext = rel.target_ref.split('.')[-1] if '.' in rel.target_ref else 'png'
            output_path = os.path.join(output_dir, f"image_{image_count}.{ext}")
            with open(output_path, 'wb') as f:
                f.write(image)

    return image_count
```

### 步骤2：AI视觉分析（三层降级策略）

**必须使用以下降级链，按顺序尝试，任一层成功即停止**：

```yaml
image_analysis_fallback_chain:
  layer_1_mcp:
    tool: "mcp__zai-mcp-server__analyze_image"
    when: "MCP服务可用且余额充足"
    pros: "专业视觉模型，分析质量高"
    failure: "HTTP 429 / 余额不足 / 连接超时"
    action_on_fail: "降级到 Layer 2"

  layer_2_read_tool:
    tool: "Read tool（Claude Code 内置）"
    when: "MCP不可用 或 作为首选直接使用"
    pros: "永远可用，无需外部服务，Claude原生多模态能力"
    usage: "Read tool 直接读取图片文件，Claude自动进行视觉分析"
    failure: "几乎不会失败（只要图片文件存在且格式正确）"
    action_on_fail: "降级到 Layer 3"

  layer_3_tesseract_ocr:
    tool: "pytesseract OCR"
    when: "以上两层均不可用"
    pros: "纯本地运行，无需任何外部API"
    cons: "仅提取文字，无法识别UI布局/颜色/流程图结构"
    usage: "python -c \"import pytesseract; from PIL import Image; print(pytesseract.image_to_string(Image.open('img.png'), lang='chi_sim+eng'))\""
    action_on_fail: "报错终止，通知用户"
```

**执行规则**：
1. 先尝试 MCP，失败时记录错误但不中断
2. 降级到 Read tool（Claude 原生视觉），这是最可靠的兜底
3. Read tool 对界面截图、流程图、表格都能有效识别
4. 仅当 Read tool 也无法处理时才用 Tesseract OCR（丢失布局信息）
5. **禁止因 MCP 失败就跳过图片分析**

**批量处理建议（图片>10张时）**：
- Read tool 支持每次读取一张图片，按 `extracted/images/` 文件列表顺序处理
- 为加速，可以并行发送多张图片（每张一个 Read tool 调用）
- 每处理完一批，立即写入 images-content.md 的对应章节

使用Claude Vision API或类似工具对每个图片进行分析：

```yaml
ai_vision_analysis_prompt: |
  分析这张PRD/技术方案截图，提取以下信息：

  1. 图片类型判断
     - 界面截图（表单/列表/弹窗/详情页）
     - 流程图（业务流程/系统交互/状态机）
     - 表格（数据表/配置表/规则表）
     - 架构图（系统架构/数据流向/模块关系）
     - 代码片段（SQL/配置/接口定义）

  2. 关键元素识别
     - 界面截图：输入字段名称、按钮文字、提示信息、验证规则
     - 流程图：步骤顺序、决策条件、异常分支、参与角色
     - 表格：表头字段、数据示例、业务规则
     - 架构图：组件名称、接口定义、数据流向
     - 代码：方法名、SQL语句、配置项

  3. 测试场景建议
     - 基于识别的元素，建议测试覆盖点
     - 边界条件和异常场景
     - 与其他功能的交互点

  输出格式：结构化Markdown
```

### 步骤3：输出images-content.md

```markdown
# 图片分析结果

## 图片总览

| 序号 | 文件名 | 类型 | 尺寸 | 关键内容摘要 |
|------|--------|------|------|--------------|
| 1 | image1.png | 界面截图 | 1200x800 | 筛选生成弹窗，包含字段A、B、C |
| 2 | image2.png | 流程图 | 1600x900 | 订单状态流转，包含X、Y、Z状态 |
| ... | ... | ... | ... | ... |

## 详细分析

### image1.png - 筛选生成弹窗

**图片信息**
- 类型：界面截图
- 尺寸：1200x800
- 来源：PRD第3页

**识别的界面元素**
- 输入字段：
  - 字段A（类型：文本，约束：必填，最大长度50）
  - 字段B（类型：下拉选择，选项：X/Y/Z）
  - 字段C（类型：日期选择，约束：不能早于今天）
- 按钮：
  - 确认按钮
  - 取消按钮
- 提示信息：
  - "*为必填项"

**测试场景建议**
- TC-001: 字段A为空提交，验证必填校验
- TC-002: 字段B选择各选项，验证功能正确
- TC-003: 字段C选择过去日期，验证日期校验

### image2.png - 订单状态流转图

**图片信息**
- 类型：流程图
- 尺寸：1600x900
- 来源：技术方案第5页

**识别的流程步骤**
1. 初始状态：待支付
2. 动作：用户支付 → 状态：已支付
3. 动作：支付超时 → 状态：已取消
4. 动作：退款申请 → 状态：退款中
5. 动作：退款完成 → 状态：已退款

**测试场景建议**
- TC-010: 正常支付流程验证
- TC-011: 支付超时场景
- TC-012: 退款流程验证
- TC-013: 非法状态转换（如直接待支付→已退款）
```

### 步骤4：复制图片到output目录

```python
import shutil
import os

def copy_images_to_output(extracted_dir, output_dir):
    """复制提取的图片到output目录"""
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(extracted_dir):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            src = os.path.join(extracted_dir, filename)
            dst = os.path.join(output_dir, filename)
            shutil.copy2(src, dst)

    return len(os.listdir(output_dir))
```

---

## 图片类型处理指南

### 1. 界面截图

**识别重点**：
- 所有输入字段（名称、类型、约束、默认值）
- 所有按钮（文字、状态：启用/禁用）
- 所有提示信息（错误提示、帮助文本）
- 验证规则（必填、格式、长度限制）
- 联动逻辑（选择A后展示/隐藏B）

**测试用例应用**：
- 字段验证用例（必填、格式、边界值）
- 按钮状态用例（启用条件、点击效果）
- 联动逻辑用例（条件展示/隐藏）

### 2. 流程图

**识别重点**：
- 开始节点和结束节点
- 所有步骤节点（顺序、操作）
- 决策节点（条件、分支）
- 异常处理路径
- 参与角色（用户/系统/外部服务）

**测试用例应用**：
- 正常流程用例（主路径覆盖）
- 分支流程用例（各决策分支）
- 异常流程用例（错误处理路径）
- 状态机用例（状态转换验证）

### 3. 表格

**识别重点**：
- 表头字段（名称、含义）
- 数据行（示例值、格式）
- 特殊标记（必填、只读、默认值）
- 业务规则（计算公式、校验逻辑）

**测试用例应用**：
- 字段验证用例（类型、长度、格式）
- 业务规则用例（计算公式验证）
- 边界值用例（最大/最小值）

### 4. 架构图

**识别重点**：
- 系统组件（名称、职责）
- 接口定义（名称、参数、返回值）
- 数据流向（输入、处理、输出）
- 外部依赖（第三方服务、数据库）

**测试用例应用**：
- 集成测试用例（组件间交互）
- 接口测试用例（参数、返回值）
- 异常场景用例（依赖故障）

---

## 常见错误与预防

| 错误 | 后果 | 预防措施 |
|------|------|----------|
| 忘记提取图片 | 遗漏界面元素测试 | 强制检查extracted/images/目录 |
| 仅保存图片未分析 | 无法生成对应测试用例 | 强制要求AI视觉分析输出 |
| 分析结果不详细 | 测试用例覆盖不足 | 要求识别所有字段、按钮、流程步骤 |
| 图片位置错误 | 引用失效 | 验证output/images/可访问 |
| 未整合到prd.md | 生成时遗漏参考 | 在prd.md末尾添加图片分析摘要 |

---

## 质量检查标准

```yaml
quality_standards:
  image_extraction:
    - "所有内嵌图片已提取（数量与文档中一致）"
    - "图片格式正确（png/jpg/jpeg）"
    - "图片清晰可辨认"

  image_analysis:
    - "每张图片都有AI视觉分析结果"
    - "界面截图识别出所有输入字段"
    - "界面截图识别出所有按钮"
    - "流程图识别出所有步骤和分支"
    - "表格识别出所有表头和数据行"

  content_integration:
    - "images-content.md结构完整"
    - "包含图片总览表"
    - "包含详细分析"
    - "包含测试场景建议"

  output_verification:
    - "output/images/目录存在"
    - "图片数量与extracted/images/一致"
    - "图片可被正常访问"
```

---

## 目录结构

提取后的图片按来源分开存放：

```
requirements/REQ-XXX/
├── extracted/
│   ├── images/
│   │   ├── prd/              # PRD文档图片
│   │   │   ├── prd_image_001.png
│   │   │   └── prd_image_002.png
│   │   └── tech-design/      # 技术方案文档图片
│   │       ├── tech_image_001.png
│   │       └── tech_image_002.png
│   └── images-content.md     # AI视觉分析结果
└── output/
    └── images/               # 汇总输出（包含prd和tech-design）
        ├── prd/
        └── tech-design/
```

## 快速检查命令

```bash
# 使用脚本提取图片（自动区分PRD和技术方案）
python scripts/extractors/docx.py "input/prd/需求文档.docx" "requirements/REQ-XXX/extracted/"

# 检查PRD图片数量
echo "PRD图片数量:"
ls requirements/REQ-XXX/extracted/images/prd/ | wc -l

# 检查技术方案图片数量
echo "技术方案图片数量:"
ls requirements/REQ-XXX/extracted/images/tech-design/ | wc -l

# 检查图片分析结果是否存在
echo "图片分析结果:"
cat requirements/REQ-XXX/extracted/images-content.md | head -50

# 检查output目录
ls requirements/REQ-XXX/output/images/ -R | wc -l
```
