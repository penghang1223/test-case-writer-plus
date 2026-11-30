import csv
import json

import pytest

from scripts.adapters.local import LocalSink, LocalSource
from scripts.archive_version import archive
from scripts.init_requirement import initialize
from scripts.output.md2excel import export_excel
from scripts.stage_constants import STAGES
from scripts.tc_engine.cli import main
from scripts.tc_engine.feedback_cli import apply_knowledge, receive_feedback, record_feedback
from scripts.tc_engine.requirements_review import recall_knowledge
from scripts.tools.check_links import broken_links
from scripts.update_state import update


def test_local_workflow_order_approval_and_rewind(tmp_path):
    req = initialize(tmp_path / "requirements", "订单", "local")
    assert initialize(req.parent, "库存", "local").name.startswith("REQ-002")
    state = req / "state.json"
    with pytest.raises(ValueError, match="前序"):
        update(state, STAGES[1], "done")
    for index in range(4):
        update(state, STAGES[index], "done", next_stage=index + 1)
    with pytest.raises(ValueError, match="人工确认"):
        update(state, STAGES[4], "done", reason="复核")
    data = update(state, STAGES[4], "done", approval="测试审批记录", next_stage=5,
                  metadata={"plan_config": {"case_format": "fullcase"}})
    assert data["plan_config"]["case_format"] == "fullcase"
    assert data["stages"][STAGES[4]]["human_intervention"]
    data = update(state, STAGES[2], "in_progress")
    assert data["stages"][STAGES[4]] == {"status": "pending"}


def test_local_fetch_review_and_sink(tmp_path):
    req = initialize(tmp_path, "订单", "local")
    prd = tmp_path / "订单验证.md"
    prd.write_text("# 订单\n\n订单金额必须大于 0。", encoding="utf-8")
    result = LocalSource().fetch(str(prd), req)
    assert result.success and "金额" in result.markdown
    assert main(["build-ir", str(req)]) == 0
    assert main(["prd-review", str(req)]) == 0
    assert (req / "artifacts" / "S3-prd-review-report.md").is_file()
    sink = LocalSink(req / "output")
    with pytest.raises(ValueError, match="超出"):
        sink.upload_file(prd, "../")
    assert sink.upload_file(prd, "shared").endswith("shared/订单验证.md")


def test_local_source_reads_real_synthetic_docx(tmp_path):
    from docx import Document

    doc = Document()
    doc.add_heading("库存调整", level=1)
    doc.add_paragraph("库存调整数量需要大于零。")
    source = tmp_path / "库存调整.docx"
    doc.save(source)
    result = LocalSource().fetch(str(source), tmp_path / "REQ-001")
    assert result.success and "库存调整数量需要大于零" in result.markdown


def test_recall_excludes_deprecated_and_traversal(tmp_path):
    (tmp_path / "_index.yaml").write_text(
        "modules:\n  order:\n    keywords: [订单]\n    file: order.md\n", encoding="utf-8")
    (tmp_path / "order.md").write_text("[[stock]]\n[[../private]]\n[[old]]", encoding="utf-8")
    (tmp_path / "stock.md").write_text("库存规则", encoding="utf-8")
    (tmp_path / "old.md").write_text("status: deprecated\n", encoding="utf-8")
    assert set(recall_knowledge(tmp_path, "订单")[0]) == {"order.md", "stock.md"}


