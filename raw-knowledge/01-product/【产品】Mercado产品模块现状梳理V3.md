1、抽象扩展、流程+公共能力抽象，场景+功能路由

2、数据层拆分

3、性能保证：sql、接口参数透传

4、日志：完整的日志追踪和 统一打印模板

5、补充一个和平台交互，接口调用，webhook的泳道图等。从刊登、同步过程进行画图

# 现状梳理

## 一、背景

- 核心能力：Mercado产品模块的核心功能包括：产品刊登、批量编辑（库存，价格等）、同步产品信息、提供多维度视图。
- 历史债务成因：早期以快速响应业务需求为核心，采用堆叠式开发，优先保障功能快速上线，缺乏架构合理性与代码规范性考量。业务增长带来数据量和数据多样性提升，业务场景复杂化，但系统未同步迭代，核心功能与数据管理模式停留在初期，导致系统稳定性和数据一致性问题发生频次高。
- 业务侧痛点分析：
- 常见客服反馈问题：数据不一致，发布失败，卡在发布中等问题，排查耗时久
![W5eWdXd1JoDo.png](images/W5eWdXd1JoDo.png)

![Eg9VdOv6FoSr.png](images/Eg9VdOv6FoSr.png)

![Du1bdOkK4oum.png](images/Du1bdOkK4oum.png)


这类问题时常会出现，每次排查缺乏日志信息，不易排查异常发生的业务节点，有时还要测试造数据进行本地复现，去判断原因。

- Up功能扩展，迭代时间与测试成本高：每次Up迭代，开发都需要梳理普通产品逻辑代码，测试同学要回归普通产品的流程：如Up的汽配优化，涉及到对Item维度的产品数据操作，又改动到普通产品的同步，测试必须回归普通产品的汽配功能。
- 技术侧根因分析
- 架构层：服务边界模糊、方法职责过载、流程抽象不足。
- 数据层：数据模型臃肿，违背单一原则。
- 代码层：功能集中（单控制器与服务类承载所有能力，代码近 2 万行）、逻辑耦合（公共方法复用无隔离、流程缺乏抽象）、规范缺失（日志不完整、注释匮乏、代码健壮性）；
---

## 二、产品模块信息梳理

产品类型图

![FvnPd0YIeoJH.png](images/FvnPd0YIeoJH.png)

### 1.核心实体关系：

![FXm1dKjrsoab.png](images/FXm1dKjrsoab.png)

- MercadoFamilyProduct：Up产品的Family信息，一个Family下存在单个或多个Up数据。
- MercadoUserProduct：Up产品的Up维度信息，一个Up产品可以有单个或多个Item维度数据，Up维度类比普通产品结构，可以视为普通产品的变种维度，区别在于Up产品可以在Item维度支持不同的价格和库存信息。
- MercadoProduct：普通产品信息，同时存储Up产品的Item维度信息。
- MercadoVariation：普通产品变种信息，记录普通产品多变种数据，Up产品不存在这一层次数据。
### 2.核心功能与方法：

[嵌入表格]

### 3.核心流程分析：

#### 3.1。产品刊登时序图

![BOTJdxTHlozj.png](images/BOTJdxTHlozj.png)

产品刊登，在前置校验、数据填充、本地的数据新增、编辑逻辑是类似的，底层均是Item维度数据处理，可以一定程度复用，但发布过程中，对UP和普通产品的处理会出现多种差异逻辑的耦合，改动引起的影响变得明显

- 大致流程：
1. 店铺权限：店铺授权是否过期，子店铺权限校验
1. 高危操作：高危操作判断是否需要邮箱验证
1. 参数校验：对变种数量、分类属性、产品信息合法性
1. 参数填充：属性填充、物流填充、基础信息填充等
1. 新增/编辑：依据入参是否存在ID，进行编辑和新增的判断。
1. 发布：新增发布-非在线产品刊登会新增发布；编辑发布-在线产品刊登会编辑发布。发布和编辑发布的方法中，Up与普通Item产品的逻辑开始出现耦合。
#### 3.2.产品发布流程

![GETCd5A53obr.png](images/GETCd5A53obr.png)

#### 3.3.同步产品

![S4zFdqUqDo8C.png](images/S4zFdqUqDo8C.png)

