#!/usr/bin/env python3
"""
XMind文件生成器 - 将测试用例直接生成为.xmind文件

使用方法:
    python xmind_generator.py <input.json> <output.xmind>
    python xmind_generator.py <input.md> <output.xmind>

示例:
    python xmind_generator.py requirements/REQ-001/test-cases.json output/test-cases.xmind
"""

import json
import re
import sys
import os
from pathlib import Path
from typing import Dict, List, Any, Optional

try:
    import xmind
    from xmind.core import workbook, saver
    from xmind.core.topic import TopicElement
except ImportError:
    print("[错误] 请先安装xmind库: pip install xmind")
    sys.exit(1)


class XMindGenerator:
    """XMind文件生成器"""

    # 优先级对应的图标
    PRIORITY_MARKERS = {
        'P0': 'priority-1',  # 红色
        'P1': 'priority-2',  # 橙色
        'P2': 'priority-3',  # 黄色
        'P3': 'priority-4',  # 绿色
    }

    # 测试方法对应的图标
    METHOD_MARKERS = {
        '场景法': 'symbol-right',
        '边界值': 'symbol-exclamation',
        '等价类': 'symbol-question',
        '状态迁移': 'symbol-number',
        '错误推测': 'symbol-minus',
        '并发测试': 'symbol-star',
        '幂等性': 'symbol-refresh',
        '安全测试': 'symbol-lock',
    }

    def __init__(self, title: str = "测试用例集"):
        self.title = title
        # 从模板加载工作簿
        import xmind
        template_path = self._get_template_path()
        self.workbook = xmind.load(template_path)
        self.sheet = self.workbook.getPrimarySheet()
        self.sheet.setTitle(title)
        self.root_topic = self.sheet.getRootTopic()
        self.root_topic.setTitle(title)

    def _get_template_path(self) -> str:
        """获取模板文件路径"""
        # 尝试多个可能的路径
        possible_paths = [
            # 相对于脚本的路径
            os.path.join(os.path.dirname(__file__), '..', 'test-case-writer-plus', 'assets', 'template.xmind'),
            os.path.join(os.path.dirname(__file__), '..', 'assets', 'template.xmind'),
            # 相对于当前工作目录
            'test-case-writer-plus/assets/template.xmind',
            'assets/template.xmind',
            'template.xmind',
        ]

        for path in possible_paths:
            if os.path.exists(path):
                return path

        # 如果没有找到，创建临时模板
        return self._create_temp_template()

    def _create_temp_template(self) -> str:
        """创建临时模板文件"""
        import tempfile
        import zipfile

        temp_dir = tempfile.gettempdir()
        template_path = os.path.join(temp_dir, 'xmind_template.xmind')

        content_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<xmap-content version="2.0" xmlns="urn:xmind:xmap:xmlns:content:2.0">
  <sheet id="1">
    <topic id="2" structure-class="org.xmind.ui.logic.right">
      <title>测试用例集</title>
    </topic>
  </sheet>
