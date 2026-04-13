#!/usr/bin/env python3
"""
PRD和技术方案图片提取与分析脚本
从Word/PDF文档提取内嵌图片，并进行AI视觉分析

图片存放规则:
- PRD文档图片 -> extracted/images/prd/
- 技术方案文档图片 -> extracted/images/tech-design/

使用方法:
    python extract_images.py <requirements目录>

示例:
    python extract_images.py requirements/REQ-001-订单功能
"""

import os
import sys
import shutil
from pathlib import Path


def extract_images_from_docx(docx_path, output_dir, prefix=""):
    """从Word文档提取所有内嵌图片"""
    try:
        from docx import Document
    except ImportError:
        print("[错误] 未安装python-docx，请运行: pip install python-docx")
        return 0

    doc = Document(docx_path)
    image_count = 0

    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    # 遍历所有关系（图片是关系的一部分）
    rels = doc.part.rels
    for rel in rels.values():
        if "image" in rel.target_ref:
            try:
                image = rel.target_part.blob
                image_count += 1

                # 确定文件扩展名
                if '.' in rel.target_ref:
                    ext = rel.target_ref.split('.')[-1]
                else:
                    ext = 'png'

                # 使用前缀区分不同来源的图片
                filename = f"{prefix}image_{image_count:03d}.{ext}" if prefix else f"image_{image_count:03d}.{ext}"
                output_path = os.path.join(output_dir, filename)
                with open(output_path, 'wb') as f:
                    f.write(image)

                print(f"  [提取] {filename}")
            except Exception as e:
                print(f"  [警告] 提取图片失败: {e}")

    return image_count


def extract_images_from_pdf(pdf_path, output_dir, prefix=""):
    """从PDF文档提取图片（使用pdf2image）"""
    try:
        from pdf2image import convert_from_path
    except ImportError:
        print("[错误] 未安装pdf2image，请运行: pip install pdf2image")
        print("[提示] 还需要安装poppler: https://github.com/oschwartz10612/poppler-windows/releases")
        return 0

    os.makedirs(output_dir, exist_ok=True)

    try:
        images = convert_from_path(pdf_path)
        for i, image in enumerate(images, 1):
            filename = f"{prefix}page_{i:03d}.png" if prefix else f"page_{i:03d}.png"
            output_path = os.path.join(output_dir, filename)
            image.save(output_path, 'PNG')
            print(f"  [提取] {filename}")

        return len(images)
    except Exception as e:
        print(f"[错误] PDF图片提取失败: {e}")
        return 0


