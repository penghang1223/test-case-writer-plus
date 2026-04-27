#!/usr/bin/env python3
"""
知识库精华提取器
从核心知识文件中提取写用例真正需要的信息，生成精简版 knowledge-core.md

用法:
    python knowledge_distiller.py
"""

import re
from pathlib import Path

KB_ROOT = Path(__file__).parent.parent / "knowledgebase"
OUTPUT = KB_ROOT / "_distilled" / "knowledge-core.md"


def read_file(rel_path):
    path = KB_ROOT / rel_path
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="ignore")


def extract_yaml_block(content):
    """提取 YAML frontmatter"""
    if not content.startswith("---"):
        return {}
    end = content.find("---", 3)
    if end < 0:
        return {}
    yaml_text = content[3:end].strip()
    result = {}
    for line in yaml_text.split("\n"):
        if ":" in line and not line.strip().startswith("-"):
            k, v = line.split(":", 1)
            result[k.strip()] = v.strip()
    return result


def remove_yaml(content):
    """去掉 YAML frontmatter"""
    if content.startswith("---"):
        end = content.find("---", 3)
        if end >= 0:
            return content[end + 3:].strip()
    return content


def strip_obsidian_links(text):
    """去掉 Obsidian 双向链接 [[xxx]]"""
    return re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', r'\1', text)


def strip_mermaid(text):
    """去掉 mermaid 代码块，保留关键状态描述"""
    def repl(m):
        inner = m.group(1)
        lines = []
        for line in inner.split("\n"):
            line = line.strip()
            if "-->" in line and not line.startswith("stateDiagram"):
                lines.append(line)
        return "\n".join(lines) if lines else ""
    return re.sub(r'```mermaid\n(.*?)```', repl, text, flags=re.DOTALL)


def extract_sections(text):
    """按二级标题提取章节"""
    sections = {}
    current = None
    buffer = []
    for line in text.split("\n"):
        m = re.match(r'^##\s+(.+)$', line)
        if m:
            if current:
                sections[current] = "\n".join(buffer).strip()
            current = m.group(1).strip()
            buffer = []
        elif current:
            buffer.append(line)
    if current:
        sections[current] = "\n".join(buffer).strip()
    return sections


def extract_table(text, max_rows=20):
    """提取 Markdown 表格内容，返回行列表"""
    lines = text.split("\n")
    rows = []
    in_table = False
    for line in lines:
        if line.strip().startswith("|") and "---" not in line:
            cells = [c.strip() for c in line.split("|")[1:-1]]
            if cells and any(cells):
                rows.append(cells)
    return rows[:max_rows]


def extract_yaml_rules(text):
    """提取 ```yaml ... ``` 块中的规则"""
    rules = []
    for m in re.finditer(r'```yaml\n(.*?)```', text, re.DOTALL):
        block = m.group(1).strip()
        rule_id = ""
        name = ""
        checks = []
        for line in block.split("\n"):
            line = line.strip()
            if line.startswith("rule_id:"):
                rule_id = line.split(":", 1)[1].strip()
            elif line.startswith("name:"):
                name = line.split(":", 1)[1].strip()
            elif line.startswith("-") and ("校验" in line or "检查" in line or ">=" in line or "==" in line or "禁止" in line):
                checks.append(line.lstrip("- ").strip())
        if rule_id or name:
            rules.append((rule_id, name, checks))
    return rules


def extract_state_machine(text):
    """从 mermaid 或文字中提取状态机"""
    states = []
    transitions = []

    # 从 mermaid 提取
    for m in re.finditer(r'```mermaid\n(.*?)```', text, re.DOTALL):
        inner = m.group(1)
        for line in inner.split("\n"):
            line = line.strip()
            if "-->" in line and not line.startswith("stateDiagram"):
                transitions.append(line)

    # 从表格提取
    for m in re.finditer(r'###\s+(.*状态.*)\n\n\|(.+?)\|', text, re.DOTALL):
        table_text = m.group(0)
        rows = extract_table(table_text)
        if rows:
            for row in rows[1:]:
                if len(row) >= 2:
                    states.append(f"{row[0]}: {row[1]}")

    return transitions, states


