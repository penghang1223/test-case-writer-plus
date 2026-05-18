#!/usr/bin/env python3
"""Upload test case Markdown to a Feishu online document.

Usage:
    python upload_doc.py --app-id "cli_xxx" --app-secret "xxx" --doc-id "xxx" --file "path/to/file.md"
"""

import argparse
import json
import re
import sys
import time
import urllib.request

APP_ID = ""
APP_SECRET = ""
FEISHU_API = "https://open.feishu.cn/open-apis"
DOC_ID = ""
MD_FILE = ""


def parse_args():
    parser = argparse.ArgumentParser(description="Upload test case Markdown to Feishu doc")
    parser.add_argument("--app-id", required=True, help="Feishu App ID")
    parser.add_argument("--app-secret", required=True, help="Feishu App Secret")
    parser.add_argument("--doc-id", required=True, help="Feishu Doc ID")
    parser.add_argument("--file", required=True, help="Path to Markdown file")
    return parser.parse_args()


def get_token(app_id, app_secret):
    url = f"{FEISHU_API}/auth/v3/tenant_access_token/internal"
    data = json.dumps({"app_id": app_id, "app_secret": app_secret}).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())["tenant_access_token"]


def feishu_get(url, token):
    headers = {"Authorization": f"Bearer {token}"}
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def feishu_post(url, token, payload):
    data = json.dumps(payload).encode()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def feishu_delete(url, token):
    headers = {"Authorization": f"Bearer {token}"}
    req = urllib.request.Request(url, headers=headers, method="DELETE")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def make_text_run(text, bold=False):
    run = {"text_run": {"content": text}}
    if bold:
        run["text_run"]["text_element_style"] = {"bold": True}
    return run


def make_text_paragraph(text_parts):
    """text_parts: list of (text, bold_bool) tuples"""
    elements = [make_text_run(t, b) for t, b in text_parts]
    return {"block_type": 2, "text": {"elements": elements}}


def make_heading(text, level=1):
    bt = 2 + level
    key = f"heading{level}"
    return {
        "block_type": bt,
        key: {"elements": [make_text_run(text, bold=True)]},
    }


def make_bullet(text, indent_level=0):
    return {
        "block_type": 12,
        "bullet": {
            "elements": [make_text_run(text)],
            "style": {"indent_level": indent_level},
        },
    }


def make_divider():
    return {"block_type": 22}


def parse_markdown_to_blocks(md_content):
    """Parse MD content into Feishu blocks list."""
    blocks = []
    lines = md_content.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]

        # Skip empty lines
        if not line.strip():
            i += 1
            continue

        # Skip the initial frontmatter (lines 1-7 before the first ---)
        if line.strip() == "---" and len(blocks) == 0:
            # Skip frontmatter block
            i += 1
            while i < len(lines) and lines[i].strip() != "---":
                i += 1
            i += 1  # skip closing ---
            continue

        # Skip the horizontal rule separator
        if line.strip() == "---":
            i += 1
            continue

        # ## Module header
        m = re.match(r"^##\s+(.+)$", line)
        if m:
            blocks.append(make_heading(m.group(1).strip(), level=1))
            i += 1
            continue

        # ### or #### Sub-module header
        m = re.match(r"^#{3,4}\s+(.+)$", line)
        if m:
            blocks.append(make_heading(m.group(1).strip(), level=2))
            i += 1
            continue

        # Test case line: - TC-XXX：description (2 spaces indent)
        m = re.match(r"^(  )- (TC-\S+：.+)$", line)
        if m:
            blocks.append(make_bullet(m.group(2), indent_level=0))
            i += 1
            continue

        # Sub-items: - **字段**: value (4 spaces indent)
        m = re.match(r"^( {4})- \*\*(.+?)\*\*\s*(.*)", line)
        if m:
            label = m.group(2)
            value = m.group(3).strip()
            if value:
                # Like **优先级**: P0
                blocks.append(make_text_paragraph([(f"{label}: {value}", False)]))
            else:
                # Section header like **前置条件** with sub-items below
                blocks.append(make_text_paragraph([(label, True)]))
            i += 1
            continue

        # Nested sub-items: - 具体内容 (6 spaces indent, under 前置条件/预期结果)
        m = re.match(r"^( {6})- (.+)$", line)
        if m:
            blocks.append(make_bullet(m.group(2), indent_level=1))
            i += 1
            continue

        # Deeper nested: 8 spaces
        m = re.match(r"^( {8})- (.+)$", line)
        if m:
            blocks.append(make_bullet(m.group(2), indent_level=2))
            i += 1
            continue

        # Numbered step under 测试步骤: "    1. xxx"
        m = re.match(r"^( {4})(\d+)\.\s+(.+)$", line)
        if m:
            blocks.append(make_bullet(f"{m.group(2)}. {m.group(3)}", indent_level=1))
            i += 1
            continue

        # Plain text fallback
        if line.strip():
            blocks.append(make_text_paragraph([(line.strip(), False)]))

        i += 1

    return blocks


def main():
    args = parse_args()

    print("Getting token...")
    token = get_token(args.app_id, args.app_secret)

    # Read markdown file
    with open(args.file, "r", encoding="utf-8") as f:
        md_content = f.read()

    print(f"Parsing markdown ({len(md_content)} chars, {len(md_content.splitlines())} lines)...")
    blocks = parse_markdown_to_blocks(md_content)
    print(f"Parsed into {len(blocks)} Feishu blocks")

    # Delete existing blocks
    print("Fetching existing blocks...")
    url = f"{FEISHU_API}/docx/v1/documents/{args.doc_id}/blocks?page_size=500"
    result = feishu_get(url, token)
    existing = result.get("data", {}).get("items", [])
    print(f"Found {len(existing)} existing blocks")

    deleted = 0
    for block in reversed(existing):
        bid = block["block_id"]
        if bid == args.doc_id:
            continue
        try:
            del_url = f"{FEISHU_API}/docx/v1/documents/{args.doc_id}/blocks/{bid}"
            feishu_delete(del_url, token)
            deleted += 1
            if deleted % 30 == 0:
                time.sleep(0.1)
        except Exception as e:
            print(f"  Delete skip {bid}: {e}")
    print(f"Deleted {deleted} blocks")

    # Create new blocks in batches
    print(f"Creating {len(blocks)} new blocks...")
    batch_size = 30
    created = 0
    parent_id = args.doc_id

    for start in range(0, len(blocks), batch_size):
        batch = blocks[start:start + batch_size]
        create_url = f"{FEISHU_API}/docx/v1/documents/{args.doc_id}/blocks/{parent_id}/children"
        payload = {"children": batch, "index": -1}

        try:
            result = feishu_post(create_url, token, payload)
            code = result.get("code", -1)
            if code == 0:
                created += len(batch)
                print(f"  Batch {start}-{start + len(batch) - 1}: OK ({len(batch)} blocks)")
            else:
                print(f"  Batch {start} failed: code={code}, msg={result.get('msg', '')}")
                # Fallback: create one by one
                for j, blk in enumerate(batch):
                    idx = start + j
                    try:
                        r = feishu_post(create_url, token, {"children": [blk], "index": -1})
                        if r.get("code") == 0:
                            created += 1
                        else:
                            print(f"    Single block {idx} failed: {r.get('msg')}")
                        time.sleep(0.05)
                    except Exception as e:
                        print(f"    Single block {idx} exception: {e}")
            time.sleep(0.15)
        except Exception as e:
            print(f"  Exception at batch {start}: {e}")

    print(f"\nDone! Created {created} blocks total")


if __name__ == "__main__":
    main()
