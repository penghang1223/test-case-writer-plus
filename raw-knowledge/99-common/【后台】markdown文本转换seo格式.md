  1. 普通段落统一用：<span style="font-size:16px;font-

     family:Arial,Helvetica,sans-serif;">...</span>

  2. 段落之间常用空行：<br /><br />

  3. 主标题用：<h2 style="font-size:20px;font-family:Arial,Helvetica,sans-

     serif;"><strong>标题</strong></h2>

  4. 次级标题有两种：

  5. 步骤型小标题：<h3><span style="font-size:16px;"><span style="font-

     family:Arial,Helvetica,sans-serif;"><strong>...</strong></span></span></h3>

  6. FAQ问题标题：<h3 style="font-size:18px;font-family:Arial,Helvetica,sans-

     serif;"><strong>...</strong></h3>

  7. 列表统一用：<ul style="font-size:16px;font-family:Arial,Helvetica,sans-

     serif;"><li>...</li></ul>

  8. 强调型示例块用：

     <p style="font-size:16px;font-family:Arial,Helvetica,sans-serif;padding:8px

     12px;background:#f5f5f5;border-left:3px solid #000;margin:10px

     0;"><em>...</em></p>

  9. 功能点列表中的“标签词”用<strong>词:</strong>放在<li>开头。

  10. 西语特殊字符做HTML实体转义：如¿→&iquest;，ó→&oacute;，“→&ldquo;，…

     →&hellip;。

  11. CTA通常放在末段span内，链接写法：<a href="..." target="_blank">...</a>，并

     保留[表情]文本。

  12. 末尾补一个隐藏占位：<span style="display: none;">&nbsp;</span>

  技术方案

  方案：在 CKEditor 工具栏旁边加一个"导入文本"按钮，点击弹出一个文本框，粘贴文本后一键转换并填入编辑器。

  实现步骤：

1. 写一个 textToSeoHtml(text) 转换函数
1. 在使用 CKEditor 的页面加一个按钮，点击后弹 Modal 输入文本
1. 调用转换函数，结果通过 setData() 塞进编辑器
