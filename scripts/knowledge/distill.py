#!/usr/bin/env python3
"""
知识蒸馏器
从 _raw/ 原始文档中提取结构化知识，合并到 Wiki 文件。

用法:
    python scripts/knowledge/distill.py --dry-run       # 预览
    python scripts/knowledge/distill.py --all           # 处理全部
    python scripts/knowledge/distill.py --entity Order  # 仅处理 Order 相关
    python scripts/knowledge/distill.py --report        # 生成报告
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import lib
from config import KB_ROOT, RAW_DIRS, ENTITY_KEYWORDS


class DistillationResult:
    """蒸馏结果"""
    def __init__(self):
        self.new_entities = []
        self.updated_entities = []
        self.new_apis = []
        self.updated_apis = []
        self.skipped = []
        self.errors = []

    def summary(self):
        return (
            f"新实体: {len(self.new_entities)}, "
            f"更新实体: {len(self.updated_entities)}, "
            f"新API: {len(self.new_apis)}, "
            f"更新API: {len(self.updated_apis)}, "
            f"跳过: {len(self.skipped)}, "
            f"错误: {len(self.errors)}"
        )


def detect_entity_type(text, filename):
    """检测文档属于哪种实体类型"""
    content = (text + " " + filename).lower()
    # 计算匹配分数，返回得分最高的
    scores = {}
    for entity_name, keywords in ENTITY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw.lower() in content)
        if score > 0:
            scores[entity_name] = score
    if not scores:
        return None
    return max(scores, key=scores.get)


def extract_rules_from_doc(text):
    """从文档中提取业务规则"""
    rules = []
    for yaml_block in lib.extract_yaml_blocks(text):
        rule = {}
        for line in yaml_block.split("\n"):
            line = line.strip()
            if line.startswith("rule_id:"):
                rule["id"] = line.split(":", 1)[1].strip()
            elif line.startswith("name:"):
                rule["name"] = line.split(":", 1)[1].strip()
            elif line.startswith("-") and any(kw in line for kw in ["校验", "检查", "禁止", "必须", "不能"]):
                rule.setdefault("checks", []).append(line.lstrip("- ").strip())
        if rule.get("id") or rule.get("name"):
            rules.append(rule)
    return rules


def extract_api_definitions(text):
    """从文档中提取 API 定义"""
    apis = []
    # 匹配表格中的 API 行
    for table in lib.extract_tables(text):
        if len(table) < 2:
            continue
        header = " ".join(table[0]).lower()
        if any(kw in header for kw in ["接口", "api", "方法", "path", "路径", "请求"]):
            for row in table[1:]:
                if len(row) >= 3:
                    apis.append({
                        "name": row[0],
                        "method": row[1] if len(row) > 1 else "",
                        "path": row[2] if len(row) > 2 else "",
                        "desc": row[3] if len(row) > 3 else "",
                    })
    # 也匹配文本中的 API 路径
    for m in re.finditer(r'(GET|POST|PUT|DELETE)\s+(/\S+)', text):
        apis.append({
            "name": "",
            "method": m.group(1),
            "path": m.group(2),
            "desc": "",
        })
    return apis


def extract_field_definitions(text):
    """从文档中提取字段定义"""
    fields = []
    for table in lib.extract_tables(text):
        if len(table) < 2:
            continue
        header = " ".join(table[0])
        if any(kw in header for kw in ["字段", "field", "列", "属性"]):
            for row in table[1:]:
                if len(row) >= 2:
                    fields.append({
                        "name": row[0],
                        "type": row[1] if len(row) > 1 else "",
                        "required": row[2] if len(row) > 2 else "",
                        "desc": row[3] if len(row) > 3 else row[1],
                    })
    return fields


def merge_entity_content(existing_content, new_content, entity_name, source_path):
    """增量合并实体内容 — 仅提取结构化数据（表格、规则、场景），不全文追加。
    如果新内容无知识贡献，返回 None。"""
    now = datetime.now().strftime("%Y-%m-%d")

    existing_fm = lib.parse_frontmatter(existing_content)
    existing_sections = lib.extract_sections(existing_content)

    # 从新内容中提取结构化数据
    new_tables = lib.extract_tables(new_content)
    new_rules = extract_rules_from_doc(new_content)
    new_scenarios = lib.extract_test_scenarios(new_content)

    # 如果没有任何结构化数据，跳过此文件（不更新 source_req）
    if not new_tables and not new_rules and not new_scenarios:
        return None

    has_changes = False

    # 合并 sections
    merged_sections = dict(existing_sections)

    # 追加新表格到"数据库表结构" section
    if new_tables:
        table_section = merged_sections.get("数据库表结构", "")
        for table in new_tables[:3]:  # 最多取 3 个表格
            table_md = "\n".join("| " + " | ".join(row) + " |" for row in table)
            if table_md not in table_section:
                table_section += "\n\n" + table_md
                has_changes = True
        merged_sections["数据库表结构"] = table_section.strip()

    # 追加新规则到"核心业务规则" section
    if new_rules:
        rule_section = merged_sections.get("核心业务规则", "")
        for rule in new_rules[:5]:
            rule_line = f"- [{rule.get('id', '')}] {rule.get('name', '')}"
            if rule_line not in rule_section:
                rule_section += f"\n{rule_line}"
                has_changes = True
        merged_sections["核心业务规则"] = rule_section.strip()

    # 追加新场景到"常见测试场景" section
    if new_scenarios:
        scenario_section = merged_sections.get("常见测试场景", "")
        for s in new_scenarios[:5]:
            if s not in scenario_section:
                scenario_section += f"\n- {s}"
                has_changes = True
        merged_sections["常见测试场景"] = scenario_section.strip()

    if not has_changes:
        return None  # 所有内容都已存在，无需更新

    # 重建文件
    lines = []
    lines.append("---")
    lines.append(f"entity_type: 业务实体")
    lines.append(f"platform: UpSeller")
    lines.append(f"updated_at: {now}")
    related = existing_fm.get("related_entities", "[]")
    lines.append(f"related_entities: {related}")
    lines.append(f"tags: [entity]")
    sources = existing_fm.get("source_req", "")
    if source_path.stem not in sources:
        sources = f"{sources}, {source_path.stem}".strip(", ")
    sources = cap_sources(sources)
    lines.append(f"source_req: {sources}")
    lines.append("---")
    lines.append("")
    lines.append(f"# {entity_name}")
    lines.append("")

    for title, text in merged_sections.items():
        lines.append(f"## {title}")
        lines.append(text)
        lines.append("")

    lines.append("## 关联引用")
    lines.append("<!-- backlinks auto-generated by build_knowledge_index.py -->")
    lines.append("")

    return "\n".join(lines)


def create_new_entity(content, entity_name, source_path):
    """创建新实体文件 — 仅提取关键结构化数据"""
    now = datetime.now().strftime("%Y-%m-%d")

    tables = lib.extract_tables(content)
    rules = extract_rules_from_doc(content)
    scenarios = lib.extract_test_scenarios(content)
    transitions = lib.extract_state_transitions(content)
    sections = lib.extract_sections(content)

    lines = []
    lines.append("---")
    lines.append(f"entity_type: 业务实体")
    lines.append(f"platform: UpSeller")
    lines.append(f"source_req: {source_path.stem}")
    lines.append(f"created_at: {now}")
    lines.append(f"updated_at: {now}")
    lines.append(f"risk_level: P1")
    lines.append(f"status: active")
    lines.append(f"related_entities: []")
    lines.append(f"tags: [entity]")
    lines.append(f'version: "1.0"')
    lines.append("---")
    lines.append("")
    lines.append(f"# {entity_name}")
    lines.append("")

    # 实体定义（取第一个非表格段落）
    lines.append("## 实体定义")
    for title, text in sections.items():
        if "定义" in title or "概述" in title or "说明" in title:
            lines.append(text)
            break
    lines.append("")

    # 数据库表结构
    if tables:
        lines.append("## 数据库表结构")
        for table in tables[:3]:
            table_md = "\n".join("| " + " | ".join(row) + " |" for row in table)
            lines.append(table_md)
            lines.append("")

    # 状态机
    if transitions:
        lines.append("## 状态机")
        lines.append("```mermaid")
        lines.append("stateDiagram-v2")
        for t in transitions:
            lines.append(f"    {t}")
        lines.append("```")
        lines.append("")

    # 核心业务规则
    if rules:
        lines.append("## 核心业务规则")
        for rule in rules[:10]:
            rule_line = f"- [{rule.get('id', '')}] {rule.get('name', '')}"
            checks = rule.get("checks", [])
            if checks:
                rule_line += f" ({'; '.join(checks[:2])})"
            lines.append(rule_line)
        lines.append("")

    # 测试场景
    if scenarios:
        lines.append("## 常见测试场景")
        for s in scenarios[:10]:
            lines.append(f"- {s}")
        lines.append("")

    lines.append("## 关联引用")
    lines.append("<!-- backlinks auto-generated by build_knowledge_index.py -->")
    lines.append("")

    return "\n".join(lines)


# ========== 噪声文档过滤 ==========

# 这些类型的文档只记录流程/问题，不应注入到实体知识中
NOISE_KEYWORDS = [
    "例会", "复盘", "测试例会", "会议纪要", "事故复盘", "问题复盘", "项目复盘",
    "培训", "SOP", "规范", "开发规范", "代码规范", "测试规范", "上线方案",
    "技术方案", "技评", "技术评审", "上线清单", "回滚方案", "发版", "hotfix",
    "Release train", "春节发版", "渗透测试", "安全测试", "性能测试",
    "入职", "新人", "团队管理", "述职报告", "工作地图", "里程碑",
    "调研", "竞品", "运营", "SEO", "帮助文档", "文案", "翻译",
    "AI生成", "博客", "Blog", "官网", "登录", "注册", "授权",
    "组件抽离", "公共组件", "升级vue", "Vue3", "webpack", "vite",
    "npm", "node", "内存优化", "SQL优化", "慢SQL", "性能优化",
    "APM", "监控", "巡检", "Sonar", "CI", "CD", "Jenkins",
    "K8S", "k8s", "pod", "域名", "CDN", "cos", "腾讯云",
    "cursor", "Amazon Q", "Claude", "openclaw", "OpenClaw",
    "权限申请", "账号申请", "显示器申请", "LDAP",
]

# 仅当文档包含至少一个"知识信号"时才合并到实体
KNOWLEDGE_SIGNALS = [
    "rule_id", "业务规则", "字段", "状态", "状态机", "枚举",
    "表结构", "t_order", "t_product", "t_inventory", "t_shipment", "t_sku", "数据库", "schema",
    "校验", "拦截", "必填", "限制", "约束",
    "测试场景", "Given", "When", "Then",
    "API", "接口", "path", "endpoint",
    "mermaid", "stateDiagram",
]

MAX_SOURCE_REQ = 15  # source_req 最多保留的条目数


def is_noise_doc(text, filename):
    """判断是否为纯噪声文档（会议纪要、培训、入职等无业务知识的文档）。
    放宽策略：只过滤明确无业务知识的类型，保留'上线方案'、'技评'等可能含业务规则的文件。"""
    fname_lower = filename.lower()
    # 仅过滤明确无业务知识的文件类型
    pure_noise_patterns = [
        "例会", "会议纪要", "测试例会",
        "入职", "述职", "工作地图", "里程碑",
        "cursor", "openclaw", "claude code",
        "权限申请", "账号申请", "显示器申请",
        "养号", "拉新SOP", "短信营销", "社群",
        "周报", "月报", "考勤",
    ]
    if any(pat in fname_lower for pat in pure_noise_patterns):
        return True
    # 内容中噪声关键词密度极高（4+个不同类型的噪声词）
    content_lower = (text + " " + filename).lower()
    noise_count = sum(1 for kw in NOISE_KEYWORDS if kw.lower() in content_lower)
    return noise_count >= 5


def has_knowledge_signal(text):
    """文档是否包含可提取的结构化知识信号"""
    content_lower = text.lower()
    return any(sig.lower() in content_lower for sig in KNOWLEDGE_SIGNALS)


def cap_sources(sources_str, max_items=MAX_SOURCE_REQ):
    """截断 source_req 到最大条目数"""
    if not sources_str:
        return ""
    parts = [s.strip() for s in sources_str.split(",") if s.strip()]
    if len(parts) <= max_items:
        return ", ".join(parts)
    # 保留前 max_items-1 个 + 一个汇总条目
    kept = parts[:max_items - 1]
    kept.append(f"...等{len(parts)}个来源")
    return ", ".join(kept)


def process_raw_file(file_path, result, dry_run=False):
    """处理单个原始文件"""
    try:
        content = lib.read_file_safe(file_path)
        if not content or len(content) < 100:
            result.skipped.append((file_path, "内容太短"))
            return

        # 噪声过滤：跳过会议纪要、复盘、规范等纯流程文档
        if is_noise_doc(content, file_path.name):
            result.skipped.append((file_path, "噪声文档"))
            return

        # 知识信号检查：无结构化知识则跳过
        if not has_knowledge_signal(content):
            result.skipped.append((file_path, "无知识信号"))
            return

        entity = detect_entity_type(content, file_path.name)
        if not entity:
            result.skipped.append((file_path, "未识别实体类型"))
            return

        entity_dir = "business-entities"
        entity_file = KB_ROOT / entity_dir / f"{entity}.md"

        if entity_file.exists():
            existing = lib.read_file_safe(entity_file)
            new_content = merge_entity_content(existing, content, entity, file_path)
            if new_content is None:
                result.skipped.append((file_path, "无新知识"))
                return
            result.updated_entities.append((entity, file_path))
            if not dry_run:
                entity_file.write_text(new_content, encoding="utf-8")
        else:
            new_content = create_new_entity(content, entity, file_path)
            result.new_entities.append((entity, file_path))
            if not dry_run:
                (KB_ROOT / entity_dir).mkdir(parents=True, exist_ok=True)
                entity_file.write_text(new_content, encoding="utf-8")

    except Exception as e:
        result.errors.append((file_path, str(e)))


def main():
    parser = argparse.ArgumentParser(description="知识蒸馏器")
    parser.add_argument("--dry-run", action="store_true", help="预览模式")
    parser.add_argument("--all", action="store_true", help="处理所有原始文档")
    parser.add_argument("--entity", type=str, help="仅处理指定实体相关文件")
    parser.add_argument("--report", action="store_true", help="生成蒸馏报告")
    args = parser.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")

    result = DistillationResult()

    # 收集所有要处理的文件
    files_to_process = []
    for dir_name, dir_path in RAW_DIRS.items():
        if not dir_path.exists():
            continue
        files_to_process.extend(list(dir_path.rglob("*.md")))
        files_to_process.extend(list(dir_path.rglob("*.json")))

    if not files_to_process:
        print("未发现待处理的原始文档。请先运行 clean_raw_dump.py 迁移原始文件。")
        return

    print(f"发现 {len(files_to_process)} 个待处理文件")

    for f in files_to_process:
        if args.entity:
            if args.entity.lower() not in f.name.lower() and args.entity.lower() not in f.parent.name.lower():
                continue
        process_raw_file(f, result, args.dry_run)

    print(f"\n蒸馏完成: {result.summary()}")

    if result.new_entities:
        print("\n新实体:")
        for name, path in result.new_entities:
            print(f"  + {name} (from {path.name})")

    if result.updated_entities:
        print("\n更新实体:")
        for name, path in result.updated_entities:
            print(f"  ~ {name} (from {path.name})")

    if args.report:
        report_dir = KB_ROOT / "_distilled"
        report_dir.mkdir(parents=True, exist_ok=True)
        report_path = report_dir / f"distillation-report-{datetime.now().strftime('%Y%m%d')}.md"
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"# 知识蒸馏报告\n\n")
            f.write(f"时间: {datetime.now().isoformat()}\n")
            f.write(f"模式: {'预览' if args.dry_run else '执行'}\n\n")
            f.write(f"## 统计\n\n")
            f.write(f"{result.summary()}\n\n")
            if result.new_entities:
                f.write("## 新实体\n\n")
                for name, path in result.new_entities:
                    f.write(f"- {name} (来源: {path.name})\n")
            if result.updated_entities:
                f.write("\n## 更新实体\n\n")
                for name, path in result.updated_entities:
                    f.write(f"- {name} (来源: {path.name})\n")
        print(f"\n报告: {report_path}")


if __name__ == "__main__":
    main()
