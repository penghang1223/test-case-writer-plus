# 图片AI视觉分析结果

## 图片分类总览表

| 来源文档 | 图片数 | 类型 | 状态 |
|----------|--------|------|------|
| 安兔对接问题沟通清单 | 2 | 代码示例/流程图 | 已分析 |

## 图片1: OAuth签名Java代码示例

**来源文档**: 安兔对接问题沟通清单
**图片路径**: extracted/images/prd-antu/image_1.png
**图片类型**: 代码截图

**核心元素**:
- 代码语言: Java
- 关键类: HmacUtils (Apache Commons Codec)
- 签名算法: HMAC-SHA256
- 签名参数拼接: appKey={appKey}&nonce={nonce}&timestamp={timestamp}
- 请求头: X-App-Key, X-Timestamp, X-Nonce, X-Sign, X-Sign-Type

**关键业务断言**:
- 断言1: X-Nonce为32位以内随机字符串，不可重复
- 断言2: X-Timestamp为毫秒时间戳，需在有效时间内
- 断言3: 签名结果通过HMAC-SHA256(appSecret, signParams)生成
- 断言4: 仅获取Token接口需要X-Sign，其余接口仅需Authorization

**关联用例编号**: TC-AUTH-SIGN-001~004

## 图片2: 签名流程图

**来源文档**: 安兔对接问题沟通清单
**图片路径**: extracted/images/prd-antu/image_2.png
**图片类型**: 流程图

**核心元素**:
- 步骤1: 生成timestamp（当前时间毫秒）
- 步骤2: 生成nonce（随机字符串）
- 步骤3: 拼接签名字符串 appKey=xxx&nonce=xxx&timestamp=xxx
- 步骤4: HMAC-SHA256签名
- 步骤5: 携带签名请求Token接口

**关联用例编号**: TC-AUTH-SIGN-001

## 图片→用例追溯表

| 图片文件名 | 来源文档 | 关键元素 | 引用用例编号 | 引用状态 |
|------------|----------|----------|-------------|----------|
| image_1.png | 沟通清单 | Java签名代码 | TC-AUTH-SIGN-001~004 | 已引用 |
| image_2.png | 沟通清单 | 签名流程图 | TC-AUTH-SIGN-001 | 已引用 |
