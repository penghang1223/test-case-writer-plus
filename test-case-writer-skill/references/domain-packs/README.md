# 领域扩展包（Domain Packs）

## 概述

本目录包含 **可选的领域专用测试指南**，用于特定行业/业务场景的测试用例生成。

## 重要说明

- **默认不加载**：领域扩展包不会被执行引擎默认加载
- **按需启用**：仅当被测系统属于该领域时，才应手动引用
- **非核心路径**：这些扩展是对核心测试模式的补充，不是必需组件

## 如何使用

1. 在 `references/system/pattern-registry.md` 中添加关键词映射
2. 当检测到对应领域关键词时，路由到相应的扩展包文件
3. 扩展包中的测试指南将作为额外知识来源参与用例生成

示例（在 pattern-registry.md 中添加）：

```yaml
# 电商领域（可选）
domain: ecommerce
trigger_keywords: ["商品", "SKU", "[占位]同步", "电商", "店铺"]
load_files:
  - "references/domain-packs/ecommerce/product-sync-testing.md"
  - "references/domain-packs/ecommerce/reconciliation-testing.md"
```

## 当前可用的扩展包

| 扩展包 | 目录 | 适用场景 |
|--------|------|---------|
| 电商领域 | `ecommerce/` | 电商 SaaS、商品同步、[占位]管理、对账等 |

## 如何添加新的扩展包

1. 在 `domain-packs/` 下创建新目录（如 `healthcare/`、`logistics/`）
2. 将领域相关的测试指南文件放入该目录
3. 在 `pattern-registry.md` 中注册关键词映射
4. 更新本 README 的"当前可用的扩展包"列表

## 目录结构约定

```
domain-packs/
├── README.md                    # 本文件
├── ecommerce/                   # 电商领域
│   ├── product-sync-testing.md  # 商品同步测试指南
│   └── reconciliation-testing.md # 对账测试指南
└── <new-domain>/                # 新增领域目录
    └── ...                      # 领域测试文件
```
