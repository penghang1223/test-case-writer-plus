#!/usr/bin/env python3
"""
知识提取脚本：从历史需求的 PRD 中提取结构化知识，更新 knowledgebase/
Step 9 知识沉淀的自动化实现
"""
import json
import os
import re
from datetime import datetime

# 知识库路径
KB_DIR = 'knowledgebase'
ENTITY_DIR = f'{KB_DIR}/01-业务实体'
API_DIR = f'{KB_DIR}/02-API模式'
RULE_DIR = f'{KB_DIR}/04-平台规则'
REPORT_DIR = f'{KB_DIR}/99-知识提取报告'
TEMPLATE_DIR = f'{KB_DIR}/_templates'


def ensure_dirs():
    """确保知识库目录存在"""
    for d in [ENTITY_DIR, API_DIR, RULE_DIR, REPORT_DIR]:
        os.makedirs(d, exist_ok=True)


def read_prd_json(path):
    """读取 prd.json"""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"  Error reading {path}: {e}")
        return None


def extract_from_structured_prd(data, req_name):
    """从结构化 prd.json 提取知识（REQ-001/002 格式）"""
    results = {
        'entities': [],
        'apis': [],
        'rules': [],
        'state_machines': [],
        'features': []
    }
    metadata = data.get('metadata', {})

    # 提取业务实体
    for obj in data.get('business_objects', []):
        entity = {
            'name': obj.get('name', ''),
            'attributes': obj.get('attributes', []),
            'source_req': req_name,
        }
        results['entities'].append(entity)

    # 提取 API
    for api in data.get('apis', []):
        results['apis'].append({
            'name': api.get('name', ''),
            'method': api.get('method', ''),
            'path': api.get('path', ''),
            'parameters': api.get('parameters', []),
            'response': api.get('response', {}),
            'source_req': req_name,
        })

    # 提取业务规则
    for rule in data.get('business_rules', []):
        results['rules'].append({
            'rule_id': rule.get('rule_id', ''),
            'name': rule.get('name', ''),
            'description': rule.get('description', ''),
            'checks': rule.get('checks', []),
            'source_req': req_name,
        })

    # 提取状态机
    for sm in data.get('state_machines', []):
        results['state_machines'].append({
            'entity': sm.get('entity', ''),
            'states': sm.get('states', []),
            'transitions': sm.get('transitions', []),
            'source_req': req_name,
        })

    # 提取功能特性
    for feat in data.get('features', []):
        results['features'].append({
            'id': feat.get('id', ''),
            'name': feat.get('name', ''),
            'description': feat.get('description', ''),
            'priority': feat.get('priority', ''),
            'source_req': req_name,
        })

    return results


def parse_entity_name(full_name):
    """从 '实体名(表名)' 解析出实体名"""
    match = re.match(r'^(.+?)\s*[\(（]', full_name)
    if match:
        return match.group(1).strip()
    return full_name.strip()


def entity_to_filename(entity_name):
    """将实体名转换为文件名的安全形式"""
    name = parse_entity_name(entity_name)
    # 中文实体名映射为英文（简化处理）
    mapping = {
        '订单': 'Order',
        '库存': 'Inventory',
        '促销': 'Promotion',
        '商品': 'Product',
        'SKU': 'SKU',
        '用户': 'User',
        '仓库': 'Warehouse',
        '采购单': 'Procurement',
        '箱唛': 'BoxLabel',
        'CRM': 'CRM',
        '任务': 'Task',
        '发票': 'Invoice',
        '物流': 'Logistics',
        '活动': 'Activity',
        '折扣': 'Discount',
    }
    for cn, en in mapping.items():
        if cn in name:
            return en
    # 清理特殊字符
    safe = re.sub(r'[^\w\s-]', '', name)
    safe = re.sub(r'\s+', '-', safe)
    return safe or 'Unknown'


