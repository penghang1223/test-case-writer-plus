#!/usr/bin/env python3
"""
飞书 OAuth 2.0 授权助手 - 获取 user_access_token

用法:
    python feishu_oauth_auth.py

流程:
    1. 生成飞书授权链接
    2. 启动本地 HTTP 服务器接收回调
    3. 用户在浏览器打开链接并授权
    4. 自动提取 code 并换取 user_access_token
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread

FEISHU_API_BASE = "https://open.feishu.cn/open-apis"
CC_CONNECT_CONFIG_PATH = os.path.expanduser("~/.cc-connect/config.toml")
REDIRECT_URI = "http://localhost:8080/callback"
STATE = "feishu_wiki_auth_123456"


class CallbackHandler(BaseHTTPRequestHandler):
    """处理 OAuth 回调"""
    code = None

    def do_GET(self):
        from urllib.parse import parse_qs, urlparse
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        if "code" in params:
            CallbackHandler.code = params["code"][0]
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write("""
            <html>
            <head><meta charset="utf-8"></head>
            <body style="font-family:sans-serif;text-align:center;padding:50px;">
                <h1>[OK] 授权成功</h1>
                <p>请回到终端查看结果</p>
            </body>
            </html>
            """.encode("utf-8"))
        else:
            self.send_response(400)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            error = params.get("error", ["unknown"])[0]
            self.wfile.write(f"""
            <html>
            <head><meta charset="utf-8"></head>
            <body style="font-family:sans-serif;text-align:center;padding:50px;">
                <h1>[失败] 授权失败</h1>
                <p>错误: {error}</p>
            </body>
            </html>
            """.encode("utf-8"))

    def log_message(self, format, *args):
        pass  # 静默日志


def parse_config_toml(config_path):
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


def http_request(method, url, headers=None, data=None, timeout=60):
    headers = headers or {}
    req_data = data.encode("utf-8") if data else None
    try:
        req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode("utf-8"))
        except:
            return {"code": e.code, "msg": str(e)}
    except Exception as e:
        return {"code": -1, "msg": str(e)}


def get_user_access_token(app_id, app_secret, code):
    """用 code 换取 user_access_token"""
    url = f"{FEISHU_API_BASE}/authen/v1/access_token"
    payload = {
        "grant_type": "authorization_code",
        "code": code,
    }
    # 使用 app_access_token 来调用
    # 先获取 app_access_token
    app_token_url = f"{FEISHU_API_BASE}/auth/v3/app_access_token/internal"
    app_token_result = http_request(
        "POST", app_token_url,
        headers={"Content-Type": "application/json"},
        data=json.dumps({"app_id": app_id, "app_secret": app_secret}),
        timeout=30
    )
    if app_token_result.get("code") != 0:
        print(f"[错误] 获取 app_access_token 失败: {app_token_result}")
        return None

    app_access_token = app_token_result.get("app_access_token")

    result = http_request(
        "POST", url,
        headers={
            "Authorization": f"Bearer {app_access_token}",
            "Content-Type": "application/json",
        },
        data=json.dumps(payload),
        timeout=30
    )

    if result.get("code") != 0:
        print(f"[错误] 换取 user_access_token 失败: {result}")
        return None

    return result.get("data", {})


def main():
    app_id, app_secret = parse_config_toml(CC_CONNECT_CONFIG_PATH)
    if not app_id or not app_secret:
        print("[错误] 无法读取飞书配置")
        sys.exit(1)

    print("=" * 60)
    print("飞书 OAuth 2.0 授权助手")
    print("=" * 60)
    print()
    print("[!] 前置要求：")
    print("   1. 在飞书开放平台 -> 你的应用 -> 安全设置")
    print("   2. 添加 OAuth 2.0 回调地址:")
    print(f"      {REDIRECT_URI}")
    print("   3. 勾选【Web 应用】并启用")
    print()
    print("如果以上已完成，按 Enter 继续...")
    input()

    # 生成授权链接
    auth_url = (
        f"https://open.feishu.cn/open-apis/authen/v1/index"
        f"?app_id={app_id}"
        f"&redirect_uri={urllib.parse.quote(REDIRECT_URI)}"
        f"&state={STATE}"
    )

    print(f"\n[链接] 授权链接:\n   {auth_url}\n")

    # 启动本地 HTTP 服务器
    print("[服务器] 启动本地回调服务器 (localhost:8080)...")
    server = HTTPServer(("localhost", 8080), CallbackHandler)
    server_thread = Thread(target=server.serve_forever)
    server_thread.daemon = True
    server_thread.start()

    # 尝试打开浏览器
    print("[浏览器] 正在打开浏览器...")
    try:
        webbrowser.open(auth_url)
    except Exception:
        print("   请手动复制链接到浏览器打开")

    print("\n[等待] 等待授权回调...")
    print("   (请在浏览器中完成授权)\n")

    # 等待回调
    timeout = 120
    start = time.time()
    while CallbackHandler.code is None and time.time() - start < timeout:
        time.sleep(0.5)

    if CallbackHandler.code is None:
        print("[错误] 等待超时，未收到回调")
        server.shutdown()
        sys.exit(1)

    print(f"[OK] 收到授权码: {CallbackHandler.code[:20]}...")
    server.shutdown()

    # 换取 token
    print("\n[交换] 正在换取 user_access_token...")
    token_data = get_user_access_token(app_id, app_secret, CallbackHandler.code)

    if not token_data:
        sys.exit(1)

    user_access_token = token_data.get("access_token")
    refresh_token = token_data.get("refresh_token")
    expires_in = token_data.get("expires_in")

    print("\n" + "=" * 60)
    print("[OK] 授权成功!")
    print("=" * 60)
    print(f"\nuser_access_token: {user_access_token[:40]}...")
    print(f"refresh_token: {refresh_token[:40]}..." if refresh_token else "")
    print(f"expires_in: {expires_in} 秒")

    # 保存 token
    token_file = Path("feishu_user_token.json")
    token_file.write_text(json.dumps({
        "user_access_token": user_access_token,
        "refresh_token": refresh_token,
        "expires_at": time.time() + expires_in,
        "obtained_at": time.time(),
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[保存] Token 已保存到: {token_file.absolute()}")

    # 测试 token
    print("\n[测试] 测试 token 是否能读取 wiki...")
    test_result = http_request(
        "GET",
        f"{FEISHU_API_BASE}/wiki/v2/spaces/7550632821170143235/nodes?page_size=10",
        headers={"Authorization": f"Bearer {user_access_token}"},
    )
    if test_result.get("code") == 0:
        items = test_result.get("data", {}).get("items", [])
        print(f"   [OK] 成功! 获取到 {len(items)} 个节点")
    else:
        print(f"   [失败] 仍然失败: {test_result.get('msg', 'unknown error')}")


if __name__ == "__main__":
    main()
