目录

- 1、FreeMarker 是什么？
- 2、FreeMarker 应用场景？
- 3、FreeMarker 如何应用？
- 4、FreeMarker 编写pdf table 标签属性说明？
- 5、面单主要尺寸 pageSize ？
- 6、FreeMarker 应用注意？
-             1、keepTogether 属性使用不生效？
-             2、页面生成报错其他问题
## 1、FreeMarker 是什么？

1、官网：http://www.freemarker.net/，http://freemarker.foofun.cn/index.html
2、指令：常见指令 

## 2、FreeMarker 应用场景？

1、写freeMarker结构，通过pdf生成器，生成pdf

## 3、FreeMarker 如何应用？

1、常用语法

1）定义变量
<#assign varName = 1>

2）逻辑判断

3）调用变量
${varName}

4）遍历列表

## 4、FreeMarker 编写pdf table 标签属性说明？

该属性主要通过后台代码定义实现，详情看 PdfGenerator.java 文件

1、常用标签

2、常用属性

## 5、面单主要尺寸 pageSize ？

1、A4（595, 842），10x15（297, 421），10x20

## 6、FreeMarker 应用注意？

#### 1、keepTogether 属性使用不生效？

原因：table 外层不能再嵌套标签

例子一：文本类型

1、异常：不正常分页断开

![BShxdK6Gfo9H.png](images/BShxdK6Gfo9H.png)

2、正常：正常分页断开

![QJnrd92g3o9n.png](images/QJnrd92g3o9n.png)

例子二：商品列表类型

1、异常：不正常分页断开

![RVSHd4d2nod8.png](images/RVSHd4d2nod8.png)

2、正常：正常分页断开

![NkcYdbH0IoXK.png](images/NkcYdbH0IoXK.png)

代码

#### 2、页面生成报错其他问题

1、column="3" 列数设置不对，例如 column="3 1 3"

2、不支持 & 等字符

导致报错

![RbYNdZdhyob7.png](images/RbYNdZdhyob7.png)

