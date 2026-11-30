"""tc_engine CLI（Task 16）。

命令：
    build-ir      从 extracted/ 构建 RequirementIR
    validate-ir   校验 IR（或 JSON 文件）
    generate      路由 + 生成候选用例
    audit         覆盖审计，输出 coverage-ledger/gaps
    fill-gaps     定向补洞
    export        导出 xmind/markdown/csv
    run           串联全流程，默认 --until test-cases（不自动蒸馏/提交/推送）

纪律：
    - 不绑定自动推送、不执行 Git。
    - --dry-run 不写任何文件。
    - 失败返回稳定非零错误码。
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any

from scripts.extractors._image_gate import check_image_analysis_gate

from scripts.tc_engine.artifacts import (
    ARTIFACT_CANDIDATE_CASES,
    ARTIFACT_COVERAGE_GAPS,
    ARTIFACT_COVERAGE_LEDGER,
    ARTIFACT_REQUIREMENT_IR,
    ARTIFACT_TEST_CASES,
    ArtifactStore,
)
from scripts.tc_engine.coverage import build_coverage_ledger, find_gaps, human_readable_summary
from scripts.tc_engine.deduplicate import deduplicate
from scripts.tc_engine.evidence import validate_evidence
from scripts.tc_engine.gap_filling import fill_gaps
from scripts.tc_engine.generators import ALL_GENERATORS
from scripts.tc_engine.incremental import compute_files_hash, compute_ir_hash
from scripts.tc_engine.ir_builder import build_requirement_ir
from scripts.tc_engine.models import RequirementIR, TestCase, ValidationError, validate_cases_against_ir
from scripts.tc_engine.providers import FixtureProvider, invoke_provider
from scripts.tc_engine.quality import score
from scripts.tc_engine.router import route

QUALITY_REPORT = "quality-report.json"
QUALITY_FAILED = 4
INPUT_ARTIFACTS = ("prd.json", "tech-design.json", "image-analysis.json")


def _input_hash(store):
    gate = check_image_analysis_gate(store.extracted_dir)
    if not gate["passed"]:
        raise ValidationError(gate["message"])
    paths = [store.path(name) for name in INPUT_ARTIFACTS if store.exists(name)]
    paths.extend(p for p in store.path("images").rglob("*") if p.is_file())
    return compute_files_hash(paths)


def _requirement_id_from_dir(req_dir: Path) -> str:
    return req_dir.name or "REQ-UNKNOWN"


def _load_ir(store: ArtifactStore) -> RequirementIR:
    return store.read_model(ARTIFACT_REQUIREMENT_IR, RequirementIR)


def _load_cases(store: ArtifactStore, name: str = ARTIFACT_TEST_CASES) -> list[TestCase]:
    if not store.exists(name):
        return []
    data = store.read_json(name)
    return [TestCase.model_validate(c) for c in data]


def _persist_audit(store, ledger, dry_run):
    gaps = find_gaps(ledger)
    if not dry_run:
        store.write_model(ARTIFACT_COVERAGE_LEDGER, ledger)
        store.write_json(ARTIFACT_COVERAGE_GAPS, [g.model_dump() for g in gaps])
    return gaps


def _review_cases(store, ir, cases, dry_run, *, source="model"):
    validate_cases_against_ir(ir, cases)
    cases, _ = deduplicate(cases)
    ledger = build_coverage_ledger(ir, cases)
    report = score(ir, cases, ledger)
    gaps = _persist_audit(store, ledger, dry_run)
    blocked = [a for a in ir.ambiguities if a.kind == "blocking"]
    passed = bool(cases) and bool(ledger.items) and report.hard_pass and not gaps and not blocked
    if not dry_run:
        payload = [c.model_dump() for c in cases]
        store.write_json(ARTIFACT_CANDIDATE_CASES, payload)
        if passed:
            store.write_json(ARTIFACT_TEST_CASES, payload)
        store.write_json(QUALITY_REPORT, {
            **asdict(report), "status": "ready" if passed else "draft",
            "uncovered_count": len(gaps), "ir_hash": compute_ir_hash(ir), "case_source": source,
            "blocking_ambiguities": [a.model_dump() for a in blocked],
        })
    print(f"质量门禁：{'通过' if passed else '待修订'} | 用例 {len(cases)} | 缺口 {len(gaps)} | 待确认 {len(blocked)}")
    for gate in report.failed_gates():
        print(f"  {gate.name}: {gate.reason}")
    return 0 if passed else QUALITY_FAILED


def cmd_prepare(args):
    store = ArtifactStore(args.requirement_dir)
    ir = _load_ir(store)
    if ir.input_hash != _input_hash(store):
        raise ValidationError("提取资料已变化，请先重新运行 build-ir")
    decision = route(ir)
    cases = _load_cases(store, ARTIFACT_CANDIDATE_CASES) if args.gaps_only else []
    ledger = build_coverage_ledger(ir, cases)
    state = store.requirement_dir / "state.json"
    config = json.loads(state.read_text(encoding="utf-8")).get("plan_config") if state.is_file() else None
    print(json.dumps({
        "requirement_ir": ir.model_dump(mode="json"),
        "plan_config": config,
        "tasks": [
            gen.build_task(ir).model_dump(mode="json") for gen in ALL_GENERATORS
            if gen.name in decision.enabled and not args.gaps_only
        ],
        "coverage_items": [item.model_dump() for item in find_gaps(ledger)],
        "existing_cases": [case.model_dump(mode="json") for case in cases],
        "extracted_documents": {
            name: store.read_json(name) for name in INPUT_ARTIFACTS if store.exists(name)
        } if not args.gaps_only else {},
        "case_schema": TestCase.model_json_schema(),
        "ir_schema": RequirementIR.model_json_schema(),
    }, ensure_ascii=False, indent=2))
    return 0


def cmd_fetch(args):
    from scripts.adapters import get_source

    source = get_source(args.channel)
    if args.dry_run:
        print(f"将通过 {type(source).__name__} 提取文档")
        return 0
    result = source.fetch(args.input, Path(args.requirement_dir))
    if not result.success:
        print(f"{result.error_code}: {result.error_message}", file=sys.stderr)
        return 2
    print(f"已提取 {result.title} · 图片 {len(result.images)}")
    if result.suggestion:
        print(result.suggestion)
    return 0


def cmd_prd_review(args):
    from scripts.tc_engine.requirements_review import review_prd

    store = ArtifactStore(args.requirement_dir)
    score_value, blocked, markdown = review_prd(_load_ir(store))
    print(markdown, end="")
    if not args.dry_run:
        report = store.requirement_dir / "artifacts" / "S3-prd-review-report.md"
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(markdown, encoding="utf-8")
        if score_value < 70 or blocked:
            supplement = store.requirement_dir / "input" / "prd" / "PRD-补充说明.md"
            supplement.parent.mkdir(parents=True, exist_ok=True)
            if not supplement.exists():
                supplement.write_text("# PRD 补充说明\n\n" + "\n".join(f"- {item}" for item in blocked)
                                      + "\n请核对 S3 评审报告中的未确认项。\n", encoding="utf-8")
    return 0


def cmd_recall(args):
    from scripts.config import kb_root
    from scripts.tc_engine.requirements_review import recall_knowledge

    store = ArtifactStore(args.requirement_dir)
    ir = _load_ir(store)
    text = "\n".join([ir.title, *ir.entities, *(rule.description for rule in ir.business_rules)])
    hits, possible = recall_knowledge(kb_root(), text)
    keywords = sorted({key for data in hits.values() for key in data["keywords"]})
    lines = ["# S5 知识召回", "", "## 召回关键词", "、".join(keywords) or "无关键词命中",
             "", "## 召回页面", *(f"- {path}" for path in hits),
             "", "## 注入规则"]
    lines.extend(f"### {path}\n\n{data['excerpt']}\n" for path, data in hits.items())
    lines.extend(["", "## 未召回但可能相关", "、".join(possible) or "无候选",
                  "", "PRD 与知识冲突时以本次需求为准，并在评审中记录差异。"])
    markdown = "\n".join(lines) + "\n"
    print(markdown, end="")
    if not args.dry_run:
        report = store.requirement_dir / "artifacts" / "S5-knowledge-recall-report.md"
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(markdown, encoding="utf-8")
    return 0


def cmd_review(args):
    store = ArtifactStore(args.requirement_dir)
    ir = _load_ir(store)
    if ir.input_hash != _input_hash(store):
        raise ValidationError("提取资料已变化，请先重新运行 build-ir")
    _require_approval(store)
    raw = json.loads(Path(args.cases).read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValidationError("候选用例必须是 JSON 数组")
    incoming = [TestCase.model_validate(case) for case in raw]
    existing = []
    if args.append:
        report = store.read_json(QUALITY_REPORT) if store.exists(QUALITY_REPORT) else {}
        if report.get("ir_hash") != compute_ir_hash(ir) or report.get("case_source") != "model":
            raise ValidationError("当前需求没有可追加的模型候选稿，请提交完整候选 JSON")
        existing = _load_cases(store, ARTIFACT_CANDIDATE_CASES)
    return _review_cases(store, ir, [*existing, *incoming], args.dry_run)


# ---------------------------------------------------------------------------
# 子命令实现
# ---------------------------------------------------------------------------
def cmd_build_ir(args) -> int:
    req_dir = Path(args.requirement_dir)
    if not req_dir.is_dir():
        print(f"[错误] 目录不存在: {req_dir}", file=sys.stderr)
        return 2
    store = ArtifactStore(req_dir)
    input_hash = _input_hash(store)
    result = build_requirement_ir(
        str(req_dir),
        requirement_id=_requirement_id_from_dir(req_dir),
        title=req_dir.name,
        input_hash=input_hash,
    )
    if args.dry_run:
        print(f"[dry-run] 阶段: requirement_ir | IR 规则数: {len(result.ir.business_rules)}")
        return 0
    store.write_model(ARTIFACT_REQUIREMENT_IR, result.ir)
    print(f"阶段: requirement_ir | 产物: {ARTIFACT_REQUIREMENT_IR} | "
          f"规则 {len(result.ir.business_rules)} 字段 {len(result.ir.fields)} 冲突 {len(result.conflicts)}")
    return 0


def cmd_validate_ir(args) -> int:
    target = Path(args.requirement_dir_or_file)
    if target.is_file():
        ir = RequirementIR.model_validate_json(target.read_text(encoding="utf-8"))
    else:
        store = ArtifactStore(target)
        if not store.exists(ARTIFACT_REQUIREMENT_IR):
            print(f"[错误] 缺少 {ARTIFACT_REQUIREMENT_IR}", file=sys.stderr)
            return 2
        ir = _load_ir(store)
    try:
        validate_evidence(ir, [])
    except ValidationError as e:
        print(f"[失败] IR 校验未通过: {e}", file=sys.stderr)
        return 1
    print(f"阶段: validate-ir | 通过 | 规则 {len(ir.business_rules)} 状态机 {len(ir.state_machines)}")
    return 0


def _require_approval(store):
    state_file = store.requirement_dir / "state.json"
    if state_file.is_file():
        state = json.loads(state_file.read_text(encoding="utf-8"))
        approval = state["stages"]["4_confirming"]
        if approval.get("status") != "done" or not approval.get("human_intervention"):
            raise ValidationError("请先完成 S4 的实际人工确认")


def _generation_provider(args, store):
    if args.provider_command:
        from scripts.tc_engine.providers.command import CommandProvider

        _require_approval(store)
        return CommandProvider(args.provider_command)
    return FixtureProvider()


def cmd_generate(args) -> int:
    store = ArtifactStore(args.requirement_dir)
    ir = _load_ir(store)
    decision = route(ir)
    if args.provider_command and args.dry_run:
        print("[dry-run] 已选择模型连接器，未执行")
        return 0
    provider = _generation_provider(args, store)
    cases: list[TestCase] = []
    for gen in ALL_GENERATORS:
        if gen.name in decision.enabled:
            task = gen.build_task(ir)
            cases.extend(invoke_provider(provider, task, ir, cases))
    cases, report = deduplicate(cases)
    if args.dry_run:
        print(f"[dry-run] 阶段: candidate_generation | 将生成 {len(cases)} 用例 | 去重删除 {len(report.removed)}")
        return 0
    store.write_json(ARTIFACT_CANDIDATE_CASES, [c.model_dump() for c in cases])
    print(f"阶段: candidate_generation | 产物: {ARTIFACT_CANDIDATE_CASES} | 用例 {len(cases)} | "
          f"启用生成器: {','.join(decision.enabled)}")
    return 0


def cmd_audit(args) -> int:
    store = ArtifactStore(args.requirement_dir)
    ir = _load_ir(store)
    case_file = ARTIFACT_CANDIDATE_CASES if store.exists(ARTIFACT_CANDIDATE_CASES) else ARTIFACT_TEST_CASES
    cases = _load_cases(store, case_file)
    ledger = build_coverage_ledger(ir, cases)
    gaps = find_gaps(ledger)
    if args.dry_run:
        print(f"[dry-run] 阶段: coverage_audit | 覆盖率 {ledger.summary.get('overall',0):.1%} | 缺口 {len(gaps)}")
        return 0
    store.write_model(ARTIFACT_COVERAGE_LEDGER, ledger)
    store.write_json(ARTIFACT_COVERAGE_GAPS, [g.model_dump() for g in gaps])
    print(human_readable_summary(ledger))
    print(f"阶段: coverage_audit | 产物: {ARTIFACT_COVERAGE_LEDGER},{ARTIFACT_COVERAGE_GAPS} | "
          f"缺口(blocker) {len(gaps)}")
    return 0 if not gaps else 0  # audit 不因缺口非零退出；缺口在报告中列出


def cmd_fill_gaps(args) -> int:
    store = ArtifactStore(args.requirement_dir)
    ir = _load_ir(store)
    cases = _load_cases(store, ARTIFACT_CANDIDATE_CASES) or _load_cases(store, ARTIFACT_TEST_CASES)
    if args.provider_command and args.dry_run:
        print("[dry-run] 已选择模型连接器，未执行")
        return 0
    result = fill_gaps(ir, cases, _generation_provider(args, store), max_iterations=args.max_iterations)
    if args.dry_run:
        print(f"[dry-run] 阶段: gap_filling | 将补洞至 {result.coverage_history[-1]:.1%} | "
              f"未解决 {len(result.blockers)}")
        return 0
    store.write_json(ARTIFACT_CANDIDATE_CASES, [c.model_dump() for c in result.cases])
    print(f"阶段: gap_filling | 用例 {len(result.cases)} | 停止: {result.stopped_reason} | "
          f"未解决缺口(blocker) {len(result.blockers)}")
    return 0


def cmd_export(args) -> int:
    store = ArtifactStore(args.requirement_dir)
    name = ARTIFACT_CANDIDATE_CASES if args.draft else ARTIFACT_TEST_CASES
    cases = _load_cases(store, name)
    report = store.read_json(QUALITY_REPORT) if store.exists(QUALITY_REPORT) else {}
    if not cases or (not args.draft and report.get("status") != "ready"):
        print("[错误] 当前没有通过质量门禁的用例", file=sys.stderr)
        return QUALITY_FAILED
    ir = _load_ir(store)
    if (ir.input_hash != _input_hash(store) or (not args.draft and (
        cases != _load_cases(store, ARTIFACT_CANDIDATE_CASES) or report.get("ir_hash") != compute_ir_hash(ir)
    ))):
        print("[错误] 候选用例已变化，请重新审计", file=sys.stderr)
        return QUALITY_FAILED
    validate_cases_against_ir(ir, cases)
    if args.core_only:
        cases = [case for case in cases if case.priority in ("P0", "P1")]
    if not cases:
        print("[错误] 指定范围内没有用例", file=sys.stderr)
        return QUALITY_FAILED
    state_file = store.requirement_dir / "state.json"
    config = {}
    if state_file.is_file():
        config = json.loads(state_file.read_text(encoding="utf-8")).get("plan_config", {})
    formats = args.format.split(",") if args.format else config.get("output_formats", ["markdown", "csv", "xmind"])
    fmts = ["markdown" if f.strip() == "md" else f.strip() for f in formats if f.strip()]
    if not fmts or set(fmts) - {"xmind", "markdown", "csv", "xlsx", "json"}:
        print("[错误] 格式应为 xmind、markdown、csv、xlsx 或 json", file=sys.stderr)
        return 2
    out_dir = Path(args.output_dir) if args.output_dir else (Path(args.requirement_dir) / "output")
    title = args.title or ir.title
    if config.get("title_version"):
        title = f"{title} {config['title_version']}"
    case_format = args.case_format or config.get("case_format", "fullcase")
    stem = "test-cases"
    if args.draft:
        stem = f"draft-{stem}"
        title = f"待评审 · {title}"
    if args.core_only:
        stem = f"{stem}-core"
    if args.dry_run:
        print(f"[dry-run] 阶段: export | 格式 {fmts} | 用例 {len(cases)}")
        return 0
    produced = []
    for fmt in fmts:
        if fmt == "markdown":
            from scripts.tc_engine.exporters import export_markdown
            p = export_markdown(cases, out_dir / f"{stem}.md", title, case_format=case_format)
        elif fmt == "csv":
            from scripts.tc_engine.exporters import export_csv
            p = export_csv(cases, out_dir / f"{stem}.csv")
        elif fmt == "xmind":
            from scripts.tc_engine.exporters import export_xmind
            p = export_xmind(cases, out_dir / f"{stem}.xmind", title)
        elif fmt == "json":
            out_dir.mkdir(parents=True, exist_ok=True)
            p = out_dir / f"{stem}.json"
            p.write_text(json.dumps([c.model_dump(mode="json") for c in cases], ensure_ascii=False, indent=2),
                         encoding="utf-8")
        else:
            from scripts.output.md2excel import export_cases_excel
            p = out_dir / f"{stem}.xlsx"
            export_cases_excel(cases, p)
        produced.append(str(p))
    print(f"阶段: export | 产物: {', '.join(produced)}")
    return 0


def cmd_run(args) -> int:
    """串联全流程，默认停在 test-cases（不自动蒸馏/提交/推送）。"""
    req_dir = Path(args.requirement_dir)
    if not req_dir.is_dir():
        print(f"[错误] 目录不存在: {req_dir}", file=sys.stderr)
        return 2
    store = ArtifactStore(req_dir)

    # build-ir（内存构建，dry-run 时不落盘）
    input_hash = _input_hash(store)
    ir_result = build_requirement_ir(
        str(req_dir), requirement_id=_requirement_id_from_dir(req_dir),
        title=req_dir.name, input_hash=input_hash,
    )
    ir = ir_result.ir
    if not args.dry_run:
        store.write_model(ARTIFACT_REQUIREMENT_IR, ir)
    print(f"阶段: requirement_ir | 规则 {len(ir.business_rules)} 字段 {len(ir.fields)} "
          f"冲突 {len(ir_result.conflicts)}")

    # generate
    decision = route(ir)
    if args.provider_command and args.dry_run:
        print("[dry-run] 已选择模型连接器，未执行")
        return 0
    provider = _generation_provider(args, store)
    cases: list[TestCase] = []
    for gen in ALL_GENERATORS:
        if gen.name in decision.enabled:
            cases.extend(invoke_provider(provider, gen.build_task(ir), ir, cases))
    cases, _ = deduplicate(cases)
    print(f"阶段: candidate_generation | 用例 {len(cases)}")

    # fill-gaps
    result = fill_gaps(ir, cases, provider, max_iterations=3)
    cases = result.cases
    print(f"阶段: gap_filling | 用例 {len(cases)} | 停止: {result.stopped_reason} | "
          f"blocker {len(result.blockers)}")

    return _review_cases(store, ir, cases, args.dry_run, source="model" if args.provider_command else "fixture")


# ---------------------------------------------------------------------------
# 入口
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tc_engine", description="AI 测试用例生成引擎 CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(p):
        p.add_argument("requirement_dir")
        p.add_argument("--dry-run", action="store_true", help="不写任何文件")

    p = sub.add_parser("build-ir", help="构建 RequirementIR"); add_common(p); p.set_defaults(func=cmd_build_ir)
    p = sub.add_parser("fetch", help="提取本地、飞书或钉钉文档"); add_common(p)
    p.add_argument("input"); p.add_argument("--channel", choices=("local", "feishu", "dingtalk")); p.set_defaults(func=cmd_fetch)
    p = sub.add_parser("validate-ir", help="校验 IR"); p.add_argument("requirement_dir_or_file"); p.set_defaults(func=cmd_validate_ir)
    p = sub.add_parser("prd-review", help="生成五维 PRD 评审初稿"); add_common(p); p.set_defaults(func=cmd_prd_review)
    p = sub.add_parser("recall", help="按需召回本地业务知识"); add_common(p); p.set_defaults(func=cmd_recall)
    p = sub.add_parser("generate", help="生成候选用例"); add_common(p); p.set_defaults(func=cmd_generate)
    p.add_argument("--provider-command", help="可执行模型连接器，标准输入输出使用 JSON")
    p = sub.add_parser("audit", help="覆盖审计"); add_common(p); p.set_defaults(func=cmd_audit)
    p = sub.add_parser("prepare", help="输出供模型使用的生成任务 JSON"); add_common(p)
    p.add_argument("--gaps-only", action="store_true"); p.set_defaults(func=cmd_prepare)
    p = sub.add_parser("review", help="审计模型返回的候选 JSON"); add_common(p)
    p.add_argument("cases"); p.add_argument("--append", action="store_true"); p.set_defaults(func=cmd_review)
    p = sub.add_parser("fill-gaps", help="定向补洞"); add_common(p)
    p.add_argument("--provider-command")
    p.add_argument("--max-iterations", type=int, default=3); p.set_defaults(func=cmd_fill_gaps)
    p = sub.add_parser("export", help="导出多格式"); add_common(p)
    p.add_argument("--format")
    p.add_argument("--case-format", choices=("testpoint", "fullcase"))
    p.add_argument("--draft", action="store_true", help="导出明确标注的候选评审稿")
    p.add_argument("--core-only", action="store_true", help="仅导出 P0/P1")
    p.add_argument("--output-dir"); p.add_argument("--title"); p.set_defaults(func=cmd_export)
    p = sub.add_parser("run", help="串联全流程（默认到 test-cases）"); add_common(p)
    p.add_argument("--provider-command")
    p.add_argument("--until", choices=("test-cases", "quality_gate"), default="test-cases")
    p.set_defaults(func=cmd_run)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ValidationError as e:
        print(f"[错误] 校验失败: {e}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        print(f"[错误] 文件缺失: {e}", file=sys.stderr)
        return 2
    except Exception as e:  # noqa: BLE001
        print(f"[错误] {type(e).__name__}: {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
