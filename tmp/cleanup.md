## 任务完成后清理（必须执行）

**原则**：AI 在执行任务过程中产生的临时数据，必须在任务完成后清理，不在用户本地保留。

### 清理清单

```yaml
cleanup_on_task_complete:
  temp_directories:
    - path: "temp_images/"
      description: "图片提取临时目录"
      condition: "确认图片已归档到 extracted/images/ 后可删除"
    
    - path: "/tmp/docx_extract_*/"
      description: "文档解压临时目录"
      condition: "提取完成后立即删除"
    
    - path: "output/temp/"
      description: "输出生成临时文件"
      condition: "生成完成后立即删除"
  
  temp_files:
    - pattern: "*.tmp"
      description: "所有临时文件"
    - pattern: "*.temp"
      description: "临时数据文件"
    - pattern: "*~"
      description: "备份文件"
  
  process_temp:
    - "pandoc 中间文件"
    - "Python 缓存文件 (__pycache__, *.pyc)"
    - "解压的文档内容（已提取所需数据后）"
```

### 清理命令

```bash
# 清理项目根目录下的临时目录
rm -rf temp_images/ 2>/dev/null
rm -rf output/temp/ 2>/dev/null

# 清理系统临时目录中的相关文件
rm -rf /tmp/docx_extract_* 2>/dev/null
rm -rf /tmp/test-case-* 2>/dev/null

# 清理Python缓存
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete 2>/dev/null
find . -type f -name "*.tmp" -delete 2>/dev/null
```

### 清理确认

任务结束前必须执行：
- [ ] 检查项目根目录是否有 `temp_images/` 残留
- [ ] 检查是否有 `.tmp`、`.temp` 文件残留
- [ ] 检查 `/tmp/` 中是否遗留了本次任务的临时目录
- [ ] 确认所有临时数据已清理后再结束任务

---
