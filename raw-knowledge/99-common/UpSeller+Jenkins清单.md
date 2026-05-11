# 1、发版项目

	Jenkins地址：https://cd-pipeline.meiyunji.net/view/upseller/	发版地址：https://oprtools.meiyunji.net/ （无相关账号或权限请联系运维：周少洪 or 谢良有）

## 1.1 生产服务

### 1.1.1  前端

Tag Job： upseller-micro-tag

| 环境 | job | 测试 | upseller-micro-test | alpha | upseller-micro-alpha | prod | upseller-micro |
环境

job

测试

upseller-micro-test

alpha

upseller-micro-alpha

prod

upseller-micro

### 1.1.2  后端

Tag Job：upseller-tag

| 环境 | job | 测试 | upseller-test | alpha | upseller-alpha-k8s | prod | upseller-app-k8s | 定时 | upseller-cron-k8s |
环境

job

测试

upseller-test

alpha

upseller-alpha-k8s

prod

upseller-app-k8s

定时

upseller-cron-k8s

### 1.1.3  发票

Tag Job：upseller-invoice-tag

| 环境 | job | 测试 | upseller-invoice-test | alpha | upseller-invoice-alpha | prod | upseller-invoice | 定时 | upseller-invoice-cron |
环境

job

测试

upseller-invoice-test

alpha

upseller-invoice-alpha

prod

upseller-invoice

定时

upseller-invoice-cron

## 1.2 后台项目

### 1.2.1 后端

Tag Job：upseller-mgmt-tag

| 环境 | job | prod | upseller-mgmt |
环境

job

prod

upseller-mgmt

### 1.2.2 前端

Tag Job：upseller-mgmt-web-tag

| 环境 | job | prod | upseller-mgmt-web |
环境

job

prod

upseller-mgmt-web

## 1.3 官网项目

### 1.3.1 前端

Tag Job：upseller-officialweb-tag

| 环境 | job | prod | upseller-officialweb |
环境

job

prod

upseller-officialweb

## 1.4 Blog 项目

Tag Job：upseller-blog-web-tag

| 环境 | job | 测试 | upseller-blog-web-test | alpha | upseller-blog-web-alpha | prod | upseller-blog-web |
环境

job

测试

upseller-blog-web-test

alpha

upseller-blog-web-alpha

prod

upseller-blog-web

## 1.5 CPA项目

### 1.5.1 前端

Tag Job：upseller-cpa-web-tag

| 环境 | job | prod | upseller-cpa-web |
环境

job

prod

upseller-cpa-web

### 1.5.2 后端

Tag Job：upseller-cpa-tag

| 环境 | job | prod | upseller-cpa |
环境

job

prod

upseller-cpa

## 1.6 帮助文档

### 1.6.1 APP项目帮助文档

Tag Job：upseller-faq-tag

| 环境 | job | 测试 | upseller-faq-test | alpha | upseller-faq-alpha | prod | upseller-faq |
环境

job

测试

upseller-faq-test

alpha

upseller-faq-alpha

prod

upseller-faq

### 1.6.2 upseller 内部知识库

Tag Job：upseller-km-faq-web-tag

| 环境 | job | alpha | upseller-km-faq-web-alpha |
环境

job

alpha

upseller-km-faq-web-alpha

## 1.7 其他服务

### 1.7.1 Node.Js

Tag Job：upseller-nodejs-tag

| 环境 | job | 测试 | upseller-nodejs-test | alpha | upseller-nodejs-alpha | prod | upseller-nodejs |
环境

job

测试

upseller-nodejs-test

alpha

upseller-nodejs-alpha

prod

upseller-nodejs

### 1.7.2 WebHook

Tag Job：upseller-webhook-tag

| 环境 | job | prod | upseller-webhook |
环境

job

prod

upseller-webhook

### 1.7.3 图片媒体空间

Tag Job：upseller-media-space-tag

| 环境 | job | 测试 | upseller-media-space-test | alpha | upseller-media-space-alpha | prod | upseller-media-space |
环境

job

测试

upseller-media-space-test

alpha

upseller-media-space-alpha

prod

upseller-media-space

### 1.7.3 AI图片编辑器

Tag Job：upseller-image-editor-tag

| 环境 | job | 测试 | upseller-image-editor-test | prod | upseller-image-editor |
环境

job

测试

upseller-image-editor-test

prod

upseller-image-editor

# 2、发版流程

任意项目更新，流程都是相同（部分项目没有测试或者alpha环境）：打Tag -> 测试 -> alpha -> prod，在上线完成后，需要发送对应的通知到企微群，携带对应上线的版本号，区别不同的是上线分为：主干、分支

## 2.1 release（主干）上线

#### a.确定上线代码是否已合并主干

#### b.打tag时，需选择对应的选项（release）

#### c.核对版本号，每个项目在构建时都会显示对应的版本号格式，例如下图，tag构建完成后应该是：0.0.xxxx的格式

## 2.2 feature（分支）上线

### a.确定分支是否已经更改相关的版本号，分支版本号理论上是不能与主干（release）版本相同

### b.在打tag时，需选择对应选项（feature）

详细流程细节请阅读相关Wiki：

