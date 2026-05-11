# 业务知识

存放业务逻辑、流程说明、产品规则等非实体类的业务知识。

## 目录结构

```
11-业务知识/
└── UpSeller/
    ├── 流程/
    │   ├── 订单生命周期.md
    │   ├── 采购入库流程.md
    │   └── 退款处理流程.md
    └── 规则/
        ├── 拉美税务规则.md
        ├── VIP套餐权益规则.md
        └── 多平台同步规则.md
```

## 命名规范

```
{业务主题}.md
```

## 文件格式

```yaml
---
doc_type: 业务知识
platform: UpSeller
knowledge_type: 流程 / 规则 / 说明
related_entities: [Order, Inventory]
tags: [业务知识, upseller]
---
```