</xmap-content>
'''

        manifest_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest xmlns="urn:xmind:xmap:xmlns:manifest:1.0" version="1.0">
  <file-entry full-path="content.xml" media-type="text/xml"/>
</manifest>
'''

        meta_xml = '''<?xml version="1.0" encoding="UTF-8"?>
<meta xmlns="urn:xmind:xmap:xmlns:meta:2.0" version="2.0">
  <Creator>
    <Name>XMind</Name>
    <Version>8.0</Version>
  </Creator>
</meta>
'''

        with zipfile.ZipFile(template_path, 'w') as zf:
            zf.writestr('content.xml', content_xml)
            zf.writestr('META-INF/manifest.xml', manifest_xml)
            zf.writestr('meta.xml', meta_xml)

        return template_path

    def set_root_style(self):
        """设置根主题样式"""
        # 设置根主题为中心主题样式
        self.root_topic.setAttribute('structure-class', 'org.xmind.ui.logic.right')

    def add_module(self, module_name: str, priority: str = "") -> TopicElement:
        """添加模块主题"""
        module_topic = self.root_topic.addSubTopic()

        # 如果有优先级，添加标记
        if priority and priority in self.PRIORITY_MARKERS:
            module_name = f"[{priority}] {module_name}"
            module_topic.addMarker(self.PRIORITY_MARKERS[priority])

        module_topic.setTitle(module_name)
        module_topic.setAttribute('structure-class', 'org.xmind.ui.logic.right')

        # 设置样式 - 使用不同颜色区分优先级
        style_id = self._get_module_style(priority)
        if style_id:
            module_topic.setAttribute('style-id', style_id)

        return module_topic

    def _get_module_style(self, priority: str) -> Optional[str]:
        """根据优先级获取样式ID"""
        # XMind内置样式ID
        styles = {
            'P0': 'red',  # 红色 - 最重要
            'P1': 'orange',  # 橙色
            'P2': 'yellow',  # 黄色
            'P3': 'green',  # 绿色
        }
        return styles.get(priority)

    def add_subgroup(self, parent: TopicElement, subgroup_name: str) -> TopicElement:
        """添加子分组"""
        subgroup_topic = parent.addSubTopic()
        subgroup_topic.setTitle(subgroup_name)
        return subgroup_topic

    def add_test_case(self, parent: TopicElement, test_case: Dict) -> TopicElement:
        """添加测试用例"""
        case_id = test_case.get('id', 'TC-UNKNOWN')
        case_name = test_case.get('name', '未命名用例')
        priority = test_case.get('priority', 'P3')
        test_method = test_case.get('testMethod', '')

        # 创建用例主题
        case_topic = parent.addSubTopic()
        case_topic.setTitle(f"{case_id}: {case_name}")

        # 添加优先级标记
        if priority in self.PRIORITY_MARKERS:
            case_topic.addMarker(self.PRIORITY_MARKERS[priority])

        # 添加测试方法标记
        for method, marker in self.METHOD_MARKERS.items():
            if method in test_method:
                case_topic.addMarker(marker)
                break

        # 添加详细信息作为子主题
        self._add_case_details(case_topic, test_case)

        return case_topic

    def _add_case_details(self, case_topic: TopicElement, test_case: Dict):
        """添加用例详细信息"""

        # 基本信息
        info_topic = case_topic.addSubTopic()
        info_topic.setTitle("📋 基本信息")
        info_topic.addMarker('info')

        priority = test_case.get('priority', '')
        if priority:
            p_topic = info_topic.addSubTopic()
            p_topic.setTitle(f"优先级: {priority}")

        test_method = test_case.get('testMethod', '')
        if test_method:
            m_topic = info_topic.addSubTopic()
            m_topic.setTitle(f"测试方法: {test_method}")

        module = test_case.get('module', '')
        if module:
            mod_topic = info_topic.addSubTopic()
            mod_topic.setTitle(f"模块: {module}")

        # 前置条件
        preconditions = test_case.get('preconditions', [])
        if preconditions:
            pre_topic = case_topic.addSubTopic()
            pre_topic.setTitle("🔧 前置条件")
            pre_topic.addMarker('flag-red')
            for pre in preconditions:
                p = pre_topic.addSubTopic()
                p.setTitle(str(pre))

        # 测试步骤
        test_steps = test_case.get('testSteps', [])
        if test_steps:
            steps_topic = case_topic.addSubTopic()
            steps_topic.setTitle("📌 测试步骤")
            steps_topic.addMarker('flag-blue')
            for i, step in enumerate(test_steps, 1):
                s = steps_topic.addSubTopic()
                if isinstance(step, dict):
                    action = step.get('action', '')
                    data = step.get('data', '')
                    if data:
                        s.setTitle(f"{i}. {action}\n数据: {json.dumps(data, ensure_ascii=False)}")
                    else:
                        s.setTitle(f"{i}. {action}")
                else:
                    s.setTitle(f"{i}. {step}")

        # 测试数据
        test_data = test_case.get('testData', {})
        if test_data:
            data_topic = case_topic.addSubTopic()
            data_topic.setTitle("📝 测试数据")
            data_topic.addMarker('flag-green')
            for key, value in test_data.items():
                d = data_topic.addSubTopic()
                d.setTitle(f"{key}: {value}")

        # 预期结果
        expected_results = test_case.get('expectedResults', [])
        if expected_results:
            exp_topic = case_topic.addSubTopic()
            exp_topic.setTitle("✅ 预期结果")
            exp_topic.addMarker('flag-purple')
            for exp in expected_results:
                e = exp_topic.addSubTopic()
                e.setTitle(str(exp))

        # 断言详情
        assertions = test_case.get('assertions', [])
        if assertions:
            assert_topic = case_topic.addSubTopic()
            assert_topic.setTitle("🔍 断言详情")
            assert_topic.addMarker('star-red')
            for assertion in assertions:
                a = assert_topic.addSubTopic()
                if isinstance(assertion, dict):
                    atype = assertion.get('type', '')
                    query = assertion.get('query', '')
                    expected = assertion.get('expected', '')
                    a.setTitle(f"[{atype}] {query} = {expected}")
                else:
                    a.setTitle(str(assertion))

        # 备注
        remarks = test_case.get('remarks', '')
        if remarks:
            rem_topic = case_topic.addSubTopic()
            rem_topic.setTitle("💬 备注")
            rem_topic.addMarker('note')
            r = rem_topic.addSubTopic()
            r.setTitle(str(remarks))

    def add_summary(self, summary: Dict):
        """添加统计汇总"""
        summary_topic = self.root_topic.addSubTopic()
        summary_topic.setTitle("📊 统计汇总")
        summary_topic.addMarker('group')

        total = summary.get('total', 0)
        if total:
            t = summary_topic.addSubTopic()
            t.setTitle(f"总用例数: {total}")

        for priority in ['P0', 'P1', 'P2', 'P3']:
            count = summary.get(priority.lower(), 0)
            if count:
                p = summary_topic.addSubTopic()
                p.setTitle(f"{priority}用例数: {count}")
                if priority in self.PRIORITY_MARKERS:
                    p.addMarker(self.PRIORITY_MARKERS[priority])

    def save(self, output_path: str):
        """保存XMind文件"""
        # 确保目录存在
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

        # 使用WorkbookSaver直接保存
        from xmind.core.saver import WorkbookSaver
        saver = WorkbookSaver(self.workbook)
        saver.save(output_path)
        print(f"[OK] XMind文件已保存: {output_path}")


