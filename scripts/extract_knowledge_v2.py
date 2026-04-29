#!/usr/bin/env python3
"""
知识提取脚本 v2：从 Markdown PRD 中提取结构化知识
支持多种 PRD 格式（结构化 JSON + 非结构化 Markdown）
"""
import json
import os
import re
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

KB_DIR = 'knowledgebase'
ENTITY_DIR = f'{KB_DIR}/01-业务实体'
API_DIR = f'{KB_DIR}/02-API模式'
RULE_DIR = f'{KB_DIR}/04-平台规则'
REPORT_DIR = f'{KB_DIR}/99-知识提取报告'


def ensure_dirs():
    for d in [ENTITY_DIR, API_DIR, RULE_DIR, REPORT_DIR]:
        os.makedirs(d, exist_ok=True)


def read_file(path):
    """读取文件内容"""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return None


def read_prd_json(path):
    """读取 prd.json"""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None


def extract_tables_from_md(content):
    """从 Markdown 中提取所有表格"""
    tables = []
    lines = content.split('\n')
    i = 0
    while i < len(lines):
        if '|' in lines[i] and i + 1 < len(lines) and '---' in lines[i+1]:
            # 找到表格开始
            header = [c.strip() for c in lines[i].split('|') if c.strip()]
            i += 2  # 跳过表头分隔行
            rows = []
            while i < len(lines) and '|' in lines[i]:
                cells = [c.strip() for c in lines[i].split('|')]
                # 过滤空单元格
                cells = [c for c in cells if c]
                if cells and cells != header:
                    rows.append(cells)
                i += 1
            if header and rows:
                tables.append({'header': header, 'rows': rows})
        else:
            i += 1
    return tables


def extract_code_blocks(content):
    """提取代码块"""
    blocks = []
    pattern = r'```(\w*)\n(.*?)```'
    for match in re.finditer(pattern, content, re.DOTALL):
        lang = match.group(1)
        code = match.group(2).strip()
        blocks.append({'language': lang, 'code': code})
    return blocks


def extract_sections(content):
    """提取 Markdown 标题结构"""
    sections = []
    pattern = r'^(#{1,4})\s+(.+)$'
    for match in re.finditer(pattern, content, re.MULTILINE):
        level = len(match.group(1))
        title = match.group(2).strip()
        sections.append({'level': level, 'title': title})
    return sections


def infer_entity_from_tables(tables, req_name):
    """从表格推断业务实体"""
    entities = []
    for table in tables:
        header = [h.lower() for h in table['header']]
        # 判断是否是字段定义表（有字段名、类型、必填等列）
        if any(k in header for k in ['字段名', '字段', '名称', 'name']) and \
           any(k in header for k in ['类型', 'type', '数据类型']):
            entity_name = f"实体_{len(entities)+1}"
            attrs = []
            for row in table['rows']:
                if len(row) >= 2:
                    attr = {'name': row[0], 'type': row[1] if len(row) > 1 else ''}
                    if len(row) > 2:
                        attr['required'] = 'Y' if any(k in row[2].lower() for k in ['是', 'y', '必填']) else 'N'
                    if len(row) > 3:
                        attr['description'] = row[3]
                    attrs.append(attr)
            if attrs:
                entities.append({
                    'name': entity_name,
                    'attributes': attrs,
                    'source_req': req_name,
                })
    return entities


def infer_apis_from_content(content, req_name):
    """从内容推断 API"""
    apis = []
    # 匹配 API 路径模式
    api_patterns = [
        r'(GET|POST|PUT|DELETE|PATCH)\s+(/[\w/\-_{}]+)',
        r'接口[路径]*[:：]\s*(GET|POST|PUT|DELETE|PATCH)?\s*(/[\w/\-_{}]+)',
    ]
    for pattern in api_patterns:
        for match in re.finditer(pattern, content):
            method = match.group(1)
            path = match.group(2)
            # 查找上下文中的接口名
            context_start = max(0, match.start() - 200)
            context = content[context_start:match.start()]
            name = 'API接口'
            for line in context.split('\n'):
                if '接口' in line or 'API' in line:
                    name = line.strip().strip(':#-*').replace('接口', '').replace('API', '').strip() or name
            apis.append({
                'name': name,
                'method': method,
                'path': path,
                'source_req': req_name,
            })
    return apis


def infer_rules_from_content(content, req_name):
    """从内容推断业务规则"""
    rules = []
    # 匹配规则模式
    rule_patterns = [
        r'规则[:：]\s*(.+?)(?:\n|$)',
        r'约束[:：]\s*(.+?)(?:\n|$)',
        r'校验[:：]\s*(.+?)(?:\n|$)',
        r'限制[:：]\s*(.+?)(?:\n|$)',
    ]
    for pattern in rule_patterns:
        for match in re.finditer(pattern, content):
            rules.append({
                'rule_id': f'RULE-{len(rules)+1:03d}',
                'name': match.group(1).strip(),
                'description': '',
                'source_req': req_name,
            })
    # 去重
    seen = set()
    unique_rules = []
    for r in rules:
        key = r['name']
        if key not in seen:
            seen.add(key)
            unique_rules.append(r)
    return unique_rules[:20]  # 限制数量