def analyze_images_with_ai(images_dir, output_file, source_name=""):
    """
    使用AI视觉分析图片内容

    注意：此函数需要手动调用AI API进行分析
    这里只生成分析模板文件
    """
    if not os.path.exists(images_dir):
        return False

    images = sorted([f for f in os.listdir(images_dir)
                     if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp'))])

    if not images:
        return False

    header = f"## {source_name}图片分析\n\n" if source_name else "## 图片分析\n\n"

    # 生成分析模板
    md_content = [f"{header}"]
    md_content.append("### 图片总览\n")
    md_content.append("| 序号 | 文件名 | 类型 | 尺寸 | 关键内容摘要 |\n")
    md_content.append("|------|--------|------|------|--------------|\n")

    for i, img_file in enumerate(images, 1):
        md_content.append(f"| {i} | {img_file} | 待分析 | 待分析 | 待分析 |\n")

    md_content.append("\n### 详细分析\n")

    for i, img_file in enumerate(images, 1):
        img_path = os.path.join(images_dir, img_file)

        md_content.append(f"\n#### {img_file}\n")
        md_content.append(f"**图片信息**\n")
        md_content.append(f"- 类型：待识别（界面截图/流程图/表格/架构图/代码）\n")
        md_content.append(f"- 来源：{source_name if source_name else '待填写'}\n")
        md_content.append(f"- 路径：{img_path}\n")

        md_content.append(f"\n**AI视觉分析结果**\n")
        md_content.append(f"（请使用Claude Vision或类似工具分析此图片，填写以下内容）\n\n")

        md_content.append("如果是界面截图：\n")
        md_content.append("- 输入字段：\n")
        md_content.append("  - 字段名（类型，约束，默认值）\n")
        md_content.append("- 按钮：\n")
        md_content.append("  - 按钮文字（状态：启用/禁用）\n")
        md_content.append("- 提示信息：\n")
        md_content.append("- 验证规则：\n\n")

        md_content.append("如果是流程图：\n")
        md_content.append("- 流程步骤：\n")
        md_content.append("- 决策条件：\n")
        md_content.append("- 异常分支：\n\n")

        md_content.append("**测试场景建议**\n")
        md_content.append("- TC-XXX: 测试场景描述\n")

    return ''.join(md_content)


def copy_images_to_output(extracted_dir, output_dir):
    """复制提取的图片到output目录"""
    os.makedirs(output_dir, exist_ok=True)

    image_count = 0
    for root, dirs, files in os.walk(extracted_dir):
        for filename in files:
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                src = os.path.join(root, filename)
                # 保持子目录结构
                rel_path = os.path.relpath(root, extracted_dir)
                dst_dir = os.path.join(output_dir, rel_path) if rel_path != '.' else output_dir
                os.makedirs(dst_dir, exist_ok=True)
                dst = os.path.join(dst_dir, filename)
                shutil.copy2(src, dst)
                image_count += 1

    print(f"[完成] 已复制 {image_count} 张图片到 {output_dir}")
    return image_count


def process_document_directory(input_dir, extracted_dir, source_name, prefix=""):
    """处理指定目录下的文档"""
    if not os.path.exists(input_dir):
        return 0, ""

    doc_files = []
    for ext in ['*.docx', '*.pdf', '*.pptx']:
        doc_files.extend(Path(input_dir).glob(ext))

    if not doc_files:
        return 0, ""

    print(f"\n[信息] 在 {source_name} 找到 {len(doc_files)} 个文档文件")

    total_images = 0
    analysis_content = f"# {source_name}图片AI视觉分析结果\n\n"

    for doc_file in doc_files:
        print(f"\n[处理] {doc_file.name}")

        if doc_file.suffix.lower() == '.docx':
            count = extract_images_from_docx(str(doc_file), extracted_dir, prefix)
        elif doc_file.suffix.lower() == '.pdf':
            count = extract_images_from_pdf(str(doc_file), extracted_dir, prefix)
        else:
            print(f"[跳过] 不支持的文件类型: {doc_file.suffix}")
            continue

        total_images += count
        print(f"[完成] 提取了 {count} 张图片")

    # 生成该目录的图片分析
    if total_images > 0:
        analysis = analyze_images_with_ai(extracted_dir, "", source_name)
        return total_images, analysis

    return 0, ""


def main():
    if len(sys.argv) < 2:
        print("用法: python extract_images.py <requirements目录>")
        print("示例: python extract_images.py requirements/REQ-001-订单功能")
        sys.exit(1)

    req_dir = sys.argv[1]

    # 定义目录结构
    input_prd_dir = os.path.join(req_dir, "input", "prd")
    input_tech_dir = os.path.join(req_dir, "input", "tech-design")

    extracted_prd_dir = os.path.join(req_dir, "extracted", "images", "prd")
    extracted_tech_dir = os.path.join(req_dir, "extracted", "images", "tech-design")

    output_images_dir = os.path.join(req_dir, "output", "images")

    total_images = 0
    all_analysis = []

    # 1. 处理PRD文档图片
    if os.path.exists(input_prd_dir):
        count, analysis = process_document_directory(
            input_prd_dir, extracted_prd_dir, "PRD文档", "prd_"
        )
        total_images += count
        if analysis:
            all_analysis.append(analysis)

    # 2. 处理技术方案文档图片
    if os.path.exists(input_tech_dir):
        count, analysis = process_document_directory(
            input_tech_dir, extracted_tech_dir, "技术方案文档", "tech_"
        )
        total_images += count
        if analysis:
            all_analysis.append(analysis)

    if total_images == 0:
        print("\n[信息] 未从文档中提取到图片")
        print("[提示] 如果文档确实包含图片，请检查文档格式或手动提取")
        sys.exit(0)

    print(f"\n[汇总] 共提取 {total_images} 张图片")
    print(f"  - PRD图片: {extracted_prd_dir}")
    print(f"  - 技术方案图片: {extracted_tech_dir}")

    # 3. 合并生成AI视觉分析模板
    images_content_file = os.path.join(req_dir, "extracted", "images-content.md")
    with open(images_content_file, 'w', encoding='utf-8') as f:
        f.write("# 图片AI视觉分析结果\n\n")
        f.write("> 本文档包含PRD和技术方案文档中所有图片的AI视觉分析结果\n\n")
        f.write("---\n\n")
        for analysis in all_analysis:
            f.write(analysis)
            f.write("\n---\n\n")

    print(f"\n[完成] 已生成AI视觉分析模板: {images_content_file}")
    print("[提示] 请使用Claude Vision等工具分析图片，填写分析结果")

    # 4. 复制到output目录
    extracted_root = os.path.join(req_dir, "extracted", "images")
    copy_images_to_output(extracted_root, output_images_dir)

    print("\n[完成] 图片提取流程结束")
    print(f"  - 提取目录: {extracted_root}")
    print(f"  - 输出目录: {output_images_dir}")


if __name__ == '__main__':
    main()
