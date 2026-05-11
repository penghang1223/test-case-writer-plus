## 一、app帮助文档跳转链接规范

upseller_web库内有需要跳转到帮助文档的地方采用翻译key的方式注入链接，通过HelpDocs这个翻译文档去维护各语言的帮助文档链接，如若某语言无链接则写入"no"字符串，可通过公共方法utils中的filterTxtNo方法判断链接是否存在，该方法会返回一个布尔值。

示例：

![VnPqdgnbKoCn.png](images/VnPqdgnbKoCn.png)

![HS7udDUKKokR.png](images/HS7udDUKKokR.png)