def extract_test_scenarios(text):
    """提取测试场景列表"""
    scenarios = []
    in_section = False
    for line in text.split("\n"):
        if "测试场景" in line or "测试关注点" in line:
            in_section = True
            continue
        if in_section and line.strip().startswith("## "):
            break
        if in_section and re.match(r'^\d+\.\s+\*\*(.*?)\*\*', line.strip()):
            m = re.match(r'^\d+\.\s+\*\*(.*?)\*\*\s*-?\s*(.*)', line.strip())
            if m:
                scenarios.append(f"{m.group(1)}: {m.group(2)}")
            else:
                scenarios.append(line.strip().lstrip("1234567890. "))
        elif in_section and line.strip().startswith("-"):
            scenarios.append(line.strip().lstrip("- "))
    return scenarios[:10]


def distill_entity(file_path, entity_name):
    """提炼业务实体"""
    content = read_file(file_path)
    if not content:
        return ""

    yaml_meta = extract_yaml_block(content)
    body = remove_yaml(content)
    body = strip_obsidian_links(body)

    sections = extract_sections(body)
    lines = [f"### {entity_name}"]

    # 风险等级
    risk = yaml_meta.get("risk_level", "")
    if risk:
        lines.append(f"**风险等级**: {risk}")

    # 状态机
    transitions, states = extract_state_machine(body)
    if transitions:
        lines.append(f"**状态流转**: {', '.join(transitions[:5])}")
    if states:
        lines.append(f"**状态定义**: {', '.join(states[:8])}")

    # 核心规则
    rules = extract_yaml_rules(body)
    if rules:
        lines.append("**核心规则**:")
        for rid, name, checks in rules[:5]:
            rule_text = f"- [{rid}] {name}" if rid else f"- {name}"
            if checks:
                rule_text += f" ({'; '.join(checks[:2])})"
            lines.append(rule_text)

    # 关键字段（从表格提取）
    for section_title, section_text in sections.items():
        if "字段" in section_title or "表结构" in section_title:
            rows = extract_table(section_text, max_rows=15)
            if rows and len(rows) > 1:
                lines.append("**关键字段**:")
                for row in rows[1:10]:
                    if len(row) >= 2:
                        field = row[0]
                        desc = row[3] if len(row) > 3 else row[1]
                        lines.append(f"  - {field}: {desc}")
            break

    # 测试场景
    scenarios = extract_test_scenarios(body)
    if scenarios:
        lines.append("**P0测试场景**:")
        for s in scenarios[:5]:
            lines.append(f"  - {s}")

    lines.append("")
    return "\n".join(lines)


def distill_defects():
    """提炼缺陷根因"""
    content = read_file("05-缺陷根因/defect-root-causes.md")
    if not content:
        return ""

    body = remove_yaml(content)
    body = strip_obsidian_links(body)

    lines = ["## 2. 缺陷根因模式\n"]
    lines.append("| ID | 根因类别 | 风险 | 写用例时必须覆盖 |")
    lines.append("|----|---------|------|----------------|")

    # 提取根因索引表
    for m in re.finditer(r'\|\s*(RC-\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(P\d)\s*\|', body):
        rc_id = m.group(1)
        category = m.group(2).strip()
        pattern = m.group(3).strip()
        freq = m.group(4).strip()
        risk = m.group(5)
        lines.append(f"| {rc_id} | {category} | {risk} | {freq} |")

    # 提取每个根因的关键检查点
    lines.append("")
    for m in re.finditer(r'###\s+(RC-\d+)\s+(.+?)\n(.*?)(?=###|##\s|$)', body, re.DOTALL):
        rc_id = m.group(1)
        category = m.group(2).strip()
        section = m.group(3)

        # 提取 Pattern 对应规则
        checks = []
        in_pattern = False
        for line in section.split("\n"):
            if "Pattern" in line and "强制覆盖" in line:
                in_pattern = True
                continue
            if in_pattern and line.strip().startswith("-"):
                checks.append(line.strip().lstrip("- "))
            elif in_pattern and line.strip().startswith("##"):
                break

        if checks:
            lines.append(f"**{rc_id} {category}**: {'; '.join(checks[:3])}")

    lines.append("")
    return "\n".join(lines)


