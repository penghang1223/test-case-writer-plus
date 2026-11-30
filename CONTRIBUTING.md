# 贡献指南

先阅读 [阶段流程](test-case-writer-skill/references/system/stage-workflow.md)。保留用户原有修改，测试使用合成或脱敏样本。变更须能通过断链检查和离线测试。

```bash
python scripts/tools/check_links.py .
python -m pytest tests
```
