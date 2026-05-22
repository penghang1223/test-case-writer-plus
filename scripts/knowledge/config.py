"""知识蒸馏共享配置（已迁移至 common.paths，本文件保留向后兼容）"""
import sys
from pathlib import Path

# 确保 common 包可导入
sys.path.insert(0, str(Path(__file__).parent.parent))
from common.paths import (
    PROJECT_ROOT,
    KNOWLEDGE_DIR as KB_ROOT,
    REFERENCES_KNOWLEDGE_DIR as SKILL_KB_ROOT,
    RAW_KNOWLEDGE_DIR,
)

# 原始资料目录（L1）
RAW_DIRS = {
    "business_knowledge": RAW_KNOWLEDGE_DIR / "99-common" / "08-需求文档",
    "tech_operations": RAW_KNOWLEDGE_DIR / "99-common" / "09-技术方案",
    "tech_knowledge": RAW_KNOWLEDGE_DIR / "99-common" / "13-参考资料",
    "product": RAW_KNOWLEDGE_DIR / "01-product",
    "order": RAW_KNOWLEDGE_DIR / "02-order",
    "procurement": RAW_KNOWLEDGE_DIR / "03-procurement",
    "inventory": RAW_KNOWLEDGE_DIR / "04-inventory",
    "customer_service": RAW_KNOWLEDGE_DIR / "05-customer-service",
    "data": RAW_KNOWLEDGE_DIR / "06-data",
    "finance": RAW_KNOWLEDGE_DIR / "07-finance",
}

# 旧 knowledgebase/ dump 目录（已废弃，仅用于遗留数据检测）
LEGACY_DUMP_DIRS = [
    PROJECT_ROOT / "knowledgebase" / "01-UpSeller业务知识库",
    PROJECT_ROOT / "knowledgebase" / "01-UpSeller业务知识库-备用运营",
    PROJECT_ROOT / "knowledgebase" / "02-UpSeller技术运营知识库",
]

# 核心知识目录（L2 knowledge/ 下的子目录）
CORE_DIRS = [
    "business-entities", "api-patterns", "data-samples",
    "defect-root-causes", "test-methods", "engineering",
    "business", "postmortems", "extraction-reports",
    "platforms", "state-machines",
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
