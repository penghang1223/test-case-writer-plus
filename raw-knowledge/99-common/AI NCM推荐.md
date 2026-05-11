## 一、模型选型

锚定任务类型：理解类任务：NCM推荐基于文本摘要等侧重语义理解的任务

适配数据特性：小样本场景：NCM规范共计1w余条，训练样本20w左右，适合轻量级模型

考量资源与成本：云端部署：成本低，后续的运维和算力消耗成本也更易控制

满足合规与安全需求：无敏感数据：无需本地部署

基于上述判断，可以选择云端部署，轻量级模型进行SFT微调，高效衔接通用模型与特定需求，最终选型：

qwen3-8b

## 二、模型训练

数据准备

- 收集线上用户开票成功的发票产品标题和NCM数据
- 本地清洗数据：按每个ncm取50个不同标题清洗数据一共有18w多条  
数据拆分

- 导出数据为CSV格式
- 读取CSV数据并转换为JSON Lines格式
- python工具划分训练集和评测集（8:2）
SFT训练

- 导入训练集
![HNhYdsFweoMH.png](images/HNhYdsFweoMH.png)

- 模型选择qwen3-8b，训练模式选择：高效训练，其他参数都默认。
![RVD8dtBxKo2M.png](images/RVD8dtBxKo2M.png)

模型部署

![BkhodyrdQobk.png](images/BkhodyrdQobk.png)

## 三、接入模型

测试了3种接入方案：

1、openai sdk + aliyun 接入点，方案可行，依赖变动较大(okhttp、jackson、kotlin)

2、aliyun DashScope sdk，方案可行，无需配置 base_url，依赖有变动（okhttp大版本升级）

3、http POST，方案可行，可自定义配置管理请求连接，需要配置aliyun http url，无需改动依赖

目前按方式3http请求方式接入，无需升级依赖，最小改动，兼容openai http请求响应。

## 四、业务对接

1、单例客户端：使用单例线程池方式创建Apache_Http Client (双重锁单例模式)，避免重复创建，消耗资源。

2、模型参数：配置模型参数、超时时间等关键参数：

- model：训练模型的code标识
- api_key：密钥
- base_url： HTTP方式调用时需配置的endpoint
- temperature：采样温度，控制模型生成文本的多样性;temperature越高，生成的文本更多样，反之，生成的文本更确定, 取值范围： [0, 2)
- enable_thinking：思考模式
3、代理加速：服务器站点在巴西圣保罗，阿里百炼模型只有国内节点支持SFT微调，所以需要配置代理进行加速。

4、冗余机制：模型调用可能存在失败，冗余一次重试机制。

5、校验机制：为了提高用户体验，增加AI推荐NCM验证，通过查询前置保存的NCM规范信息表，进行对照，校验模型返回数据是否存在幻觉。

6、数据埋点，信息保存：保存用户使用的AI NCM数据，以及是否应用，用于后续观察数据并对模型进行进一步优化。

7、权益校验：用户需花费2upcoins进行AINcm推荐（不同VIP等级赠送不同次数），如果推荐成功，再进行扣除。

