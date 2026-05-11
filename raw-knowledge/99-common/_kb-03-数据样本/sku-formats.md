---
sample_type: 数据样本
data_category: SKU编码
platform: UpSeller, Mercado, Shopee, Amazon
extracted_at: 2025-04-14
sample_count: 20
status: active
tags: [sample, sku]
---

# SKU 编码格式样本

## 格式规范

### 标准 SKU 格式

| 格式类型 | 示例 | 说明 | 适用场景 |
|----------|------|------|----------|
| 标准格式 | SKU-0001-0001 | 系统内部SKU | UpSeller内部管理 |
| 平台格式 | PRD-2024-A001 | 平台产品编码 | Mercado/Shopee等 |
| FBM格式 | FBM-123456 | FBM发货编码 | FBM仓库管理 |
| 变种格式 | SKU-0001-RED-L | 颜色尺寸组合 | 多变种商品 |

### 字段组成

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
    - 平台码: PRD/MCR/SHP等
    - 年份: 4位年份
    - 编码: 字母+数字
```

## 测试数据样本

### 正常 SKU

```yaml
正常系统SKU:
  - "SKU-0001-0001"
  - "SKU-0001-0002"
  - "SKU-0002-0001"
  - "SKU-9999-9999"

正常平台SKU:
  - "PRD-2024-A001"
  - "MCR-2024-B002"
  - "SHP-2024-C003"
  - "AMZ-2024-D004"

正常FBM SKU:
  - "FBM-123456"
  - "FBM-999999"
```

### 边界值 SKU

```yaml
最短SKU:
  - "SKU-0001-1"        # 可能不合法

最长SKU:
  - "SKU-9999-99999999" # 超长
  - "PRD-2024-ABCDEFGH" # 超长

特殊字符边界:
  - "SKU-0001-000A"     # 含字母
  - "PRD-2024-0001"     # 数字编码
```

### 异常 SKU

```yaml
非法格式:
  - ""                   # 空字符串
  - "SKU"                # 缺少编号
  - "SKU-0001"           # 缺少流水号
  - "ABC-0001-0001"      # 错误前缀
  - "SKU-01-01"          # 长度不足

特殊字符:
  - "SKU 0001 0001"      # 含空格
  - "SKU#0001#0001"      # 含特殊符号
  - "SKU-0001-0001\n"    # 含换行
  - "SKU-0001-\u0000"    # 含空字符

SQL注入风险:
  - "SKU-0001-0001' OR '1'='1"
  - "SKU-0001-0001'; DROP TABLE t_product;--"
```

## 使用场景

### 生成测试数据

```yaml
场景1: 正常商品创建
input: 使用 "SKU-0001-{random 4 digit}"
output: SKU-0001-1234, SKU-0001-5678

场景2: 边界值测试
input: 使用边界值样本
output: 测试系统对边界值的处理

场景3: 异常数据测试
input: 使用异常样本
output: 验证系统拦截非法SKU
```

---

**提取来源**: REQ-001, REQ-002, REQ-003
**提取时间**: 2025-04-14
**版本**: v1.0



## 关联引用

暂无关联引用
