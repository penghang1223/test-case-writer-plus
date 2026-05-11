# 1.使用

## 代码检查

提交的commit-msg格式： <type>(scope?): <subject>

当提交代码报错时，执行npm run lint-staged查看错误信息，根据定位及错误类型提示进行更改，error类型的更改完即可提交。(会先输出显示stylelint的错误，解决完后才会输出eslint的错误信息。stylelint规则 )

如果stylelint的样式报错过多，可先执行一遍npm run lint-staged:fix-css进行自动修复，但存在一些自动修复不了的报错，则会先抛出来如下图，需要先手动处理修复完提交到暂存区，再重新执行npm run lint-staged:fix-css进行自动修复

![CivddnytSoCp.png](images/CivddnytSoCp.png)

## 绕过钩子

方法1：通过命令提交添加--no-verify参数绕过钩子git commit -m "test" --no-verify

方法2：本地关闭CI/CD钩子检测，或者将.husky下的pre-commit文件代码npm run lint-staged注释掉再提交，一般用于代码合并冲突时历史代码问题过多，注意不要把pre-commit给提交了

## 注意事项

1.所有的检查及修复都只对提交到暂存区的文件生效，未提交暂存的不影响。

2.像scss样式的@include这类语法属性需写在其他属性的最下方，避免受stylelint排序影响。(目前配置是会把该语法排序到其他属性下方)

3.eslint 的 no-shadow 配置(禁止变量声明覆盖外层作用域的变量) 值目前已降为"1"只做警告，解决历史代码问题导致的检查不通过无法提交代码，后续有类似问题先看下能否将代码修复满足规则，或者加注释// eslint-disable-next-line XXX，若代码改动实在太多再和大家确认下是否需要修改规则配置降级处理。（临时方案：绕过钩子）

![DHpudYLSjoan.png](images/DHpudYLSjoan.png)

## vsCode插件

安装eslint和stylelint插件后，可在settings.json中配置开启文件保存时自动修复

# 2.介绍

## husky

husky 其实也就是 git hook ，可以在git工作流的某个时机触发脚本，当钩子中的脚本发生错误，则停止当前git操作。比如我们在git commit之前进行eslint语法检查，eslint检查过程中报错或者警告太多则会中断指令（git commit）执行，这样就保证了提交到远程的代码是通过eslint检查的。

## eslint

eslint 本质就是一个内置有解析器的工具，它可以将项目代码解析成AST，然后根据AST抽象语法树分析出代码里存在的问题然后给出警告或者报错，在代码编写阶段尽早得发现和修复存在的错误。

## lint-staged

lint-staged 可以对git提交前暂存的文件进行lint检查和自动修复。如果一个项目中期才引入husky，为了防止历史文件报错，或者说我们单纯的不想进行全量的eslint检查，我们只想对git add到暂存区（staged area）的文件进行lint检查，那么可以借助lint-staged来实现。

## commitlint

commitlint 主要用于检查项目Git提交的信息是否符合特定的格式规范，如果不符合规范则提交失败。

## stylelint

stylelint 用于在代码中发现并报告样式代码中的问题。它可以帮助团队保持一致的代码风格，并避免常见的错误。StyleLint 支持多种样式语言，包括 CSS、SCSS、Less 等，可以检查各种规则，如缩进、空格、命名约定等。它还支持自定义规则，以便根据团队的具体需求进行配置。

# 3.安装与配置

## 版本

由于各个插件依赖版本的配置方式及命令不同，安装依赖将以下列版本为准：

## 配置eslint

给项目安装eslint依赖，初始化生成 .eslintrc.js 配置文件：

eslint的主要使用命令为如下两个：

规则配置项详见官网：官网文档

可自行针对项目引入eslint-plugin-import、eslint-plugin-node、eslint-plugin-promis、eslint-plugin-vue等eslint生态插件进行扩展适配。

在项目根目录创建.eslintignore文件忽略指定文件的检查。

## 配置stylelint

安装stylelint：

pnpm i stylelint stylelint-config-standard -D

安装CSS属性排序插件 stylelint-order 和预处理语法适配插件 stylelint-scss：

pnpm i stylelint-order stylelint-scss -D

在项目根目录创建.stylelintrc.js配置文件：Rules 

完成后可通过npx stylelint命令进行代码检查，添加--fix后缀可自动修复代码。

## 配置commitlint

安装依赖：

pnpm i @commitlint/cli @commitlint/config-conventional -D

在项目根目录创建.stylelintrc.js配置文件：

## 配置 husky 和 lint-staged

由于husky多个版本的配置方式都有所不同，这里以版本8的使用配置为例

安装husky和lint-staged

pnpm i husky lint-staged -D

初始化

根目录下新建 lint-staged.config.js 和 lint-staged-fix-css.js(根据需要)

配置lint-staged.config.js

配置lint-staged-fix-css.js

package.json中添加script命令

在scripts里添加prepare命令后，其他分支仓库安装依赖时将会自动执行初始化

lint-stage命令是对暂存区的代码进行检查，添加--no-stash参数表示检查不通过时，禁止自动保存到stash栈中

lint-staged:fix-css命令是执行 stylelint --fix 自动修复暂存区里匹配的样式文件

然后添加 hook 配置，在提交前执行lint-staged的配置检查

（注：如果使用npm i lint-staged -g全局安装，那么可以直接在命令行执行lint-staged，但如果如上只在项目内安装lint-staged作为dev依赖，就需要借助npx或者script脚本间接执行lint-staged命令） 

添加commit-msg提交钩子

完成以上配置后，后续提交代码时，将会对暂存区代码进行commitLint、eslint、stylelint检查，检查不通过将会阻止本次提交。

