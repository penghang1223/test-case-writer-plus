import json, urllib.request
from pathlib import Path

FEISHU_API_BASE = "https://open.feishu.cn/open-apis"
token = json.loads(Path('feishu_user_token.json').read_text(encoding='utf-8'))['user_access_token']
wiki_token = "MIczw5sMqi3XGYkCL4ncjeQenUh"

def api_get(path):
    req = urllib.request.Request(f"{FEISHU_API_BASE}{path}", headers={"Authorization": f"Bearer {token}"})
    resp = urllib.request.urlopen(req)
    return json.loads(resp.read().decode('utf-8'))

# 1. Get wiki node info
node_result = api_get(f"/wiki/v2/spaces/get_node?token={wiki_token}")
if node_result.get('code') != 0:
    print(f"[Error] Get node failed: {node_result}")
    exit(1)

node = node_result['data']['node']
print(f"Title: {node.get('title', 'N/A')}")
print(f"Obj type: {node.get('obj_type')}")
print(f"Obj token: {node.get('obj_token')}")
print(f"Space ID: {node.get('space_id')}")
print()

# 2. If docx, get content
obj_type = node.get('obj_type')
obj_token = node.get('obj_token')

if obj_type == 'docx' and obj_token:
    # Get document blocks
    blocks_result = api_get(f"/docx/v1/documents/{obj_token}/blocks?page_size=500")
    if blocks_result.get('code') != 0:
        print(f"[Error] Get blocks failed: {blocks_result}")
        exit(1)

    items = blocks_result.get('data', {}).get('items', [])
    blocks_map = {b['block_id']: b for b in items}
    page = blocks_map.get(obj_token)

    def get_content_dict(block):
        skip = {"block_id", "block_type", "block_type_name", "parent_id", "children"}
        for k, v in block.items():
            if k not in skip:
                return v
        return {}

    def extract_text(content):
        if not content or isinstance(content, list):
            return ""
        parts = []
        for elem in content.get('elements', []):
            if isinstance(elem, dict):
                if 'text_run' in elem:
                    tr = elem['text_run']
                    parts.append(tr.get('content', '') if isinstance(tr, dict) else str(tr))
                elif 'text' in elem:
                    t = elem['text']
                    parts.append(t.get('content', '') if isinstance(t, dict) else str(t))
            elif isinstance(elem, str):
                parts.append(elem)
        return "".join(parts)

    md_parts = []
    def render_block(block_id, depth=0):
        if depth > 6:
            return
        block = blocks_map.get(block_id)
        if not block:
            return
        bt = block.get('block_type')
        content = get_content_dict(block)
        text = extract_text(content)

        if bt == 31:  # table_row
            cell_ids = block.get('children', [])
            cells = []
            for cid in cell_ids:
                cell = blocks_map.get(cid)
                if cell:
                    cell_text = ""
                    for tc_id in cell.get('children', []):
                        tc = blocks_map.get(tc_id)
                        if tc:
                            cell_text += extract_text(get_content_dict(tc))
                    cells.append(cell_text.strip())
            if cells:
                md_parts.append("| " + " | ".join(cells) + " |\n")
        elif bt in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11):
            if bt >= 3:
                level = min(bt - 2, 6)
                md_parts.append(f"{'#' * level} {text}\n\n")
            else:
                if text.strip():
                    md_parts.append(f"{text}\n\n")
        elif bt == 12:
            md_parts.append(f"- {text}\n")
        elif bt == 13:
            md_parts.append(f"1. {text}\n")
        elif bt in (19, 27):
            md_parts.append("[图片]\n\n")
        elif bt == 16 or bt == 22:
            md_parts.append("---\n\n")
        elif bt == 25:
            if text:
                md_parts.append(f"> {text}\n\n")
        elif bt == 30:
            md_parts.append("[表格]\n\n")
        elif bt == 43:
            md_parts.append("[画板]\n\n")
        elif bt == 23:
            name = content.get('name', '')
            if name:
                md_parts.append(f"[附件: {name}]\n\n")
        else:
            if text.strip():
                md_parts.append(f"{text}\n\n")

        for cc_id in block.get('children', [])[:50]:
            render_block(cc_id, depth + 1)

    if page:
        for child_id in page.get('children', []):
            render_block(child_id)

    md_content = "".join(md_parts)
    safe_title = node.get('title', 'untitled').replace('/', '_').replace('\\', '_')[:80]
    output_file = Path(f"{safe_title}.md")
    output_file.write_text(md_content, encoding='utf-8')
    print(f"Content saved to: {output_file}")
    print(f"Content length: {len(md_content)} chars")
    print()
    print("=" * 60)
    print(md_content[:3000])
    if len(md_content) > 3000:
        print(f"\n... ({len(md_content) - 3000} more chars)")
else:
    print(f"Document type is '{obj_type}', not docx. Cannot extract content.")
