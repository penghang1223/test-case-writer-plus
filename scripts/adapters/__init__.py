"""Document channels with a common input and output contract."""

from scripts.config import get


def get_source(kind=None):
    kind = kind or get("DOC_SOURCE", "local")
    if kind == "local":
        from .local import LocalSource
        return LocalSource()
    if kind == "feishu":
        from .feishu import FeishuSource
        return FeishuSource()
    if kind == "dingtalk":
        from .dingtalk import DingtalkSource
        return DingtalkSource()
    raise ValueError(f"未知文档渠道：{kind}")
