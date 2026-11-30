#!/usr/bin/env python3
"""
技术方案文档专用提取器

专门用于提取技术方案文档中的API定义、SQL表结构、JSON示例等

使用方法:
    python tech_design.py <input.docx|md> <output_dir>

输出:
    - tech-design.json: 结构化数据（含api_definitions, sql_definitions, code_blocks）
    - tech-design-api.yaml: OpenAPI 3.0格式的API规范
    - tech-design.md: Markdown格式（保留原格式）
"""

import re
import json
import yaml
import os
import sys
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict

if __package__ in (None, ""):
    sys.path[0] = str(Path(__file__).resolve().parents[2])

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

# 统一产物契约（Task 4）
from scripts.extractors._artifact_contract import (
    add_artifact_type_arg,
    infer_mode,
    make_meta,
    resolve_output_paths,
)


@dataclass
class APIDefinition:
    """API接口定义"""
    name: str = ""
    method: str = ""
    path: str = ""
    description: str = ""
    request_schema: Optional[Dict] = None
    response_schema: Optional[Dict] = None
    parameters: List[Dict] = None
    source_table: int = 0

    def __post_init__(self):
        if self.parameters is None:
            self.parameters = []


@dataclass
class SQLDefinition:
    """SQL表定义"""
    table_name: str = ""
    columns: List[Dict] = None
    indexes: List[Dict] = None
    primary_key: str = ""
    engine: str = "InnoDB"
    charset: str = "utf8mb4"
    raw_sql: str = ""

    def __post_init__(self):
        if self.columns is None:
            self.columns = []
        if self.indexes is None:
            self.indexes = []


