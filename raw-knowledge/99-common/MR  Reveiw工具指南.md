本工具：本地代理运行的 MR Review 页面：

 调用 GitLab API 和 Codex 流式接口。生成Review 报告

工具地址

https://drive.weixin.qq.com/s?k=ABMAQQcHAAYwybwhpr

代码压缩包：

[附件: review(1).zip]

## 文件说明

- mr-review.html：主页面
- mr-review-proxy.js：本地代理服务，负责
- 提供静态页面访问
- 转发 /proxy 请求
- 透传流式响应
- mr-review-chunk-config.js：大 MR 分块配置，只给根目录下的本地 HTML 页面使用
- mr-review-rules.js：Review 规则
- mr-review-badcases.js：Bad Cases 示例
## 运行环境

需要：

- Node.js 16 及以上
- 可访问 GitLab 和 Codex 接口的网络
这个代理服务不依赖第三方 npm 包，直接用 Node 即可启动。

## 启动方式

在当前目录执行：

node mr-review-proxy.js

如果你想改端口，例如 3888：

PORT=3888 node mr-review-proxy.js

#### 插件安装方式

1. 打开浏览器扩展程序
1. 点击加载未打包扩展程序
1. 将文件夹的extension应用
1. 在扩展程序点击GitLab MR Code Review 运行
## 使用步骤

1. 启动本地代理 
1. 浏览器打开 http://localhost:3777/
1. 输入完整 MR URL
1. 点击“确认获取”
1. 点击“生成 Review 报告”
默认勾选“深度思考”，思考时间会久但会更准确。

## Review 逻辑

### 文件过滤

Review 前会自动跳过以下文件：

- 二进制/资源文件：.png, .jpg, .svg, .woff, .pdf, .mp4, .zip, .lock, .map 等
- 锁文件/配置文件：pnpm-lock.yaml, package-lock.json, yarn.lock, .eslintignore, .gitignore, README.md, CHANGELOG.md, .d.ts 等
- 特定目录：node_modules/, dist/, coverage/, vendor/, cdn/
- 静态资源目录：static/js/, static/css/, static/cdn/, static/vendor/
- 构建产物：.min.js, .min.css, .bundle.js, .bundle.css
### 小 MR 正常流程

当 MR 未触发大 MR 阈值时，走单次流式请求：

1. 获取 MR 的 diff changes
1. 过滤掉不需要 review 的文件
1. 收集上下文信息：
- 文件内容（新增/修改文件的完整内容）
- 使用分析（在项目中搜索被修改文件的引用关系）
1. 构建 prompt：diff 文本 + 文件上下文 + 使用分析 + Review 规则 + Bad Cases
1. 调用 Codex 流式接口，实时渲染 Markdown 报告
1. 勾选"深度思考"时附带 reasoning: { effort: "high" }
### 大 MR 判定

满足以下任一条件即判定为大 MR：

maxChangedFiles: 40       — 变更文件数 ≥ 40

maxChangedLines: 1600     — 变更总行数 ≥ 1600

maxPromptChars: 350000    — prompt 文本长度 ≥ 350000

maxUsageMatches: 75       — 引用匹配数 ≥ 75

### 大 MR 分块流程

大 MR 触发后走分块审查逻辑，整体流程：

#### 文件分组

通过 mr-review-chunk-config.js 中的 groupMrReviewChangedFiles 将变更文件分为三类：

- shared（公共/基础）：工具函数、公共组件、API 定义、类型声明、配置文件等
- global（全局/框架）：路由、状态管理、布局、中间件、国际化等
- biz（业务）：页面、业务组件、业务逻辑等
#### MR 规模评估

调用 evaluateMrReviewSize 计算各维度指标，再由 analyzeMrReviewGroups 判定是否为大 MR。

#### 构建执行计划

buildLargeMrExecutionPlan 将分组打包为执行批次：

- 每个批次有 token 上限（默认 120000 字符，来自 mr-review-chunk-config.js 的 execution.maxBatchPromptChars）
- 同类型文件尽量合并到一个批次
- 超出上限则拆分为多个批次
#### 三阶段批次执行

阶段一：shared（公共文件）  → 并行执行所有 shared 批次

阶段二：global（全局文件）  → 串行执行，携带前序滚动摘要

阶段三：biz（业务文件）     → 串行执行，携带前序滚动摘要

- 每个批次独立调用 Codex 接口生成局部 review
- 每个批次完成后提取结构化结果（JSON），生成滚动摘要
- 后续批次的 prompt 包含前序摘要（最大 12000 字符），实现跨批次上下文传递
- 批次失败时生成 fallback 占位结果，不阻断整体流程
#### 报告聚合

- 按严重程度排序：critical → major → minor → suggestion
- 去重合并相同文件的 findings
- 生成总览统计 + 分文件详细报告 + 总结建议 
