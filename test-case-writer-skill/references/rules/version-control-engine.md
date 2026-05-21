# 版本控制引擎规则

## 版本号规范

### 格式定义

```
{YYYY-MM-DD-N}
```

| 部分 | 含义 | 示例 |
|------|------|------|
| YYYY | 4位年份 | 2025 |
| MM | 2位月份 | 04, 12 |
| DD | 2位日期 | 01, 15 |
| N | 当日序号 | 1, 2, 3 |

### 示例

```
2025-04-10-1   # 2025年4月10日第1次生成
2025-04-10-2   # 2025年4月10日第2次生成
2025-04-13-1   # 2025年4月13日第1次生成
2025-04-14-1   # 2025年4月14日第1次生成
```

### 与旧版本对比

| 维度 | 旧方案 (v1.0_20250410) | 新方案 (2025-04-10-1) |
|------|----------------------|----------------------|
| 时间识别 | 需要解析 | 一眼看出 |
| 同日多次 | 无法区分 | 清晰区分 (-1, -2, -3) |
| 排序 | 混乱 | 自然时间顺序 |
| 维护成本 | 需决定 major/minor | 自动生成 |

---

## 目录结构

### 完整结构

```
output/
├── current/                          # 【当前版本】固定目录名
│   ├── test-cases/                   # 测试用例（不含版本号）
│   │   ├── 需求名称-xmind.md        # 简洁文件名
│   │   ├── 需求名称-excel.xlsx
│   │   └── README.md                # 当前版本说明
│   └── images/                       # 图片符号链接
│       └── ...
│
├── versions/                         # 【历史版本】
│   ├── 2025-04-10-1/                 # 第1个版本
│   │   ├── test-cases/
│   │   ├── extracted/                # 该版本的源数据快照
│   │   └── version-meta.yaml         # 版本元数据
│   ├── 2025-04-10-2/                 # 第2个版本（同日）
│   └── 2025-04-13-1/                 # 第3个版本
│
├── version-history.md                # 【版本历史总览】
└── version-latest.md                 # 【最新对比】上次 vs 本次
```

### current/ 目录说明

**定位**：始终指向最新版本，方便快速查看

**特点**：
- 文件名不含版本号，简化使用
- 每次生成新版本时，旧版本自动移入 versions/
- 可作为工作区直接打开

### versions/ 目录说明

**定位**：历史版本归档

**特点**：
- 按版本号命名子目录
- 每个版本包含完整的源数据和输出
- 可回溯任意历史版本

---

## 版本生成流程

### 流程图

```
开始
  ↓
1. 检测 versions/ 目录
   ↓
2. 确定当日序号 N
   - 查找 versions/ 下今天的版本
   - N = 最大序号 + 1
   ↓
3. 新版本号 = YYYY-MM-DD-N
   ↓
4. current/ 是否存在？
   ├─ 是（再次生成）→ 将 current/ 整体移入 versions/{旧版本号}/
   └─ 否（首次生成）→ 跳过，直接创建 current/
   ↓
5. 创建新的 current/
   - current/test-cases/
   - current/images/
   ↓
6. 生成测试用例到 current/
   ↓
7. 更新 version-history.md
   - 首次生成：仅记录 current/，不写 versions/
   - 再次生成：versions/ 中已有旧版本，自动追加记录
   ↓
结束
```

### 步骤详解

#### 步骤 1-2: 确定版本号

```python
# 伪代码
def generate_version_id():
    today = datetime.now().strftime("%Y-%m-%d")
    existing = list_versions_for_date(today)
    
    if not existing:
        return f"{today}-1"
    else:
        max_seq = max([int(v.split("-")[-1]) for v in existing])
        return f"{today}-{max_seq + 1}"
```

**示例**：
```
versions/2025-04-10-1/ 存在 → 新版本 = 2025-04-10-2
versions/2025-04-10-1/ 和 2025-04-10-2/ 存在 → 新版本 = 2025-04-10-3
versions/ 下无 2025-04-10-* → 新版本 = 2025-04-10-1
```

