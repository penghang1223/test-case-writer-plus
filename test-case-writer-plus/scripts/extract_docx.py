#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DOCX文档提取工具 - 增强版
提取Word文档内容为结构化Markdown、JSON和YAML

增强功能:
1. API自动提取: 从文本中识别API路径和HTTP方法
2. 业务对象检测: 自动识别PRD中的业务实体
3. EasyOCR支持: 更准确的中文图片识别
4. YAML输出: OpenAPI格式接口定义

使用方法:
    python extract_docx.py <input.docx> <output_dir>

示例:
    python extract_docx.py input/prd/需求文档.docx requirements/REQ-001-订单功能/extracted
"""

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
import json
import os
import sys
import re
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Any

# Windows编码配置
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

# 可选依赖
HAS_YAML = False
HAS_EASYOCR = False
HAS_PYTESSERACT = False

try:
    import yaml
    HAS_YAML = True
except ImportError:
    pass

try:
    import easyocr
    HAS_EASYOCR = True
except ImportError:
    pass

try:
    import pytesseract
    from PIL import Image
    # 尝试设置Windows常见安装路径
    possible_paths = [
        r'C:\Program Files\Tesseract-OCR\tesseract.exe',
        r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
        r'C:\Users\admin\AppData\Local\Tesseract-OCR\tesseract.exe',
    ]
    for path in possible_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            break
    HAS_PYTESSERACT = True
except ImportError:
    pass


# =============================================================================
# 业务对象和API检测配置
# =============================================================================

# 常见业务对象关键词映射
BUSINESS_OBJECT_KEYWORDS = {
    "订单": {"id": "Order", "related": ["订单号", "订单状态", "订单金额"]},
    "商品": {"id": "Product", "related": ["商品ID", "商品名称", "商品价格"]},
    "SKU": {"id": "SKU", "related": ["SKU编码", "SKU名称", "SKU库存"]},
    "库存": {"id": "Inventory", "related": ["库存数量", "可用库存", "占用库存"]},
    "用户": {"id": "User", "related": ["用户ID", "用户名", "用户类型"]},
    "支付": {"id": "Payment", "related": ["支付单号", "支付方式", "支付状态"]},
    "仓库": {"id": "Warehouse", "related": ["仓库ID", "仓库名称", "仓库地址"]},
    "供应商": {"id": "Supplier", "related": ["供应商ID", "供应商名称"]},
    "采购单": {"id": "PurchaseOrder", "related": ["采购单号", "采购状态"]},
    "箱唛": {"id": "CartonLabel", "related": ["箱唛编号", "箱唛状态", "箱号"]},
    "采购入库单": {"id": "PurchaseInbound", "related": ["入库单号", "入库状态"]},
    "店铺": {"id": "Shop", "related": ["店铺ID", "店铺名称"]},
    "平台": {"id": "Platform", "related": ["平台类型", "平台店铺"]},
    "促销": {"id": "Promotion", "related": ["活动ID", "促销类型", "活动时间"]},
    "VIP": {"id": "VIPSubscription", "related": ["套餐类型", "套餐状态"]},
    "任务": {"id": "Task", "related": ["任务ID", "任务状态", "任务类型"]},
    "客户": {"id": "Customer", "related": ["客户ID", "客户等级"]},
    "发票": {"id": "Invoice", "related": ["发票号", "发票类型"]},
    "物流": {"id": "Logistics", "related": ["物流单号", "物流状态"]},
}

# HTTP方法检测
HTTP_METHODS = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']

# API路径正则模式
API_PATTERNS = [
    r'(GET|POST|PUT|DELETE|PATCH)\s+(/[\w\/\-_{}]+)',
    r'(GET|POST|PUT|DELETE|PATCH)\s+(http[s]?://[^\s]+)',
    r'(/api/[\w\/\-_{}]+)',
    r'(/v\d+/[\w\/\-_{}]+)',
]

# 功能点检测关键词
FEATURE_KEYWORDS = [
    "功能", "支持", "修改", "编辑", "查询", "设置",
    "新增", "删除", "导入", "导出", "批量", "自动",
    "创建", "更新", "取消", "审核", "确认", "推送"
]


class DocxExtractor:
    """Word文档提取器 - 增强版"""

    def __init__(self, docx_path: str, output_dir: str):
        self.input_path = Path(docx_path).resolve()
        self.output_dir = Path(output_dir).resolve()
        self.images_dir = self.output_dir / "images"

        # 确保输出目录存在
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.images_dir.mkdir(parents=True, exist_ok=True)

        # 加载文档
        try:
            self.doc = Document(str(self.input_path))
            print(f"✓ 成功加载文档: {self.input_path.name}")
        except Exception as e:
            print(f"✗ 加载文档失败: {e}")
            raise

        # 初始化数据结构
        self.extracted_data = {
            "metadata": {},
            "content": {
                "paragraphs": [],
                "tables": [],
                "headings": []
            },
            "images": []
        }

        self.all_text_content = ""  # 用于关键词搜索的完整文本

    def extract_all(self) -> Dict:
        """提取所有内容"""
        print("\n开始提取文档内容...")

        # 提取元数据
        self._extract_metadata()

        # 提取段落和标题
        self._extract_paragraphs()

        # 提取表格
        self._extract_tables()

        # 提取图片
        self._extract_images()

        # 提取结构化信息
        self._extract_structured_info()

        print(f"✓ 提取完成")
        return self.extracted_data

    def _extract_metadata(self):
        """提取文档元数据"""
        core_props = self.doc.core_properties

        self.extracted_data["metadata"] = {
            "title": core_props.title or self.input_path.stem,
            "author": core_props.author or "Unknown",
            "created": str(core_props.created) if core_props.created else None,
            "modified": str(core_props.modified) if core_props.modified else None,
            "filename": self.input_path.name,
            "extracted_at": datetime.now().isoformat()
        }

        print(f"  - 标题: {self.extracted_data['metadata']['title']}")
        print(f"  - 作者: {self.extracted_data['metadata']['author']}")

    def _extract_paragraphs(self):
        """提取段落和标题"""
        paragraphs = []
        headings = []

        for i, para in enumerate(self.doc.paragraphs):
            text = para.text.strip()
            if not text:
                continue

            # 检测标题（基于样式）
            style_name = para.style.name if para.style else "Normal"
            is_heading = style_name.startswith('Heading') or text.startswith('#')

            para_data = {
                "index": i,
                "text": text,
                "style": style_name,
                "is_heading": is_heading,
                "level": self._get_heading_level(style_name, text)
            }

            paragraphs.append(para_data)

            if is_heading:
                headings.append(para_data)

            # 累积文本用于关键词搜索
            self.all_text_content += text + " "

        self.extracted_data["content"]["paragraphs"] = paragraphs
        self.extracted_data["content"]["headings"] = headings

        print(f"  - 段落数: {len(paragraphs)}")
        print(f"  - 标题数: {len(headings)}")

    def _get_heading_level(self, style_name: str, text: str) -> int:
        """获取标题级别"""
        # 从样式名判断
        if style_name.startswith('Heading'):
            try:
                return int(style_name.replace('Heading', ''))
            except:
                pass

        # 从Markdown风格判断
        if text.startswith('#'):
            return len(text) - len(text.lstrip('#'))

        # 从中文数字判断
        if text.startswith('一、') or text.startswith('1.') or text.startswith('一.'):
            return 1
        if text.startswith('1.1') or text.startswith('（一）') or text.startswith('(一)'):
            return 2
        if text.startswith('1.1.1') or text.startswith('（1）') or text.startswith('(1)'):
            return 3

        return 0

    def _extract_tables(self):
        """提取表格"""
        tables = []

        for i, table in enumerate(self.doc.tables):
            table_data = {
                "index": i,
                "rows": len(table.rows),
                "cols": len(table.columns),
                "data": []
            }

            for row in table.rows:
                row_data = []
                for cell in row.cells:
                    # 清理单元格文本，保留代码块格式
                    cell_text = cell.text.strip()
                    row_data.append(cell_text)
                table_data["data"].append(row_data)

            tables.append(table_data)

        self.extracted_data["content"]["tables"] = tables
        print(f"  - 表格数: {len(tables)}")

    def _extract_images(self):
        """提取图片"""
        image_count = 0
        rels = self.doc.part.rels

        for rel in rels.values():
            if "image" in rel.target_ref:
                try:
                    image_part = rel.target_part
                    image_bytes = image_part.blob

                    # 生成文件名（使用哈希避免重复）
                    image_hash = hashlib.md5(image_bytes).hexdigest()[:8]
                    ext = self._get_image_extension(image_part.content_type)
                    image_filename = f"image_{image_count + 1:03d}_{image_hash}{ext}"
                    image_path = self.images_dir / image_filename

                    # 保存图片
                    with open(image_path, 'wb') as f:
                        f.write(image_bytes)

                    self.extracted_data["images"].append({
                        "filename": image_filename,
                        "path": str(image_path),
                        "hash": image_hash
                    })

                    image_count += 1

                except Exception as e:
                    print(f"  警告: 提取图片失败: {e}")

        print(f"  - 图片数: {image_count} (保存到 {self.images_dir})")

    def _get_image_extension(self, content_type: str) -> str:
        """根据内容类型获取图片扩展名"""
        extensions = {
            'image/png': '.png',
            'image/jpeg': '.jpg',
            'image/gif': '.gif',
            'image/bmp': '.bmp'
        }
        return extensions.get(content_type, '.png')

    def _extract_structured_info(self):
        """提取结构化信息（业务对象、API、功能点）"""
        print("\n提取结构化信息...")

        # 1. 提取业务对象
        business_objects = self._extract_business_objects()
        self.extracted_data["business_objects"] = business_objects
        print(f"  - 识别业务对象: {len(business_objects)} 个")
        for obj in business_objects:
            print(f"    • {obj['id']} ({obj['name']})")

        # 2. 提取API
        apis = self._extract_apis()
        self.extracted_data["apis"] = apis
        print(f"  - 识别API: {len(apis)} 个")
        for api in apis[:5]:  # 只显示前5个
            print(f"    • {api['method']} {api['endpoint']}")
        if len(apis) > 5:
            print(f"    ... 还有 {len(apis) - 5} 个API")

        # 3. 提取功能点
        features = self._extract_features()
        self.extracted_data["features"] = features
        print(f"  - 识别功能点: {len(features)} 个")

    def _extract_business_objects(self) -> List[Dict]:
        """从内容中提取业务对象"""
        objects = []
        seen_ids = set()

        for cn_name, info in BUSINESS_OBJECT_KEYWORDS.items():
            en_name = info["id"]

            # 检查是否包含业务对象关键词
            if cn_name in self.all_text_content:
                if en_name not in seen_ids:
                    # 提取相关属性（如果在文本中出现）
                    attributes = []
                    for related in info.get("related", []):
                        if related in self.all_text_content:
                            attributes.append(related)

                    objects.append({
                        "id": en_name,
                        "name": cn_name,
                        "attributes": attributes[:5],  # 最多5个属性
                        "confidence": "high" if cn_name in self.all_text_content[:1000] else "medium"
                    })
                    seen_ids.add(en_name)

        return objects

    def _extract_apis(self) -> List[Dict]:
        """从内容中提取API定义"""
        apis = []
        seen_endpoints = set()

        # 合并所有文本内容（包括表格）
        all_text = self.all_text_content
        for table in self.extracted_data["content"]["tables"]:
            for row in table["data"]:
                all_text += " ".join(row) + " "

        # 应用API正则模式
        for pattern in API_PATTERNS:
            matches = re.findall(pattern, all_text)
            for match in matches:
                if isinstance(match, tuple):
                    method, path = match
                else:
                    # 尝试从上下文推断方法
                    method = self._infer_http_method(match, all_text)
                    path = match

                endpoint_key = f"{method} {path}"
                if endpoint_key not in seen_endpoints:
                    apis.append({
                        "endpoint": path,
                        "method": method,
                        "description": "",
                        "parameters": [],
                        "responses": {}
                    })
                    seen_endpoints.add(endpoint_key)

        return apis

    def _infer_http_method(self, path: str, context: str) -> str:
        """根据路径和上下文推断HTTP方法"""
        # 基于路径关键词推断
        if any(kw in path.lower() for kw in ['create', 'add', 'new', 'save']):
            return 'POST'
        if any(kw in path.lower() for kw in ['update', 'edit', 'modify']):
            return 'PUT'
        if any(kw in path.lower() for kw in ['delete', 'remove']):
            return 'DELETE'
        if any(kw in path.lower() for kw in ['list', 'query', 'search', 'get']):
            return 'GET'

        # 检查上下文中的方法定义
        path_start = context.find(path)
        if path_start > 0:
            context_before = context[max(0, path_start-50):path_start]
            for method in HTTP_METHODS:
                if method in context_before.upper():
                    return method

        return 'GET'  # 默认为GET

    def _extract_features(self) -> List[Dict]:
        """从标题中提取功能点"""
        features = []

        for heading in self.extracted_data["content"]["headings"]:
            text = heading["text"]
            level = heading["level"]

            # 跳过太高级别的标题（如文档标题）
            if level <= 1:
                continue

            # 检查是否包含功能关键词
            if any(keyword in text for keyword in FEATURE_KEYWORDS):
                features.append({
                    "id": f"F-{len(features) + 1:03d}",
                    "name": text,
                    "priority": "P1",
                    "description": text,
                    "business_rules": [],
                    "apis": [],
                    "risk_patterns": []
                })

        return features

    def analyze_images_with_ocr(self) -> Dict[str, str]:
        """使用OCR识别图片内容"""
        if not self.extracted_data["images"]:
            return {}

        print("\n开始OCR图片识别...")
        results = {}

        # 优先使用pytesseract（Windows上更稳定）
        if HAS_PYTESSERACT:
            print("  使用Tesseract OCR引擎")
            for img_info in self.extracted_data["images"]:
                try:
                    img = Image.open(img_info["path"])
                    text = pytesseract.image_to_string(img, lang='chi_sim+eng')
                    results[img_info["filename"]] = text
                    print(f"  ✓ {img_info['filename']}: 识别成功")
                except Exception as e:
                    results[img_info["filename"]] = f"识别失败: {str(e)}"
                    print(f"  ✗ {img_info['filename']}: 识别失败")
        else:
            print("  警告: 未安装OCR引擎，跳过图片识别")
            print("  建议安装: pip install easyocr")

        return results

    def generate_markdown(self) -> str:
        """生成Markdown格式"""
        md_lines = []

        # 标题
        title = self.extracted_data["metadata"].get("title", "文档内容")
        md_lines.append(f"# {title}")
        md_lines.append("")

        # 元数据
        md_lines.append("## 文档信息")
        md_lines.append("")
        md_lines.append(f"- **文件名**: {self.extracted_data['metadata']['filename']}")
        md_lines.append(f"- **作者**: {self.extracted_data['metadata']['author']}")
        md_lines.append(f"- **提取时间**: {self.extracted_data['metadata']['extracted_at']}")
        md_lines.append("")

        # 识别的业务对象
        if self.extracted_data.get("business_objects"):
            md_lines.append("## 识别的业务对象")
            md_lines.append("")
            for obj in self.extracted_data["business_objects"]:
                md_lines.append(f"- **{obj['id']}** ({obj['name']})")
                if obj.get("attributes"):
                    md_lines.append(f"  - 属性: {', '.join(obj['attributes'])}")
            md_lines.append("")

        # 识别的API
        if self.extracted_data.get("apis"):
            md_lines.append("## 识别的API接口")
            md_lines.append("")
            md_lines.append("| 方法 | 路径 | 描述 |")
            md_lines.append("|------|------|------|")
            for api in self.extracted_data["apis"][:20]:  # 最多显示20个
                md_lines.append(f"| {api['method']} | {api['endpoint']} | {api.get('description', '')} |")
            md_lines.append("")

        # 内容
        md_lines.append("## 内容")
        md_lines.append("")

        for para in self.extracted_data["content"]["paragraphs"]:
            text = para["text"]
            level = para["level"]

            if para["is_heading"] and level > 0:
                md_lines.append(f"{'#' * (level + 1)} {text}")
            else:
                md_lines.append(text)

            md_lines.append("")

        # 表格
        if self.extracted_data["content"]["tables"]:
            md_lines.append("## 表格")
            md_lines.append("")

            for i, table in enumerate(self.extracted_data["content"]["tables"]):
                md_lines.append(f"### 表格 {i + 1}")
                md_lines.append("")

                for row_idx, row in enumerate(table["data"]):
                    # 处理单元格内容中的换行
                    cleaned_row = [cell.replace('\n', '<br>') for cell in row]
                    md_lines.append("| " + " | ".join(cleaned_row) + " |")
                    if row_idx == 0:
                        md_lines.append("| " + " | ".join(["---"] * len(row)) + " |")

                md_lines.append("")

        # 图片引用
        if self.extracted_data["images"]:
            md_lines.append("## 图片")
            md_lines.append("")
            for img in self.extracted_data["images"]:
                md_lines.append(f"![{img['filename']}](./images/{img['filename']})")
                md_lines.append("")

        return "\n".join(md_lines)

    def generate_structured_json(self) -> Dict:
        """生成结构化的PRD JSON"""
        structured = {
            "metadata": self.extracted_data["metadata"],
            "business_objects": self.extracted_data.get("business_objects", []),
            "features": self.extracted_data.get("features", []),
            "apis": self.extracted_data.get("apis", []),
            "data_models": self._extract_data_models(),
            "error_codes": []
        }
        return structured

    def _extract_data_models(self) -> List[Dict]:
        """从表格中提取数据模型"""
        models = []

        for table in self.extracted_data["content"]["tables"]:
            if not table["data"]:
                continue

            # 检测是否是字段定义表
            first_row = table["data"][0]
            field_keywords = ['字段', '字段名', '参数', '参数名', '名称', 'name', 'field']

            if any(kw in ' '.join(first_row).lower() for kw in field_keywords):
                model_name = f"Table_{table['index'] + 1}"
                fields = []

                for row in table["data"][1:]:  # 跳过表头
                    if len(row) >= 2:
                        fields.append({
                            "name": row[0],
                            "type": row[1] if len(row) > 1 else "string",
                            "description": row[2] if len(row) > 2 else "",
                            "required": "必填" in ' '.join(row) or "required" in ' '.join(row).lower()
                        })

                models.append({
                    "name": model_name,
                    "fields": fields
                })

        return models

    def generate_openapi_yaml(self) -> str:
        """生成OpenAPI 3.0格式的YAML"""
        if not HAS_YAML:
            return "# 需要安装pyyaml: pip install pyyaml"

        title = self.extracted_data["metadata"].get("title", "API")

        openapi_spec = {
            "openapi": "3.0.0",
            "info": {
                "title": title,
                "version": "1.0.0",
                "description": f"从 {self.input_path.name} 自动提取的API定义"
            },
            "paths": {}
        }

        for api in self.extracted_data.get("apis", []):
            path = api["endpoint"]
            method = api["method"].lower()

            if path not in openapi_spec["paths"]:
                openapi_spec["paths"][path] = {}

            openapi_spec["paths"][path][method] = {
                "summary": api.get("description", ""),
                "operationId": f"{method}_{path.replace('/', '_').strip('_')}",
                "parameters": [],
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

        return yaml.dump(openapi_spec, allow_unicode=True, sort_keys=False)

    def save_outputs(self):
        """保存所有输出文件"""
        print("\n保存输出文件...")

        # 1. 保存原始提取数据（JSON）
        raw_json_path = self.output_dir / "extracted_raw.json"
        with open(raw_json_path, 'w', encoding='utf-8') as f:
            json.dump(self.extracted_data, f, ensure_ascii=False, indent=2)
        print(f"  ✓ 原始数据: {raw_json_path}")

        # 2. 保存Markdown
        md_content = self.generate_markdown()
        md_path = self.output_dir / "prd.md"
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"  ✓ Markdown: {md_path}")

        # 3. 保存结构化JSON
        structured = self.generate_structured_json()
        structured_path = self.output_dir / "prd.json"
        with open(structured_path, 'w', encoding='utf-8') as f:
            json.dump(structured, f, ensure_ascii=False, indent=2)
        print(f"  ✓ 结构化JSON: {structured_path}")

        # 4. 保存YAML（如果支持）
        if HAS_YAML:
            yaml_path = self.output_dir / "api-schema.yaml"
            with open(yaml_path, 'w', encoding='utf-8') as f:
                f.write(self.generate_openapi_yaml())
            print(f"  ✓ OpenAPI YAML: {yaml_path}")

        # 5. 保存OCR结果
        ocr_results = self.analyze_images_with_ocr()
        if ocr_results:
            images_content_path = self.output_dir / "images-content.md"
            with open(images_content_path, 'w', encoding='utf-8') as f:
                f.write("# 图片内容OCR识别结果\n\n")
                for filename, text in ocr_results.items():
                    f.write(f"## {filename}\n\n")
                    f.write("```\n")
                    f.write(text)
                    f.write("\n```\n\n")
            print(f"  ✓ OCR结果: {images_content_path}")

        print(f"\n✓ 所有文件已保存到: {self.output_dir}")


def main():
    if len(sys.argv) < 3:
        print("用法: python extract_docx.py <input.docx> <output_dir>")
        print("示例: python extract_docx.py input/prd/需求.docx requirements/REQ-001/extracted")
        print("\n可选依赖:")
        print("  pip install pyyaml    # 启用YAML输出")
        print("  pip install easyocr   # 启用EasyOCR中文识别")
        print("  pip install pytesseract pillow  # 启用Tesseract OCR")
        sys.exit(1)

    docx_path = sys.argv[1]
    output_dir = sys.argv[2]

    if not os.path.exists(docx_path):
        print(f"[错误] 文件不存在: {docx_path}")
        sys.exit(1)

    print("=" * 60)
    print("DOCX文档提取工具 - 增强版")
    print("=" * 60)

    try:
        extractor = DocxExtractor(docx_path, output_dir)
        extractor.extract_all()
        extractor.save_outputs()

        print("\n" + "=" * 60)
        print("提取完成!")
        print("=" * 60)

    except Exception as e:
        print(f"\n[错误] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
