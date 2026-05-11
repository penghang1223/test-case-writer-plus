一、需求背景（简要描述需求的背景和相关信息）：

在 Monorepo 需求中我们将 Upseller 前端项目改造成单主包（up-main）的形态并完成了项目 CI/CD ，发布上线流程的调整，本期计划在一期的基础上，完成多语言（up-i18n），静态资源（up-static），工具库（up-utils），通用组件库（up-ui），文档（up-docs）的这几个子包的项目框架的搭建，并跑通流程。

二、功能需求（详细描述需求的功能和特性）：

本次需求在 packages 目录下新增 up-i18n， up-static， up-utils， up-ui， up-docs 5个子包，完成子包项目的搭建（本次改造尽量将影响降到最低，暂不引入到 up-mian 包使用）：

up-i18n：国际化多语言包

目标：将原本 up-main 中的多语言文件抽离，使用时引用语言文件到对应项目中创建 i18n 示例

注意：需要修改 多语言 CI 部署路径

i18n.yml 中的 path 由 packages/up-main/src/i18n/langs/modules/${mod}_${lang}.js

变更为 packages/up-i18n/modules/${mod}_${lang}.js

本期完成后项目中会存在两份多语言资源，计划三期需求中完成 up-mian 中的多语言改造后，再删除重复资源。

使用案例：

使用 webpack 构建的项目：

``` 

// en.js

import { loadModulesFiles, importLangFiles } from '../utils/importLangFiles'

const modulesFiles = require.context('../../../up-i18n/modules', true, /\.js$/)

const modules = importLangFiles(modulesFiles, '_en')

const obj = {

    ...modules,

    'lang_code': 'en',

    'lang_name': 'English',

    'whatsAppUrl': 'https://chat.whatsapp.com/JmMOmMq96ysC3YqwgT5v6e'

}

export default obj

```

使用 vite/rollop 构建的项目：

``` 

// en.js

import { loadModulesFiles, importLangFiles } from '../utils/importLangFiles'

const modulesFiles = import.meta.globEager('../../../up-i18n/modules/*_en.js')

const modules = importLangFiles(modulesFiles, '_en')

const obj = {

    ...modules,

    'lang_code': 'en',

    'lang_name': 'English',

    'whatsAppUrl': 'https://chat.whatsapp.com/JmMOmMq96ysC3YqwgT5v6e'

}

export default obj

```

up-static：静态资源包

目标：本次只将 iconfont 资源文件抽离，在 up-static/fonticon 目录下，后续再考虑其他多处复用的静态资源抽离，使用时直接引用资源

本期完成后项目中会存在两份图标资源，计划三期需求中完成 up-mian 中的图标资源使用调整，再删除重复资源。

使用案例：

在 package.json 中添加依赖

// package.json

"dependencies": {

    "up-static": "workspace:^"

  },

在项目入口文件中导入 css 文件

// 项目入口文件

import 'up-static/fontIcon/iconfont.css'

使用 svg 时通过 import 导入具体路径

import errorSvg from 'up-static/fontIcon/svg/error_new.svg'

up-utils：工具库

目标：将原来项目中封装的通用工具方法抽离到工具库中，单独打包处理后被其他项目使用，支持按需导入使用

项目搭建方案：

1. 使用 rollop 构建，打包成 esm 等多种形式的产物

2. 自动生成打包入口文件，新增方法无需手动导出

3. 自动化生成方法，单测模版？

使用示例：

在 src 目录下 创建 number/add.js 

![J5YzdkcTKo9T.png](images/J5YzdkcTKo9T.png)

![UtJ6dDiqfouV.png](images/UtJ6dDiqfouV.png)

在 package.json 中添加依赖

// package.json

"dependencies": {

    "up-utils": "workspace:^"

  },

在文件中直接导入使用

import { add } from 'up-utils'

up-ui：通用组件库

目标：将原来项目中的基础组件抽离到通用组件中，单独打包处理后被其他项目使用，支持按需导入是全量导入，支持多语言设置

项目搭建方案：

1. 使用 vite 构建，打包成 esm 等多种形式的产物

2. 使用 up-i18n 创建多语言实例，导出多语言设置方法

3. 实现 install 方法支持全量导入

4. 每个组件实现 esm 导出支持按需导入

注意：

1. 当前多语言引入了项目全部多语言，后续可考虑新建一个组件多语言文件进行单独管理，避免引入不必要的资源

