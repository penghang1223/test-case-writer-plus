## 一、实现目标

本手册旨在指导研发人员和代码审查人员使用 Amazon Q 进行高效、全面的代码审查，确保在不同工作场景下（研发本地、Git 平台）均能覆盖所有改动点，并输出带有风险等级和优化建议的审查报告。

---

## 二、系统环境

- IDE 版本：2024.3.4
- Amazon Q 插件版本：3.89.243
- 主干分支：release/0.0.x
- 示例分支：feature/wip-amazonQTest-kph
- 代码改动范围：示例中覆盖 6 个文件，涉及 104 处改动（含业务代码与测试代码）
---

## 三、操作流程

### 场景 1：研发本地审查（基于 IDE + git diff）

#### 1. AWS账号激活级安装 Amazon Q 插件

参考AWS账号激活流程以及VSCode和IDEA安装激活流程

在 JetBrains 系列 IDE 中安装 Amazon Q 插件。

![ZQGEd75Mgo2X.png](images/ZQGEd75Mgo2X.png)

---

#### 2. 打开 Amazon Q 工具栏

在 IDE 右侧点击 Amazon Q 工具栏。

![FtD8dXI6HozT.png](images/FtD8dXI6HozT.png)

---

#### 3. 输入代码审查提示词并执行

在对话框中输入以下 CR 提示词，并手动点击右下角 Run 按钮（注意：部分版本无需点击，会自动执行）：

截图示例：

![SN6rd9RCKoIF.png](images/SN6rd9RCKoIF.png)

---

#### 4. 根据 CR 结果进行修改

- Amazon Q 会展示每个文件的问题列表及优化建议
- 根据风险等级执行对应修改：
- 高风险：立即修复（安全/严重功能问题）
- 中风险：优先优化（性能/稳定性）
- 低风险：按规范调整（风格/可读性）
截图示例：

![TJ3cdNse8o5e.png](images/TJ3cdNse8o5e.png)

![Ef7CdMIafolH.png](images/Ef7CdMIafolH.png)

![XFKKdt48noRf.png](images/XFKKdt48noRf.png)

![UGTldUAUSomh.png](images/UGTldUAUSomh.png)

![OLn7deULgoTn.png](images/OLn7deULgoTn.png)

![JngzdqsLcotG.png](images/JngzdqsLcotG.png)

---

#### 5. 总结

- 使用命令：
覆盖所有改动点与文件，实现全面审查

- 
- 相比 /review 针对单文件或项目的模式，此方式更贴近实际工作场景
- 输出包含风险等级和可执行的优化建议，可作为后续修改与测试依据
---

### 场景 2：Git 平台审查

#### 1. 发起一个代码合并请求，审核人改为AIOps

![NEMQdSdHmorj.png](images/NEMQdSdHmorj.png)

#### 2. 等待几分钟后，出现审查结果

![GLu2d1NWuo9h.png](images/GLu2d1NWuo9h.png)

---

#### 3. 总结

- 直接在代码合并请求页面将审核人改成AIOps，直接生成代码审核建议
## 四、附

Amazon Q使用注意事项
AWS账号激活流程以及VSCode和IDEA安装激活流程
Amazon Q 开发者版用户指南

---

## 五、FAQ（维护常见问题）

1. Q：为什么建议使用 ... 而不是 ..？
A：... 会比较两个分支的合并基点到目标分支之间的全部差异，保证覆盖所有改动点；.. 只比较某个提交区间，可能漏掉改动。
1. Q：研发本地审查与 Git 平台审查有何区别？
A：本地审查灵活、可随时执行，适合快速反馈；平台审查更适合团队协作与审查记录沉淀。
1. Q：未提交到分支的代码能否进行审查？
A：不能。
