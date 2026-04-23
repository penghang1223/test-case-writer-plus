# Requirements 工作区

存放处理后的需求目录，每个需求独立管理。

## 目录结构

```
requirements/
└── REQ-{编号}-{需求名称}/
    ├── README.md              # 需求元数据
    ├── input/                 # 原始文档（从根目录 input/ 复制）
    │   ├── prd/               # PRD文档
    │   └── tech-design/       # 技术设计文档
    ├── extracted/             # 提取的结构化数据
    │   ├── prd.md             # Word → Markdown
    │   ├── prd.json           # 结构化数据
    │   ├── api-schema.yaml    # API定义
    │   └── images/            # 提取的图片
    └── output/                # 生成的测试用例
        ├── test-cases/        # 始终指向最新版本
        ├── images/            # 符号链接到 extracted/images/
        ├── version-report.md  # 版本差异报告
        └── versions/          # 版本历史
            ├── v1.0_20240410/
            └── v1.1_20240415/
```

## 命名规范

### 需求目录
```
REQ-{3位编号}-{中文需求名称}/
```

示例：
- `REQ-001-订单同步功能/`
- `REQ-002-VIP套餐管理/`
- `REQ-003-库存扣减与同步/`

### 输入文件
```
{类型}-{名称}-v{版本号}.{扩展名}
```

| 类型前缀 | 含义 | 示例 |
|----------|------|------|
| PRD | 产品需求文档 | `PRD-订单同步-v1.0.docx` |
| API | API接口定义 | `API-订单服务-v2.0.yaml` |
| DDL | 数据库定义 | `DDL-订单表-v1.0.sql` |

### 版本目录
```
versions/v{主版本}.{次版本}_{YYYYMMDD}/
```

示例：
- `versions/v1.0_20240410/`
- `versions/v1.1_20240415/`
- `versions/v2.0_20240501/`

## 工作流

### 方式1：从 input/ 自动生成（推荐）

1. **放置文档**
   ```bash
   # 把文档放入根目录 input/
   cp "订单功能PRD.docx" test-case-writer-skill/input/prd/
   ```

2. **调用AI生成**
   ```
   用户：为 "input/prd/订单功能PRD.docx" 生成测试用例
   AI：自动完成以下步骤：
       1. 创建 requirements/REQ-003-订单功能/
       2. 复制文档到需求目录 input/
       3. 数据提取（Word → Markdown/JSON/YAML）
       4. 生成测试用例
       5. 输出到 output/test-cases/
   ```

### 方式2：直接操作 requirements/

如果需求目录已存在，直接使用：

```
用户：为 "requirements/REQ-001-库存同步功能" 生成测试用例
AI：1. 检查 extracted/prd.json 是否存在
    2. 如不存在 → 先执行数据提取
    3. 执行测试用例生成流程
    4. 输出到 output/test-cases/
```

### 方式3：PRD 更新后重新生成（版本控制）

```
用户：为 "input/prd/库存同步功能PRD.docx" 重新生成测试用例（已更新）
AI：1. 检测历史版本
    2. 对比差异，生成新版本号
    3. 重新提取数据
    4. 生成新测试用例
    5. 创建版本目录 versions/v1.1_YYYYMMDD/
    6. 生成 version-report.md 差异报告
    7. output/test-cases/ 指向最新版本
```

## 数据提取

当用户提供 Word 文档时，自动执行：

| 输入 | 输出 | 说明 |
|------|------|------|
| `input/prd/PRD.docx` | `extracted/prd.md` | 完整Markdown文本 |
| `input/prd/PRD.docx` | `extracted/prd.json` | 结构化数据 |
| `input/prd/PRD.docx` | `extracted/api-schema.yaml` | API定义（如有） |
| `input/prd/PRD.docx` | `extracted/images/` | 提取的图片 |

## 版本控制

### 版本检测
- 对比 input/ 文件与上次版本的哈希值
- 检测到变更 → 自动创建新版本

### 版本命名规则
- **重大变更**: 主版本 +1 (v1.0 → v2.0)
- **功能增强**: 次版本 +1 (v1.0 → v1.1)

### 版本报告
每次更新后自动生成 `output/version-report.md`，包含：
- 变更摘要（新增/修改/删除）
- 测试用例影响分析
- 版本间统计对比
- 建议操作

## 示例

完整示例：
```
requirements/REQ-001-订单同步功能/
├── README.md                          # 需求元数据
├── input/
│   └── prd/
│       └── PRD-订单同步-v1.1.docx     # 原始文档
├── extracted/
│   ├── prd.md                         # Markdown版本
│   ├── prd.json                       # 结构化数据
│   ├── api-schema.yaml                # API定义
│   └── images/
│       ├── fig-1-流程图.png
│       └── fig-2-状态机.png
└── output/
    ├── test-cases/                    # 始终指向最新版本
    │   ├── test-cases.md
    │   └── test-cases.json
    ├── images/                        # 符号链接
    ├── version-report.md              # 差异报告
    └── versions/                      # 版本历史
        ├── v1.0_20240410/
        │   ├── test-cases/
        │   ├── extracted/
        │   └── version-meta.yaml
        └── v1.1_20240415/
            ├── test-cases/
            ├── extracted/
            └── version-meta.yaml
```
