需求链接：

技评链接：

执行计划：

| sql | 执行计划 | 备注 | explain select id, language, keyword, keyword_lower_case, link, status, create_time, update_timefrom t_seo_keywordwhere id = 3 |  |  | explain select id, `language`, keyword, keyword_lower_case, link, status, create_time, update_time        from t_seo_keyword        where language = 'pt' and keyword_lower_case = 'dd1' |  |  | explain select id, `language`, keyword, keyword_lower_case, link, status, create_time, update_time        from t_seo_keyword        where language = 'pt' and keyword like '%dd1%' and status = 0        order by id desc |  | 分页查询，需要全模糊导致索引命中下降 |
sql

执行计划

备注

explain select id, language, keyword, keyword_lower_case, link, status, create_time, update_time

from t_seo_keyword

where id = 3

![O103d8tDeo5c.png](images/O103d8tDeo5c.png)

explain select id, `language`, keyword, keyword_lower_case, link, status, create_time, update_time

        from t_seo_keyword

        where language = 'pt' and keyword_lower_case = 'dd1'

![IrymdXwrRoIX.png](images/IrymdXwrRoIX.png)

explain select id, `language`, keyword, keyword_lower_case, link, status, create_time, update_time

        from t_seo_keyword

        where language = 'pt' and keyword like '%dd1%' and status = 0

        order by id desc

![Ehy6de8T1ot2.png](images/Ehy6de8T1ot2.png)

分页查询，需要全模糊导致索引命中下降

后端：

1. 表结构变动、是否分库分表、是否已做分库分表配置（责任人：周立伟）：新增DML语句，见上表
1. 是否加入删除店铺不清除数据白名单（前提是新增表包含shop_id字段）：否
1. 是否需要重新部署管理平台、alpha0：管理平台需要
1. 跑数据（如果需要跑完后上线，则需要给出预估时间如：5小时）：无
1. jar包（sdk版本号）：无
1. 配置文件、多语言导入配置、服务：前端导入模板文件
1. 影响范围 ：新功能，本次先上管理后台，后续上线帮助中心
1. 历史数据（是否兼容处理，否则给出跑数据时间）：无
1. 是否存在资损风险场景：无
1. 定时任务：无
1. 上线顺序（定时任务、发票服务、upseller等）：无要求
1. 审代码 （责任人：各小组负责人）：
1. 合并代码（如果为分支则给出分支名）：主干
1. 发车（若为分支上线需注明）（责任人：QA）：
1. 上alpha（责任人：QA）：
1. 线上测试数据改动做还原处理（若有改动线上数据如：价格、库存、上下架等）（责任人：QA）：
1. 灰度方案（责任人：待定）：无
1. 上线（责任人：QA）：
1. 回滚方案（项目回滚或者暂停发布必须通知到负责人回滚代码）（责任人：周立伟）：回滚到上一版本代码
1. 回滚后产生的新数据处理方案（责任人：开发）：
1. 是否同步运营同学（和产品同学确认）：是
1. 是否第二天早上上线（基于复杂度和风险场景判断，和产品同学共识）：
前端（若有较大变动）：

1. 是否改动到公共组件：无
1. 是否需要提示前端版本更新：不需要
1. 是否需要进行前端压力测试：不需要
1. 其他变动情况：无
1. 拉最新主干代码解决冲突：
1. 管理后台配置
