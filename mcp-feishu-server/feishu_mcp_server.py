#!/usr/bin/env python3
"""
飞书 MCP 服务器 - 稳定版
提供飞书文档读取、消息发送等功能
"""

import asyncio
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.extract_feishu_doc_v2 import (
    extract_feishu_document,
    FEISHU_API_BASE,
    get_tenant_access_token,
)


class FeishuMCPServer:
    """飞书 MCP 服务器"""

    def __init__(self, config_path=None):
        self.config_path = config_path or Path.home() / ".cc-connect" / "config.toml"
        self.app_id = None
        self.app_secret = None
        self.token = None
        self.token_expires_at = 0
        self._load_config()

    def _load_config(self):
        """加载配置"""
        if not self.config_path.exists():
            print(f"[警告] 配置文件不存在: {self.config_path}", file=sys.stderr)
            return

        try:
            content = self.config_path.read_text(encoding="utf-8")
            for line in content.splitlines():
                line = line.strip()
                if line.startswith("app_id"):
                    self.app_id = line.split("=", 1)[1].strip().strip('"')
                if line.startswith("app_secret"):
                    self.app_secret = line.split("=", 1)[1].strip().strip('"')
            print(f"[信息] 配置加载成功: app_id={self.app_id[:10]}...", file=sys.stderr)
        except Exception as e:
            print(f"[错误] 加载配置失败: {e}", file=sys.stderr)

    async def get_token(self):
        """获取访问令牌（带缓存）"""
        now = datetime.now().timestamp()
        if self.token and now < self.token_expires_at - 60:
            return self.token

        if not self.app_id or not self.app_secret:
            raise RuntimeError("未配置飞书 App ID 和 App Secret")

        self.token = get_tenant_access_token(self.app_id, self.app_secret)
        self.token_expires_at = now + 7200  # 2小时有效期
        return self.token

    async def handle_request(self, request):
        """处理 MCP 请求"""
        method = request.get("method")
        params = request.get("params", {})

        if method == "initialize":
            return {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {},
                    "resources": {}
                },
                "serverInfo": {
                    "name": "feishu-mcp-server",
                    "version": "1.0.0"
                }
            }

        elif method == "tools/list":
            return {
                "tools": [
                    {
                        "name": "feishu_read_doc",
                        "description": "读取飞书文档（支持 docx/wiki）",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "url": {
                                    "type": "string",
                                    "description": "飞书文档链接"
                                },
                                "output_dir": {
                                    "type": "string",
                                    "description": "输出目录（可选）"
                                }
                            },
                            "required": ["url"]
                        }
                    },
                    {
                        "name": "feishu_send_message",
                        "description": "发送飞书消息",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "chat_id": {
                                    "type": "string",
                                    "description": "会话 ID"
                                },
                                "content": {
                                    "type": "string",
                                    "description": "消息内容"
                                }
                            },
                            "required": ["chat_id", "content"]
                        }
                    }
                ]
            }

        elif method == "tools/call":
            tool_name = params.get("name")
            arguments = params.get("arguments", {})

            if tool_name == "feishu_read_doc":
                return await self._tool_read_doc(arguments)
            elif tool_name == "feishu_send_message":
                return await self._tool_send_message(arguments)
            else:
                raise ValueError(f"未知工具: {tool_name}")

        elif method == "ping":
            return {}

        else:
            raise ValueError(f"未知方法: {method}")

    async def _tool_read_doc(self, arguments):
        """读取飞书文档"""
        url = arguments.get("url")
        output_dir = arguments.get("output_dir")

        try:
            result = extract_feishu_document(
                url,
                output_dir=output_dir,
                config_path=str(self.config_path)
            )
            return {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(result, ensure_ascii=False, indent=2)
                    }
                ]
            }
        except Exception as e:
            return {
                "content": [
                    {
                        "type": "text",
                        "text": f"错误: {str(e)}"
                    }
                ],
                "isError": True
            }

    async def _tool_send_message(self, arguments):
        """发送飞书消息"""
        chat_id = arguments.get("chat_id")
        content = arguments.get("content")

        try:
            token = await self.get_token()
            import urllib.request
            import urllib.error

            url = f"{FEISHU_API_BASE}/im/v1/messages?receive_id_type=chat_id"
            payload = {
                "receive_id": chat_id,
                "msg_type": "text",
                "content": json.dumps({"text": content}, ensure_ascii=False)
            }
            data = json.dumps(payload).encode("utf-8")
            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }

            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=30) as resp:
                result = json.loads(resp.read().decode("utf-8"))

            if result.get("code") != 0:
                raise RuntimeError(f"发送消息失败: {result}")

            return {
                "content": [
                    {
                        "type": "text",
                        "text": "消息发送成功"
                    }
                ]
            }
        except Exception as e:
            return {
                "content": [
                    {
                        "type": "text",
                        "text": f"错误: {str(e)}"
                    }
                ],
                "isError": True
            }

    async def run(self):
        """运行 MCP 服务器（stdio 模式）"""
        print("[信息] 飞书 MCP 服务器启动", file=sys.stderr)

        reader = asyncio.StreamReader()
        protocol = asyncio.StreamReaderProtocol(reader)
        await asyncio.get_running_loop().connect_read_pipe(lambda: protocol, sys.stdin)

        while True:
            try:
                # 读取 JSON-RPC 请求
                line = await reader.readline()
                if not line:
                    break

                line = line.strip()
                if not line:
                    continue

                request = json.loads(line.decode("utf-8"))
                request_id = request.get("id")

                try:
                    result = await self.handle_request(request)
                    response = {
                        "jsonrpc": "2.0",
                        "id": request_id,
                        "result": result
                    }
                except Exception as e:
                    response = {
                        "jsonrpc": "2.0",
                        "id": request_id,
                        "error": {
                            "code": -32603,
                            "message": str(e)
                        }
                    }

                # 发送响应
                sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
                sys.stdout.flush()

            except Exception as e:
                print(f"[错误] {e}", file=sys.stderr)
                continue


def main():
    """主函数"""
    server = FeishuMCPServer()
    asyncio.run(server.run())


if __name__ == "__main__":
    main()
