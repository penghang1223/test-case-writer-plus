#!/usr/bin/env python3
"""
XMind文件生成器 - 将测试用例直接生成为.xmind文件（支持 XMind Zen / XMind 2020+）

使用方法:
    python xmind.py <input.json> <output.xmind>
    python xmind.py <input.md> <output.xmind>
    python xmind.py <input.md> <output.xmind> --title "标题"

示例:
    python xmind.py requirements/REQ-001/test-cases.json output/test-cases.xmind
"""

import json
import re
import sys
import os
import uuid
import zipfile
from pathlib import Path
from typing import Dict, List, Any, Optional


def generate_uuid() -> str:
    """生成UUID"""
    return str(uuid.uuid4())


def create_topic(title: str, branch_folded: bool = False) -> Dict:
    """创建一个主题节点"""
    topic = {
        "id": generate_uuid(),
        "class": "topic",
        "title": title,
    }
    if branch_folded:
        topic["branch"] = "folded"
    return topic


def add_children(topic: Dict, children: List[Dict]):
    """为主题添加子节点"""
    if "children" not in topic:
        topic["children"] = {"attached": []}
    topic["children"]["attached"].extend(children)


class XMindZenGenerator:
    """XMind Zen 2020+ 格式生成器（基于 content.json）"""

    def __init__(self, title: str = "测试用例集"):
        self.title = title
        self.sheets = []
        self._create_sheet(title)

    def _create_sheet(self, title: str):
        """创建一个新的 sheet"""
        self.root_topic = {
            "id": generate_uuid(),
            "class": "topic",
            "title": title,
            "structureClass": "org.xmind.ui.map.clockwise",
        }
        self.current_sheet = {
            "id": generate_uuid(),
            "class": "sheet",
            "title": title,
            "rootTopic": self.root_topic,
        }
        self.sheets.append(self.current_sheet)

    def add_module(self, module_name: str, priority: str = "") -> Dict:
        """添加模块主题"""
        display_name = f"{module_name}" if not priority else f"{module_name} [{priority}]"
        module_topic = create_topic(display_name)
        add_children(self.root_topic, [module_topic])
        return module_topic

    def add_subgroup(self, parent: Dict, subgroup_name: str) -> Dict:
        """添加子分组"""
        subgroup_topic = create_topic(subgroup_name, branch_folded=True)
        add_children(parent, [subgroup_topic])
        return subgroup_topic

    def add_test_case(self, parent: Dict, case_id: str, case_name: str, details: Dict):
        """添加测试用例"""
        case_topic = create_topic(f"{case_id}: {case_name}", branch_folded=True)
        add_children(parent, [case_topic])

        # 添加优先级
        priority = details.get("priority", "")
        if priority:
            p_topic = create_topic(f"优先级: {priority}", branch_folded=True)
            add_children(case_topic, [p_topic])

        # 添加测试方法
        test_method = details.get("testMethod", "")
        if test_method:
            m_topic = create_topic(f"测试方法: {test_method}", branch_folded=True)
            add_children(case_topic, [m_topic])

        # 前置条件
        preconditions = details.get("preconditions", [])
        if preconditions:
            pre_topic = create_topic("前置条件", branch_folded=True)
            add_children(case_topic, [pre_topic])
            for pre in preconditions:
                p = create_topic(str(pre), branch_folded=True)
                add_children(pre_topic, [p])

        # 测试步骤
        test_steps = details.get("testSteps", [])
        if test_steps:
            steps_topic = create_topic("测试步骤", branch_folded=True)
            add_children(case_topic, [steps_topic])
            for i, step in enumerate(test_steps, 1):
                s = create_topic(f"{i}. {step}", branch_folded=True)
                add_children(steps_topic, [s])

        # 测试数据
        test_data = details.get("testData", {})
        if test_data:
            data_topic = create_topic("测试数据", branch_folded=True)
            add_children(case_topic, [data_topic])
            for key, value in test_data.items():
                d = create_topic(f"{key}: {value}", branch_folded=True)
                add_children(data_topic, [d])

        # 预期结果
        expected_results = details.get("expectedResults", [])
        if expected_results:
            exp_topic = create_topic("预期结果", branch_folded=True)
            add_children(case_topic, [exp_topic])
            for exp in expected_results:
                e = create_topic(str(exp), branch_folded=True)
                add_children(exp_topic, [e])

        # 结构化断言（Task 14：保留 type/target/operator/expected/source_refs）
        assertions = details.get("assertions", [])
        if assertions:
            ass_topic = create_topic("断言", branch_folded=True)
            add_children(case_topic, [ass_topic])
            for a in assertions:
                if isinstance(a, dict):
                    line = f"[{a.get('type','')}] {a.get('target','')} {a.get('operator','')} {a.get('expected','')}"
                    if a.get("source_refs"):
                        line += f"  (refs: {','.join(a['source_refs'])})"
                else:
                    line = str(a)
                add_children(ass_topic, [create_topic(line, branch_folded=True)])

        # 来源引用（Task 14：保留 source_refs / requirement_refs）
        source_refs = details.get("sourceRefs", [])
        req_refs = details.get("requirementRefs", [])
        if source_refs or req_refs:
            ref_topic = create_topic("来源引用", branch_folded=True)
            add_children(case_topic, [ref_topic])
            for r in source_refs:
                add_children(ref_topic, [create_topic(f"source: {r}", branch_folded=True)])
            for r in req_refs:
                add_children(ref_topic, [create_topic(f"req: {r}", branch_folded=True)])

        return case_topic

    def add_summary(self, summary: Dict):
        """添加统计汇总"""
        summary_topic = create_topic("统计汇总", branch_folded=True)
        add_children(self.root_topic, [summary_topic])

        total = summary.get("total", 0)
        if total:
            t = create_topic(f"总用例数: {total}", branch_folded=True)
            add_children(summary_topic, [t])

        for priority in ["P0", "P1", "P2", "P3"]:
            count = summary.get(priority.lower(), 0)
            if count:
                p = create_topic(f"{priority}用例数: {count}", branch_folded=True)
                add_children(summary_topic, [p])

    def save(self, output_path: str, thumbnail_png: Optional[bytes] = None):
        """保存为.xmind文件"""
        os.makedirs(os.path.dirname(os.path.abspath(output_path)) if os.path.dirname(output_path) else ".", exist_ok=True)

        content_json = json.dumps(self.sheets, ensure_ascii=False, indent=2)

        manifest = {
            "file-entries": {
                "content.json": {},
                "metadata.json": {},
            }
        }

        metadata = {
            "creator": {
                "name": "test-case-writer-plus",
                "version": "1.0"
            }
        }

        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("content.json", content_json)
            zf.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))
            zf.writestr("metadata.json", json.dumps(metadata, ensure_ascii=False, indent=2))

            # 如果有缩略图则添加
            if thumbnail_png:
                zf.writestr("Thumbnails/thumbnail.png", thumbnail_png)
                manifest["file-entries"]["Thumbnails/thumbnail.png"] = {}

        print(f"[OK] XMind文件已保存: {output_path}")