#### 步骤 3-5: 移动旧版本

```bash
# 旧方案：直接覆盖 test-cases/
# 问题：丢失历史版本

# 新方案：先归档，再创建
if [ -d "current/" ]; then
    # 读取 current/README.md 获取旧版本号
    old_version=$(grep "版本:" current/test-cases/README.md | awk '{print $2}')
    
    # 移动到 versions/
    mv current/ "versions/${old_version}/"
fi

# 创建新的 current/
mkdir -p current/test-cases
mkdir -p current/images
```

#### 步骤 6-7: 生成并更新历史

```bash
# 生成测试用例到 current/
generate_test_cases --output=current/test-cases/

# 注意：不再无条件复制到 versions/
# 首次生成：只有 current/，无 versions/ 副本
# 再次生成时：旧 current/ 已在步骤4移入 versions/，新内容在 current/
```

#### 步骤 8: 更新版本历史

更新 `version-history.md`：
```markdown
# 版本历史

| 版本 | 日期 | 用例数 | 变更说明 | 状态 |
|------|------|--------|----------|------|
| 2025-04-13-1 | 2025-04-13 | 45 | 新增性能测试用例 | 历史 |
| 2025-04-10-2 | 2025-04-10 | 42 | 补充边界值测试 | 历史 |
| 2025-04-10-1 | 2025-04-10 | 38 | 初始版本 | 历史 |
```

更新 `version-latest.md`（本次 vs 上次）：
```markdown
# 版本对比：2025-04-13-1 vs 2025-04-10-2

## 统计

| 指标 | 上次 (2025-04-10-2) | 本次 (2025-04-13-1) | 变化 |
|------|-------------------|-------------------|------|
| 总用例 | 42 | 45 | +3 |
| P0 | 15 | 16 | +1 |
| P1 | 18 | 19 | +1 |
| P2 | 9 | 10 | +1 |

## 新增用例

1. TC-XXX-045: 性能测试-并发创建订单
2. TC-XXX-046: 边界值-最大库存数量
3. TC-XXX-047: 异常测试-网络超时

## 修改用例

无

## 删除用例

无
```

---

## 文件命名规范

### current/ 目录（最新版本）

**规则**：文件名**不含版本号**，简洁易用

```
{需求名}-{格式标识}.{扩展名}
```

**正确示例**：
```
current/test-cases/
├── 订单支持更改商品配对信息-xmind.md
├── 订单支持更改商品配对信息-excel.xlsx
├── 订单支持更改商品配对信息-json.json
└── README.md
```

**README.md 模板**：
```markdown
# 订单支持更改商品配对信息 - 测试用例

## 当前版本 (2025-04-13-1)

- **生成时间**: 2025-04-13 14:30
- **执行引擎**: 15步流程
- **执行模式**: 深度模式
- **总用例数**: 45个

### 统计信息

| 指标 | 数值 | 占比 |
|------|------|------|
| P0用例 | 16 | 36% |
| P1用例 | 19 | 42% |
| P2用例 | 10 | 22% |

### 输出文件

- **XMind格式**: [订单支持更改商品配对信息-xmind.md](订单支持更改商品配对信息-xmind.md)
- **Excel格式**: [订单支持更改商品配对信息-excel.xlsx](订单支持更改商品配对信息-excel.xlsx)

---

## 快速导航

- [版本历史总览](../version-history.md)
- [最新版本对比](../version-latest.md)
- [历史版本归档](../versions/)
```

### versions/ 目录（历史版本）

**规则**：保留版本号，完整归档

```
versions/2025-04-10-1/
├── test-cases/
│   ├── 订单支持更改商品配对信息-xmind.md
│   └── README.md
├── extracted/                    # 源数据快照
│   ├── prd.md
│   ├── prd.json
│   └── images/
└── version-meta.yaml             # 元数据
```

