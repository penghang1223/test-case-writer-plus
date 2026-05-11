问题/原因：

![OuLRd0VcIops.png](images/OuLRd0VcIops.png)

案例一 https://dianxiaomi.feishu.cn/record/GdBerg9iWeEaLKc9RCucJdNKnMb

解决：

全局匹配这类问题

:key="[^"]*\.[^"]*"

如果是动态key必须考虑数据异常，避免受数据影响

例如 :key="(item.id || '')+index"

