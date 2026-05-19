# 知识提取报告

## 本次提取摘要
- **需求**: REQ-030-ABC分析
- **提取时间**: 2026-05-19
- **模式**: 深度模式

## 实体更新

| 实体 | 操作 | 变更内容 |
|------|------|----------|
| Product | 已有 | 补充ABC分类相关字段：validMetric, singleSkuRatio, cumulativeRatio, abcCategory |
| Variation | 已有 | 补充ABC分类相关字段，关联product |
| Statistics | 新增 | ABC分析统计数据实体 |

## API 模式更新

| 模块 | 新增接口 | 模式识别 |
|------|----------|----------|
| 数据统计 | /statistics/product-abc-summary | 汇总类接口 |
| 数据统计 | /statistics/product-abc-page | 分页类接口(含累计计算) |
| 数据统计 | /statistics/product-abc-export | 导出类接口(流式) |
| 数据统计 | /statistics/variation-abc-summary | 汇总类接口 |
| 数据统计 | /statistics/variation-abc-page | 分页类接口(含累计计算) |
| 数据统计 | /statistics/variation-abc-export | 导出类接口(流式) |
| 灰度控制 | /api/statistics/grayscale/abc-analysis | 灰度开关查询 |

## 新增业务规则

```yaml
rule_id: DATA-ABC-001
name: ABC分类规则
description: |
  按指标值(销售额/销量)降序排列，逐行累计占比
  累计占比<=80%: A类
  累计占比>80%且<=95%: B类
  累计占比>95%: C类
  跨区间产品划入上一级

rule_id: DATA-ABC-002
name: 导出限制
description: 单次导出不超过20000条，使用流式处理

rule_id: DATA-ABC-003
name: 日期范围限制
description: 统计周期最大支持90天

rule_id: DATA-ABC-004
name: 大数据量自适应策略
description: |
  数据量<=10w: 分页分批查询(每页1W)
  数据量>10w: 等频分桶(10桶)+边界局部精准查询
```

## 数据样本更新

| 类型 | 样本 |
|------|------|
| 大数据量puid | 2484(85w产品销量), 13116, 50231, 45614 |
| 中等数据量puid | 19410(2.9w), 141033(5k), 26983(1.5w) |

## 文件变更清单
- 知识报告: requirements/REQ-030-ABC分析/output/knowledge-report.md (新建)
- API Schema: requirements/REQ-030-ABC分析/extracted/api-schema.yaml (新建)
