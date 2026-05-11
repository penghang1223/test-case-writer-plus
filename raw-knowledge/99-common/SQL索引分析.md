### 执行计划

![RyqGdQsVio2h.png](images/RyqGdQsVio2h.png)

### 索引失效场景

- 违反最左匹配
- 使用函数条件
- 左模糊/左右模糊
- 使用隐式转换
- 非条件，比如 !=、not in、not null (非对决，需要看执行计划)
- 使用between
- in或者范围查询数量较多
