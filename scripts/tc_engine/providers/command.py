"""Run a model adapter in a fresh process with a scoped JSON request."""

import json
import subprocess
from pathlib import Path

from scripts.tc_engine.models import TestCase, ValidationError


class CommandProvider:
    name = "command"

    def __init__(self, executable, *, timeout=120):
        path = Path(executable).expanduser().resolve()
        if not path.is_file():
            raise ValueError("模型连接器必须是存在的可执行文件")
        self.executable = path
        self.timeout = timeout

    def generate_cases(self, task, requirement_ir, existing_cases):
        request = {
            "task": task.model_dump(mode="json"),
            "requirement_ir": requirement_ir.model_dump(mode="json"),
            "existing_cases": [{"id": case.id, "title": case.title} for case in existing_cases],
            "case_schema": TestCase.model_json_schema(),
        }
        try:
            result = subprocess.run(
                [str(self.executable)], input=json.dumps(request, ensure_ascii=False),
                capture_output=True, encoding="utf-8", timeout=self.timeout, check=True,
            )
            response = json.loads(result.stdout)
        except (OSError, subprocess.SubprocessError, ValueError) as exc:
            raise ValidationError(f"模型连接器执行失败：{type(exc).__name__}") from exc
        if not isinstance(response, list):
            raise ValidationError("模型响应必须是用例 JSON 数组")
        return response