def parse_test_cases_from_json(json_path: str) -> Dict:
    """从JSON文件解析测试用例"""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 处理标准JSON格式
    if 'testCases' in data:
        return data

    # 处理简化格式（只有用例列表）
    if isinstance(data, list):
        return {'testCases': data, 'testSuite': {'name': '测试用例集'}}

    return data


def parse_test_cases_from_md(md_path: str) -> Dict:
    """从Markdown文件解析测试用例"""
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    test_cases = []
    current_case = None
    current_section = None

    lines = content.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # 匹配用例行: - TC-XXX-001: 用例名称
        case_match = re.match(r'^-\s*(TC-[A-Z]+-\d+)[：:]\s*(.+)$', line)
        if case_match:
            if current_case:
                test_cases.append(current_case)
            current_case = {
                'id': case_match.group(1),
                'name': case_match.group(2),
                'priority': '',
                'testMethod': '',
                'preconditions': [],
                'testSteps': [],
                'testData': {},
                'expectedResults': [],
                'remarks': ''
            }
            i += 1
            continue

        # 匹配属性
        if current_case:
            # 优先级
            priority_match = re.match(r'^\s+-\s*\*\*优先级\*\*[：:]\s*(P\d)', line)
            if priority_match:
                current_case['priority'] = priority_match.group(1)
                i += 1
                continue

            # 测试方法
            method_match = re.match(r'^\s+-\s*\*\*测试方法\*\*[：:]\s*(.+)$', line)
            if method_match:
                current_case['testMethod'] = method_match.group(1)
                i += 1
                continue

            # 前置条件、测试步骤等（简化处理）
            section_match = re.match(r'^\s+-\s*\*\*(.+?)\*\*', line)
            if section_match:
                current_section = section_match.group(1)
                i += 1
                continue

            # 收集内容
            if current_section and line.startswith('- ') and not line.startswith('- TC-'):
                content = line[2:].strip()
                if current_section == '前置条件':
                    current_case['preconditions'].append(content)
                elif current_section == '预期结果':
                    current_case['expectedResults'].append(content)
                elif current_section == '备注':
                    current_case['remarks'] = content
                i += 1
                continue

        i += 1

    if current_case:
        test_cases.append(current_case)

    return {
        'testCases': test_cases,
        'testSuite': {'name': '测试用例集'}
    }


