## 执行检查清单

### Step 2 数据提取（关键检查点）
- [ ] **【强制】去重检查：requirements/ 下是否已有相同飞书文档的提取结果？如有则复用**
- [ ] **【强制】序号唯一：使用 shell 扫描 requirements/ 取最大 REQ 编号 +1，禁止凭记忆**
- [ ] **【强制】Word/PDF文档已提取为Markdown**
- [ ] **【强制】JSON结构化数据已生成**
- [ ] **【强制】JSON结构化数据已生成**
- [ ] **【强制】检测源文档是否包含图片 → 如有则继续以下检查**
- [ ] **【强制】图片已提取到 extracted/images/ 目录**
- [ ] **【强制】图片已复制/链接到 output/images/ 目录**

### Step 4 图片分析闸门（强制阻断）
- [ ] **【强制】AI视觉分析已完成，结果保存到 extracted/images-content.md**
- [ ] **【强制】界面截图识别出字段、按钮、表单**
- [ ] **【强制】流程图识别出步骤、分支、异常路径**
- [ ] **【强制】图片分析数量 >= 实际图片数量**
- [ ] **【强制】图片分析结果已整合到prd.md或单独可用**
- [ ] **【闸门】images-content.md 不存在或为空 → 禁止进入 Step 5**

### Step 5-8 分析与路由
- [ ] Step 5: 输入分类完成？业务对象识别完成？
- [ ] **Step 6: 技术方案分析完成？【强制】**
  - [ ] 技术方案文档已提取？
  - [ ] API定义已识别？（api_definitions）
  - [ ] SQL定义已识别？（sql_definitions）
  - [ ] 分类已修正为Hybrid（如检测到API）？
- [ ] Step 7: 从 pattern-registry.md 获取路由规则？
  - [ ] 如为Hybrid类型，同时加载 api-test-patterns + business-test-patterns？
- [ ] Step 8: Risk Pattern 智能匹配完成？

### Step 9-11 生成与优化
- [ ] Step 9: 扩展引擎执行完成？预算检查通过？**【必须参考images-content.md生成UI断言用例】**
  - [ ] 界面截图中的每个字段/按钮是否生成对应测试用例？
  - [ ] 颜色/状态标识（绿/黄/红）是否有对应验证用例？
  - [ ] 收起/展开交互是否有测试覆盖？
  - [ ] 诊断建议/提示文案是否作为预期结果验证？
- [ ] **Step 8-9: 歧义问题是否已收集到 extracted/ambiguities.json？**
- [ ] Step 10: 去重与规范化完成？
- [ ] Step 11: 优先级判定完成？分布达标？

### Step 12-13 验证与输出
- [ ] Step 12: 5项覆盖率验证完成？达标？
- [ ] Step 13: 版本控制完成？
  - [ ] 版本号生成正确（YYYY-MM-DD-N 格式）？
  - [ ] 旧版本已移入 versions/{日期}/？
  - [ ] current/ 目录创建成功？
  - [ ] current/test-cases/ 文件名**不含版本号**？
  - [ ] version-history.md 已更新？
- [ ] Step 13: 输出文件命名符合规范？
- [ ] Step 13: current/README.md 已创建？

### Step 14 知识沉淀（强制 + 自动化）
- [ ] Step 14: 识别新的业务实体？
- [ ] Step 14: 识别新的 API 模式？
- [ ] Step 14: 提取测试数据样本？
- [ ] Step 14: 更新知识库文件？
- [ ] Step 14: 生成知识提取报告？
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/distill.py --all --report`
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/index.py --inject`
- [ ] **Step 14 自动化**: 调用 `python scripts/knowledge/core.py`

### Step 14 输出校验
```yaml
step_9_validation:
  checks:
    - "knowledge-core.md 已更新"
    - "_indexes/ 下的索引文件已重建"
    - "涉及的实体文件已更新（updated_at 字段变化）"
    - "skill 知识副本已同步"
```
