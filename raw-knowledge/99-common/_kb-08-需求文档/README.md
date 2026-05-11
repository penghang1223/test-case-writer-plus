# 需求文档

存放各需求的 PRD、需求规格说明书、产品需求文档。

## 目录结构

```
08-需求文档/
└── UpSeller/
    ├── REQ-001-订单同步.md
    ├── REQ-002-VIP套餐.md
    └── ...
```

## 命名规范

```
REQ-{编号}-{需求名称}.md
```

## 文件格式

使用 Obsidian YAML frontmatter：

```yaml
---
doc_type: 需求文档
platform: UpSeller
req_id: REQ-001
status: 已上线 / 开发中 / 已废弃
priority: P0 / P1 / P2
product_owner: xxx
created_at: 2026-01-15
updated_at: 2026-04-20
tags: [需求, upseller]
---
```
