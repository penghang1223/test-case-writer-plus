# 需求文档：

本次需求要解决问题：

问题4、5、6

# 问题一：Invalid Request Parameters [skuList]：-跟随temu重新配对需求

- 原因：搬家来的单品，选择的temu分类不包含销售属性时，命中自定义变种主题，由于来源产品没有变种。也没有变种主题和值，这里就没有给值，导致没配对上。丢失了变种，发布时也没有sku信息，所以报这个错。
- 解决办法：产品定方案，针对来源产品是单品，命中temu预设主题时，默认哪个主题哪个变种值
- 复现：Shopee搬家，单品搬至temu BR下面分类，只有自定义变种主题。CDs & Vinyl(CD和黑胶唱片) > Jazz(爵士乐) > Brazilian Jazz(巴西爵士乐)
- 方案：单品搬家过来，如果命中的分类有必填，从必填属性值取第一位。如果分类无销售属性，预设主题取颜色，值写死多色
# 问题二：Invalid Request Parameters [specIdList]-跟随temu重新配对需求

- 原因：产品走了分类配对，但配对了分类没有配对主题。导致发布时仍是来源主题，而不是temu的主题。草稿箱必须保存后才会生成saleAttribute属性，即变种信息的主题和值属性JSON串。
- 方案：新增、编辑、发布时，对用户变种的变种主题信息进行校验，saleAttribute属性必填，为空视为无变种信息，提示未找到变种信息。
# 问题三：The size specification entry is not in one group-已上线

- 原因：尺码变种主题，我们选择的变种值，可能前端分组逻辑有问题，当前销售属性中尺码得分组合和变种值如下。但P和M的组别并不是同一组。导致传过去的规格ID，产生了跨组。
- 分类ID为39129，站点时BR，可以进行排查  
- 结果：前端已排查并优化，待10.24号测试验证后上线。
![Qr5Nd0dOcoz4.png](images/Qr5Nd0dOcoz4.png)

![DKpwdqnwcoqH.png](images/DKpwdqnwcoqH.png)

# 问题四：Incorrect video ratio

- 原因：视频上传后，发布到Temu，响应视频比例不正确。当前视频对应是Detail Video，平台对视频有新规范，前端是否对视频信息进行了限制。
![RICZdJFQlojH.png](images/RICZdJFQlojH.png)

# 问题五：Rich text not supported

- 原因：平台响应描述内容中，包含富文本
- 内容：
Descrição do Produto:\n\nO Controle Remoto 433MHz é um dispositivo prático e versátil, indicado para acionar equipamentos que utilizam a frequência de 433MHz, tais como portões eletrônicos, alarmes e outros sistemas de segurança. Com um design compacto e moderno, seu formato ergonômico facilita o uso no dia a dia, mantendo a comodidade e o controle sobre os dispositivos compatíveis.\n\nCaracterísticas:\n\n\t•\tFrequência de operação: 433MHz\n\n\t•\tCompatível com diversos equipamentos que utilizem códigos fixos nessa frequência\n\n\t•\tDesign compacto, leve e ergonômico\n\n\t•\tAlcance de até 50 metros em área aberta\n\n\t•\tAlimentação por bateria CR2032 de longa duração\n\nMarcas e Modelos Compatíveis:\n\n\t•\tEquipamentos de marcas como PPA, Garen, Peccinin, Nice, Multicontrol, entre outros modelos que operem com código fixo em 433MHz.\n\n\t•\tAlguns alarmes automotivos e residenciais simples, também na frequência de 433MHz.\n\nMarcas e Modelos Incompatíveis:\n\n\t•\tDispositivos que utilizem tecnologia de código rotativo (rollin\n\ng code) ou criptografia avançada, incluindo determinados modeloDispositivos que utilizem tecnologia de código rotativo (rollin</p><p>g code) ou criptografia avançada, incluindo determinados modelos das marcas ROSSI, PPA, Peccinin, Intelbras e Seg, entre outros.</p><p>\t•\tDispositivos que não operem em 433MHz ou que utilizem outros padrões de comunicação, como Bluetooth ou Wi-Fi.</p><p>Como Utilizar:</p><p>\t1.\tConfiguração Inicial: Consulte o manual para associar o controle aos equipamentos desejados, seguindo as orientações do fabricante.</p><p>\t2.\tOperação: Uma vez configurado, basta pressionar o botão correspondente ao dispositivo que se deseja acionar.</p><p>\t3.\tManutenção: Verifique periodicamente a bateria e substitua quando necessário para manter o desempenho ideal.</p><p>O Controle Remoto 433MHz oferece praticidade e organização na gestão de diversos equipamentos, simplificando o uso e garantindo um acesso mais direto às funcionalidades dos dispositivos compatíveis.</p> 这里有富文本内容吗

需要前端同学帮忙看下，是否包含富文本内容。看前后端是否统一处理。

- 方案：前端校验，刊登时描述不能包含富文本内容。后端：搬家、复制、采集，去除描述中的富文本。
# 问题六：Invalid Request Parameters 尺码表问题

- 原因：核对请求报文，尺码表中elements是空的。线上用户PUID 167415  
- 平台接口未返回时，不传尺码表到后台
![W5oXdyNAZoAe.png](images/W5oXdyNAZoAe.png)

- 方案：
# 问题七：自定义变种值错误-跟随temu重新配对需求

- 原因：用户自定义变种值包含中文和特殊字段，保存时，要进行校验
- 解决方案：是否前端和后端都要做校验。涉及功能：新增、编辑、发布、批量发布。
- 结果：temu重新配对需求中已添加，但当前缺乏翻译key。
![DMOtdyUwDoWN.png](images/DMOtdyUwDoWN.png)