def generate_entity_md(entity_data, existing_content=None):
    """生成/更新实体 Markdown 文件"""
    name = parse_entity_name(entity_data['name'])
    attrs = entity_data.get('attributes', [])
    source_req = entity_data.get('source_req', '')

    # 提取表名
    table_match = re.search(r'[\(（](\w+)[\)）]', entity_data['name'])
    table_name = table_match.group(1) if table_match else ''

    # 判断风险等级
    risk_level = 'P1'
    if any(k in name for k in ['订单', '库存', '支付', '资金']):
        risk_level = 'P0'

    # 构建 frontmatter
    lines = [
        '---',
        f'entity_type: 业务实体',
        f'platform: UpSeller',
        f'source_req: {source_req}',
        f'extracted_at: {datetime.now().strftime("%Y-%m-%d")}',
        f'risk_level: {risk_level}',
        f'status: active',
        'tags: [entity, upseller]',
        '---',
        '',
        f'# {name}实体',
        '',
        f'## 实体定义',
        '',
    ]

    if table_name:
        lines.append(f'数据库表: `{table_name}`')
        lines.append('')

    # 字段表格
    if attrs:
        lines.append('### 字段定义')
        lines.append('')
        lines.append('| 字段名 | 类型 | 必填 | 说明 |')
        lines.append('|--------|------|------|------|')
        for attr in attrs:
            if isinstance(attr, dict):
                attr_name = attr.get('name', '')
                attr_type = attr.get('type', '')
                required = 'Y' if attr.get('required') else 'N'
                desc = attr.get('description', '')
                if 'values' in attr:
                    desc += f' (取值: {attr["values"]})'
            elif isinstance(attr, str):
                attr_name = attr
                attr_type = ''
                required = ''
                desc = ''
            else:
                attr_name = str(attr)
                attr_type = ''
                required = ''
                desc = ''
            lines.append(f'| {attr_name} | {attr_type} | {required} | {desc} |')
        lines.append('')

    lines.append(f'**提取来源**: {source_req}')
    lines.append(f'**提取时间**: {datetime.now().strftime("%Y-%m-%d")}')
    lines.append('**维护状态**: active')
    lines.append('')

    return '\n'.join(lines)


def update_entity_file(entity_data):
    """更新实体文件，合并已有内容"""
    filename = entity_to_filename(entity_data['name']) + '.md'
    filepath = os.path.join(ENTITY_DIR, filename)

    new_content = generate_entity_md(entity_data)

    if os.path.exists(filepath):
        # 已有文件，追加新字段（不覆盖原有结构）
        with open(filepath, 'r', encoding='utf-8') as f:
            existing = f.read()
        # 简单策略：如果文件中已有该来源的标记，跳过
        if entity_data.get('source_req', '') in existing:
            print(f"    Skip {filename} (already has {entity_data['source_req']})")
            return
        # 追加新内容到末尾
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
                    req = 'Y' if attr.get('required') else 'N'
                    desc = attr.get('description', '')
                    if 'values' in attr:
                        desc += f' (取值: {attr["values"]})'
                    f.write(f"| {attr.get('name','')} | {attr.get('type','')} | {req} | {desc} |\n")
        print(f"    Updated {filename}")
    else:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"    Created {filename}")


def update_api_file(apis):
    """更新 API 模式文件"""
    filepath = os.path.join(API_DIR, 'upseller-apis.md')

    # 读取已有内容
    existing = ''
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            existing = f.read()

    new_lines = []
    new_lines.append(f"\n\n## API 更新 ({datetime.now().strftime('%Y-%m-%d')})\n\n")

    for api in apis:
        name = api.get('name', '')
        method = api.get('method', '')
        path = api.get('path', '')
        params = api.get('parameters', [])
        source = api.get('source_req', '')

        new_lines.append(f"### {name}\n\n")
        new_lines.append(f"- **方法**: {method}\n")
        new_lines.append(f"- **路径**: `{path}`\n")
        new_lines.append(f"- **来源**: {source}\n\n")

        if params:
            new_lines.append("**参数**:\n\n")
            new_lines.append("| 参数名 | 类型 | 必填 | 说明 |\n")
            new_lines.append("|--------|------|------|------|\n")
            for p in params:
                if isinstance(p, dict):
                    req = 'Y' if p.get('required') else 'N'
                    new_lines.append(f"| {p.get('name','')} | {p.get('type','')} | {req} | {p.get('description','')} |\n")
                elif isinstance(p, str):
                    new_lines.append(f"| {p} | | | |\n")
            new_lines.append("\n")

    new_content = ''.join(new_lines)

    if os.path.exists(filepath):
        with open(filepath, 'a', encoding='utf-8') as f:
            f.write(new_content)
    else:
        # 创建新文件，带 frontmatter
        header = [
            '---',
            'entity_type: API模式',
            'platform: UpSeller',
            f'updated_at: {datetime.now().strftime("%Y-%m-%d")}',
            'status: active',
            'tags: [api, upseller]',
            '---',
            '',
            '# UpSeller API 模式',
            '',
            '## 通用模式',
            '',
            '- 列表查询: GET/POST /api/{module}/list, 分页(page/size)',
            '- 详情查询: GET /api/{module}/detail, 参数id',
            '- 创建/更新: POST /api/{module}/create|update',
            '- 删除: POST /api/{module}/delete|remove',
            '',
        ]
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('\n'.join(header))
            f.write(new_content)

    print(f"    Updated upseller-apis.md (+{len(apis)} APIs)")


