"""Test: render the feishu doc using the new API structure"""
import json, os, time, urllib.request

app_id = 'cli_a96ac47492215bc0'
app_secret = '1II7wYM9bszBRuIg1pCdkdXyKrlbBHmS'
doc_id = 'NWFhdfWIYoC60Kx2Byjc57X2nLb'
img_dir = 'requirements/REQ-TEMP-飞书测试文档/extracted/images/feishu'
os.makedirs(img_dir, exist_ok=True)

# Get token
url = 'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal'
data = json.dumps({'app_id': app_id, 'app_secret': app_secret}).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='POST')
with urllib.request.urlopen(req, timeout=30) as resp:
    token = json.loads(resp.read().decode('utf-8'))['tenant_access_token']

# Get all top-level blocks
blocks_url = f'https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks?page_size=500'
req = urllib.request.Request(blocks_url, headers={'Authorization': f'Bearer {token}'}, method='GET')
with urllib.request.urlopen(req, timeout=30) as resp:
    all_blocks = json.loads(resp.read().decode('utf-8'))['data']['items']

# Build map
blocks_map = {}
for b in all_blocks:
    blocks_map[b['block_id']] = b

# Get page block children
page_block = blocks_map.get(doc_id)
if not page_block:
    print("Page block not found")
    exit(1)

children_ids = page_block.get('children', [])
print(f"Page has {len(children_ids)} direct children")

# Fetch missing children
for child_id in children_ids:
    if child_id not in blocks_map:
        try:
            fetch_url = f'https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{child_id}'
            req = urllib.request.Request(fetch_url, headers={'Authorization': f'Bearer {token}'}, method='GET')
            with urllib.request.urlopen(req, timeout=30) as resp:
                result = json.loads(resp.read().decode('utf-8'))
            if result.get('code') == 0:
                child = result.get('data', {}).get('block', {})
                blocks_map[child_id] = child
        except:
            pass

def get_text_from_block(block):
    """Extract text from any block type"""
    bt = block.get('block_type')
    # Get content dict (first non-structural key)
    content = None
    for k in block.keys():
        if k not in ('block_id', 'block_type', 'block_type_name', 'parent_id', 'children'):
            content = block[k]
            break
    if not content:
        return ""
    elements = content.get('elements', [])
    parts = []
    for elem in elements:
        if isinstance(elem, dict):
            tr = elem.get('text_run', {})
            if isinstance(tr, dict):
                parts.append(tr.get('content', ''))
            elif 'text' in elem:
                parts.append(elem.get('text', ''))
    return ''.join(parts)

def render_block(block):
    """Render a single block to markdown"""
    bt = block.get('block_type')

    if bt == 2:  # text/paragraph
        text = get_text_from_block(block)
        return f'{text}\n\n' if text.strip() else '\n'

    if bt in (3, 4, 5, 6, 7, 8, 9, 10, 11):  # heading
        level = bt - 2
        text = get_text_from_block(block)
        return f"{'#' * level} {text}\n\n"

    if bt == 12:  # bullet
        text = get_text_from_block(block)
        return f'- {text}\n'

    if bt == 13:  # ordered
        text = get_text_from_block(block)
        return f'1. {text}\n'

    if bt == 16:  # divider
        return '---\n\n'

    if bt == 19 or bt == 27:  # image (v1=19, v2=27)
        content = block.get('image')
        if content:
            file_token = content.get('token', '')
            if file_token:
                ext = content.get('ext', 'png') or 'png'
                filename = f'feishu_{block.get("block_id", "")[:12]}.{ext}'
                filepath = os.path.join(img_dir, filename)
                if not os.path.exists(filepath):
                    download_url = f'https://open.feishu.cn/open-apis/drive/v1/medias/{file_token}/download'
                    req = urllib.request.Request(download_url, headers={'Authorization': f'Bearer {token}'}, method='GET')
                    try:
                        with urllib.request.urlopen(req, timeout=30) as resp2:
                            with open(filepath, 'wb') as f:
                                f.write(resp2.read())
                        time.sleep(0.1)
                    except:
                        pass
                if os.path.exists(filepath):
                    return f'![{filename}](images/feishu/{filename})\n\n'
        return ''

    if bt == 25:  # callout
        text = get_text_from_block(block)
        return f'> 💡 {text}\n\n'

    if bt == 30:  # embedded sheet
        return '[嵌入表格]\n\n'

    if bt == 43:  # board/diagram
        return '[画板/思维导图]\n\n'

    if bt == 23:  # file attachment
        content = block.get('file')
        if content:
            name = content.get('name', '')
            return f'[附件: {name}]\n\n'
        return ''

    if bt == 22:  # divider (alternative)
        return '---\n\n'

    if bt == 31:  # table row - will be handled separately
        return ''

    if bt == 32:  # table cell
        return ''

    if bt == 17:  # table
        return ''  # handled by table_row

    # Unknown type - return empty
    return ''

# Now render all children in order
md_parts = []
image_count = 0

for child_id in children_ids:
    child = blocks_map.get(child_id)
    if not child:
        continue

    bt = child.get('block_type')

    # Handle table specially (type 31 = table_row in the flattened list)
    if bt == 31:
        # Get table children
        children_ids_of_table = child.get('children', [])
        table_cells = []
        for cell_id in children_ids_of_table:
            cell_block = blocks_map.get(cell_id)
            if not cell_block:
                continue
            # Table cell has children (text blocks)
            cell_children_ids = cell_block.get('children', [])
            cell_text = ""
            for tc_id in cell_children_ids:
                tc_block = blocks_map.get(tc_id)
                if tc_block:
                    cell_text += get_text_from_block(tc_block)
            table_cells.append(cell_text.strip())

        if table_cells:
            col_count = 6  # from table property
            rows = []
            for i in range(0, len(table_cells), col_count):
                rows.append(table_cells[i:i+col_count])
            if rows:
                for i, row in enumerate(rows):
                    # Pad row if needed
                    row = row + [''] * (col_count - len(row))
                    md_parts.append('| ' + ' | '.join(row) + ' |')
                    if i == 0:
                        md_parts.append('| ' + ' | '.join(['---'] * col_count) + ' |')
                md_parts.append('\n')
        continue

    md = render_block(child)
    md_parts.append(md)
    if 'images/feishu' in md:
        image_count += 1

md = ''.join(md_parts)
print(f"\n=== Generated Markdown ({len(md)} chars, {image_count} images) ===\n")
print(md)

# Save
with open('requirements/REQ-TEMP-飞书测试文档/extracted/prd-v2-test.md', 'w', encoding='utf-8') as f:
    f.write(md)
print(f"\nSaved to prd-v2-test.md")
