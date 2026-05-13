# LLM Wiki 架构文档

## 一句话总结

**raw-knowledge（人放原始资料） → Claude 自动蒸馏 → knowledge/（结构化 Wiki）→ Obsidian（可视化查看）→ 用例生成（消费知识）**

## 架构图

```
┌──────────────────────────────────────────────────────────────┐
│                    LLM Wiki 知识管理架构                        │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────┐    Claude 蒸馏    ┌──────────────────────┐  │
│  │ raw-knowledge/ │ ────────────> │   knowledge/ (Wiki)  │  │
│  │ (原始资料层)  │                 │   (结构化知识层)      │  │
│  │              │                 │                      │  │
│  │ 01-product/  │                 │ MOC.md (入口导航)    │  │
│  │ 02-order/    │                 │ _index.yaml (Claude) │  │
│  │ 03-procure/  │                 │ product.md           │  │
│  │ 04-inventory/│                 │ order.md             │  │
│  │ 05-customer/ │                 │ inventory.md         │  │
│  │ 06-data/     │                 │ procurement.md       │  │
│  │ 07-finance/  │                 │ finance.md           │  │
│  │ 99-common/   │                 │ promotion.md         │  │
│  └─────────────┘                 │ customer-service.md  │  │
│                                   │ data.md              │  │
│                                   │ common.md            │  │
│                                   │ state-machines/      │  │
│                                   │ .obsidian/ (配置)    │  │
│                                   └──────────┬───────────┘  │
│                                              │              │
│                    ┌─────────────────────────┼─────────┐    │
│                    │          消费者           │         │    │
│                    │                           │         │    │
│              ┌─────┴─────┐              ┌─────┴─────┐    │    │
│              │ Obsidian   │              │ Claude    │    │    │
│              │ (人看)    │              │ (AI消费)  │    │    │
│              │           │              │           │    │    │
│              │ Graph     │              │ Step -1   │    │    │
│              │ Backlinks │              │ 关键词匹配 │    │    │
│              │ MOC.md    │              │ 加载知识   │    │    │
│              │           │              │           │    │    │
│              └───────────┘              └─────┬─────┘    │    │
│                                               │          │    │
│                                        ┌──────┴──────┐   │    │
│                                        │ 测试用例生成  │   │    │
│                                        │ requirements │   │    │
│                                        │ /REQ-XXX/    │   │    │
│                                        └─────────────┘   │    │
│                                                          │    │
└──────────────────────────────────────────────────────────┘
```

## 1. 数据流（5步闭环）

### 步骤 1：人放原始资料
```
用户将 PRD、技术方案、会议记录等原始文件放入 raw-knowledge/{module}/
```

### 步骤 2：Claude 自动蒸馏
```
Claude 读取 raw-knowledge/ 中的原始文件，蒸馏成结构化 Wiki：
- 提取实体定义（字段、类型、业务规则）
- 提取状态机（状态列表、转换矩阵）
- 提取 API 列表（路径、方法、参数）
- 提取缺陷记录（编号、根因、严重度）
- 提取业务规则（规则ID、描述、测试要点）
```

### 步骤 3：Obsidian 可视化
```
用 Obsidian 打开 knowledge/ 目录：
- MOC.md 作为入口导航页
- [[wiki-link]] 双向链接自动连接相关文件
- Graph View 展示模块间关系图谱
- Tag 分类：knowledge/order, knowledge/inventory 等
```

### 步骤 4：用例生成消费
```
生成测试用例时，Claude 通过 Step -1 加载知识：
1. 读取 _index.yaml 关键词索引
2. 根据 PRD 关键词匹配对应模块
3. 加载 knowledge/{module}.md
4. 加载 knowledge/state-machines/{entity}-states.md
5. 将知识注入用例生成上下文
```

### 步骤 5：知识反哺
```
用例生成中发现的新缺陷/新规则 → 回写到 knowledge/{module}.md
形成闭环：原始资料 → 蒸馏 → 消费 → 反哺 → 再蒸馏
```

## 2. 文件职责矩阵