def update_rule_file(rules):
    """更新平台规则文件"""
    filepath = os.path.join(RULE_DIR, 'UpSeller', 'README.md')
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    new_lines = []
    new_lines.append(f"\n\n## 规则更新 ({datetime.now().strftime('%Y-%m-%d')})\n\n")

    for rule in rules:
        rule_id = rule.get('rule_id', '')
        name = rule.get('name', '')
        desc = rule.get('description', '')
        checks = rule.get('checks', [])
        source = rule.get('source_req', '')

        new_lines.append(f"### {rule_id}: {name}\n\n")
        if desc:
            new_lines.append(f"{desc}\n\n")
        if checks:
            new_lines.append("**校验项**:\n")
            for c in checks:
                new_lines.append(f"- {c}\n")
            new_lines.append("\n")
        new_lines.append(f"*来源: {source}*\n\n")

    new_content = ''.join(new_lines)

    if os.path.exists(filepath):
        with open(filepath, 'a', encoding='utf-8') as f:
            f.write(new_content)
    else:
        header = [
            '---',
            'entity_type: 平台规则',
            'platform: UpSeller',
            f'updated_at: {datetime.now().strftime("%Y-%m-%d")}',
            'status: active',
            'tags: [rules, upseller]',
            '---',
            '',
            '# UpSeller 平台规则',
            '',
            '## 不变性约束',
            '',
        ]
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('\n'.join(header))
            f.write(new_content)

    print(f"    Updated platform rules (+{len(rules)} rules)")


def generate_report(all_results):
    """生成知识提取报告"""
    report_path = os.path.join(REPORT_DIR, f'{datetime.now().strftime("%Y%m%d")}-知识提取报告.md')

    lines = [
        '---',
        f'date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}',
        'type: 知识提取报告',
        '---',
        '',
        '# 知识提取报告',
        '',
        f'**提取时间**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}',
        f'**处理需求数**: {len(all_results)}',
        '',
        '## 提取摘要',
        '',
        '| 需求 | 实体数 | API数 | 规则数 |',
        '|------|--------|-------|--------|',
    ]

    total_entities = 0
    total_apis = 0
    total_rules = 0

    for req_name, results in all_results:
        ec = len(results['entities'])
        ac = len(results['apis'])
        rc = len(results['rules'])
        total_entities += ec
        total_apis += ac
        total_rules += rc
        lines.append(f'| {req_name} | {ec} | {ac} | {rc} |')

    lines.append('')
    lines.append(f'**总计**: {total_entities} 个实体, {total_apis} 个API, {total_rules} 条规则')
    lines.append('')

    lines.append('## 实体清单')
    lines.append('')
    for req_name, results in all_results:
        for e in results['entities']:
            lines.append(f"- `{parse_entity_name(e['name'])}` ({req_name})")
    lines.append('')

    lines.append('## API 清单')
    lines.append('')
    for req_name, results in all_results:
        for a in results['apis']:
            lines.append(f"- `{a.get('method', '')} {a.get('path', '')}` - {a.get('name', '')} ({req_name})")
    lines.append('')

    lines.append('## 规则清单')
    lines.append('')
    for req_name, results in all_results:
        for r in results['rules']:
            lines.append(f"- `{r.get('rule_id', '')}`: {r.get('name', '')} ({req_name})")
    lines.append('')

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"\nReport saved: {report_path}")


def main():
    ensure_dirs()

    req_dirs = [d for d in os.listdir('requirements')
                if d.startswith('REQ') and os.path.isdir(f'requirements/{d}')]
    req_dirs.sort()

    all_results = []

    for req_dir in req_dirs:
        prd_json_path = f'requirements/{req_dir}/extracted/prd.json'
        if not os.path.exists(prd_json_path):
            continue

        data = read_prd_json(prd_json_path)
        if not data:
            continue

        # 只处理结构化格式（有 business_objects）
        if 'business_objects' not in data:
            continue

        print(f"Processing: {req_dir}")
        results = extract_from_structured_prd(data, req_dir)
        all_results.append((req_dir, results))

        # 更新知识库
        for entity in results['entities']:
            update_entity_file(entity)

        if results['apis']:
            update_api_file(results['apis'])

        if results['rules']:
            update_rule_file(results['rules'])

    # 生成报告
    if all_results:
        generate_report(all_results)

    print(f"\n=== Done ===")
    print(f"Processed {len(all_results)} requirements")


if __name__ == '__main__':
    main()
