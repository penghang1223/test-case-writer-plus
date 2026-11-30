#!/usr/bin/env python3
"""
DOCX文档提取工具 - 提取Word文档内容为结构化Markdown和JSON

增强功能：
1. 识别JSON/SQL代码块
2. 提取API接口定义
3. 处理复杂嵌套表格
4. 智能内容分类

使用方法:
    python docx.py <input.docx> <output_dir> [--mode=prd|tech-design]

示例:
    python docx.py input/prd/需求文档.docx requirements/REQ-001-订单功能/extracted
    python docx.py input/tech-design/技术方案.docx extracted/ --mode=tech-design
"""

import json
import os
import sys
import re
import yaml
from pathlib import Path
from typing import Dict, List, Any, Tuple, Optional

if __package__ in (None, ""):
    sys.path[0] = str(Path(__file__).resolve().parents[2])

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.ns import qn
from scripts.extractors._image_gate import enforce_image_analysis_gate
from scripts.extractors._artifact_contract import (
    add_artifact_type_arg,
    infer_mode,
    make_meta,
    resolve_output_paths,
)


class ContentExtractor:
    """增强型内容提取器"""

    def __init__(self, docx_path: str, mode: str = "auto"):
        self.docx_path = docx_path
        self.mode = mode
        self.doc = Document(docx_path)
        self.content_structure = {
            "metadata": {
                "source": os.path.basename(docx_path),
                "title": "",
                "version": "",
                "author": "",
                "doc_type": "unknown",
                "extracted_at": self._get_timestamp()
            },
            "sections": [],
            "tables": [],
            "code_blocks": [],
            "api_definitions": [],
            "sql_definitions": [],
            "business_rules": [],
            "images": []
        }

    def _get_timestamp(self) -> str:
        from datetime import datetime
        return datetime.now().isoformat()

    def is_api_document(self) -> bool:
        """检测是否为API/技术方案文档"""
        api_keywords = [
            r'接口', r'API', r'endpoint', r'url',
            r'POST', r'GET', r'PUT', r'DELETE', r'PATCH',
            r'JSON', r'request', r'response',
            r'参数', r'parameter',
            r'CREATE TABLE', r'SQL',
            r'三方仓', r'推送'
        ]

        text_content = []
        for para in self.doc.paragraphs:
            if para.text.strip():
                text_content.append(para.text.strip())

        for table in self.doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        text_content.append(cell.text.strip())

        full_text = '\n'.join(text_content)

        matches = 0
        for keyword in api_keywords:
            if re.search(keyword, full_text, re.IGNORECASE):
                matches += 1

        # 匹配5个以上关键词认为是API文档
        return matches >= 5

    def looks_like_json(self, text: str) -> bool:
        """检测文本是否像JSON"""
        json_patterns = [
            r'^\s*\{[\s\S]*\}\s*$',  # 对象
            r'^\s*\[[\s\S]*\]\s*$',  # 数组
            r'"\w+":\s*"[^"]*"',     # 键值对
            r'"\w+":\s*\d+',          # 数字值
            r'"\w+":\s*(true|false|null)',  # 布尔/null
        ]
        return any(re.search(p, text.strip()) for p in json_patterns)

    def looks_like_sql(self, text: str) -> bool:
        """检测文本是否像SQL"""
        sql_patterns = [
            r'CREATE\s+TABLE',
            r'ALTER\s+TABLE',
            r'INSERT\s+INTO',
            r'UPDATE\s+\w+\s+SET',
            r'DELETE\s+FROM',
            r'SELECT\s+.*\s+FROM',
            r'`\w+`\s+\w+\(',  # 字段定义
            r'ENGINE=InnoDB',
            r'COMMENT=',
        ]
        return any(re.search(p, text, re.IGNORECASE) for p in sql_patterns)

    def extract_json_structure(self, text: str) -> Optional[Dict]:
        """尝试提取JSON结构"""
        try:
            # 清理可能的格式问题
            cleaned = text.strip()
            # 移除markdown代码块标记
            cleaned = re.sub(r'^```\w*\n?', '', cleaned)
            cleaned = re.sub(r'\n?```$', '', cleaned)
            return json.loads(cleaned)
        except:
            return None

    def extract_sql_info(self, text: str) -> Optional[Dict]:
        """提取SQL表结构信息"""
        info = {
            "type": "unknown",
            "table_name": None,
            "columns": [],
            "indexes": [],
            "raw": text[:500] if len(text) > 500 else text
        }

        # 检测表名
        create_match = re.search(r'CREATE\s+TABLE\s+[`"]?(\w+)[`"]?', text, re.IGNORECASE)
        if create_match:
            info["type"] = "CREATE_TABLE"
            info["table_name"] = create_match.group(1)

        # 提取字段
        field_pattern = r'`(\w+)`\s+(\w+(?:\(\d+(?:,\d+)?\))?)\s*(.*?)(?:,|\n|$)'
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

            info["columns"].append(column)

        # 提取索引
        idx_pattern = r'(UNIQUE\s+)?KEY\s+[`"]?(\w+)[`"]?\s*\(([^)]+)\)'
        for match in re.finditer(idx_pattern, text, re.IGNORECASE):
            info["indexes"].append({
                "unique": bool(match.group(1)),
                "name": match.group(2),
                "columns": [c.strip().strip('`') for c in match.group(3).split(',')]
            })

        return info

    def extract_api_from_table(self, table_data: List[List[str]]) -> Optional[Dict]:
        """从表格中提取API定义"""
        if not table_data or len(table_data) < 2:
            return None

        headers = [h.lower() for h in table_data[0]]

        # 检测API接口表格的特征
        api_indicators = ['接口', '方法', 'url', 'path', 'endpoint', '描述', '功能']
        has_api_indicator = any(ind in ' '.join(headers) for ind in api_indicators)

        if not has_api_indicator:
            return None

        apis = []
        for row in table_data[1:]:
            if len(row) < 2:
                continue

            api_info = {
                "name": "",
                "method": "",
                "path": "",
                "description": "",
                "parameters": [],
                "responses": []
            }

            for i, cell in enumerate(row):
                if i >= len(headers):
                    continue

                header = headers[i]
                cell_lower = cell.lower()

                if '接口' in header or 'name' in header:
                    api_info["name"] = cell
                elif '方法' in header or 'method' in header:
                    # 检测HTTP方法
                    methods = re.findall(r'(GET|POST|PUT|DELETE|PATCH)', cell_upper := cell.upper())
                    api_info["method"] = methods[0] if methods else cell
                elif 'url' in header or 'path' in header or '地址' in header:
                    api_info["path"] = cell
                elif '描述' in header or '功能' in header or 'description' in header:
                    api_info["description"] = cell

            if api_info["name"] or api_info["path"]:
                apis.append(api_info)

        return {"apis": apis} if apis else None

    def extract_table_enhanced(self, table: Table, table_index: int) -> Tuple[List[str], Dict]:
        """增强版表格提取"""
        rows = []
        for row in table.rows:
            row_data = []
            for cell in row.cells:
                # 递归提取单元格中的内容（包括嵌套表格）
                cell_text = self._extract_cell_content(cell)
                row_data.append(cell_text)
            if row_data:
                rows.append(row_data)

        if not rows:
            return [], {}

        # 生成Markdown表格
        md = []
        md.append('| ' + ' | '.join(rows[0]) + ' |')
        md.append('|' + '|'.join(['---' for _ in rows[0]]) + '|')
        for row in rows[1:]:
            md.append('| ' + ' | '.join(row) + ' |')

        # 检查是否包含JSON/SQL/API定义
        table_content = '\n'.join(['|'.join(row) for row in rows])

        table_data = {
            "index": table_index,
            "headers": rows[0] if rows else [],
            "rows": rows[1:] if len(rows) > 1 else [],
            "contains_json": False,
            "contains_sql": False,
            "extracted_apis": None,
            "extracted_json": None,
            "extracted_sql": None
        }

        # 尝试提取JSON
        if self.looks_like_json(table_content):
            table_data["contains_json"] = True
            json_obj = self.extract_json_structure(table_content)
            if json_obj:
                table_data["extracted_json"] = json_obj
                self.content_structure["code_blocks"].append({
                    "type": "json",
                    "source": f"table_{table_index}",
                    "content": json_obj
                })

        # 尝试提取SQL
        if self.looks_like_sql(table_content):
            table_data["contains_sql"] = True
            sql_info = self.extract_sql_info(table_content)
            if sql_info:
                table_data["extracted_sql"] = sql_info
                self.content_structure["sql_definitions"].append(sql_info)

        # 尝试提取API
        api_info = self.extract_api_from_table(rows)
        if api_info:
            table_data["extracted_apis"] = api_info
            self.content_structure["api_definitions"].extend(api_info["apis"])

        return md, table_data

    def _extract_cell_content(self, cell) -> str:
        """递归提取单元格内容"""
        texts = []
        for para in cell.paragraphs:
            if para.text.strip():
                texts.append(para.text.strip())

        # 处理单元格中的表格
        for table in cell.tables:
            for row in table.rows:
                row_texts = []
                for c in row.cells:
                    row_texts.append(self._extract_cell_content(c))
                if row_texts:
                    texts.append(' | '.join(row_texts))

        return ' '.join(texts) if texts else ''

    def extract_images(self, output_dir: str) -> List[Dict]:
        """提取文档中的图片"""
        images = []
        image_dir = os.path.join(output_dir, "images")
        os.makedirs(image_dir, exist_ok=True)

        rels = self.doc.part.rels
        image_count = 0

        for rel in rels.values():
            if "image" in rel.target_ref:
                image_count += 1
                image_name = f"image_{image_count:03d}.{rel.target_ref.split('.')[-1]}"
                image_path = os.path.join(image_dir, image_name)

                try:
                    image_data = rel.target_part.blob
                    with open(image_path, 'wb') as f:
                        f.write(image_data)

                    images.append({
                        "filename": image_name,
                        "path": f"./images/{image_name}",
                        "original_ref": rel.target_ref,
                        "size": len(image_data)
                    })
                except Exception as e:
                    print(f"[警告] 提取图片失败: {e}")

        return images

    def extract(self) -> Tuple[str, Dict]:
        """执行完整提取"""
        # 检测文档类型
        is_api_doc = self.is_api_document()
        if self.mode == "auto":
            self.mode = "tech-design" if is_api_doc else "prd"
        self.content_structure["metadata"]["doc_type"] = self.mode

        md_lines = []
        current_section = None
        current_text = []
        table_index = 0

        for element in self.doc.element.body:
            tag = element.tag.split('}')[-1] if '}' in element.tag else element.tag

            if tag == 'p':
                para = Paragraph(element, self.doc)
                text = para.text.strip()

                if not text:
                    continue

                # 检测标题
                style_name = para.style.name if para.style else ""
                if style_name and style_name.startswith('Heading'):
                    # 保存上一个section
                    if current_section and current_text:
                        current_section["content"] = '\n'.join(current_text)
                        self.content_structure["sections"].append(current_section)

                    level = 1
                    try:
                        level = int(style_name.replace('Heading', ''))
                    except:
                        pass

                    current_section = {
                        "level": level,
                        "title": text,
                        "content": ""
                    }
                    md_lines.append('#' * level + ' ' + text)
                    current_text = []

                    if level == 1 and not self.content_structure["metadata"]["title"]:
                        self.content_structure["metadata"]["title"] = text
                else:
                    # 检测代码块
                    if self.looks_like_json(text):
                        json_obj = self.extract_json_structure(text)
                        if json_obj:
                            self.content_structure["code_blocks"].append({
                                "type": "json",
                                "source": "paragraph",
                                "content": json_obj
                            })
                            md_lines.append(f"```json\n{text}\n```")
                            current_text.append(text)
                            continue

                    if self.looks_like_sql(text):
                        sql_info = self.extract_sql_info(text)
                        if sql_info:
                            self.content_structure["sql_definitions"].append(sql_info)
                            md_lines.append(f"```sql\n{text}\n```")
                            current_text.append(text)
                            continue

                    # 检测业务规则
                    rule_patterns = [
                        r'^[\d一二三四五六七八九十]+[\.、]\s*',
                        r'^(规则|业务规则|约束|限制)[：:]',
                        r'(必须|不得|只能|至少|最多|不超过)',
                    ]
                    if any(re.search(p, text) for p in rule_patterns):
                        self.content_structure["business_rules"].append(text)

                    md_lines.append(text)
                    current_text.append(text)

            elif tag == 'tbl':
                table = Table(element, self.doc)
                table_index += 1
                table_md, table_data = self.extract_table_enhanced(table, table_index)

                if table_md:
                    if current_section and current_text:
                        current_section["content"] = '\n'.join(current_text)

                    md_lines.append('')
                    md_lines.append(f'<!-- Table {table_index} -->')
                    md_lines.extend(table_md)
                    md_lines.append('')
                    md_lines.append(f'<!-- End Table {table_index} -->')
                    md_lines.append('')

                    self.content_structure["tables"].append(table_data)
                    current_text = []

        # 保存最后一个section
        if current_section and current_text:
            current_section["content"] = '\n'.join(current_text)
            self.content_structure["sections"].append(current_section)

        return '\n'.join(md_lines), self.content_structure