def parse_test_cases_from_json(json_path: str) -> Dict:
    """从JSON文件解析测试用例"""
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if "testCases" in data:
        return data
    if isinstance(data, list):
        return {"testCases": data, "testSuite": {"name": "测试用例集"}}
    return data


def parse_test_cases_from_md(md_path: str) -> Dict:
    """从Markdown文件解析测试用例（XMind格式Markdown）"""
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.split("\n")

    # 数据结构
    modules = {}  # {module_name: {subgroup_name: [cases]}}
    current_module = None
    current_subgroup = None
    current_case = None
    current_section = None

    # 正则匹配
    module_re = re.compile(r"^##\s+(.+)$")
    subgroup_re = re.compile(r"^###\s+(.+)$")
    case_re = re.compile(r"^-\s*(TC[-A-Z0-9]+(?:-P[0-3])?)[：:]\s*(.+)$")
    point_re = re.compile(r"^-\s*\*\*\[(P[0-3])\]\s*(.+?)\*\*\s*$")
    # attr_re: 匹配 - **字段**: 值 或 - **字段**： (值可为空)
    attr_re = re.compile(r"^-\s*\*\*(.+?)\*\*[：:]?\s*(.*)$")
    content_re = re.compile(r"^\s+(\d+)\.\s+(.+)$")

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # 模块标题
        m = module_re.match(stripped)
        if m:
            current_module = m.group(1).strip() if m.lastindex else m.group(0).strip()
            if current_module not in modules:
                modules[current_module] = {}
            current_subgroup = None
            current_case = None
            i += 1
            continue

        # 子分组标题
        m = subgroup_re.match(stripped)
        if m:
            current_subgroup = m.group(1).strip()
            if current_module and current_module in modules:
                if current_subgroup not in modules[current_module]:
                    modules[current_module][current_subgroup] = []
            current_case = None
            i += 1
            continue

        # 用例标题
        m = case_re.match(stripped)
        point = point_re.match(stripped)
        if m or point:
            case_id = m.group(1) if m else f"TC-POINT-{i + 1}"
            case_name = m.group(2) if m else point.group(2)
            current_case = {
                "id": case_id,
                "name": case_name,
                "priority": point.group(1) if point else "",
                "testMethod": "",
                "preconditions": [],
                "testSteps": [],
                "testData": {},
                "expectedResults": [],
            }
            current_section = None
            if current_module and current_subgroup:
                modules[current_module][current_subgroup].append(current_case)
            elif current_module:
                if "默认分组" not in modules[current_module]:
                    modules[current_module]["默认分组"] = []
                modules[current_module]["默认分组"].append(current_case)
            i += 1
            continue

        # 用例属性
        if current_case:
            point_id = re.match(r"^-\s*用例[：:]\s*(TC-[\w-]+)$", stripped)
            if point_id:
                current_case["id"] = point_id.group(1)
                i += 1
                continue
            if stripped.startswith("- ✅ "):
                current_case["expectedResults"].append(stripped.removeprefix("- ✅ "))
                i += 1
                continue
            m = attr_re.match(stripped)
            if m:
                key = m.group(1)
                value = m.group(2)
                if key == "优先级":
                    current_case["priority"] = value
                elif key == "测试方法":
                    current_case["testMethod"] = value
                elif value and (key == "预期结果" or key.startswith("断言")):
                    current_case["expectedResults"].append(value)
                else:
                    current_section = key
                i += 1
                continue

            # 章节标题（无冒号内容，如 **前置条件**）
            section_match = re.match(r'^-\s*\*\*(.+?)\*\*[：:]?$', stripped)
            if section_match:
                current_section = section_match.group(1)
                i += 1
                continue

            # 收集前置条件、预期结果等内容
            if stripped.startswith("-") and not case_re.match(stripped):
                content = stripped[1:].strip()
                if current_section == "前置条件":
                    current_case["preconditions"].append(content)
                elif current_section == "预期结果":
                    current_case["expectedResults"].append(content)
                elif current_section == "测试数据":
                    if ":" in content or "：" in content:
                        parts = re.split(r'[:：]', content, 1)
                        current_case["testData"][parts[0].strip()] = parts[1].strip()
                i += 1
                continue

            # 测试步骤（带序号）
            m = content_re.match(line)
            if m and current_section == "测试步骤":
                current_case["testSteps"].append(m.group(2))
                i += 1
                continue
            # 测试步骤（无序号，以-开头）
            if stripped.startswith("-") and current_section == "测试步骤" and not case_re.match(stripped):
                current_case["testSteps"].append(stripped[1:].strip())
                i += 1
                continue

        i += 1

    return {
        "modules": modules,
        "testSuite": {"name": "测试用例集"},
    }


