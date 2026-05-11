# 背景

Upseller APP项目埋点通过腾讯云服务监控，前端代码开发方式参考

以店铺授权上报为例

通过上述例子，上报非常简单，但是将上报的数据，生成可视化仪表盘，需要书写一定的SQL语句，现通过店铺授权上报的例子，进行分析，为后续有类似场景开发的需求，增添参考意义。

# 仪表盘SQL编辑

![QJjhdxaVeo3b.png](images/QJjhdxaVeo3b.png)

这是近一天用户上报数据，通过SQL生成的一个仪表盘，并且根据puid去重，计算比例。

去重版

非去重版

1. 统计事件，名称与注册上报事件对应
(event_properties.name:("new_user_store_auth_guide_click" OR "new_user_store_auth_list_click" ))
1. 事件名称定义对应列（定义为事件key）
    event_properties.name AS "事件key",
    event_properties.name_label AS "事件名称",
1. count 计数，DISTINCT parent_id 以parent_id 去重
    count(DISTINCT parent_id) AS "PUID数量",
1. 判断语句，根据事件target值上报的数量计数，并且以parent_id 去重 END结束
CASE 
        WHEN event_properties.name = 'new_user_store_auth_guide_click' THEN cast(count(DISTINCT CASE WHEN  event_properties.target = 'step1' THEN parent_id END) AS varchar)
        ELSE '-'

END AS "第一步",

1. 去重，计算百分比
CASE 
        WHEN event_properties.name = 'new_user_store_auth_list_click' THEN cast(round(
            count(DISTINCT CASE WHEN (event_properties.target = 'auth_success' AND event_properties.data = 'true')THEN parent_id END) * 100.0 / 
            nullif(count(DISTINCT CASE WHEN event_properties.target = 'auth_success' THEN parent_id END), 0), 2) AS varchar) || '%'
        ELSE '-' 
    END AS "新用户授权成功率"

1. 分组统计
GROUP BY event_properties.name, event_properties.name_label

按两个字段对数据进行分组，将具有相同 event_properties.name 和 event_properties.name_label 的记录归为一组，这个在店铺授权中实际没有用

1. 排序,控制事件key展示顺序，这里控制new_user_store_auth_guide_click在第一行
ORDER BY 

 CASE 
        WHEN event_properties.name = 'new_user_store_auth_guide_click' THEN 0
        WHEN event_properties.name = 'new_user_store_auth_list_click' THEN 1
        ELSE 3

1. 限制查询结果返回的最大行数
LIMIT 100000

