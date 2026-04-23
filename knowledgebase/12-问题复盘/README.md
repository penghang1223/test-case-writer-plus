# 问题复盘

存放线上问题、故障复盘、Bug根因分析、事故报告等。

## 目录结构

```
12-问题复盘/
└── UpSeller/
    ├── 2026-04-超卖事故复盘.md
    ├── 2026-03-同步失败分析.md
    └── ...
```

## 命名规范

```
{YYYY-MM}-{问题简述}.md
```

## 文件格式

```yaml
---
doc_type: 问题复盘
platform: UpSeller
incident_date: 2026-04-15
severity: P0 / P1 / P2
status: 已闭环 / 跟进中
related_req: REQ-001
related_entities: [Order, Inventory]
tags: [问题复盘, upseller]
---
```