def extract_from_md_prd(content, req_name):
    """从 Markdown PRD 提取知识"""
    results = {
        'entities': [],
        'apis': [],
        'rules': [],
        'sections': [],
    }

    if not content:
        return results

    tables = extract_tables_from_md(content)
    sections = extract_sections(content)
    code_blocks = extract_code_blocks(content)

    results['sections'] = [s['title'] for s in sections]
    results['entities'] = infer_entity_from_tables(tables, req_name)
    results['apis'] = infer_apis_from_content(content, req_name)
    results['rules'] = infer_rules_from_content(content, req_name)

    return results


def entity_to_filename(entity_name):
    """实体名转文件名"""
    mapping = {
        '订单': 'Order', '库存': 'Inventory', '促销': 'Promotion',
        '商品': 'Product', 'SKU': 'SKU', '用户': 'User',
        '仓库': 'Warehouse', '采购单': 'Procurement',
        '箱唛': 'BoxLabel', 'CRM': 'CRM', '任务': 'Task',
        '发票': 'Invoice', '物流': 'Logistics', '活动': 'Activity',
        '折扣': 'Discount', '取消订单': 'CancelOrder',
        '海外仓': 'OverseasWarehouse', '配对': 'Pairing',
    }
    for cn, en in mapping.items():
        if cn in entity_name:
            return en
    safe = re.sub(r'[^\w\s-]', '', entity_name)
    safe = re.sub(r'\s+', '-', safe)
    return safe or 'Unknown'


def parse_entity_name(full_name):
    match = re.match(r'^(.+?)[\s\(（]', full_name)
    return match.group(1).strip() if match else full_name.strip()


def generate_entity_md(entity_data):
    name = parse_entity_name(entity_data['name'])
    attrs = entity_data.get('attributes', [])
    source_req = entity_data.get('source_req', '')

    lines = [
        '---',
        f'entity_type: 业务实体',
        f'platform: UpSeller',
        f'source_req: {source_req}',
        f'extracted_at: {datetime.now().strftime("%Y-%m-%d")}',
        'risk_level: P1',
        'status: active',
        'tags: [entity, upseller]',
        '---',
        '',
        f'# {name}实体',
        '',
        '## 实体定义',
        '',
    ]

    if attrs:
        lines.append('### 字段定义')
        lines.append('')
        lines.append('| 字段名 | 类型 | 必填 | 说明 |')
        lines.append('|--------|------|------|------|')
        for attr in attrs:
            if isinstance(attr, dict):
                aname = attr.get('name', '')
                atype = attr.get('type', '')
                req = attr.get('required', '')
                desc = attr.get('description', '')
            elif isinstance(attr, str):
                aname, atype, req, desc = attr, '', '', ''
            else:
                aname, atype, req, desc = str(attr), '', '', ''
            lines.append(f'| {aname} | {atype} | {req} | {desc} |')
        lines.append('')

    lines.append(f'**提取来源**: {source_req}')
    lines.append(f'**提取时间**: {datetime.now().strftime("%Y-%m-%d")}')
    lines.append('')

    return '\n'.join(lines)


def update_entity_file(entity_data):
    filename = entity_to_filename(entity_data['name']) + '.md'
    filepath = os.path.join(ENTITY_DIR, filename)
    new_content = generate_entity_md(entity_data)

    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            existing = f.read()
        if entity_data.get('source_req', '') in existing:
            print(f"    Skip {filename} (already exists)")
            return
        with open(filepath, 'a', encoding='utf-8') as f:
            f.write('\n\n---\n\n')
            f.write(f"## 更新记录 ({datetime.now().strftime('%Y-%m-%d')})\n\n")
            f.write(f"**来源**: {entity_data.get('source_req', '')}\n\n")
            attrs = entity_data.get('attributes', [])
            if attrs:
                f.write("### 补充字段\n\n")
                f.write("| 字段名 | 类型 | 必填 | 说明 |\n")
                f.write("|--------|------|------|------|\n")
                for attr in attrs:
                    if isinstance(attr, dict):
                        req = attr.get('required', '')
                        desc = attr.get('description', '')
                        f.write(f"| {attr.get('name','')} | {attr.get('type','')} | {req} | {desc} |\n")
        print(f"    Updated {filename}")
    else:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"    Created {filename}")


