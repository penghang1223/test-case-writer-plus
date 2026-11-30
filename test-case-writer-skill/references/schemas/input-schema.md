# 输入格式规范

## 概览

本文档定义测试用例生成时接受的输入数据格式，帮助测试工程师提供规范的输入信息。

## 支持的输入类型

### 1. 需求文档（PRD）

**格式**：Markdown、Word、PDF、纯文本

**必需要素**：
- 功能名称
- 功能描述
- 业务规则
- 操作流程
- 数据要求

**示例格式**：

```markdown
# 功能名称：用户登录

## 功能描述
用户使用用户名和密码登录系统，登录成功后可访问系统功能。

## 业务规则
1. 用户名长度：3-20个字符
2. 密码长度：6-20个字符，包含大小写字母和数字
3. 连续错误登录5次，账号锁定30分钟
4. 登录成功后，token有效期24小时

## 操作流程
1. 用户打开登录页面
2. 输入用户名和密码
3. 点击登录按钮
4. 系统验证用户信息
5. 验证成功，跳转首页
6. 验证失败，提示错误信息

## 数据要求
- 用户名：必填，字符串
- 密码：必填，字符串
- 验证码：可选，字符串

## 接口信息
- 接口地址：POST /api/v1/user/login
- 请求参数：
  - username: 用户名
  - password: 密码
  - captcha: 验证码（可选）
- 响应参数：
  - code: 状态码
  - message: 错误信息
  - data: 用户信息和token
```

---

### 2. API 接口文档

**格式**：OpenAPI/Swagger、Markdown、JSON

**必需要素**：
- 接口地址
- 请求方法
- 请求参数
- 响应参数
- 错误码

**示例格式（Markdown）**：

```markdown
# 用户登录接口

## 基本信息
- 接口名称：用户登录
- 接口地址：POST /api/v1/user/login
- 接口描述：用户使用用户名和密码登录系统

## 请求参数

### Headers
| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| Content-Type | string | 是 | application/json |

### Body
| 参数名 | 类型 | 必填 | 说明 | 示例 |
|--------|------|------|------|------|
| username | string | 是 | 用户名，长度3-20字符 | testuser |
| password | string | 是 | 密码，长度6-20字符 | Pass@123 |
| captcha | string | 否 | 验证码，6位数字 | 123456 |

## 响应参数

### 成功响应（200）
```json
{
  "code": 0,
  "message": "success",
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user_info": {
      "user_id": 10001,
      "username": "testuser",
      "nickname": "测试用户",
      "email": "test@example.com"
    }
  }
}
```

### 错误响应
| 状态码 | code | message | 说明 |
|--------|------|---------|------|
| 400 | 40001 | 参数校验失败 | 参数格式或必填项错误 |
| 401 | 40101 | 用户名或密码错误 | 凭证错误 |
| 403 | 40301 | 账号已被锁定 | 账号锁定 |

## 业务规则
1. 用户名和密码必填
2. 用户名长度 3-20 字符
3. 密码长度 6-20 字符
4. 连续错误登录 5 次，账号锁定 30 分钟
5. Token 有效期 24 小时
```

**示例格式（OpenAPI/Swagger）**：

```yaml
openapi: 3.0.0
info:
  title: 用户服务API
  version: 1.0.0
paths:
  /api/v1/user/login:
    post:
      summary: 用户登录
      description: 用户使用用户名和密码登录系统
      tags:
        - 用户管理
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - username
                - password
              properties:
                username:
                  type: string
                  minLength: 3
                  maxLength: 20
                  description: 用户名
                  example: testuser
                password:
                  type: string
                  minLength: 6
                  maxLength: 20
                  description: 密码
                  example: Pass@123
                captcha:
                  type: string
                  pattern: '^\d{6}$'
                  description: 验证码（可选）
                  example: "123456"
      responses:
        '200':
          description: 登录成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  code:
                    type: integer
                    example: 0
                  message:
                    type: string
                    example: success
                  data:
                    type: object
                    properties:
                      token:
                        type: string
                      user_info:
                        type: object
                        properties:
                          user_id:
                            type: integer
                          username:
                            type: string
                          nickname:
                            type: string
```

