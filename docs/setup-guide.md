# 安装与渠道配置

运行 `python -m pip install -r requirements.txt` 安装依赖，再用 `python scripts/tools/doctor.py --setup` 建立目录并自检。

本地输入使用 `DOC_SOURCE=local`。飞书通过环境变量或用户本地 cc-connect 配置读取凭证。钉钉使用 `DINGTALK_CONNECTOR` 指向已配置的本地连接器。程序向其标准输入写入 JSON，并读取标准输出的 JSON。

连接器请求支持 `fetch`、`upload_markdown`、`upload_file`。fetch 返回 `success`、`title`、`markdown`。上传返回 `success` 和 `url`。外部上传前核对用户指定的文档和文件夹。

流程见 [S0–S13](../test-case-writer-skill/references/system/stage-workflow.md)。
