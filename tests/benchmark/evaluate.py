#!/usr/bin/env python3
"""Benchmark 评估器（Task 17）。

对 manifest 中每个样本运行 tc_engine 新流程，计算同口径指标，
与旧流程基线（old_baseline）对比，输出报告。

纪律（来自优化计划）：
    - 输出旧流程与新流程的同口径报告。
    - 新流程未胜出的指标必须保留，不得只报告优势。
    - 未完成 benchmark（样本不足 / 无基线）前，不得宣称"最好/最优"。

用法:
    python tests/benchmark/evaluate.py --manifest tests/benchmark/manifest.yaml
    python tests/benchmark/evaluate.py --manifest ... --output report.md
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

import yaml

# 让 tests/benchmark 能导入 scripts.tc_engine（项目根在 sys.path）
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from scripts.tc_engine.coverage import build_coverage_ledger, find_gaps  # noqa: E402
from scripts.tc_engine.deduplicate import deduplicate  # noqa: E402
from scripts.tc_engine.gap_filling import fill_gaps  # noqa: E402
from scripts.tc_engine.generators import ALL_GENERATORS  # noqa: E402
from scripts.tc_engine.ir_builder import build_requirement_ir  # noqa: E402
from scripts.tc_engine.models import RequirementIR  # noqa: E402
from scripts.tc_engine.providers import FixtureProvider, invoke_provider  # noqa: E402
from scripts.tc_engine.quality import score  # noqa: E402
from scripts.tc_engine.router import route  # noqa: E402


def _load_manifest(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def evaluate_sample(sample: dict, benchmark_root: Path) -> dict[str, Any]:
    sample_dir = benchmark_root / sample["path"]
    extracted = sample_dir / "extracted"
    input_hash = "bench"

    t0 = time.perf_counter()
    ir_result = build_requirement_ir(
        str(sample_dir), requirement_id=sample["id"], title=sample["id"], input_hash=input_hash
    )
    ir = ir_result.ir
    t_ir = time.perf_counter() - t0

    decision = route(ir)
    provider = FixtureProvider()
    cases = []
    provider_calls = 0
    t1 = time.perf_counter()
    for gen in ALL_GENERATORS:
        if gen.name in decision.enabled:
            cases.extend(invoke_provider(provider, gen.build_task(ir), ir, cases))
            provider_calls += 1
    cases, dup_report = deduplicate(cases)
    t_gen = time.perf_counter() - t1

    t2 = time.perf_counter()
    result = fill_gaps(ir, cases, provider, max_iterations=3)
    cases = result.cases
    t_gap = time.perf_counter() - t2

    ledger = build_coverage_ledger(ir, cases)
    gaps = find_gaps(ledger)
    report = score(ir, cases)

    p0p1 = [c for c in cases if c.priority in ("P0", "P1")]
    sourceless = [c.id for c in p0p1 if not c.source_refs and not c.requirement_refs]
    dup_rate = (dup_report.input_count - dup_report.output_count) / dup_report.input_count if dup_report.input_count else 0.0

    return {
        "sample_id": sample["id"],
        "category": sample.get("category", ""),
        "rule_coverage": ledger.summary.get("business_rule", 0.0),
        "field_boundary_coverage": ledger.summary.get("field", 0.0),
        "state_coverage": ledger.summary.get("state", 0.0),
        "risk_coverage": ledger.summary.get("risk", 0.0),
        "overall_coverage": ledger.summary.get("overall", 0.0),
        "case_count": len(cases),
        "p0p1_count": len(p0p1),
        "sourceless_assertion_count": len(sourceless),
        "duplicate_rate": round(dup_rate, 4),
        "unresolved_gaps": len(gaps),
        "quality_score": report.total_score,
        "hard_gate_passed": report.hard_pass,
        "time_ir_s": round(t_ir, 4),
        "time_generate_s": round(t_gen, 4),
        "time_gapfill_s": round(t_gap, 4),
        "time_total_s": round(t_ir + t_gen + t_gap, 4),
        "provider_calls": provider_calls,  # FixtureProvider 不消耗真实模型 token
        "token_cost": 0,  # 真实模型 adapter 接入后填充
    }


def aggregate(results: list[dict]) -> dict[str, Any]:
    if not results:
        return {}
    keys = ["rule_coverage", "field_boundary_coverage", "state_coverage", "risk_coverage",
            "overall_coverage", "duplicate_rate", "quality_score", "time_total_s",
            "sourceless_assertion_count", "unresolved_gaps", "provider_calls"]
    agg = {}
    for k in keys:
        vals = [r[k] for r in results]
        agg[k] = round(sum(vals) / len(vals), 4)
    return agg


def render_report(manifest: dict, results: list[dict], agg: dict) -> str:
    min_samples = manifest.get("min_samples_for_conclusion", 10)
    complete = len(results) >= min_samples
    old_baseline = manifest.get("old_baseline")

    lines = ["# Benchmark 报告", ""]
    lines.append(f"- 样本数: {len(results)} (结论所需最少 {min_samples})")
    lines.append(f"- benchmark 状态: {'complete' if complete else 'INCOMPLETE'}")
    if not complete:
        lines.append('- **警告**: 样本不足，不得据此宣称「最好/最优」。')
    if not old_baseline:
        lines.append("- **警告**: 未提供旧流程基线，无法做新旧对比；以下仅为新流程指标。")
    lines.append("")

    lines.append("## 新流程聚合指标")
    if agg:
        for k, v in agg.items():
            lines.append(f"- {k}: {v}")
    lines.append("")

    lines.append("## 逐样本指标")
    lines.append("| 样本 | 类别 | 规则覆盖率 | 边界覆盖率 | 状态覆盖率 | 重复率 | 质量分 | 耗时(s) | 无来源断言 | 未解缺口 |")
    lines.append("|------|------|-----------|-----------|-----------|--------|--------|---------|-----------|----------|")
    for r in results:
        lines.append(
            f"| {r['sample_id']} | {r['category']} | {r['rule_coverage']:.1%} | "
            f"{r['field_boundary_coverage']:.1%} | {r['state_coverage']:.1%} | "
            f"{r['duplicate_rate']:.1%} | {r['quality_score']} | {r['time_total_s']} | "
            f"{r['sourceless_assertion_count']} | {r['unresolved_gaps']} |"
        )

    if old_baseline:
        lines.append("")
        lines.append("## 新旧对比（同口径）")
        lines.append("> 旧流程未胜出的指标必须保留。")
        # 对比逻辑：读取 old_baseline.json 同口径指标，逐项标注新流程是否胜出
        try:
            base = json.loads(Path(old_baseline).read_text(encoding="utf-8")) if Path(old_baseline).exists() else None
        except Exception:  # noqa: BLE001
            base = None
        if base:
            for k, new_v in agg.items():
                old_v = base.get(k)
                if old_v is None:
                    lines.append(f"- {k}: 新={new_v} 旧=未提供")
                else:
                    win = new_v >= old_v if k not in ("duplicate_rate", "time_total_s", "sourceless_assertion_count", "unresolved_gaps") else new_v <= old_v
                    lines.append(f"- {k}: 新={new_v} 旧={old_v} {'✓胜出' if win else '✗未胜出(保留)'}")
        else:
            lines.append("- 旧流程基线文件未找到，跳过对比。")

    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="tc_engine benchmark 评估")
    parser.add_argument("--manifest", default=str(Path(__file__).parent / "manifest.yaml"))
    parser.add_argument("--output", default=None, help="报告输出路径（默认 stdout）")
    args = parser.parse_args(argv)

    manifest_path = Path(args.manifest)
    if not manifest_path.exists():
        print(f"[错误] manifest 不存在: {manifest_path}", file=sys.stderr)
        return 2
    manifest = _load_manifest(manifest_path)
    samples = manifest.get("samples", [])
    benchmark_root = manifest_path.parent

    results = []
    for s in samples:
        try:
            results.append(evaluate_sample(s, benchmark_root))
        except Exception as e:  # noqa: BLE001
            print(f"[警告] 样本 {s['id']} 评估失败: {e}", file=sys.stderr)

    agg = aggregate(results)
    report = render_report(manifest, results, agg)
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"报告已写入 {args.output}")
    else:
        print(report)
    # 同时输出机器可读结果
    out_json = (Path(args.output).parent / "results.json") if args.output else (benchmark_root / "results.json")
    out_json.write_text(json.dumps({"results": results, "aggregate": agg}, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