class TechDesignExtractor:
    """技术方案文档提取器"""

    # API检测关键词
    API_KEYWORDS = [
        '接口', 'API', 'endpoint', 'url', 'URI',
        'POST', 'GET', 'PUT', 'DELETE', 'PATCH',
        '请求', '响应', 'request', 'response',
        '参数', 'parameter', '入参', '出参',
        'JSON', 'body', 'header'
    ]

    # SQL检测关键词
    SQL_KEYWORDS = [
        'CREATE TABLE', 'ALTER TABLE', 'DROP TABLE',
        'INSERT INTO', 'UPDATE', 'DELETE FROM',
        'SELECT', 'FROM', 'WHERE',
        'ENGINE=InnoDB', 'CHARSET=', 'COMMENT='
    ]

    def __init__(self, input_path: str):
        self.input_path = input_path
        self.is_docx = input_path.endswith('.docx')
        self.doc = None
        if self.is_docx:
            self.doc = Document(input_path)

        self.apis: List[APIDefinition] = []
        self.sql_tables: List[SQLDefinition] = []
        self.json_schemas: List[Dict] = []
        self.business_rules: List[str] = []

    def extract(self) -> Dict[str, Any]:
        """执行完整提取"""
        if self.is_docx:
            self._extract_from_docx()
        else:
            self._extract_from_markdown()

        return {
            "metadata": {
                "source": os.path.basename(self.input_path),
                "doc_type": "tech-design",
                "extracted_at": self._get_timestamp(),
                "api_count": len(self.apis),
                "sql_table_count": len(self.sql_tables),
                "json_schema_count": len(self.json_schemas)
            },
            "api_definitions": [asdict(api) for api in self.apis],
            "sql_definitions": [asdict(sql) for sql in self.sql_tables],
            "json_schemas": self.json_schemas,
            "business_rules": self.business_rules
        }

    def _get_timestamp(self) -> str:
        from datetime import datetime
        return datetime.now().isoformat()

    def _extract_from_docx(self):
        """从Word文档提取"""
        # 提取所有文本块
        text_blocks = []

        for para in self.doc.paragraphs:
            text = para.text.strip()
            if text:
                text_blocks.append(('paragraph', text))

        # 提取表格
        for i, table in enumerate(self.doc.tables):
            table_data = self._extract_table_data(table)
            if table_data:
                text_blocks.append(('table', i, table_data))
                self._analyze_table(i, table_data)

        # 分析文本块
        for i, block in enumerate(text_blocks):
            if block[0] == 'paragraph':
                self._analyze_text(block[1])

    def _extract_from_markdown(self):
        """从Markdown文件提取"""
        with open(self.input_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 提取代码块
        code_blocks = re.findall(r'```(\w*)\n(.*?)```', content, re.DOTALL)
        for lang, code in code_blocks:
            self._analyze_code_block(lang, code)

        # 提取表格
        tables = re.findall(r'\|(.+?)\|\n\|[-:| ]+\|\n((?:\|.+\|\n?)*)', content)
        for header, rows in tables:
            table_data = self._parse_markdown_table(header, rows)
            if table_data:
                self._analyze_table(0, table_data)

    def _extract_table_data(self, table: Table) -> List[List[str]]:
        """提取表格数据"""
        rows = []
        for row in table.rows:
            row_data = []
            for cell in row.cells:
                # 处理嵌套表格
                cell_text = self._extract_cell_content(cell)
                row_data.append(cell_text)
            if any(row_data):
                rows.append(row_data)
        return rows

    def _extract_cell_content(self, cell) -> str:
        """递归提取单元格内容"""
        texts = []
        for para in cell.paragraphs:
            if para.text.strip():
                texts.append(para.text.strip())

        # 处理单元格内的嵌套表格
        for table in cell.tables:
            for row in table.rows:
                row_texts = []
                for c in row.cells:
                    row_texts.append(self._extract_cell_content(c))
                if row_texts:
                    texts.append(' | '.join(row_texts))

        return '\n'.join(texts)

    def _parse_markdown_table(self, header: str, rows: str) -> List[List[str]]:
        """解析Markdown表格"""
        result = []

        # 处理表头
        headers = [h.strip() for h in header.split('|') if h.strip()]
        result.append(headers)

        # 处理行
        for row in rows.strip().split('\n'):
            if row.strip() and row.startswith('|'):
                cells = [c.strip() for c in row.split('|')[1:-1]]
                if cells:
                    result.append(cells)

        return result

    def _analyze_table(self, table_index: int, table_data: List[List[str]]):
        """分析表格内容"""
        if not table_data or len(table_data) < 2:
            return

        headers = [h.lower() for h in table_data[0]]
        header_text = ' '.join(headers)

        # 检测API接口表
        if self._is_api_table(headers):
            self._extract_api_from_table(table_index, table_data)

        # 检测参数字段表
        elif self._is_parameter_table(headers):
            self._extract_parameters_from_table(table_data)

        # 检测SQL相关内容
        for row in table_data:
            for cell in row:
                if self._looks_like_sql(cell):
                    sql_def = self._parse_sql(cell)
                    if sql_def:
                        self.sql_tables.append(sql_def)

    def _is_api_table(self, headers: List[str]) -> bool:
        """判断是否为API接口表"""
        api_indicators = ['接口', '功能', '描述', '方法', 'method', 'url', 'path', '地址']
        return any(ind in ' '.join(headers) for ind in api_indicators)

    def _is_parameter_table(self, headers: List[str]) -> bool:
        """判断是否为参数字段表"""
        param_indicators = ['参数', '字段', '类型', '必填', '说明', '描述', 'parameter', 'field']
        return any(ind in ' '.join(headers) for ind in param_indicators)

    def _extract_api_from_table(self, table_index: int, table_data: List[List[str]]):
        """从表格提取API定义"""
        headers = [h.lower() for h in table_data[0]]

        for row in table_data[1:]:
            if len(row) < 2:
                continue

            api = APIDefinition(source_table=table_index)

            for i, cell in enumerate(row):
                if i >= len(headers):
                    continue

                header = headers[i]
                cell_upper = cell.upper()

                if any(k in header for k in ['接口', '名称', 'name', '功能']):
                    api.name = cell
                elif any(k in header for k in ['方法', 'method', '请求方式']):
                    methods = re.findall(r'(GET|POST|PUT|DELETE|PATCH)', cell_upper)
                    api.method = methods[0] if methods else cell
                elif any(k in header for k in ['url', 'path', '地址', '路由']):
                    api.path = cell
                elif any(k in header for k in ['描述', '说明', 'description', '功能']):
                    api.description = cell

            if api.name or api.path:
                self.apis.append(api)

    def _extract_parameters_from_table(self, table_data: List[List[str]]):
        """从表格提取参数定义"""
        # 如果当前没有API，创建一个新API用于存储参数
        if not self.apis:
            self.apis.append(APIDefinition(name="未命名接口"))

        headers = [h.lower() for h in table_data[0]]
        current_api = self.apis[-1]

        for row in table_data[1:]:
            param = {}
            for i, cell in enumerate(row):
                if i >= len(headers):
                    continue

                header = headers[i]
                if any(k in header for k in ['参数', '字段', 'name', 'parameter']):
                    param['name'] = cell
                elif any(k in header for k in ['类型', 'type']):
                    param['type'] = cell
                elif any(k in header for k in ['必填', 'required', '是否必填']):
                    param['required'] = '是' in cell or 'true' in cell.lower() or 'yes' in cell.lower()
                elif any(k in header for k in ['说明', '描述', 'description', '备注']):
                    param['description'] = cell
                elif any(k in header for k in ['示例', 'example', '默认值']):
                    param['example'] = cell

            if param.get('name'):
                current_api.parameters.append(param)

    def _analyze_text(self, text: str):
        """分析文本内容"""
        # 检测JSON
        if self._looks_like_json(text):
            json_obj = self._extract_json(text)
            if json_obj:
                self.json_schemas.append({
                    "type": "json",
                    "source": "text",
                    "content": json_obj
                })

        # 检测SQL
        if self._looks_like_sql(text):
            sql_def = self._parse_sql(text)
            if sql_def:
                self.sql_tables.append(sql_def)

        # 检测业务规则
        rule_patterns = [
            r'^[\d一二三四五六七八九十]+[\.、]\s*',
            r'规则[：:]',
            r'约束[：:]',
            r'(必须|不得|只能|至少|最多|不超过|限定)',
        ]
        if any(re.search(p, text) for p in rule_patterns):
            self.business_rules.append(text)

    def _analyze_code_block(self, lang: str, code: str):
        """分析代码块"""
        if lang.lower() in ['json', 'javascript', 'js'] or self._looks_like_json(code):
            json_obj = self._extract_json(code)
            if json_obj:
                self.json_schemas.append({
                    "type": "json",
                    "source": "code_block",
                    "language": lang,
                    "content": json_obj
                })

                # 尝试推断API结构
                if isinstance(json_obj, dict):
                    self._infer_api_from_json(json_obj)

        elif lang.lower() in ['sql', 'mysql'] or self._looks_like_sql(code):
            sql_def = self._parse_sql(code)
            if sql_def:
                self.sql_tables.append(sql_def)

    def _looks_like_json(self, text: str) -> bool:
        """检测是否像JSON"""
        text = text.strip()
        return (text.startswith('{') and text.endswith('}')) or \
               (text.startswith('[') and text.endswith(']'))

    def _looks_like_sql(self, text: str) -> bool:
        """检测是否像SQL"""
        sql_keywords = ['CREATE TABLE', 'ALTER TABLE', 'INSERT INTO',
                       'UPDATE', 'DELETE FROM', 'SELECT', 'FROM',
                       'ENGINE=InnoDB', 'CHARSET=', 'COMMENT=',
                       'PRIMARY KEY', 'UNIQUE KEY', 'INDEX']
        return any(kw in text.upper() for kw in sql_keywords)

    def _extract_json(self, text: str) -> Optional[Any]:
        """提取JSON对象"""
        try:
            # 清理文本
            cleaned = text.strip()
            cleaned = re.sub(r'^```\w*\n?', '', cleaned)
            cleaned = re.sub(r'\n?```$', '', cleaned)
            return json.loads(cleaned)
        except:
            return None

    def _parse_sql(self, text: str) -> Optional[SQLDefinition]:
        """解析SQL定义"""
        sql_def = SQLDefinition(raw_sql=text[:1000])

        # 提取表名
        create_match = re.search(r'CREATE\s+TABLE\s+[`"\']?(\w+)[`"\']?', text, re.IGNORECASE)
        if create_match:
            sql_def.table_name = create_match.group(1)

            # 提取字段
            field_pattern = r'`(\w+)`\s+(\w+(?:\(\d+(?:,\d+)?\))?)\s*([^,\n]*)'
            for match in re.finditer(field_pattern, text):
                col_name = match.group(1)
                col_type = match.group(2)
                col_attrs = match.group(3).strip()

                column = {
                    "name": col_name,
                    "type": col_type,
                    "nullable": "NOT NULL" not in col_attrs.upper(),
                    "default": None,
                    "comment": None
                }

                # 提取默认值
                default_match = re.search(r'DEFAULT\s+([^\s,]+)', col_attrs, re.IGNORECASE)
                if default_match:
                    column["default"] = default_match.group(1)

                # 提取注释
                comment_match = re.search(r"COMMENT\s*['\"](.+?)['\"]", col_attrs, re.IGNORECASE)
                if comment_match:
                    column["comment"] = comment_match.group(1)

                # 检测主键
                if 'PRIMARY KEY' in col_attrs.upper():
                    sql_def.primary_key = col_name

                sql_def.columns.append(column)

            # 提取索引
            idx_pattern = r'(UNIQUE\s+)?KEY\s+[`"\']?(\w+)[`"\']?\s*\(([^)]+)\)'
            for match in re.finditer(idx_pattern, text, re.IGNORECASE):
                sql_def.indexes.append({
                    "unique": bool(match.group(1)),
                    "name": match.group(2),
                    "columns": [c.strip().strip('`"\'') for c in match.group(3).split(',')]
                })

            # 提取引擎和字符集
            engine_match = re.search(r'ENGINE=(\w+)', text, re.IGNORECASE)
            if engine_match:
                sql_def.engine = engine_match.group(1)

            charset_match = re.search(r'CHARSET=(\w+)', text, re.IGNORECASE)
            if charset_match:
                sql_def.charset = charset_match.group(1)

            return sql_def

        return None

    def _infer_api_from_json(self, json_obj: Dict):
        """从JSON对象推断API结构"""
        # 检测是否为请求/响应结构
        request_indicators = ['referenceNo', 'trackingNo', 'warehouse', 'skuList', 'boxList']
        response_indicators = ['code', 'message', 'data', 'requestId']

        has_request = any(k in json_obj for k in request_indicators)
        has_response = any(k in json_obj for k in response_indicators)

        if has_request:
            self.json_schemas.append({
                "type": "inferred_api_request",
                "content": json_obj
            })

        if has_response:
            self.json_schemas.append({
                "type": "inferred_api_response",
                "content": json_obj
            })


def generate_openapi_spec(extraction_result: Dict, output_path: str):
    """生成OpenAPI规范文件"""
    apis = extraction_result.get("api_definitions", [])
    sql_tables = extraction_result.get("sql_definitions", [])

    spec = {
        "openapi": "3.0.0",
        "info": {
            "title": "API Documentation",
            "version": "1.0.0",
            "description": "Auto-generated from tech design document"
        },
        "paths": {},
        "components": {
            "schemas": {}
        }
    }

    # 生成paths
    for api in apis:
        path = api.get("path", "")
        if not path:
            continue
        if not path.startswith("/"):
            path = "/" + path

        method = api.get("method", "POST").lower()

        if path not in spec["paths"]:
            spec["paths"][path] = {}

        spec["paths"][path][method] = {
            "summary": api.get("name", ""),
            "description": api.get("description", ""),
            "parameters": [
                {
                    "name": p.get("name"),
                    "in": "body",
                    "required": p.get("required", False),
                    "schema": {"type": p.get("type", "string")},
                    "description": p.get("description", "")
                }
                for p in api.get("parameters", [])
            ] if api.get("parameters") else [],
            "responses": {
                "200": {
                    "description": "Success",
                    "content": {
                        "application/json": {
                            "schema": {"type": "object"}
                        }
                    }
                }
            }
        }

    # 从SQL生成schemas
    for sql in sql_tables:
        table_name = sql.get("table_name", "")
        if not table_name:
            continue

        schema_name = ''.join([w.capitalize() for w in table_name.split('_')])

        properties = {}
        required = []

        for col in sql.get("columns", []):
            col_type = col.get("type", "string")
            prop_type = "string"

            if "int" in col_type.lower():
                prop_type = "integer"
            elif "decimal" in col_type.lower() or "double" in col_type.lower() or "float" in col_type.lower():
                prop_type = "number"
            elif "datetime" in col_type.lower() or "timestamp" in col_type.lower():
                prop_type = "string"

            properties[col.get("name", "")] = {
                "type": prop_type,
                "description": col.get("comment", "")
            }

            if not col.get("nullable", True):
                required.append(col.get("name", ""))

        spec["components"]["schemas"][schema_name] = {
            "type": "object",
            "properties": properties,
            "required": required
        }

    with open(output_path, 'w', encoding='utf-8') as f:
        yaml.dump(spec, f, allow_unicode=True, sort_keys=False)


def main():
    import argparse
    parser = argparse.ArgumentParser(description='提取技术方案文档')
    parser.add_argument('input', help='输入文件 (.docx 或 .md)')
    parser.add_argument('output_dir', help='输出目录')
    parser.add_argument('--api-schema', action='store_true',
                        help='同时生成OpenAPI规范文件')
    add_artifact_type_arg(parser)

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[错误] 文件不存在: {args.input}")
        sys.exit(1)

    os.makedirs(args.output_dir, exist_ok=True)

    base_name = Path(args.input).stem
    paths = resolve_output_paths(args.output_dir, args.artifact_type, base_name)
    output_json = paths["json"]
    output_yaml = paths["api_yaml"]
    output_md = paths["md"]

    print(f"[信息] 分析技术方案: {args.input}" + (
        f" (artifact-type={args.artifact_type})" if args.artifact_type else ""))

    extractor = TechDesignExtractor(args.input)
    result = extractor.extract()

    # 产物 metadata：保存原始文件名，不再体现在核心产物文件名中。
    result["_meta"] = make_meta(Path(args.input).name, args.artifact_type, "tech-design")

    # 写入JSON
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"[OK] 提取结果: {output_json}")

    # 写入 Markdown（.md 输入时保留原内容；.docx 输入时跳过，不阻塞）
    if output_md and args.input.lower().endswith(".md"):
        with open(output_md, 'w', encoding='utf-8') as f:
            f.write(Path(args.input).read_text(encoding='utf-8'))
        print(f"[OK] Markdown saved: {output_md}")

    # 生成OpenAPI规范
    if args.api_schema and output_yaml:
        generate_openapi_spec(result, output_yaml)
        print(f"[OK] API规范: {output_yaml}")

    # 输出统计
    print("\n[提取统计]")
    print(f"  - API接口: {len(result['api_definitions'])} 个")
    print(f"  - SQL表: {len(result['sql_definitions'])} 个")
    print(f"  - JSON结构: {len(result['json_schemas'])} 个")
    print(f"  - 业务规则: {len(result['business_rules'])} 条")

    if result['api_definitions']:
        print("\n[API接口列表]")
        for api in result['api_definitions'][:5]:
            method = api.get('method', '???')
            path = api.get('path', '')
            name = api.get('name', '未命名')
            print(f"  [{method:6}] {path:30} - {name}")
        if len(result['api_definitions']) > 5:
            print(f"  ... 还有 {len(result['api_definitions']) - 5} 个接口")

    if result['sql_definitions']:
        print("\n[SQL表列表]")
        for sql in result['sql_definitions']:
            table = sql.get('table_name', 'unknown')
            col_count = len(sql.get('columns', []))
            print(f"  - {table} ({col_count} 个字段)")


if __name__ == '__main__':
    main()
