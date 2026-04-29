#!/usr/bin/env python3
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

for d in sorted(os.listdir('requirements')):
    if not d.startswith('REQ') or not os.path.isdir(f'requirements/{d}'):
        continue
    path = f'requirements/{d}/extracted/prd.md'
    if not os.path.exists(path):
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    lines = content.split('\n')
    tables = sum(1 for l in lines if '|' in l and '---' in l)
    headers = sum(1 for l in lines if l.strip().startswith('#'))
    codes = sum(1 for l in lines if l.strip().startswith('```'))
    has_field = '字段' in content
    has_api = '接口' in content or '/api/' in content
    has_rule = '规则' in content or '约束' in content
    has_state = '状态' in content
    print(f'{d}: {len(lines)}L {tables}T {headers}H {codes}C | field={has_field} api={has_api} rule={has_rule} state={has_state}')
