# 一、需求背景

![WF8ud46YHoyq.png](images/WF8ud46YHoyq.png)

目前Nuvemshop 应用市场审核未通过，需要根据平台的要求，完善对应的功能对接；

1、对接分类管理功能

# 二、平台调研

## 2.1、卖家中心调研

分类类别：进入分类管理页面，展示全部的分类。所有的父子级分类，默认都是展开状态。

![QQjpdLkYtocE.png](images/QQjpdLkYtocE.png)

分类支持的操作：

创建子分类：快速创建一个子分类；

编辑：点击进入编辑分类详情页；

隐藏分类：将该分类在商店(前台页)隐藏，关联的子分类也会被隐藏；另该功能仅支持付费用户使用；

删除分类：删除当前分类；

创建分类：即支持快速创建 "同等级的新分类"

![Qw3wdCR36oXV.png](images/Qw3wdCR36oXV.png)

创建父分类：点击右上角"创建分类"按钮，支持快速创建一个新的"一级分类"；

![L3xWd1HDboaD.png](images/L3xWd1HDboaD.png)

创建子分类：在"父分类"上，支持快速创建子分类；

![JQ7LdwI9poxz.png](images/JQ7LdwI9poxz.png)

删除分类： 删除分类时，需要二次确认是否删除；删除分类时，所有相关联的子分类，也都会被删除；且无法恢复

![NvTyd5lGzoIi.png](images/NvTyd5lGzoIi.png)

编辑分类：点击"编辑"，进入分类编辑页；支持编辑：

分类名称：必填；

描述：非必填；最多140字符；不支持富文本；

分类图片：分类的图片，会在店铺前台页展示。建议上传 220x1580 px 的图片。

Google Shopping：主要应用与google搜索。且分类的名称必须与Google的相同；Google的产品分类链接：（西语）https://support.google.com/merchants/answer/6324436?hl=es-419

SEO：选填

SEO标题：选填；最多70个字符；

SEO说明：选填；最多160字符；

类别URL：必填的；跳转到店铺(前台页)分类的URL；

是否在商店中显示：支持选择是否在商店(前台页)显示。如隐藏，则关联的子分类也会一起隐藏。

![G21Gd8nLco8H.png](images/G21Gd8nLco8H.png)

![VMZmdCcWxo6r.png](images/VMZmdCcWxo6r.png)

## 2.2、平台接口调研

获取店铺所有分类【线上已对接】

通过 GET 接口 "https://api.nuvemshop.com.br/2025-03/$STORE_ID/categories" 获取店铺的所有分类；

需要重点注意，获取分类的接口，每页返回的数量，以及获取分页的参数，避免出现获取分类不全的情况；

![NxxYdSQxVo9x.png](images/NxxYdSQxVo9x.png)

![K6urdUjnVoFa.png](images/K6urdUjnVoFa.png)

获取单个分类

通过 GET 接口 "https://api.nuvemshop.com.br/2025-03/$STORE_ID/categories/$CATEGORY_ID" 获取单个分类的详情信息；

![Sqm6dTS2CoL8.png](images/Sqm6dTS2CoL8.png)

发布分类

通过 POST 接口 "https://api.nuvemshop.com.br/2025-03/$STORE_ID/categories" 创建分类；

创建分类时，必须传的参数为：

{
    "name": {                                        //需要传3种语言的分类名称。创建时，默认3种语言都传一样的；
      "en": "HCWTEST_category_title",
      "es": "HCWTEST_category_title",
      "pt": "HCWTEST_category_title"
    },
    "parent": null                               //创建一级分类时为null。创建子分类时需要传对应父分类ID
}

![DWGCdbfweoZ7.png](images/DWGCdbfweoZ7.png)

更新分类

通过 PUT 接口 "https://api.nuvemshop.com.br/2025-03/$STORE_ID/categories/$CATEGORY_ID" 更新分类；

更新分类时，传的参数为：

{
    "parent": null,                                                             //不传或传null，会将子分类，修改为一级分类了。要绑定父分类需要传对应父分类ID。
    "name": {                                                                   //更新不传，会变成空
        "en": "HCWTEST_category_title-55",
        "es": "HCWTEST_category_title-55",
        "pt": "HCWTEST_category_title-55"
    },
    "description": {                                                          //更新不传，会变成空
        "en": "HCWTEST, Modify an existing Category description",
        "es": "HCWTEST, Modify an existing Category description",
        "pt": "HCWTEST, Modify an existing Category description"
    },
    "google_shopping_category": "Alimentos, bebidas e tabaco > Alimentos > Pratos prontos",            //更新不传，不会变成空。但是传的值，需要Google提供的分类
    "seo_title": {                                                          //更新不传，会变成空
        "en": "HCWTEST_SEO_title",
        "es": "HCWTEST_SEO_title",
        "pt": "HCWTEST_SEO_title"
    },
    "seo_description": {                                             //更新不传，会变成空
        "en": "HCWTEST_SEO_description",
        "es": "HCWTEST_SEO_description",
        "pt": "HCWTEST_SEO_description"
    },
    "handle": {                                                          //更新不传，会变成空。然后接口会返回新的默认值
        "en": "HCWTEST_Custom",
        "es": "HCWTEST_Custom",
        "pt": "HCWTEST_Custom"
    },
    "visibility": "visible",                                        //更新不传，不会变成空，只支持visible, hidden设置。默认值"visible"
}

![JitudERldoxn.png](images/JitudERldoxn.png)

删除分类

通过 DELETE 接口 "https://api.nuvemshop.com.br/2025-03/$STORE_ID/categories/$CATEGORY_ID" 删除分类；

![FmvydeDuZoOR.png](images/FmvydeDuZoOR.png)

# 三、需求描述

## 3.1、新增创建产品分类入口和列表页

![QTacdJDxIosw.png](images/QTacdJDxIosw.png)

[嵌入表格]

## 3.2、编辑产品分类

![Pz4GdhHOpoCc.png](images/Pz4GdhHOpoCc.png)

[嵌入表格]

注：更新时，要传所有字段。不传的话，可能会变成空。

# 三、参考资料

Google 文档：https://docs.google.com/spreadsheets/d/1B6qCM5GSzNL4TfRZrjoxCxZdcY_gRj8rjCEI-rhTO_4/edit?gid=2142699070#gid=2142699070

![JsyQdCcqLoNY.png](images/JsyQdCcqLoNY.png)

平台API文档链接：https://tiendanube.github.io/api-documentation/resources/category

# 四、非功能性需求

[嵌入表格]

