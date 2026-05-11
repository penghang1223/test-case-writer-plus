# 需求说明

## 需求文档

https://www.tapd.cn/tapd_fe/66310825/story/detail/1166310825001058273

## 功能

- sdk接口开发 ：
- bg.local.goods.compliance.rules.get
- bg.local.compliance.goods.list.query
- bg.local.goods.compliance.edit
- 同步合规信息：
- 内容：同步合规信息必填标识、同步合规资质及审批状态
- 触发点：同步产品信息时，同步合规信息
- Temu在线列表页，增加合规必填标识高级筛选
- 合规信息编辑页详情：
- 内容：获取合规信息待填信息
- 合规信息编辑：
- 图片上传、文件上传
- 合规信息上传，同步最新审核状态
## 方案设计

### 同步合规信息：

![AZVWdA2CsoGf.png](images/AZVWdA2CsoGf.png)

改动点：

- syncByProductId函数中，耦合syncGoodsComplianceInfo，同步合规信息接口的异常不进行抛出，不影响正常产品同步
- TemuProduct实体新增：考虑合规信息查询和展示都在列表页，将数据冗余至产品维度，而不下沉到扩展表，不利于查询。
- 
- 新增字段：
- 
### 合规信息编辑页详情：

- 接口地址：/get-compliance-rule
- 入参：String itemId
- 响应：
![SEy6d05gto3j.png](images/SEy6d05gto3j.png)

变种sku的规格ID、变种主题信息，前端无需处理，由后端进行拼接返回

### 合规信息编辑-异步接口：

- 接口地址：/compliance/edit
- 流程：
![Tn77dey75oq2.png](images/Tn77dey75oq2.png)

- 入参：
![KR1xdnhQBoLx.png](images/KR1xdnhQBoLx.png)

注意点：position，1为外包装，2为主图。需要接口调通后，跟进卖家中心实际展示效果，进行确认。