- 核心流程痛点：
- 异常发生节点难定位
- 代码阅读困难，上手成本高
- Up、普通产品逻辑耦合，特别是Up、Family信息维护，普通产品完全不需要这个逻辑，但每次都会处理，带来不必要的性能损耗。
#### 3.4.多仓库存或其他耦合度高的流程，只要大流程+耦合逻辑体现

##### 3.4.1.店铺类型业务

店铺结构图

![Mj3Vde7m7oLz.png](images/Mj3Vde7m7oLz.png)

##### 3.4.2.产品库存类型更新调用方法

[嵌入表格]

![SIz9dzl2Eorv.png](images/SIz9dzl2Eorv.png)

![IIRGdRhwHo6l.png](images/IIRGdRhwHo6l.png)

## 三、问题分析

1. 架构问题
#### 1.1 服务边界模糊

多个控制器的服务实现耦合在一个Service中，Up、Family、Item三个维度的核心功能操作，均冗余到的Item维度的Service中。Item操作中硬编码Up逻辑，导致耦合度高、开发迭代和测试回归成本高。

![EkWWdg4uyoD4.png](images/EkWWdg4uyoD4.png)

---

#### 1.2 方法职责过载

这是新增和更新产品，对产品的结构进行组装的方法，整个方法有194行，流水式处理

![MgCpd3ePdogU.png](images/MgCpd3ePdogU.png)

![T7rGddTrdogi.png](images/T7rGddTrdogi.png)

![KWfudNojwog7.png](images/KWfudNojwog7.png)

问题：

1. 职责混乱：集数据校验、第三方调用、数据库操作、状态转换等多职责于一身
1. 可读性差：代码无清晰模块划分、多层嵌套条件判断（if-else 嵌套、循环嵌套），流程混乱无序
1. 可维护性隐患：重复逻辑多处出现（如状态校验、物流判断）、修改一处可能引发连锁反应
1. 质量风险：异常处理缺失（第三方接口无日志，数据缺失难排查）、调用入口不清晰，修改一处可能引发连锁反应，测试成本高
---

#### 1.3 流程抽象不足

addPost接口：负责新增、编辑、新增发布、编辑发布、重新发布，共5个功能。

![FIQhdpygSoBp.png](images/FIQhdpygSoBp.png)

![UHCMdxfmGosI.png](images/UHCMdxfmGosI.png)

![FecPdEry0oPE.png](images/FecPdEry0oPE.png)

问题：

1. 流程与细节耦合：同时包含 “权限校验、高危操作判断、变种数量限制、分类校验、草稿箱数量检查” 等大量业务细节，未将 “通用流程框架” 与 “具体业务规则” 拆分。
1. 流程结构混乱：通过 product.getId() > 0 判断 “新增 / 编辑”，并直接在内部调用 editPost，形成 “主流程套子流程” 的耦合结构，而非 “统一入口→分支路由→各自流程” 的清晰抽象。发布产品在 addPost（新增后发布）和 editPost（编辑后发布）中完全重复，未抽象为独立的 “发布流程方法”（如 handleProductPublish），导致修改发布规则时需同步改两处代码，易漏改。
1. 通用能力缺失：用户信息（user）、店铺信息（shop）、操作类型（op）等贯穿全流程的参数，需在 addPost 和 editPost 中重复获取 / 传递，未封装为 “流程上下文对象”（如 ProductOperateContext），导致参数列表冗余、传递成本高。
1. 扩展性不足：线性硬编码流程，新增节点需修改核心逻辑，违反开闭原则。若新增 “产品审核流程”，需在 “发布” 前插入审核判断，只能在现有代码中加 if 分支，导致流程越来越臃肿。
---

#### 1.4 异常调用预警缺乏

产品模块的发布接口、库存、价格编辑接口是高频且核心的接口，会影响用户体验，严重的会造成资损。对于这类接口的调用结果，如果平台异常我们不主动感知，问题发生时就会让用户认为是我们的服务问题，降低信任感。

![EVBZdr1kloao.png](images/EVBZdr1kloao.png)

![ZY1wdh02powJ.png](images/ZY1wdh02powJ.png)

---

1. 数据层
#### 2.1 数据模型臃肿

数据结构臃肿 - 产品主表包含 127 个字段，其中大量为大字段和冷数据字段，导致全表查询性能低下，且字段扩容困难，维护成本高。

![CHOUd3tVqoGC.png](images/CHOUd3tVqoGC.png)

问题：其中大部分字段为低频使用字段，如采集信息、汽配、保修信息等，可以作为扩展信息，仅在编辑产品时被使用，而列表页查询，后端服务复用的产品信息查询中，这些字段均无使用。