def distill_apis():
    """提炼 API 模式"""
    content = read_file("02-API模式/upseller-apis.md")
    if not content:
        return ""

    body = remove_yaml(content)
    body = strip_obsidian_links(body)

    lines = ["## 3. API 规范\n"]

    # 通用接口模式
    lines.append("### 通用模式")
    lines.append("- 列表查询: GET/POST /api/{module}/list, 分页(page/size), 响应{total,pages,records}")
    lines.append("- 详情查询: GET /api/{module}/detail, 参数id")
    lines.append("- 创建/更新: POST /api/{module}/create|update")
    lines.append("- 删除: POST /api/{module}/delete|remove, 参数id或ids[]")
    lines.append("")

    # 状态码
    lines.append("### 响应状态码")
    lines.append("| code | 含义 |")
    lines.append("|------|------|")
    lines.append("| 0 | 成功 |")
    lines.append("| 400 | 请求参数错误 |")
    lines.append("| 401 | 未授权 |")
    lines.append("| 403 | 无权限 |")
    lines.append("| 404 | 资源不存在 |")
    lines.append("| 500 | 服务器错误 |")
    lines.append("| 503 | 服务暂不可用 |")
    lines.append("")

    # 字段命名规范
    lines.append("### 字段命名规范")
    lines.append("| 业务含义 | 字段名 | 类型 |")
    lines.append("|----------|--------|------|")
    lines.append("| 订单ID | orderId | string |")
    lines.append("| SKU | skuId | string |")
    lines.append("| 产品ID | itemId | string |")
    lines.append("| 仓库ID | warehouseId | string |")
    lines.append("| 数量 | quantity | integer |")
    lines.append("| 价格 | price/amount | decimal |")
    lines.append("| 状态 | status/state | integer/enum |")
    lines.append("| 创建时间 | createTime | datetime |")
    lines.append("| 更新时间 | updateTime | datetime |")
    lines.append("")

    # 分页测试关注点
    lines.append("### 分页测试边界")
    lines.append("- page=0(边界), page=1(正常), page=最大值")
    lines.append("- size=0(边界), size=100(最大), size=101(超限)")
    lines.append("- sort=不存在字段, order=非法值(非asc/desc)")
    lines.append("")

    return "\n".join(lines)


def distill_platform_rules():
    """提炼平台不变性规则"""
    # 从各个实体文件中提取核心不变性
    invariants = []

    # 订单规则
    order = read_file("01-业务实体/Order.md")
    order_rules = extract_yaml_rules(order)
    for rid, name, checks in order_rules:
        if "禁止" in name or "不能" in str(checks) or "校验" in name:
            invariants.append(f"[订单] {name}")

    # 库存规则
    inv = read_file("01-业务实体/Inventory.md")
    inv_rules = extract_yaml_rules(inv)
    for rid, name, checks in inv_rules:
        invariants.append(f"[库存] {name}")

    # 促销规则
    prm = read_file("01-业务实体/Promotion.md")
    prm_rules = extract_yaml_rules(prm)
    for rid, name, checks in prm_rules:
        invariants.append(f"[促销] {name}")

    lines = ["## 4. 平台不变性约束\n"]
    for inv in invariants:
        lines.append(f"- {inv}")

    # 补充一些已知的不变性
    lines.append("- [库存] 库存不能为负数 (availableQty >= 0, occupiedQty >= 0)")
    lines.append("- [库存] totalQty = availableQty + occupiedQty")
    lines.append("- [促销] end_time 必须 > start_time")
    lines.append("- [促销] 延续截止时间最长3年")
    lines.append("")

    return "\n".join(lines)


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    parts = [
        "# 知识库精华版（测试用例生成专用）",
        "",
        "> 自动提取自 knowledgebase 核心文件",
        f"> 生成时间: {__import__('datetime').datetime.now().isoformat()}",
        "> 更新方式: 运行 `python scripts/knowledge_distiller.py`",
        "",
        "---",
        "",
    ]

    # 1. 业务实体
    parts.append("## 1. 业务实体\n")
    parts.append(distill_entity("01-业务实体/Order.md", "1.1 订单 (Order)"))
    parts.append(distill_entity("01-业务实体/Inventory.md", "1.2 库存 (Inventory)"))
    parts.append(distill_entity("01-业务实体/Promotion.md", "1.3 促销 (Promotion)"))

    # 2. 缺陷根因
    parts.append(distill_defects())

    # 3. API 规范
    parts.append(distill_apis())

    # 4. 平台不变性
    parts.append(distill_platform_rules())

    # 合并
    content = "\n".join(parts)
    OUTPUT.write_text(content, encoding="utf-8")

    lines_count = len(content.split("\n"))
    print(f"[完成] 知识库精华版已生成: {OUTPUT}")
    print(f"[统计] 总行数: {lines_count}")
    print(f"[使用] 写用例时直接加载此文件即可，无需查询原始知识库")


if __name__ == "__main__":
    main()
