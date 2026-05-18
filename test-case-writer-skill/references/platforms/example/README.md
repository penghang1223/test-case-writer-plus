# 平台扩展示例

本文档展示如何为被测系统添加平台特定规则。

## 目录结构

```
test-case-writer-skill/references/platforms/<your-platform>/
├── platform-rules.md      # 业务规则和不变性
├── business-scenarios.md  # 平台业务场景
└── ...                    # 其他规则文件
```

## 示例：电商 SaaS 平台

### platform-rules.md

```markdown
# 电商 SaaS 平台规则

## 不变性

1. **租户隔离**：租户A的数据不可被租户B访问
2. **订单幂等**：同一订单号不可重复创建
3. **库存非负**：任何操作后库存数不得为负
```

### business-scenarios.md

```markdown
# 电商 SaaS 平台业务场景

## 场景 1：新用户注册

触发条件：用户首次访问系统
前置条件：无
```

## 注册到 Pattern Registry

在 `references/system/pattern-registry.md` 中添加关键词映射，使系统在检测到平台关键词时自动加载对应规则。