**version-meta.yaml 模板**：
```yaml
version: "2025-04-10-1"
date: "2025-04-10"
time: "15:30:00"
source_prd: "订单功能PRD.docx"
source_tech_design: "接口设计.docx"
total_cases: 38
priority_distribution:
  P0: 14
  P1: 16
  P2: 8
mode: "深度模式"
engine_version: "15步流程 v2.1"
```

---

## 使用场景

### 场景 1：查看最新版本

```bash
# 直接查看 current/ 目录
cat requirements/REQ-001/output/current/test-cases/README.md
cat requirements/REQ-001/output/current/test-cases/订单功能-xmind.md
```

### 场景 2：查看历史版本

```bash
# 查看版本历史总览
cat requirements/REQ-001/output/version-history.md

# 查看具体版本
ls requirements/REQ-001/output/versions/2025-04-10-1/
cat requirements/REQ-001/output/versions/2025-04-10-1/test-cases/订单功能-xmind.md
```

### 场景 3：对比版本差异

```bash
# 查看最新对比
cat requirements/REQ-001/output/version-latest.md

# 手动对比两个版本
diff versions/2025-04-10-1/test-cases/订单功能-xmind.md \
     versions/2025-04-10-2/test-cases/订单功能-xmind.md
```

### 场景 4：回滚到历史版本

```bash
# 将历史版本恢复为 current
cp -r versions/2025-04-10-1/ current/

# 或者创建新版本基于历史版本
# （提取历史版本的 extracted/，重新生成）
```

---

## Git 集成建议

### .gitignore 配置

```
# 历史版本不提交（生成代价低）
requirements/*/output/versions/

# 但保留 version-history.md 和 version-latest.md
!requirements/*/output/version-history.md
!requirements/*/output/version-latest.md
```

### 提交建议

```bash
# 提交当前版本
git add requirements/REQ-001/output/current/test-cases/
git add requirements/REQ-001/output/version-history.md
git commit -m "测试用例: 订单功能 v2025-04-13-1，新增3个性能测试用例"
```

---

## 迁移指南（从旧方案）

### 旧结构

```
output/
├── test-cases/
│   ├── 需求-v3.1-xmind.md
│   ├── 需求-v3.0-xmind.md
│   └── README.md
├── versions/
│   ├── v1.0_20250410/
│   └── v2.0_20250410/
└── version-report.md
```

### 迁移步骤

```bash
# 1. 创建新结构
mkdir -p output/test-cases
mkdir -p output/versions

# 2. 将最新版本保留在 test-cases/
# mv output/current/test-cases/需求-v3.1-xmind.md output/current/test-cases/需求-xmind.md

# 3. 将旧版本移入 versions/（重命名）
mv output/versions/v1.0_20250410 output/versions/2025-04-10-1
mv output/versions/v2.0_20250410 output/versions/2025-04-10-2

# 4. 更新 README.md（移除版本号）
# 5. 创建 version-history.md
# 6. 删除旧的 version-report.md
```

---

## 常见问题

### Q1: 同一天多次生成，版本号如何分配？

**A**: 自动递增序号
```
第1次生成 → 2025-04-10-1
第2次生成 → 2025-04-10-2
第3次生成 → 2025-04-10-3
```

### Q2: test-cases/ 和 versions/ 的关系？

**A**: current/test-cases/ 始终是最新版本，versions/ 只包含历史版本（再次生成时旧版本自动归档，首次生成不创建冗余副本）

### Q3: 如何知道哪个版本是最新的？

**A**: 
1. 直接看 test-cases/ 目录
2. 查看 version-history.md 的最后一行
3. 查看 versions/ 目录，按名称排序最后一个

### Q4: 文件名中要不要保留版本号？

**A**: 
- current/ 中**不要**，保持简洁
- versions/ 中保留目录名即可，文件名仍保持简洁

### Q5: 跨天生成，如何比较昨天和今天的版本？

**A**: 查看 version-latest.md，它始终对比本次 vs 上次（不管是否跨天）