---

### 3. 代码/接口定义

**格式**：代码文件、类型定义

**支持的语言**：Java、Python、Go、TypeScript、SQL 等

**示例（Java 接口定义）**：

```java
/**
 * 用户服务接口
 */
public interface UserService {
    /**
     * 用户登录
     * @param username 用户名（3-20字符）
     * @param password 密码（6-20字符，需包含大小写字母和数字）
     * @return 登录结果，包含token和用户信息
     * @throws UserNotFoundException 用户不存在
     * @throws InvalidPasswordException 密码错误
     * @throws AccountLockedException 账号锁定
     */
    LoginResult login(String username, String password) 
        throws UserNotFoundException, InvalidPasswordException, AccountLockedException;
}

/**
 * 登录结果
 */
public class LoginResult {
    private String token;          // JWT token
    private UserInfo userInfo;     // 用户信息
    private Long expiresIn;        // 过期时间（秒）
}

/**
 * 用户信息
 */
public class UserInfo {
    private Long userId;           // 用户ID
    private String username;       // 用户名
    private String nickname;       // 昵称
    private String email;          // 邮箱
    private String phone;          // 手机号（脱敏）
}
```

---

### 4. 数据库表结构

**格式**：SQL DDL、表格描述

**示例格式**：

```sql
-- 用户表
CREATE TABLE `user` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '用户ID',
  `username` varchar(20) NOT NULL COMMENT '用户名',
  `password` varchar(100) NOT NULL COMMENT '密码（加密）',
  `nickname` varchar(50) DEFAULT NULL COMMENT '昵称',
  `email` varchar(100) DEFAULT NULL COMMENT '邮箱',
  `phone` varchar(20) DEFAULT NULL COMMENT '手机号',
  `status` tinyint(1) DEFAULT '1' COMMENT '状态：0-禁用，1-正常',
  `login_error_count` int(11) DEFAULT '0' COMMENT '连续登录错误次数',
  `lock_until` datetime DEFAULT NULL COMMENT '锁定截止时间',
  `last_login_time` datetime DEFAULT NULL COMMENT '最后登录时间',
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_username` (`username`),
  UNIQUE KEY `uk_email` (`email`),
  UNIQUE KEY `uk_phone` (`phone`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 订单表
CREATE TABLE `orders` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '订单ID',
  `order_no` varchar(50) NOT NULL COMMENT '订单号',
  `user_id` bigint(20) NOT NULL COMMENT '用户ID',
  `status` varchar(20) NOT NULL COMMENT '订单状态',
  `amount` decimal(10,2) NOT NULL COMMENT '订单金额',
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_order_no` (`order_no`),
  KEY `idx_user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='订单表';
```

---

### 5. 业务流程描述

**格式**：流程图描述、步骤描述、状态机描述

**示例格式**：

```markdown
# 订单业务流程

## 主流程
1. 用户浏览商品
2. 加入购物车
3. 提交订单
4. 支付订单
5. 商家发货
6. 用户收货
7. 订单完成

## 状态流转
待支付 -> 已支付 -> 已发货 -> 已完成
         ↓
       已取消
         ↓
       已退款

## 分支场景
1. 订单支付：
   - 余额支付
   - 微信支付
   - 支付宝支付

2. 订单取消：
   - 待支付状态：用户可主动取消
   - 已支付状态：需申请退款

3. 订单退款：
   - 未发货：全额退款
   - 已发货：退货退款

## 异常场景
1. 库存不足：下单失败
2. 支付超时：订单取消
3. 支付失败：可重新支付
```

---

### 6. 测试需求描述

**格式**：自然语言描述

**示例格式**：

```markdown
# 测试需求

## 测试对象
用户登录功能

## 测试范围
1. 正常登录流程
2. 异常登录场景（错误密码、账号锁定等）
3. 参数校验（参数缺失、格式错误等）
4. 安全测试（SQL注入、XSS等）
5. 性能测试（并发登录）

## 测试重点
1. 安全性：密码加密、防暴力破解
2. 可用性：错误提示清晰、用户体验
3. 性能：支持并发登录

## 质量要求
- 用例覆盖率 ≥ 90%
- P0用例 100% 通过
- 无安全漏洞
```

---

### 7. 错误日志（ERROR_LOG）

**格式**：日志文件、错误堆栈、异常记录

**必需要素**：
- 错误发生时间
- 错误类型/错误码
- 错误堆栈或日志片段
- 触发的操作或接口
- 影响范围

**示例格式**：

```text
# 错误日志

## 错误信息
- 错误时间：2024-01-15 14:30:00
- 错误类型：NullPointerException
- 错误接口：POST /api/v1/order/create

## 错误堆栈
java.lang.NullPointerException: Cannot invoke method on null object
  at com.example.service.OrderService.calculateDiscount(OrderService.java:142)
  at com.example.service.OrderService.createOrder(OrderService.java:89)

## 触发条件
- 用户使用优惠券下单时触发
- 优惠券过期但状态未更新

## 影响范围
- 所有使用过期优惠券的订单创建失败
```

---

### 8. 缺陷记录（DEFECT_RECORD）

**格式**：Bug 报告、缺陷描述、复盘文档

**必需要素**：
- 缺陷 ID/编号
- 缺陷标题
- 复现步骤
- 实际结果 vs 预期结果
- 根本原因（如有）
- 修复方案（如有）

**示例格式**：

```text
# 缺陷记录

## 基本信息
- 缺陷 ID：BUG-001
- 标题：库存并发扣减导致超卖
- 严重程度：P0
- 模块：库存管理

## 复现步骤
1. 商品 A 库存 = 1
2. 用户 B 和用户 C 同时下单购买商品 A
3. 两个请求同时读取库存 = 1
4. 两个请求都通过库存校验
5. 两个请求都扣减库存

## 实际结果
- 两个订单都创建成功，库存变为 -1（超卖）

## 预期结果
- 仅一个订单创建成功，另一个提示库存不足

## 根本原因
- 库存扣减未加分布式锁，存在并发安全问题

## 修复方案
- 库存扣减增加 Redis 分布式锁
- 数据库增加库存 CHECK 约束
```

---

## 输入数据质量要求

### 必需项

| 输入类型 | 必需项 |
|---------|--------|
| 需求文档 | 功能名称、功能描述、业务规则 |
| API文档 | 接口地址、请求方法、请求参数、响应参数 |
| 代码定义 | 接口/类定义、参数类型、返回值类型 |
| 数据库表 | 表名、字段名、字段类型、约束条件 |
| 业务流程 | 流程步骤、状态转换、异常场景 |
| 错误日志 | 错误时间、错误类型、堆栈信息、触发操作 |
| 缺陷记录 | 缺陷ID、标题、复现步骤、实际结果与预期结果 |

### 可选项

- 示例数据
- 测试数据
- 错误码定义
- 性能要求
- 安全要求

---

## 输入格式示例

### 完整示例

```json
{
  "input_type": "api_doc",
  "api_info": {
    "name": "用户登录",
    "method": "POST",
    "path": "/api/v1/user/login",
    "description": "用户使用用户名和密码登录系统"
  },
  "request": {
    "headers": {
      "Content-Type": "application/json"
    },
    "body": {
      "username": {
        "type": "string",
        "required": true,
        "min_length": 3,
        "max_length": 20,
        "description": "用户名"
      },
      "password": {
        "type": "string",
        "required": true,
        "min_length": 6,
        "max_length": 20,
        "description": "密码"
      }
    }
  },
  "response": {
    "success": {
      "status": 200,
      "body": {
        "code": 0,
        "message": "success",
        "data": {
          "token": "string",
          "user_info": {}
        }
      }
    },
    "errors": [
      {
        "status": 401,
        "code": 40101,
        "message": "用户名或密码错误"
      }
    ]
  },
  "business_rules": [
    "用户名长度 3-20 字符",
    "密码长度 6-20 字符",
    "连续错误登录 5 次，账号锁定 30 分钟"
  ]
}
```

---

## 注意事项

- 输入数据要准确、完整、清晰
- 避免模糊描述，提供具体的数据和要求
- 提供尽可能多的业务规则和约束条件
- 如有特殊要求，请明确说明
- 对于复杂业务，建议提供流程图或状态机图