def generate_xmind_from_cases(case_dicts: List[Dict], output_path: str, title: str = "测试用例集"):
    """从 Canonical TestCase dict 列表直接生成 XMind（Task 14）。

    不反向解析 Markdown；保留 case ID、优先级、source_refs、结构化断言。
    """
    generator = XMindZenGenerator(title)
    # 按 module 分组
    modules: Dict[str, List[Dict]] = {}
    for c in case_dicts:
        modules.setdefault(c.get("module", "未分类"), []).append(c)

    for module_name, cases in modules.items():
        priorities = {c.get("priority", "") for c in cases}
        mod = generator.add_module(module_name, priority="/".join(sorted(p for p in priorities if p)))
        for c in cases:
            details = {
                "priority": c.get("priority", ""),
                "preconditions": c.get("preconditions", []),
                "testSteps": [s.get("action", str(s)) for s in c.get("steps", [])],
                "testData": c.get("test_data") or {},
                "assertions": c.get("assertions", []),
                "sourceRefs": c.get("source_refs", []),
                "requirementRefs": c.get("requirement_refs", []),
            }
            generator.add_test_case(mod, c.get("id", ""), c.get("title", ""), details)
    generator.save(output_path)
    return output_path


def generate_xmind_from_md_structure(data: Dict, output_path: str, title: str = "测试用例集"):
    """从Markdown结构生成XMind文件"""
    modules = data.get("modules", {})

    generator = XMindZenGenerator(title)

    total_cases = 0
    priority_counts = {"P0": 0, "P1": 0, "P2": 0, "P3": 0}

    for module_name, subgroups in modules.items():
        # 计算模块最高优先级
        module_priority = ""
        for p in ["P0", "P1", "P2", "P3"]:
            for subgroup_name, cases in subgroups.items():
                for case in cases:
                    if case.get("priority") == p:
                        module_priority = p
                        break
                if module_priority:
                    break
            if module_priority:
                break

        module_topic = generator.add_module(module_name, module_priority)

        for subgroup_name, cases in subgroups.items():
            if not cases:
                continue

            # 如果子分组名不是"默认分组"，则创建子分组节点
            if subgroup_name != "默认分组":
                subgroup_topic = generator.add_subgroup(module_topic, subgroup_name)
                parent = subgroup_topic
            else:
                parent = module_topic

            for case in cases:
                generator.add_test_case(
                    parent,
                    case["id"],
                    case["name"],
                    case,
                )
                total_cases += 1
                p = case.get("priority", "P3")
                if p in priority_counts:
                    priority_counts[p] += 1

    # 添加统计汇总
    summary = {"total": total_cases}
    summary.update({k.lower(): v for k, v in priority_counts.items()})
    generator.add_summary(summary)

    generator.save(output_path)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="将测试用例转换为XMind文件（XMind Zen 2020+ 格式）")
    parser.add_argument("input", help="输入文件路径 (.json 或 .md)")
    parser.add_argument("output", help="输出XMind文件路径 (.xmind)")
    parser.add_argument("--title", "-t", help="思维导图标题", default="测试用例集")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[错误] 输入文件不存在: {args.input}")
        sys.exit(1)

    input_ext = Path(args.input).suffix.lower()

    if input_ext == ".json":
        data = parse_test_cases_from_json(args.input)
        # TODO: JSON格式生成（保持兼容）
        print("[错误] JSON格式暂不支持，请使用Markdown格式")
        sys.exit(1)
    elif input_ext == ".md":
        data = parse_test_cases_from_md(args.input)
        generate_xmind_from_md_structure(data, args.output, args.title)
    else:
        print(f"[错误] 不支持的输入格式: {input_ext}")
        print("支持的格式: .md")
        sys.exit(1)

    print(f"\n[完成] XMind文件生成完成: {args.output}")


if __name__ == "__main__":
    main()
