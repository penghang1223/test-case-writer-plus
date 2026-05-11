1、排序的字段如果没有查询出来，会报错（select @@global.sql_mode; sql_mode要改一下，ONLY_FULL_GROUP_BY这个要去掉）

select item_id,qeustion_from_id from t_mercado_question where puid = ? and state = ? GROUP BY item_id,question_from_id ORDER BY question_date_created

2、select distinct(ucase(upseller_unit)) from t_tax_unit order by upseller_unit，会报错，需要带别名