2. 当前样式引入了项目全部公共样式，后续考虑组件库单独维护自己的公共样式，避免引入多余的样式

思考：

1. 能否开发模式下直接引用 vue 组件，线上使用打包资源

2. 公用样式，重置样式的处理

3. 图片资源不全量使用 up-static

4. 支持单测

项目结构：

![RLsZdAKd6orQ.png](images/RLsZdAKd6orQ.png)

多语言处理：

![DlIpdbBWcov1.png](images/DlIpdbBWcov1.png)

index.js 中 导出 i18n 实例和 $t 方法

![Dq9VdYuaLoPt.png](images/Dq9VdYuaLoPt.png)

组件导出处理：

![CCG6dKvlMo2Q.png](images/CCG6dKvlMo2Q.png)

btn/index.js 实现组件 install 方法，解构导出和默认导出

![N6O2daOrao3A.png](images/N6O2daOrao3A.png)

packages/index.js 导出目录下所有组件，当前需要手动添加，后续考虑支持自动生成

![VFLCdlskhoIg.png](images/VFLCdlskhoIg.png)

up-ui/index.js 默认导出 install 和 setLang 方法，解构导出组件

![AksfdVmiFoAK.png](images/AksfdVmiFoAK.png)

install 方法，当前需要手动添加组件，后续考虑支持自动生成

![L1xtdRuzIo56.png](images/L1xtdRuzIo56.png)

使用示例：

在 package.json 中添加依赖

// package.json

"dependencies": {

    "up-ui": "workspace:^"

  },

在入口文件中全量导入使用

// main.js

import upUI from 'up-ui'

Vue.use(upUI)

upUI.setLang(i18n.locle)

在组件中按需导入使用

// page.vue

import { NewButton }from 'up-ui'

<NewButton :options="{  title: $t('Common.Confirm')   }" />

up-docs：文档

目标：搭建前端文档工具静态站点，用于展示前端组件，工具文档等

搭建方案：

1. 使用 vitepress 搭建，只需 Markdown 即可轻松创建美观的文档站点

2. 设计符合项目的文档导航和目录

3. 支持在 md 文件中使用 Vue 组件

4. 文档部署确认？

问题：文档使用了 up-ui，由于 up-ui 包中使用了浏览器 api localStorage 会导致文档打包时服务端渲染失败，localStorage 在 up-ui 中用于获取用户语言来生成 i18n 示例，需要考虑是否在 up-ui 中通过环境判断去处理此处逻辑

顶部导航：分成组件，工具函数，项目文档三大部分，后需有新增再添加

![Cfc9dqQzsoto.png](images/Cfc9dqQzsoto.png)

在 md 文档中使用 Vue 组件：

![KETvdZ88Toyo.png](images/KETvdZ88Toyo.png)

![LijvdCyRZody.png](images/LijvdCyRZody.png)

项目开发部署流程调整

up-utils： 

![DSh8dqE4KoxT.png](images/DSh8dqE4KoxT.png)

开发时需要先执行 gen-exports 生成导出入口文件后，在执行 dev

打包时执行 build 

up-ui：需要 up-utils 打包后才能进行开发和打包

up-mian：需要先打包 up-utils，再打包 up-ui， 才能进行开发和打包

upseller-web:

![EKKrd2ZaboEQ.png](images/EKKrd2ZaboEQ.png)

开发时需要先执行 build-utils-ui 打包工具库和组件后，在执行 dev

打包时执行 production

本次需要验证整体流程的正确性（打tag，多语言部署等），暂不改动原来流程

三、上线方案

本次需求主要是项目架构及CI/CD改动，不涉及后端和业务改动

1. 上线前一天拉取线上最新代码，验证最新功能是否已合并进来
1. 测试修改发车工具（需要提前验证发车工具正确性）：
1. 影响范围 ：主要确认上一辆车功能是否缺漏
1. 审代码 （责任人：各小组负责人）：上线前一天晚上(邓全华)
1. 合并代码（如果为分支则给出分支名。责任人：邓全华）: 分支上线
1. 分支发车：上线当天早上 （打包任务：upseller-micro-test）10:00 分支：feature/monorepo
1. 分支上alpha：（打包任务：upseller-micro-alpha）10:40
1. 分支上线：（打包任务：upseller-micro）11:20
1. 灰度方案：无
1. 回滚方案（责任人：邓全华）：代码回滚至上一版本（1.1.2265），需要注意回滚要使用旧的打包任务进行回滚
1. 分支合回主干：13:30
