"""DingTalk adapter via a locally configured document connector."""

import json
import subprocess

from scripts.config import get
from .base import FetchResult
from .local import store_markdown


def request(operation, **payload):
    connector = get("DINGTALK_CONNECTOR")
    if not connector:
        raise ValueError("请配置 DINGTALK_CONNECTOR 可执行程序")
    command = [connector]
    result = subprocess.run(command, input=json.dumps({"operation": operation, **payload}, ensure_ascii=False),
                            capture_output=True, text=True, timeout=30, check=True)
    data = json.loads(result.stdout)
    if not isinstance(data, dict) or not data.get("success"):
        raise ValueError("钉钉连接器未返回成功结果")
    return data


class DingtalkSource:
    def fetch(self, url_or_path, dest_dir):
        try:
            result = request("fetch", url=url_or_path)
            return store_markdown(result["title"], result["markdown"], dest_dir)
        except (KeyError, OSError, ValueError, subprocess.SubprocessError) as exc:
            return FetchResult(False, error_code="DOC_CONNECTOR", error_message=str(exc))


class DingtalkSink:
    def upload_markdown(self, content, name, folder=None):
        return request("upload_markdown", content=content, name=name,
                       folder=folder or get("DINGTALK_FOLDER_URL"))["url"]

    def upload_file(self, path, folder=None):
        return request("upload_file", path=str(path.resolve()),
                       folder=folder or get("DINGTALK_FOLDER_URL"))["url"]