| 文件/目录 | 谁写 | 谁读 | 作用 |
|-----------|------|------|------|
| `raw-knowledge/` | 人 | Claude | 原始资料存放 |
| `knowledge/MOC.md` | Claude | 人(Obsidian) | 知识图谱入口 |
| `knowledge/_index.yaml` | Claude | Claude | 关键词路由表 |
| `knowledge/{module}.md` | Claude | Claude+人 | 结构化模块知识 |
| `knowledge/state-machines/` | Claude | Claude+人 | 实体状态机 |
| `knowledge/.obsidian/` | Claude | Obsidian | Obsidian 配置 |

## 3. Obsidian 配置说明

### 已配置的核心插件
- **Graph View**: 按 tag 分组着色，直观展示模块关系
- **Backlinks**: 自动显示哪些文件引用了当前文件
- **Properties**: 显示 YAML frontmatter 元数据
- **Outline**: 大纲导航
- **Tags**: 标签面板，支持按模块筛选

### 颜色分组（Graph View）
| 颜色 | 标签 | 模块 |
|------|------|------|
| 🔴 红色 | `knowledge/order` | 订单 |
| 🔵 蓝色 | `knowledge/inventory` | 库存 |
| 🔷 深蓝 | `knowledge/product` | 产品 |
| 🟡 黄色 | `knowledge/procurement` | 采购 |
| 🟢 绿色 | `knowledge/finance` | 财务 |
| 🟣 紫色 | `knowledge/promotion` | 促销 |

### 双向链接语法
- `[[order]]` — 链接到订单知识文件
- `[[order#业务规则]]` — 链接到订单知识的"业务规则"章节
- `[[state-machines/order-states\|订单状态机]]` — 带别名的链接

## 4. Frontmatter 规范

每个 knowledge 文件都有 YAML frontmatter：

```yaml
---
module: order                          # 模块标识
updated_at: 2026-05-11                 # 最后更新日期
version: 1.2                           # 知识版本号
tags:                                  # Obsidian 标签
  - knowledge/order
  - module/erp
aliases:                               # Obsidian 别名
  - 订单模块
  - Order
---
```

## 5. 使用方式

### 人工查看
1. 用 Obsidian 打开 `knowledge/` 目录
2. 打开 `MOC.md` 作为入口
3. 点击任意 `[[wiki-link]]` 跳转到对应知识
4. 打开 Graph View 查看模块关系

### Claude 消费
1. Claude 通过 `_index.yaml` 关键词匹配
2. 加载 `knowledge/{module}.md` 到上下文
3. 加载对应的 `state-machines/` 文件
4. 将知识注入用例生成

### 知识更新
1. 用户把新的 PRD/技术文档放入 `raw-knowledge/{module}/`
2. 触发 Claude 蒸馏，更新 `knowledge/{module}.md`
3. Obsidian 自动热重载，人立即可见更新
4. 下次用例生成时使用最新知识

## 6. 核心设计决策

| 决策 | 选择 | 原因 |
|------|------|------|
| 文件格式 | Markdown | Claude 天然可读，Obsidian 原生支持 |
| 链接方式 | Obsidian `[[wiki-link]]` | 双向链接 + Graph View |
| 索引方式 | YAML `_index.yaml` | Claude 快速关键词匹配 |
| 更新者 | Claude | 自动蒸馏，减少人工维护 |
| 查看者 | Obsidian | 可视化图谱，人工导航 |
| 存储位置 | Git 版本控制 | 可追溯历史变更 |
| 蒸馏触发 | 人工命令 + 自动 | 灵活触发时机 |

## 7. 与 test-case-writer 的集成

知识层是用例生成的核心上下文：

```
PRD → Step 0 提取 → Step -1 加载知识 → Step 1-9 生成用例
                              ↑
                    knowledge/{module}.md
                    state-machines/{entity}-states.md
```

用例生成时，知识层提供：
- 实体定义和字段约束（用于边界值测试）
- 状态机和转换矩阵（用于状态流转测试）
- 历史缺陷记录（用于回归测试）
- 业务规则（用于业务逻辑测试）
- API 列表（用于接口测试）

## 8. 最佳实践

1. **知识文件只写结构，不写具体用例** — 用例是消费产物，不是知识
2. **缺陷记录要留根因** — 不是 "fix bug" 而是 "为什么会出现这个 bug"
3. **状态机要穷举** — 所有合法状态和禁止转换都要列出来
4. **业务规则带规则ID** — 如 `[ORDER-EDIT-001]`，方便追溯
5. **保持 knowledge/ 精简** — 过时的知识比没有知识更危险
