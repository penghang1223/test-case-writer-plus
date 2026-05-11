## 一、实现目标

本手册旨在指导研发人员使用 Amazon Q 对类或方法快速生成中文注释，保证注释的规范性、可读性和完整性，便于代码维护和团队协作。

目标包括：

- 快速生成符合语言规范的注释
- 标注功能用途、关键逻辑、参数/返回值及注意事项
- 输出清晰、简洁、中文注释
- 提示词可直接复制使用，提高效率
---

## 二、系统环境

- IDE版本：2024.3.4
- Amazon Q插件版本：3.89.243
- 生成注释方式：针对具体类或方法生成注释
---

## 三、操作流程

### 场景：研发本地生成注释

#### 1. AWS账号激活级安装 Amazon Q 插件

参考AWS账号激活流程以及VSCode和IDEA安装激活流程

在 JetBrains IDE 中安装 Amazon Q 插件。

![RYNzdpHGHoHb.png](images/RYNzdpHGHoHb.png)

---

#### 2. 打开 Amazon Q 工具栏

点击 IDE 右侧的 Amazon Q 工具栏。

![Alq6dlQ5moN3.png](images/Alq6dlQ5moN3.png)

---

#### 3. 输入代码生成注释提示词并执行

在对话框内通过 @ 符号选择对应的类，方法或者是已经在当前类的时候，并手动点击右下角 Run 按钮。

提示词（可直接复制使用）：

截图示例：

![EZIVdYLM4o2a.png](images/EZIVdYLM4o2a.png)

---

#### 4. 生成注释

截图示例：

![SmUYdrk1qo0l.png](images/SmUYdrk1qo0l.png)

![Z8Zbdq3O2olv.png](images/Z8Zbdq3O2olv.png)

![MeZNd0XMXoUo.png](images/MeZNd0XMXoUo.png)

![CXf4dT3T5oaZ.png](images/CXf4dT3T5oaZ.png)

---

## 四、附

Amazon Q使用注意事项
AWS账号激活流程以及VSCode和IDEA安装激活流程

## Amazon Q 开发者版用户指南

## 五、FAQ（维护常见问题）

1. Q：提示词可以直接复制使用吗？
A： 可以，本手册提供的提示词可直接复制到对话框使用，保证生成注释的规范性。
