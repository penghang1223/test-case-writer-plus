一、创建一个pdf文档

备注：

   (1)创建文档前，可以创建一个Rectangle(矩形)，制定矩形长宽，作为Document参数

       例子：Document document = new Document(new Rectangle(0, 400, 300, 842))

   (2) out是一个输出流，可以是一个new FileOutputStream(newFile)，也可以是一个：ByteArrayOutputStream out= new ByteArrayOutputStream()

      如果是文件：最后document将输出到文件，如果是字节流，将会输入到流中

二、常用类

   PdfWriter(书写器)：当这个PdfWriter被添加到PdfDocument后，所有添加到Document的内容将会写入到与文件或网络关联的输出流中。

     例子：PdfWriter writer = PdfWriter.getInstance(document, new FileOutputStream(DEST)); DEST：生成PDF文件

  PdfContentByte对象（层操作）：

  PdfContentByte cb = pdfWriter.getDirectContent();// 得到层

  PdfReader：用于读取PDF文件；

三、添加水印

四、PdfWriter实现PDF合并

    // 得到层  

    PdfContentByte cb = writer.getDirectContent();

   PdfImportedPage page = writer.getImportedPage(reader, j);  

   cb.addTemplate(page, 0, 0);// 使用writer需要使用pdf的层,然后后添加  

   //带偏移量的 面单合并 旧面单，旧面单位置移动， a:水平缩放比例， d:垂直比例 e:x坐标移动到， f:y坐标移动到

   cb.addTemplate(page, 1.0f, 0, 0, 1.0f, -25, 385); 

五、项目中到的pdf合并()

这种操作共分两步： 

   1.先用两个面单进行1:1合并，得到想要的区域内容，返回一个新面单，

   2.在对新面单进行二次合并，此时在合并时，可以进行大小缩放，旋转等操作。

上面的代码是采用文件的方式保存：业务代码中使用 ByteArrayOutputStream baos流文件保存。

六、加打信息

  说明： 此种操作的原理，创建新面单，1:1合并旧面单，然后再新面单上加打水印，最后输出到流对象中，

七、旋转pdf - （15行旋转）

八、pdf转图片

九、