---

#### 2.2 违背单一职责

职责边界模糊 - 违背单一职责原则，在实体结构中混杂了业务逻辑与业务字段，形成了数据库实体直接穿透至业务层的不合理架构，造成代码耦合度高、可维护性差。

![DaaJd77npoFx.png](images/DaaJd77npoFx.png)

对应数据库结构的实体中，耦合了业务层的变量，直接用数据库实体在业务层进行业务数据交互

---

1. 代码层
#### 3.1 功能过度集中

单控制器与服务类承载所有能力，代码近 2 万行

- Controller：
- MercadoProductController ：普通产品控制器，负责处理产品刊登、批量操作、数据同步、多维度检索等功能。
- MercadoUserProductController：Up产品控制，负责处理Up产品的核心功能
- Service：
- MercadoProductService 承担产品几乎所有核心业务逻辑的服务实现类。
- MercadoUserProductService 只处理Up产品部分查询能力实现，核心逻辑复用普通产品实现类型，导致业务耦合，代码侵入。
#### 3.2 耦合度过高

方法过度复用

- 全表查询方法，在多处被调用，实际使用字段很少，影响整体查询性能，如获取单个产品信息，共查询118个字段，有47处调用
![LMbJdH02Qo3A.png](images/LMbJdH02Qo3A.png)

- 多场景复用同一方法（新增、更新、价格修改、库存修改）。
- 不同场景逻辑差异逐渐混入同一方法 → 方法臃肿、测试成本高。
![SOrhdRlKjoTY.png](images/SOrhdRlKjoTY.png)

![VA6cdwJ8Eope.png](images/VA6cdwJ8Eope.png)

- /add 方法包含草稿、更新、发布等多职责，逻辑相互影响。
![JTXCdOOEeoeE.png](images/JTXCdOOEeoeE.png)

![V8JKdRJd4o8l.png](images/V8JKdRJd4o8l.png)

![ZrJKd2cHooHG.png](images/ZrJKd2cHooHG.png)

---

2.2 业务逻辑耦合

- 普通产品与 up 产品逻辑相互交织：
![PfxPdsD0PoT5.png](images/PfxPdsD0PoT5.png)

![Bk2IdKgiUoVn.png](images/Bk2IdKgiUoVn.png)

![JfgVdSht3orm.png](images/JfgVdSht3orm.png)

![R8kadl5fNo2Q.png](images/R8kadl5fNo2Q.png)

#### 3.3 规范缺失

##### 3.3.1 异常结果处理

SDK 响应处理不统一，遗漏判空导致 NPE。

![SU8fdVa5Ko4H.png](images/SU8fdVa5Ko4H.png)

---

查询结果集未判空，依赖“业务必然成功”的假设。

![VukYdip4ZoVr.png](images/VukYdip4ZoVr.png)

---

##### 3.3.2 三方调用结果缺乏适当处理

平台响应结果异常，应记录错误日志，携带业务信息。抛出异常后，对于发生异常的节点和业务信息空白，影响对问题的排查。常见问题：同步数据不全，产品发布中断，库存或价格修改失败

![YnardFiVjoSV.png](images/YnardFiVjoSV.png)

![HD0adRBzsoWp.png](images/HD0adRBzsoWp.png)

---

##### 3.3.3 复制代码后未检查

历史代码存在隐藏问题，复制过来的代码存在同样问题

![QRAOd2e7NoWI.png](images/QRAOd2e7NoWI.png)

![CmtYddfjvoHH.png](images/CmtYddfjvoHH.png)

---

##### 3.3.4 缺乏注释

特殊逻辑（状态位转换、库存校验、魔法值等）难以理解

![W03Fd2snhoYH.png](images/W03Fd2snhoYH.png)

---

##### 3.3.5 日志缺乏业务信息

日志无关键上下文（shopId、productId、puid 等），日志前缀不统一，无法区分业务异常与系统异常，批量发布排查困难，需凭时间段人工匹配数据。

![U1CIdBokoov5.png](images/U1CIdBokoov5.png)

---

##### 3.3.6 缺少关键节点日志

参数校验、填充、三方调用等步骤均缺日志。出现问题时无法确认代码停在哪个节点，排查效率低。

![Xy2pdKZltoDK.png](images/Xy2pdKZltoDK.png)

---

## 三、质量与效率影响

[嵌入表格]

