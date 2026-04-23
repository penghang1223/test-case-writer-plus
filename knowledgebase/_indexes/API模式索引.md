# API 模式索引

> 自动汇总所有 API 模式文档。

## API 总览

```dataview
TABLE
  module AS "模块",
  platform AS "平台",
  status AS "状态",
  extracted_at AS "提取时间"
FROM "02-API模式"
WHERE api_type != null
SORT module ASC, file.name ASC
```

## 按模块分组

```dataview
TABLE
  file.link AS "接口",
  platform AS "平台",
  status AS "状态"
FROM "02-API模式"
WHERE api_type != null
GROUP BY module
```

## 最近更新

```dataview
TABLE
  module AS "模块",
  platform AS "平台",
  extracted_at AS "更新时间"
FROM "02-API模式"
WHERE api_type != null
SORT extracted_at DESC
LIMIT 10
```
