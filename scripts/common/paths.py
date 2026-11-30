"""
统一路径配置模块

所有脚本通过本模块获取项目目录路径，禁止在脚本中硬编码路径。

用法:
    from common.paths import PROJECT_ROOT, KNOWLEDGE_DIR, REQUIREMENTS_DIR
"""

from pathlib import Path

try:
    from scripts.config import kb_root, output_root
except ModuleNotFoundError as exc:
    if exc.name != "scripts":
        raise
    from config import kb_root, output_root

# ---------------------------------------------------------------------------
# 项目根目录（本文件位于 scripts/common/，向上回溯 3 级到达项目根）
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).parent.parent.parent.resolve()

# ---------------------------------------------------------------------------
# 三层知识目录
# ---------------------------------------------------------------------------
RAW_KNOWLEDGE_DIR = PROJECT_ROOT / "raw-knowledge"          # L1: 原始资料层
KNOWLEDGE_DIR = kb_root()                                  # L2: 蒸馏知识层
REFERENCES_KNOWLEDGE_DIR = (
    PROJECT_ROOT / "test-case-writer-skill" / "references" / "knowledge"
)                                                           # L3: 技能基线层

# ---------------------------------------------------------------------------
# 需求输入与工作区
# ---------------------------------------------------------------------------
INPUT_DIR = PROJECT_ROOT / "input"                          # 原始 PRD/技术方案输入
REQUIREMENTS_DIR = output_root()                            # REQ-XXX 工作区

# ---------------------------------------------------------------------------
# 技能目录
# ---------------------------------------------------------------------------
SKILL_DIR = PROJECT_ROOT / "test-case-writer-skill"
REFERENCES_DIR = SKILL_DIR / "references"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

# ---------------------------------------------------------------------------
# 常用子路径快捷方式
# ---------------------------------------------------------------------------
INPUT_PRD_DIR = INPUT_DIR / "prd"
INPUT_TECH_DESIGN_DIR = INPUT_DIR / "tech-design"
INPUT_IMAGES_DIR = INPUT_DIR / "images"

# knowledge/ 子目录（L2）
KNOWLEDGE_STATE_MACHINES = KNOWLEDGE_DIR / "state-machines"
KNOWLEDGE_BUSINESS_ENTITIES = KNOWLEDGE_DIR / "business-entities"
KNOWLEDGE_API_PATTERNS = KNOWLEDGE_DIR / "api-patterns"
KNOWLEDGE_DATA_SAMPLES = KNOWLEDGE_DIR / "data-samples"
KNOWLEDGE_DEFECT_ROOT_CAUSES = KNOWLEDGE_DIR / "defect-root-causes"
KNOWLEDGE_TEST_METHODS = KNOWLEDGE_DIR / "test-methods"
KNOWLEDGE_PLATFORMS = KNOWLEDGE_DIR / "platforms"
KNOWLEDGE_EXTRACTION_REPORTS = KNOWLEDGE_DIR / "extraction-reports"

# ---------------------------------------------------------------------------
# 向后兼容（旧 knowledgebase/ 已废弃，统一指向 knowledge/）
# ---------------------------------------------------------------------------
# 脚本中若曾使用 knowledgebase/ 作为 KB_ROOT，请改用 KNOWLEDGE_DIR
KB_ROOT = KNOWLEDGE_DIR  # 向后兼容别名


def ensure_dirs():
    """确保所有关键目录存在（用于初始化或调试）"""
    dirs = [
        RAW_KNOWLEDGE_DIR,
        KNOWLEDGE_DIR,
        REFERENCES_KNOWLEDGE_DIR,
        INPUT_DIR,
        REQUIREMENTS_DIR,
        KNOWLEDGE_STATE_MACHINES,
        KNOWLEDGE_BUSINESS_ENTITIES,
        KNOWLEDGE_API_PATTERNS,
        KNOWLEDGE_DATA_SAMPLES,
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
    return dirs
