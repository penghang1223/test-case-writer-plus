#!/usr/bin/env python3
"""
Reformat test cases to match output-schema.md XMind Markdown spec.
NO priority display. Clean list structure with blank lines between cases.
"""

import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

infile = 'requirements/REQ-019-多平台拆合单功能/output/test-cases/多平台拆合单功能-xmind.md'

with open(infile, 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
result = []
total_cases = 0
module_stats = {}
current_module = ''
prev_was_case = False

def determine_test_method(case_name):
    if any(kw in case_name for kw in ['正常', '成功', '展示', '流程', '入口', '按钮', '菜单', '正确']):
        return '场景法'
    elif any(kw in case_name for kw in ['边界', '上限', '最小', '最大', '19个', '20个', '10个']):
        return '边界值'
    elif any(kw in case_name for kw in ['不展示', '不可', '拦截', '禁止', '错误', '失败', '不存在']):
        return '错误推测'
    elif any(kw in case_name for kw in ['重复', '幂等', '并发']):
        return '不变量验证'
    else:
        return '等价类'


i = 0
while i < len(lines):
    line = lines[i]

    # Skip empty lines - we'll add them strategically
    if line.strip() == '':
        i += 1
        continue

    # Header lines pass through
    if line.startswith('# ') or line.startswith('> ') or line.startswith('---'):
        prev_was_case = False
        result.append(line)
        i += 1
        continue

    # Module headers (## level)
    if line.startswith('## ') and not line.startswith('### '):
        name = line[3:].strip()
        name = re.sub(r'\[P\d+\]\s*', '', name).strip()
        current_module = name
        module_stats.setdefault(name, 0)
        result.append('')
        result.append(f'## {name}')
        result.append('')
        prev_was_case = False
        i += 1
        continue

    # Sub-headers pass through
    if line.startswith('### '):
        result.append('')
        result.append(line)
        result.append('')
        prev_was_case = False
        i += 1
        continue

    # Test case lines
    case_match = re.match(r'^- \*\*(TC-[^：:]+)[：:]([^\*]+)\*\*', line)
    if case_match:
        case_id = case_match.group(1).strip()
        case_name = case_match.group(2).strip()

        preconditions = []
        steps = []
        expected = []

        j = i + 1
        while j < len(lines):
            next_line = lines[j].strip()
            if next_line.startswith('- **TC-') or next_line.startswith('###') or next_line.startswith('## '):
                break

            if '前置条件' in next_line:
                colon_match = re.search(r'[：:]\s*(.+)', next_line)
                if colon_match:
                    val = colon_match.group(1).strip()
                    if val:
                        preconditions.append(val)
            elif '测试步骤' in next_line:
                colon_match = re.search(r'[：:]\s*(.+)', next_line)
                if colon_match:
                    val = colon_match.group(1).strip()
                    if val:
                        steps.append(val)
            elif '预期结果' in next_line:
                colon_match = re.search(r'[：:]\s*(.+)', next_line)
                if colon_match:
                    val = colon_match.group(1).strip()
                    if val:
                        expected.append(val)

            j += 1

        test_method = determine_test_method(case_name)
        total_cases += 1
        module_stats[current_module] = module_stats.get(current_module, 0) + 1

        # Blank line before case for XMind separation
        if prev_was_case:
            result.append('')

        case_lines = []
        case_lines.append(f'- {case_id}：{case_name}')
        case_lines.append(f'  - **测试方法**: {test_method}')

        if preconditions:
            case_lines.append('  - **前置条件**')
            for pc in preconditions:
                case_lines.append(f'    - {pc}')
        else:
            case_lines.append('  - **前置条件**')
            case_lines.append('    - 无')

        if steps:
            case_lines.append('  - **测试步骤**')
            for si, step in enumerate(steps, 1):
                case_lines.append(f'    {si}. {step}')
        else:
            case_lines.append('  - **测试步骤**')
            case_lines.append('    1. 执行操作')

        if expected:
            case_lines.append('  - **预期结果**')
            for exp in expected:
                case_lines.append(f'    - {exp}')
        else:
            case_lines.append('  - **预期结果**')
            case_lines.append('    - 操作正常完成')

        result.extend(case_lines)
        prev_was_case = True
        i = j
        continue

    # Ambiguity list and other content pass through
    if line.startswith('## ') or line.startswith('### '):
        prev_was_case = False
    result.append(line)
    i += 1

# Add statistics section
stats_lines = [
    '',
    '---',
    '',
    '## 测试用例统计',
    '',
    f'- 总用例数：{total_cases}个',
    '',
    '### 按功能模块统计：',
]

for mod, cnt in sorted(module_stats.items()):
    stats_lines.append(f'- {mod}：{cnt}个用例')

stats_lines += [
    '',
    '### 测试方法覆盖：',
    '- 等价类划分：参数校验、状态校验用例',
    '- 边界值分析：数量边界、时间边界用例',
    '- 场景法：完整业务流程用例',
    '- 错误推测：异常场景、错误处理用例',
    '- 不变量验证：并发、幂等、唯一性用例',
    '',
]

result.extend(stats_lines)

output = '\n'.join(result)

# Clean up excessive blank lines
output = re.sub(r'\n{4,}', '\n\n\n', output)

with open(infile, 'w', encoding='utf-8') as f:
    f.write(output)

print(f'重格式化完成，共{total_cases}条用例')