def update_api_file(apis):
    if not apis:
        return
    filepath = os.path.join(API_DIR, 'upseller-apis.md')
    new_lines = [f"\n\n## API 更新 ({datetime.now().strftime('%Y-%m-%d')})\n\n"]
    for api in apis:
        new_lines.append(f"### {api.get('name', '')}\n\n")
        new_lines.append(f"- **方法**: {api.get('method', '')}\n")
        new_lines.append(f"- **路径**: `{api.get('path', '')}`\n")
        new_lines.append(f"- **来源**: {api.get('source_req', '')}\n\n")
    new_content = ''.join(new_lines)

    if os.path.exists(filepath):
        with open(filepath, 'a', encoding='utf-8') as f:
            f.write(new_content)
    else:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('# UpSeller API 模式\n\n')
            f.write(new_content)
    print(f"    Updated upseller-apis.md (+{len(apis)} APIs)")


def update_rule_file(rules):
    if not rules:
        return
    filepath = os.path.join(RULE_DIR, 'UpSeller', 'README.md')
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    new_lines = [f"\n\n## 规则更新 ({datetime.now().strftime('%Y-%m-%d')})\n\n"]
    for rule in rules:
        new_lines.append(f"### {rule.get('rule_id', '')}: {rule.get('name', '')}\n\n")
        if rule.get('description'):
            new_lines.append(f"{rule['description']}\n\n")
        new_lines.append(f"*来源: {rule.get('source_req', '')}*\n\n")
    new_content = ''.join(new_lines)

    if os.path.exists(filepath):
        with open(filepath, 'a', encoding='utf-8') as f:
            f.write(new_content)
    else:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('# UpSeller 平台规则\n\n')
            f.write(new_content)
    print(f"    Updated platform rules (+{len(rules)} rules)")


def extract_from_structured_prd(data, req_name):
    """从结构化 prd.json 提取（REQ-001/002 格式）"""
    results = {'entities': [], 'apis': [], 'rules': [], 'state_machines': []}
    for obj in data.get('business_objects', []):
        results['entities'].append({
            'name': obj.get('name', ''),
            'attributes': obj.get('attributes', []),
            'source_req': req_name,
        })
    for api in data.get('apis', []):
        results['apis'].append({
            'name': api.get('name', ''),
            'method': api.get('method', ''),
            'path': api.get('path', ''),
            'parameters': api.get('parameters', []),
            'response': api.get('response', {}),
            'source_req': req_name,
        })
    for rule in data.get('business_rules', []):
        results['rules'].append({
            'rule_id': rule.get('rule_id', f'RULE-{len(results["rules"])+1:03d}'),
            'name': rule.get('name', ''),
            'description': rule.get('description', ''),
            'source_req': req_name,
        })
    return results


def main():
    ensure_dirs()
    req_dirs = [d for d in os.listdir('requirements')
                if d.startswith('REQ') and os.path.isdir(f'requirements/{d}')]
    req_dirs.sort()

    all_results = []

    for req_dir in req_dirs:
        print(f"Processing: {req_dir}")
        prd_json_path = f'requirements/{req_dir}/extracted/prd.json'
        prd_md_path = f'requirements/{req_dir}/extracted/prd.md'

        results = None

        # 优先尝试结构化 JSON
        if os.path.exists(prd_json_path):
            data = read_prd_json(prd_json_path)
            if data and 'business_objects' in data:
                print(f"  Using structured JSON")
                results = extract_from_structured_prd(data, req_dir)

        # 回退到 Markdown
        if not results and os.path.exists(prd_md_path):
            print(f"  Using Markdown PRD")
            content = read_file(prd_md_path)
            if content:
                results = extract_from_md_prd(content, req_dir)

        if not results:
            print(f"  No extractable content")
            continue

        print(f"  Entities: {len(results['entities'])}, APIs: {len(results['apis'])}, Rules: {len(results['rules'])}")
        all_results.append((req_dir, results))

        for entity in results['entities']:
            update_entity_file(entity)
        if results['apis']:
            update_api_file(results['apis'])
        if results['rules']:
            update_rule_file(results['rules'])

    # 生成报告
    if all_results:
        report_path = os.path.join(REPORT_DIR, f'{datetime.now().strftime("%Y%m%d")}-知识提取报告-v2.md')
        lines = [
            '---',
            f'date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}',
            'type: 知识提取报告',
            '---',
            '',
            '# 知识提取报告 v2',
            '',
            f'**提取时间**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}',
            f'**处理需求数**: {len(all_results)}',
            '',
            '## 提取摘要',
            '',
            '| 需求 | 实体数 | API数 | 规则数 |',
            '|------|--------|-------|--------|',
        ]
        total_e = total_a = total_r = 0
        for req_name, r in all_results:
            ec, ac, rc = len(r['entities']), len(r['apis']), len(r['rules'])
            total_e += ec; total_a += ac; total_r += rc
            lines.append(f'| {req_name} | {ec} | {ac} | {rc} |')
        lines.append('')
        lines.append(f'**总计**: {total_e} 个实体, {total_a} 个API, {total_r} 条规则')
        lines.append('')

        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        print(f"\nReport: {report_path}")

    print(f"\n=== Done ===")
    print(f"Processed {len(all_results)} requirements")


if __name__ == '__main__':
    main()