def test_feedback_archives_and_applies_approved_knowledge(tmp_path):
    req = initialize(tmp_path, "订单", "local")
    ai = tmp_path / "ai.md"
    human = tmp_path / "human.md"
    ai.write_text("# 用例\n## 订单\n- TC-001：正常下单\n  - 可保存\n- TC-002：删除\n", encoding="utf-8")
    human.write_text("# 用例\n## 订单\n- TC-001：正常下单\n  - 可保存\n- TC-003：异常下单\n", encoding="utf-8")
    version = archive(req, baseline=ai)
    assert (version / "test-cases" / "ai.md").read_text() == ai.read_text()
    assert record_feedback(req, ai, human)["adoption_rate"] == 0.5
    record_feedback(req, ai, human)
    with (req / "output" / "adoption-history.csv").open() as stream:
        assert len(list(csv.DictReader(stream))) == 1
    assert (req / "output" / "diff-report.html").is_file()
    state = req / "state.json"
    for i, stage in enumerate(STAGES[:11]):
        kwargs = {"approval": "人审确认"} if i == 4 else {}
        update(state, stage, "done", next_stage=i + 1, **kwargs)
    received_version, received_human = receive_feedback(req, human, ai)
    assert received_version != version
    assert received_human.read_text() == human.read_text()
    update(state, STAGES[12], "done", next_stage=13)
    candidates = tmp_path / "approved.json"
    candidates.write_text(json.dumps([{
        "approved": True, "attribution": "规则覆盖不足",
        "rule": "无商品订单保存应被拒绝", "evidence": "PRD 第 3.2 节",
    }], ensure_ascii=False), encoding="utf-8")
    assert "第 3.2 节" in apply_knowledge(req, candidates, "审批记录", tmp_path / "kb").read_text()
    assert json.loads(state.read_text())["stages"][STAGES[-1]]["status"] == "done"


def test_excel_and_links(tmp_path):
    from openpyxl import load_workbook

    md = tmp_path / "cases.md"
    md.write_text("# 用例\n## 订单\n- TC-001：=公式\n  - **优先级**：P1\n"
                  "  - **预期结果**\n    - 正常保存\n", encoding="utf-8")
    sheet_path = tmp_path / "cases.xlsx"
    export_excel(md, sheet_path)
    book = load_workbook(sheet_path)
    assert book.active["D2"].value == "=公式" and book.active["D2"].data_type == "s"
    md.write_text("# 用例\n## 订单\n- **[P1] 正常下单**\n  - 用例：TC-ORDER\n"
                  "  - ✅ 保存后进入待发货\n", encoding="utf-8")
    export_excel(md, sheet_path)
    assert load_workbook(sheet_path).active["F2"].value == "保存后进入待发货"
    md.write_text("[缺失](missing.md)\n```markdown\n[示例](example.md)\n```\n", encoding="utf-8")
    assert list(broken_links(tmp_path)) == [(md.relative_to(tmp_path), 1, "missing.md")]


def test_channels_have_offline_contract(tmp_path, monkeypatch):
    from scripts.adapters import get_source
    from scripts.adapters import dingtalk
    from scripts.extractors import feishu

    def fake_feishu(url, dest_dir, **options):
        folder = tmp_path / "extracted"
        folder.mkdir(exist_ok=True)
        (folder / "prd.md").write_text("离线飞书样本", encoding="utf-8")
        return {"success": True, "title": "示例", "warning": "IMAGE_ANALYSIS_REQUIRED"}

    monkeypatch.setattr(feishu, "extract_feishu_document", fake_feishu)
    result = get_source("feishu").fetch("fixture", tmp_path)
    assert result.success and result.suggestion == "IMAGE_ANALYSIS_REQUIRED"
    monkeypatch.setattr(dingtalk, "request", lambda operation, **payload: {
        "title": "钉钉样本", "markdown": "# 离线样本", "url": "fixture",
    })
    assert get_source("dingtalk").fetch("fixture", tmp_path).success
    assert dingtalk.DingtalkSink().upload_markdown("离线样本", "example.md") == "fixture"


def test_model_connector_uses_fresh_process(tmp_path):
    import sys
    from scripts.tc_engine.models import RequirementIR, Source
    from scripts.tc_engine.providers.base import GenerationTask
    from scripts.tc_engine.providers.command import CommandProvider

    script = tmp_path / "provider"
    script.write_text(
        f"#!{sys.executable}\nimport json, sys\nr=json.load(sys.stdin)\n"
        "assert r['task']['generator_name']=='functional' and not r['existing_cases']\nprint('[]')\n",
        encoding="utf-8",
    )
    script.chmod(0o700)
    ir = RequirementIR(requirement_id="REQ-X", title="例", input_hash="test",
                       sources=[Source(source_id="SRC", source_type="prd", content_summary="示例")])
    provider = CommandProvider(script)
    assert provider.generate_cases(GenerationTask(generator_name="functional"), ir, []) == []
