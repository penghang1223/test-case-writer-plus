"""
将 XMind Markdown 用例文件转换为简化版：
去除 优先级、测试方法、前置条件 三个字段，保留测试步骤和预期结果
"""
import sys
import re

def transform(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    result = []
    skip = False
    in_test_case = False
    case_start_indent = 0

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Detect case start: "- TC-xxx："
        if re.match(r'^(\s*)- TC-\S+：', line):
            in_test_case = True
            case_start_indent = len(line) - len(line.lstrip())
            result.append(line)
            i += 1
            continue

        # Inside a test case, skip 优先级/测试方法/前置条件 blocks
        if in_test_case:
            current_indent = len(line) - len(line.lstrip())

            # End of test case: back to case indent or less (new case or section)
            if current_indent <= case_start_indent and stripped and not stripped.startswith('-'):
                in_test_case = False

            # Skip lines for 优先级, 测试方法, 前置条件
            if stripped.startswith('- **优先级**:'):
                continue
            if stripped.startswith('- **测试方法**:'):
                continue
            if stripped == '- **前置条件**':
                # Skip all indented sub-items until next top-level field
                i += 1
                while i < len(lines):
                    next_line = lines[i]
                    next_indent = len(next_line) - len(next_line.lstrip())
                    next_stripped = next_line.strip()
                    # If back to same level as 前置条件 or deeper non-list, stop skipping
                    if next_indent <= current_indent and next_stripped.startswith('- **'):
                        break
                    if next_indent <= current_indent and not next_stripped.startswith('-'):
                        break
                    i += 1
                continue

            # Remove empty lines between 前置条件 skipped block and 测试步骤
            if stripped == '' and i + 1 < len(lines) and lines[i+1].strip().startswith('- **测试步骤**'):
                i += 1
                continue

        result.append(line)
        i += 1

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(result))

    print(f"Done: {output_path}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python simplify_tc.py <input.md> [output.md]")
        sys.exit(1)

    input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    else:
        output_file = input_file.replace('.md', '-简化版.md')

    transform(input_file, output_file)
