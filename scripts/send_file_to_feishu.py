#!/usr/bin/env python3
"""
发送本地文件/图片到飞书会话

用法:
    # 发送文件
    python send_file_to_feishu.py --chat-id "oc_xxx" --file "./test.xlsx"

    # 发送图片
    python send_file_to_feishu.py --chat-id "oc_xxx" --image "./screenshot.png"

    # 发送文本+文件
    python send_file_to_feishu.py --chat-id "oc_xxx" --file "./test.xlsx" --text "测试报告请查收"

获取 chat-id:
    1. 在飞书群设置 -> 群机器人 -> 添加自定义机器人
    2. 或者在群右键 -> 群设置 -> 高级设置 -> 复制群 ID
"""

import argparse
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

FEISHU_API = "https://open.feishu.cn/open-apis"
CC_CONNECT_CONFIG = os.path.expanduser("~/.cc-connect/config.toml")


def parse_config(config_path):
    """读取 cc-connect 配置获取 app_id/app_secret"""
    try:
        content = Path(config_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None, None
    app_id = app_secret = None
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("app_id"):
            parts = line.split("=", 1)
            if len(parts) == 2:
                app_id = parts[1].strip().strip('"').strip("'")
        if line.startswith("app_secret"):
            parts = line.split("=", 1)
            if len(parts) == 2:
                app_secret = parts[1].strip().strip('"').strip("'")
    return app_id, app_secret


def get_tenant_token(app_id, app_secret):
    url = f"{FEISHU_API}/auth/v3/tenant_access_token/internal"
    data = json.dumps({"app_id": app_id, "app_secret": app_secret}).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read().decode())
        if result.get("code") != 0:
            print(f"[错误] 获取 token 失败: {result}", file=sys.stderr)
            return None
        return result["tenant_access_token"]


def upload_image(token, image_path):
    """上传图片，返回 image_key"""
    url = f"{FEISHU_API}/im/v1/images"
    boundary = "----PythonFormBoundary" + str(int(time.time() * 1000))

    file_bytes = Path(image_path).read_bytes()
    filename = os.path.basename(image_path)

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="image_type"\r\n\r\n'
        f"message\r\n"
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="image"; filename="{filename}"\r\n'
        f"Content-Type: application/octet-stream\r\n\r\n"
    ).encode("utf-8") + file_bytes + f"\r\n--{boundary}--\r\n".encode("utf-8")

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": f"multipart/form-data; boundary={boundary}",
    }

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        result = json.loads(resp.read().decode())
        if result.get("code") != 0:
            print(f"[错误] 上传图片失败: {result}", file=sys.stderr)
            return None
        return result.get("data", {}).get("image_key")


def upload_file(token, file_path):
    """上传文件，返回 file_key"""
    url = f"{FEISHU_API}/im/v1/files"
    boundary = "----PythonFormBoundary" + str(int(time.time() * 1000))

    file_bytes = Path(file_path).read_bytes()
    filename = os.path.basename(file_path)
    file_type = mimetypes.guess_type(file_path)[0] or "application/octet-stream"

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file_type"\r\n\r\n'
        f"stream\r\n"
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file_name"\r\n\r\n'
        f"{filename}\r\n"
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        f"Content-Type: {file_type}\r\n\r\n"
    ).encode("utf-8") + file_bytes + f"\r\n--{boundary}--\r\n".encode("utf-8")

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": f"multipart/form-data; boundary={boundary}",
    }

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=120) as resp:
        result = json.loads(resp.read().decode())
        if result.get("code") != 0:
            print(f"[错误] 上传文件失败: {result}", file=sys.stderr)
            return None
        return result.get("data", {}).get("file_key")


def send_message(token, chat_id, msg_type, content_dict):
    """发送消息"""
    url = f"{FEISHU_API}/im/v1/messages?receive_id_type=chat_id"
    payload = {
        "receive_id": chat_id,
        "msg_type": msg_type,
        "content": json.dumps(content_dict, ensure_ascii=False),
    }
    data = json.dumps(payload).encode()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read().decode())
        if result.get("code") != 0:
            print(f"[错误] 发送消息失败: {result}", file=sys.stderr)
            return False
        print(f"[成功] 消息已发送: {result.get('data', {}).get('message_id', 'unknown')}")
        return True


def main():
    parser = argparse.ArgumentParser(description="发送本地文件/图片到飞书")
    parser.add_argument("--chat-id", required=True, help="飞书会话 ID (oc_xxx)")
    parser.add_argument("--file", help="要发送的本地文件路径")
    parser.add_argument("--image", help="要发送的本地图片路径")
    parser.add_argument("--text", help="附带的文本消息")
    parser.add_argument("--config", default=CC_CONNECT_CONFIG, help="配置文件路径")
    args = parser.parse_args()

    if not args.file and not args.image and not args.text:
        print("[错误] 至少需要指定 --file、--image 或 --text 之一", file=sys.stderr)
        sys.exit(1)

    # 读取配置
    app_id, app_secret = parse_config(args.config)
    if not app_id or not app_secret:
        print(f"[错误] 无法读取配置: {args.config}", file=sys.stderr)
        sys.exit(1)

    # 获取 token
    token = get_tenant_token(app_id, app_secret)
    if not token:
        sys.exit(1)

    # 先发送文本（如果有）
    if args.text:
        send_message(token, args.chat_id, "text", {"text": args.text})

    # 发送图片
    if args.image:
        if not os.path.exists(args.image):
            print(f"[错误] 图片不存在: {args.image}", file=sys.stderr)
            sys.exit(1)
        print(f"[上传] 图片: {args.image}")
        image_key = upload_image(token, args.image)
        if image_key:
            send_message(token, args.chat_id, "image", {"image_key": image_key})

    # 发送文件
    if args.file:
        if not os.path.exists(args.file):
            print(f"[错误] 文件不存在: {args.file}", file=sys.stderr)
            sys.exit(1)
        print(f"[上传] 文件: {args.file}")
        file_key = upload_file(token, args.file)
        if file_key:
            send_message(token, args.chat_id, "file", {"file_key": file_key})


if __name__ == "__main__":
    main()
