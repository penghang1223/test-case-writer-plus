## 一、实现目标

本手册旨在指导研发人员使用 Amazon Q 快速生成 API 接口文档，保证文档内容的完整性、准确性和规范性，便于团队开发和接口维护。

目标包括：

- 自动生成接口说明、请求参数、返回值说明和示例
- 标注接口关键逻辑、异常处理和注意事项
- 输出中文文档，可直接用于内部或外部接口说明
- 提示词可直接复制使用
- 生成后的json可以直接进行导入，提高效率
---

## 二、系统环境

- IDE版本：2024.3.4
- Amazon Q插件版本：3.89.243
- Yapi版本：v1.8.0
- 生成方式：针对具体 API 类或方法生成接口文档
---

## 三、操作流程

### 场景：研发本地生成 API 接口文档

#### 1. AWS账号激活级安装 Amazon Q 插件

参考AWS账号激活流程以及VSCode和IDEA安装激活流程

在 JetBrains IDE 中安装 Amazon Q 插件。

![SdivdzniUo3Z.png](images/SdivdzniUo3Z.png)

---

#### 2. 打开 Amazon Q 工具栏

点击 IDE 右侧的 Amazon Q 工具栏。

![D0mTdNzG5oOU.png](images/D0mTdNzG5oOU.png)

---

#### 3. 输入生成 API 文档提示词并执行

在对话框内通过 @ 符号选择对应的类，方法或者是已经在当前类的时候，并手动点击右下角 Run 按钮。

提示词（可直接复制使用）：

截图示例：

---

#### 4. 生成 API 接口文档

截图示例：

生成对应格式的json数据，导入到yapi即可

![ErkBd2iMZojj.png](images/ErkBd2iMZojj.png)

api接口文档全部导入完成

![LzOCdHhpXo0C.png](images/LzOCdHhpXo0C.png)

对应接口文档的请求参数和响应参数

![OWW0dniUEohC.png](images/OWW0dniUEohC.png)

---

## 四、附

Amazon Q使用注意事项
AWS账号激活流程以及VSCode和IDEA安装激活流程

## Amazon Q 开发者版用户指南

## 五、FAQ（维护常见问题）

