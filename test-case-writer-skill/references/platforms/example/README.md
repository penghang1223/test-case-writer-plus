# 平台扩展示例

本文档展示如何为被测系统添加平台特定规则。

## 目录结构

```
test-case-writer-skill/references/platforms/<your-platform>/
├── platform-rules.md      # 业务规则和不变性
├── business-scenarios.md  # 平台业务场景
└── ...                    # 其他规则文件
```

## 示例：业务管理 SaaS 平台

### platform-rules.md

```markdown
# 业务管理 SaaS 平台规则

## 不变性

1. **租户隔离**：租户A的数据不可被租户B访问
2. **实体幂等**：同一业务实体标识不可重复创建
3. **数量非负**：任何操作后计数型字段不得为负（如配额、余额、[占位]等）
4. **金额一致性**：操作金额必须与业务单据金额一致
5. **状态单向流转**：业务实体状态不可逆向回退
```

### business-scenarios.md

```markdown
# 业务管理 SaaS 平台业务场景

## 场景 1：新用户注册

触发条件：用户首次访问系统
前置条件：无
```

## 注册到 Pattern Registry

在 `references/system/pattern-registry.md` 中添加关键词映射，使系统在检测到平台关键词时自动加载对应规则。
