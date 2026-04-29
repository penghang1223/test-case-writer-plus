"""知识蒸馏共享配置"""
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent
KB_ROOT = PROJECT_ROOT / "knowledgebase"
SKILL_KB_ROOT = PROJECT_ROOT / "test-case-writer-skill" / "references" / "knowledge"

RAW_DIRS = {
    "business_knowledge": KB_ROOT / "_raw" / "business_knowledge",
    "tech_operations": KB_ROOT / "_raw" / "tech_operations",
    "tech_knowledge": KB_ROOT / "_raw" / "tech_knowledge",
}

# 原始文档 dump 目录（待迁移）
LEGACY_DUMP_DIRS = [
    KB_ROOT / "01-UpSeller业务知识库",
    KB_ROOT / "01-UpSeller业务知识库-备用运营",
    KB_ROOT / "02-UpSeller技术运营知识库",
]

# 核心知识目录
CORE_DIRS = [
    "01-业务实体", "02-API模式", "03-数据样本", "04-平台规则",
    "05-缺陷根因", "06-测试方法", "07-工程实践",
    "10-测试资产", "11-业务知识", "12-问题复盘", "13-参考资料",
]

# 业务实体关键词映射
ENTITY_KEYWORDS = {
    "Order": ["订单", "order", "orderId", "t_order"],
    "Inventory": ["库存", "inventory", "sku", "availableQty", "仓库"],
    "Product": ["产品", "product", "item", "商品", "SKU", "UP", "Family"],
    "Promotion": ["促销", "promotion", "活动", "折扣", "flash"],
    "User": ["用户", "user", "CRM", "客户"],
    "Task": ["任务", "task", "跟进", "提醒"],
    "Subscription": ["套餐", "subscription", "VIP", "会员"],
    "Warehouse": ["仓库", "warehouse", "海外仓", "三方仓", "物流"],
    "Procurement": ["采购", "procurement", "采购单", "箱唛"],
    "StoreAuth": ["店铺", "store", "授权", "auth"],
}
