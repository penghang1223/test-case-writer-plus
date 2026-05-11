## 一、实现目标

本手册旨在指导研发人员使用 Amazon Q 对 SQL 语句进行分析、优化和慢查询诊断，确保在研发本地能覆盖所有改动的 SQL 语句，并输出带有性能分析、慢查询风险和优化建议的审查报告。

目标包括：

- 快速理解 SQL 的语义与执行逻辑
- 分析执行计划，找出性能瓶颈
- 提供优化建议（索引、语法改写、分区等）
- 帮助排查慢查询，输出诊断结论与优化方案
- 提示词可直接复制使用，提高研发效率
---

## 二、系统环境

- IDE 版本：2024.3.4
- Amazon Q 插件版本：3.89.243
- 主干分支：release/0.0.x
- 示例分支：feature/wip-mercadoInventoryOpt-kph
- 改动范围：覆盖所有改动的 mapper 文件，涉及 SQL 语句变更
---

## 三、操作流程

### 场景 1：研发本地 SQL 审查（基于 IDE + git diff）

#### 1. AWS 账号激活及安装 Amazon Q 插件

参考 AWS账号激活流程以及VSCode和IDEA安装激活流程

在 JetBrains IDE 中安装 Amazon Q 插件。

![Dtbtdd3nFoTL.png](images/Dtbtdd3nFoTL.png)

---

#### 2. 打开 Amazon Q 工具栏

在 IDE 右侧点击 Amazon Q 工具栏。

![TKWhdJPqLo1n.png](images/TKWhdJPqLo1n.png)

---

#### 3. 输入 SQL 分析提示词并执行

在对话框中输入以下 SQL 审查提示词，并手动点击右下角 Run 按钮：

1. 提供表结构进行详细 SQL 分析
在 Amazon Q 提示后，提供建表语句，等待分析工具生成优化建议。

![SpaBdyQM3obV.png](images/SpaBdyQM3obV.png)

1. 查看 SQL 分析结果
Amazon Q 会展示每条 SQL 的功能说明、性能分析、慢查询风险及优化建议，并生成优化后的 SQL 示例（如有）。

![X0obdZop0oz2.png](images/X0obdZop0oz2.png)

![JDXsdB9BJons.png](images/JDXsdB9BJons.png)

场景 2：Git 平台 SQL 审查

由于无法设置提示词，暂时无法进行sql 分析

## 四、附

Amazon Q使用注意事项
AWS账号激活流程以及VSCode和IDEA安装激活流程
Amazon Q 开发者版用户指南

## 五、FAQ（维护常见问题）

1. Q：如果没有 mapper 文件改动怎么办？
A：Amazon Q 会提示用户无需执行 SQL 分析。
1. Q：SQL 优化建议可以直接上线吗？
A：建议先在测试环境验证执行结果与性能，再上线生产。
1. Q：是否支持Git 平台审查？
A：暂不支持