def generate_xmind_from_structure(data: Dict, output_path: str):
    """从数据结构生成XMind文件"""
    test_suite = data.get('testSuite', {})
    test_cases = data.get('testCases', [])

    title = test_suite.get('name', '测试用例集')
    summary = test_suite.get('summary', {})

    # 创建生成器
    generator = XMindGenerator(title)
    generator.set_root_style()

    # 按模块和优先级分组
    modules = {}
    for case in test_cases:
        module = case.get('module', '未分类')
        priority = case.get('priority', 'P3')

        if module not in modules:
            modules[module] = {}
        if priority not in modules[module]:
            modules[module][priority] = []

        modules[module][priority].append(case)

    # 添加模块和用例
    for module_name, priorities in sorted(modules.items()):
        # 确定模块优先级（取最高优先级）
        module_priority = ''
        for p in ['P0', 'P1', 'P2', 'P3']:
            if p in priorities:
                module_priority = p
                break

        module_topic = generator.add_module(module_name, module_priority)

        # 添加子分组和用例
        subgroup_count = 0
        for priority in ['P0', 'P1', 'P2', 'P3']:
            if priority not in priorities:
                continue

            cases = priorities[priority]
            if len(cases) > 3:
                # 用例较多时，按优先级分子组
                subgroup_count += 1
                subgroup = generator.add_subgroup(module_topic, f"{priority}用例 ({len(cases)}个)")
                for case in cases:
                    generator.add_test_case(subgroup, case)
            else:
                # 用例较少时，直接添加
                for case in cases:
                    generator.add_test_case(module_topic, case)

    # 添加统计汇总
    if summary:
        generator.add_summary(summary)

    # 保存文件
    generator.save(output_path)


def main():
    import argparse
    parser = argparse.ArgumentParser(description='将测试用例转换为XMind文件')
    parser.add_argument('input', help='输入文件路径 (.json 或 .md)')
    parser.add_argument('output', help='输出XMind文件路径 (.xmind)')
    parser.add_argument('--title', '-t', help='思维导图标题', default='测试用例集')

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[错误] 输入文件不存在: {args.input}")
        sys.exit(1)

    input_ext = Path(args.input).suffix.lower()

    # 解析输入文件
    if input_ext == '.json':
        data = parse_test_cases_from_json(args.input)
    elif input_ext == '.md':
        data = parse_test_cases_from_md(args.input)
    else:
        print(f"[错误] 不支持的输入格式: {input_ext}")
        print("支持的格式: .json, .md")
        sys.exit(1)

    # 生成XMind文件
    generate_xmind_from_structure(data, args.output)

    # 输出统计
    test_cases = data.get('testCases', [])
    print(f"\n[统计信息]")
    print(f"  - 用例总数: {len(test_cases)}")

    priority_counts = {}
    for case in test_cases:
        p = case.get('priority', 'P3')
        priority_counts[p] = priority_counts.get(p, 0) + 1

    for p in ['P0', 'P1', 'P2', 'P3']:
        if p in priority_counts:
            print(f"  - {p}用例数: {priority_counts[p]}")

    print(f"\n[完成] XMind文件生成完成: {args.output}")


if __name__ == '__main__':
    main()
