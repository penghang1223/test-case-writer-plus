# 执行引擎（Execution Engine）

---

## 概览

本文档是测试用例生成引擎的**唯一执行入口**，定义 15 步执行流程（Step 1 ~ Step 15）。

**核心定位**：
- 不是"知识库"，是"运行时系统"
- AI 必须严格按本文件流程执行
- 不允许跳过任何步骤

---

## 执行流程

```
输入 → Step 1:知识上下文 → Step 2:数据提取 → Step 3:需求验证 → Step 4:图片分析闸门
     → Step 5:输入分类 → Step 6:技术方案分析 → Step 7:Pattern路由 → Step 8:风险叠加 → Step 9:扩展生成
     → Step 10:去重规范 → Step 11:优先级判定 → Step 12:覆盖验证 → Step 13:输出格式化
     → Step 14:知识沉淀 → Step 15:自动归档推送 → 输出测试用例集 + 更新知识库
```

| 步骤 | 名称 | 职责 | 关键输出 |
|------|------|------|----------|
| **Step 1** | **知识上下文** | **加载相关Wiki知识** | **knowledge_context, matched_files** |
| Step 2 | 数据提取 | Word→Markdown/JSON/YAML，图片下载 | extracted/prd.json, extracted/images/ |
| **Step 3** | **需求验证** | **确认当前操作需求，防止误操作** | **验证报告** |
| **Step 4** | **图片分析闸门** | **强制AI视觉分析，不分析不继续** | **extracted/images-content.md** |
| Step 5 | 输入分类 | 识别业务对象、API、状态机 | business_objects, features |
| **Step 6** | **技术方案分析** | **分析技术方案文档，提取API/SQL** | **api-schema.yaml** |
| Step 7 | Pattern路由 | 通过registry匹配Pattern | matched_patterns |
| Step 8 | 风险叠加 | 应用Risk Pattern生成异常用例 | risk_test_cases |
| Step 9 | 扩展生成 | 应用API/Business Pattern | expanded_cases |
| Step 10 | 去重规范 | 去重、规范化 | unique_cases |
| Step 11 | 优先级判定 | P0/P1/P2/P3分配 | prioritized_cases |
| Step 12 | 覆盖验证 | 6项强制校验 | coverage_report |
| Step 13 | 输出格式化 | 多格式输出、版本控制 | final_output, version_report |
| **Step 14** | **知识沉淀** | **提取业务实体/API/规则到知识库** | **knowledge_report, 更新的实体文件** |
| **Step 15** | **自动归档推送** | **推送用例到远程仓库** | **git push** |

---