def generate_api_schema(content_structure: Dict, output_path: str):
    """生成OpenAPI格式的API规范文件"""
    apis = content_structure.get("api_definitions", [])
    sql_defs = content_structure.get("sql_definitions", [])

    if not apis and not sql_defs:
        return

    api_schema = {
        "openapi": "3.0.0",
        "info": {
            "title": content_structure["metadata"]["title"] or "API Documentation",
            "version": "1.0.0",
            "description": f"Auto-generated from {content_structure['metadata']['source']}"
        },
        "paths": {},
        "components": {
            "schemas": {}
        }
    }

    # 从SQL定义生成数据模型
    for sql in sql_defs:
        if sql.get("table_name"):
            table_name = sql["table_name"]
            schema_name = ''.join([w.capitalize() for w in table_name.split('_')])

            properties = {}
            required = []

            for col in sql.get("columns", []):
                prop_type = "string"
                if "int" in col["type"].lower():
                    prop_type = "integer"
                elif "decimal" in col["type"].lower() or "double" in col["type"].lower():
                    prop_type = "number"
                elif "datetime" in col["type"].lower():
                    prop_type = "string"
                    prop_format = "date-time"

                properties[col["name"]] = {
                    "type": prop_type,
                    "description": col.get("comment", "")
                }

                if not col.get("nullable", True):
                    required.append(col["name"])

            api_schema["components"]["schemas"][schema_name] = {
                "type": "object",
                "properties": properties,
                "required": required
            }

    # 从API定义生成paths
    for api in apis:
        path = api.get("path", "/unknown")
        method = api.get("method", "POST").lower()

        if not path.startswith('/'):
            path = '/' + path

        if path not in api_schema["paths"]:
            api_schema["paths"][path] = {}

        api_schema["paths"][path][method] = {
            "summary": api.get("name", ""),
            "description": api.get("description", ""),
            "requestBody": {
                "content": {
                    "application/json": {
                        "schema": {"type": "object"}
                    }
                }
            },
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

    with open(output_path, 'w', encoding='utf-8') as f:
        yaml.dump(api_schema, f, allow_unicode=True, sort_keys=False)

    print(f"[OK] API Schema saved: {output_path}")


def enrich_from_md(md_path: str, json_structure: Dict) -> Dict:
    """
    从MD文件解析代码块，补充JSON结构中缺失的信息

    当JSON提取的API定义不完整时（缺少method/path），从MD文件的代码块中提取：
    1. JSON请求/响应示例
    2. SQL表结构
    3. 接口描述上下文
    """
    if not os.path.exists(md_path):
        return json_structure

    print(f"[信息] 从MD文件补充信息: {md_path}")

    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # 提取代码块中的JSON
    json_blocks = re.findall(r'```(?:json)?\s*\n(.*?)\n```', md_content, re.DOTALL)
    for block in json_blocks:
        block = block.strip()
        if not block:
            continue
        # 尝试解析JSON
        try:
            # 可能是JSON对象或JSON片段
            if block.startswith('{') or block.startswith('['):
                json_obj = json.loads(block)
                # 检查是否已存在
                exists = False
                for existing in json_structure.get("code_blocks", []):
                    if existing.get("content") == json_obj:
                        exists = True
                        break
                if not exists:
                    json_structure["code_blocks"].append({
                        "type": "json",
                        "source": "md_fallback",
                        "content": json_obj
                    })
        except:
            pass

    # 提取代码块中的SQL
    sql_blocks = re.findall(r'```(?:sql)?\s*\n(.*?)\n```', md_content, re.DOTALL)
    for block in sql_blocks:
        block = block.strip()
        if not block:
            continue
        # 检查是否像SQL
        if re.search(r'CREATE\s+TABLE|ALTER\s+TABLE|SELECT\s+', block, re.IGNORECASE):
            # 尝试提取SQL信息
            sql_info = None
            # 复用现有的SQL提取逻辑
            for pattern in [r'CREATE\s+TABLE\s+[`""]?(\w+)[`""]?']:
                if re.search(pattern, block, re.IGNORECASE):
                    # 简单的SQL提取
                    sql_info = extract_sql_from_text(block)
                    break

            if sql_info:
                # 检查是否已存在
                exists = False
                table_name = sql_info.get("table_name")
                for existing in json_structure.get("sql_definitions", []):
                    if existing.get("table_name") == table_name:
                        exists = True
                        break
                if not exists:
                    json_structure["sql_definitions"].append(sql_info)

    # 从MD文本中补充API的method和path
    md_lines = md_content.split('\n')
    for api in json_structure.get("api_definitions", []):
        name = api.get("name", "")
        if not name:
            continue

        # 如果已经有method和path，跳过
        if api.get("method") and api.get("path"):
            continue

        # 从功能描述推断method
        if not api.get("method"):
            desc = api.get("description", "")
            method = infer_method_from_description(name, desc)
            if method:
                api["method"] = method

        # 从名称生成path（优先使用生成的路径，而不是从MD模糊匹配）
        if not api.get("path"):
            api["path"] = generate_path_from_name(name, api.get("description", ""))

        # 可选：在MD中搜索接口名称附近的明确HTTP方法和路径信息
        # 只在表格行中搜索（接口定义表格）
        in_api_table = False
        for i, line in enumerate(md_lines):
            # 检测是否在接口表格中（接口表格前有"<!-- Table"标记）
            if '<!-- Table' in line:
                in_api_table = True
            if '<!-- End Table' in line:
                in_api_table = False

            # 只在接口表格行中匹配，并且行以"|"开头（表格行）
            if in_api_table and line.strip().startswith('|') and name in line:
                # 向前向后搜索几行
                context = '\n'.join(md_lines[max(0, i-3):min(len(md_lines), i+3)])

                # 尝试提取明确的HTTP方法（必须是大写的GET/POST等）
                method_match = re.search(r'\b(GET|POST|PUT|DELETE|PATCH)\b', context)
                if method_match and not api.get("method"):
                    api["method"] = method_match.group(1).upper()

                # 尝试提取明确的路径（必须包含/api/）
                path_match = re.search(r'(/api/[a-zA-Z0-9/_-]+)', context)
                if path_match and api.get("path", "").startswith('/api/entity'):
                    # 只有当前路径是默认的entity时才替换
                    api["path"] = path_match.group(1)

                break

    return json_structure


def extract_sql_from_text(text: str) -> Optional[Dict]:
    """从文本中提取SQL表结构信息（简化版）"""
    info = {
        "type": "unknown",
        "table_name": None,
        "columns": [],
        "indexes": []
    }

    # 检测表名
    create_match = re.search(r'CREATE\s+TABLE\s+[`""]?(\w+)[`""]?', text, re.IGNORECASE)
    if create_match:
        info["type"] = "CREATE_TABLE"
        info["table_name"] = create_match.group(1)

    # 提取字段
    field_pattern = r'`(\w+)`\s+(\w+(?:\(\d+(?:,\d+)?\))?)\s*(.*?)(?:,|\n|$)'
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

        info["columns"].append(column)

    # 提取索引
    idx_pattern = r'(UNIQUE\s+)?KEY\s+[`""]?(\w+)[`""]?\s*\(([^)]+)\)'
    for match in re.finditer(idx_pattern, text, re.IGNORECASE):
        info["indexes"].append({
            "unique": bool(match.group(1)),
            "name": match.group(2),
            "columns": [c.strip().strip('`') for c in match.group(3).split(',')]
        })

    return info if info["table_name"] else None


def infer_method_from_description(name: str, description: str) -> Optional[str]:
    """从接口名称和描述推断HTTP方法"""
    name_lower = name.lower()
    desc_lower = description.lower() if description else ""

    # POST方法关键词
    post_keywords = ['创建', '新增', '添加', '保存', '提交', '导入', '确认', '取消', '中止', '停止', '发货', '推送', 'create', 'add', 'save', 'submit', 'import', 'confirm', 'cancel', 'suspend', 'stop', 'ship', 'push']
    # GET方法关键词
    get_keywords = ['获取', '查询', '查看', '列表', '详情', '打印', 'get', 'query', 'list', 'detail', 'print', 'search']
    # PUT方法关键词
    put_keywords = ['更新', '修改', '编辑', 'put', 'update', 'edit', 'modify']
    # DELETE方法关键词
    delete_keywords = ['删除', '移除', 'delete', 'remove']

    for keyword in post_keywords:
        if keyword in name_lower or keyword in desc_lower:
            return "POST"
    for keyword in put_keywords:
        if keyword in name_lower or keyword in desc_lower:
            return "PUT"
    for keyword in delete_keywords:
        if keyword in name_lower or keyword in desc_lower:
            return "DELETE"
    for keyword in get_keywords:
        if keyword in name_lower or keyword in desc_lower:
            return "GET"

    return None


def generate_path_from_name(name: str, description: str = "") -> str:
    """从接口名称和描述生成API路径"""
    # 移除括号内容
    name = re.sub(r'[（(].*?[)）]', '', name)
    name = name.strip()

    # 映射常见操作
    path_mapping = {
        '创建': 'create',
        '新增': 'create',
        '添加': 'add',
        '保存': 'save',
        '更新': 'update',
        '修改': 'update',
        '编辑': 'edit',
        '删除': 'delete',
        '移除': 'remove',
        '查询': 'query',
        '获取': 'get',
        '查看': 'detail',
        '列表': 'list',
        '导入': 'import',
        '导出': 'export',
        '确认': 'confirm',
        '取消': 'cancel',
        '中止': 'suspend',
        '停止': 'stop',
        '发货': 'ship',
        '打印': 'print',
    }

    # 提取实体名称映射（中文->英文）
    entity_mapping = {
        '采购单': 'procure',
        '采购': 'procure',
        '订单': 'order',
        '入库单': 'inbound',
        '出库单': 'outbound',
        '库存': 'inventory',
        '商品': 'product',
        '用户': 'user',
        '箱子': 'box',
        '箱唛': 'boxmark',
        '仓库': 'warehouse',
    }

    # 查找实体名称（先从name中找，再从description中找）
    entity = None
    search_text = name + " " + description
    for cn, en in entity_mapping.items():
        if cn in search_text:
            entity = en
            break

    # 如果没找到实体，使用默认的
    if not entity:
        entity = 'entity'

    # 提取操作
    action = None
    for cn, en in path_mapping.items():
        if cn in name:
            action = en
            break

    # 如果没找到操作，根据实体判断
    if not action:
        # 特殊处理CRUD
        if '增删改查' in name:
            return f"/api/{entity}"
        action = 'action'

    return f"/api/{entity}/{action}"


def main():
    import argparse
    parser = argparse.ArgumentParser(description='提取DOCX文档为结构化数据')
    parser.add_argument('input', help='输入DOCX文件路径')
    parser.add_argument('output_dir', help='输出目录')
    parser.add_argument('--mode', choices=['prd', 'tech-design', 'auto'],
                        default='auto', help='提取模式 (默认: auto)')
    parser.add_argument('--no-api-schema', action='store_true',
                        help='不生成API Schema文件')
    parser.add_argument('--no-md-fallback', action='store_true',
                        help='不从MD文件fallback补充信息')
    add_artifact_type_arg(parser)

    args = parser.parse_args()

    docx_path = args.input
    output_dir = args.output_dir

    if not os.path.exists(docx_path):
        print(f"[错误] 文件不存在: {docx_path}")
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    base_name = Path(docx_path).stem
    paths = resolve_output_paths(output_dir, args.artifact_type, base_name)
    output_md = paths["md"]
    output_json = paths["json"]
    # artifact-type 显式指定时，若 mode 仍为 auto 则按 artifact-type 推断提取模式。
    effective_mode = args.mode
    if args.artifact_type and args.mode == "auto":
        effective_mode = infer_mode(args.artifact_type)

    print(f"[信息] 提取文档: {docx_path}")
    print(f"[信息] 模式: {effective_mode}" + (
        f" (artifact-type={args.artifact_type})" if args.artifact_type else ""))

    # 执行提取
    extractor = ContentExtractor(docx_path, mode=effective_mode)
    md_content, structure = extractor.extract()

    # 提取图片
    images = extractor.extract_images(output_dir)
    structure["images"] = images
    if images:
        print(f"[OK] 提取了 {len(images)} 张图片")

    # 产物 metadata：保存原始文件名，不再体现在核心产物文件名中。
    structure["_meta"] = make_meta(Path(docx_path).name, args.artifact_type, effective_mode)

    # 写入Markdown
    with open(output_md, 'w', encoding='utf-8') as f:
        f.write(md_content)
    print(f"[OK] Markdown saved: {output_md}")

    # 从MD文件fallback补充信息（如果不禁用）
    if not args.no_md_fallback and os.path.exists(output_md):
        structure = enrich_from_md(output_md, structure)

    # 写入JSON
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(structure, f, ensure_ascii=False, indent=2)
    print(f"[OK] JSON saved: {output_json}")

    # 生成API Schema (技术方案模式)
    if effective_mode in ['tech-design', 'auto'] and not args.no_api_schema:
        if structure.get("api_definitions") or structure.get("sql_definitions"):
            api_schema_path = paths["api_yaml"] or os.path.join(output_dir, f"{base_name}-api.yaml")
            generate_api_schema(structure, api_schema_path)

    # 输出统计信息
    print("\n[统计信息]")
    print(f"  - 章节数: {len(structure['sections'])}")
    print(f"  - 表格数: {len(structure['tables'])}")
    print(f"  - 代码块: {len(structure['code_blocks'])} (JSON/SQL)")
    print(f"  - API定义: {len(structure['api_definitions'])}")
    print(f"  - SQL定义: {len(structure['sql_definitions'])}")
    print(f"  - 业务规则: {len(structure['business_rules'])}")
    print(f"  - 图片: {len(structure['images'])}")

    if not args.no_md_fallback:
        print("\n[MD Fallback]")
        print("  - 已启用从MD文件补充信息")
        # 统计补充的method和path
        enriched_apis = [a for a in structure['api_definitions'] if a.get('method') or a.get('path')]
        if enriched_apis:
            print(f"  - 已补充Method/Path的API: {len(enriched_apis)} 个")

    if structure['api_definitions']:
        print("\n[识别到的API接口]")
        for api in structure['api_definitions'][:5]:
            method = api.get('method', 'UNKNOWN')
            path = api.get('path', '')
            name = api.get('name', '')
            print(f"  - [{method}] {path} - {name}")
        if len(structure['api_definitions']) > 5:
            print(f"  ... 还有 {len(structure['api_definitions']) - 5} 个接口")

    if structure['sql_definitions']:
        print("\n[识别到的SQL表]")
        for sql in structure['sql_definitions']:
            table = sql.get('table_name', 'unknown')
            col_count = len(sql.get('columns', []))
            print(f"  - {table} ({col_count} 个字段)")

    print("\n[完成] 文档提取完成")

    # Step 0.6: 图片分析闸门 - 强制检查图片分析完整性
    # 如果 output_dir 是 extracted/ 目录，则向上推断 requirements_dir
    output_path = Path(output_dir)
    gate_base = output_path.parent if output_path.name == "extracted" else output_path
    gate_result = enforce_image_analysis_gate(gate_base)
    if gate_result["passed"]:
        print("[OK] 图片分析闸门通过")
    else:
        print("[错误] 图片分析未通过，请按上方指引修复后重新执行")


if __name__ == '__main__':
    main()
