# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **test case generation skill** for Claude Code, specializing in cross-border e-commerce ERP testing. It provides structured methodologies and templates for generating high-quality test cases from API definitions, PRDs, and business requirements.

**Primary Language**: Chinese (测试用例生成)
**Target Domain**: Cross-border e-commerce ERP (UpSeller platform focus)
**Core Capabilities**: Multi-format output (Markdown, Excel, JSON, CSV, XMind)

## Quick Start

📖 **[查看操作指引 → OPERATIONS.md](OPERATIONS.md)**

快速命令示例：
```
为 "input/prd/订单功能PRD.docx" 生成测试用例
```

## Architecture

### Knowledge Structure

```
test-case-writer-plus/
├── SKILL.md                    # Main skill definition - START HERE
├── QUICKSTART.md               # 5-minute getting started guide
├── test-case-writer-pro/       # Skill directory
│   ├── SKILL.md                # Main skill definition
│   ├── QUICKSTART.md           # Quick start guide
│   ├── assets/                 # Test case templates
│   ├── references/             # Reference documentation
│   └── scripts/                # Future scripts
│   ├── base/                   # Testing fundamentals (methods, models)
│   ├── patterns/               # Test patterns and scenarios
│   ├── schemas/                # Output format specifications
│   ├── platforms/upseller/     # UpSeller ERP platform specifics
│   └── [other domains]/        # Security, performance, finance, etc.
```

### Two-Layer Architecture

1. **Generic Layer** (`test-case-writer-pro/references/base/`): Universal testing methodologies
   - `test-methods.md` - Equivalence class, boundary value, state transition, etc.
   - `business-models.md` - Order, inventory, payment domain models

2. **Platform Layer** (`test-case-writer-pro/references/platforms/`): Platform-specific rules
   - `upseller/platform-rules.md` - VIP tiers, procurement, tax compliance (NF-e/CFDI)
   - `upseller/business-scenarios.md` - Platform business flows

### Platform Auto-Detection

The skill automatically detects platform type from keywords:
- **UpSeller**: "UpSeller", "VIP套餐", "采购单", "NF-e", "CFDI"
- **Generic**: No specific platform identifiers

## Core Workflow (5 Steps)

When processing a test case generation request:

1. **Understand Input**: Parse API/PRD for parameters, constraints, state transitions
2. **Select Methods**: Choose testing methods based on input characteristics
3. **Generate Cases**: Apply templates to generate P0/P1/P2/P3 test cases
4. **Deduplicate & Prioritize**: Merge duplicates, ensure 20-60 cases per interface
5. **Format Output**: Generate in requested format (default: Markdown)

## Key Testing Methods

| Method | When to Use | Required Combo |
|--------|-------------|----------------|
| Equivalence Class + Boundary Value | Input parameters with ranges/constraints | Always paired |
| State Transition | Objects with state machines (orders, inventory) | + Error Guessing |
| Scenario Method | End-to-end user flows | Optional |
| Invariant Validation | Data consistency constraints | DDD modeling |
| Idempotency Testing | Distributed/retry scenarios | High priority |
| Concurrency Testing | Resource competition scenarios | Lock verification |

## Output Formats

Supported formats (user specifies, default is Markdown):
- **Markdown** - Documentation, version control
- **Excel** - Double-sheet structure for test management tools
- **JSON** - CI/CD automation integration
- **CSV** - Data analysis
- **XMind Markdown** - Mind map visualization

Format specifications: `test-case-writer-pro/references/schemas/output-schema.md`

## Invariant Checklist (Must-Generate)

For every business module, generate these test cases:

| Type | Template | Priority |
|------|----------|----------|
| Uniqueness | `{entity}-{condition} duplicate blocked` | P0 |
| State Legality | `{entity}-illegal {state} operation blocked` | P0 |
| Association Integrity | `{entity}-associated {object} missing handling` | P0 |
| Concurrency Safety | `concurrent {operation} on {entity} - data consistency` | P0 |
| Idempotency | `{operation} then repeat {operation} - idempotent` | P0 |
| Cross-tenant Isolation | `cross-account access to {entity} blocked` | P1 |

## Priority Definitions

- **P0**: Core functions, high-risk scenarios (30%+ of cases, must execute)
- **P1**: Important functions, boundary scenarios (should execute)
- **P2**: Secondary functions, exception scenarios (recommended)
- **P3**: Edge cases, optimization suggestions (optional)

## Data Flow Architecture

### Directory Structure

```
test-case-writer-plus/
├── input/                           # 原始数据层（用户手动存放）
│   ├── prd/                         # PRD文档
│   ├── tech-design/                 # 技术设计文档
│   └── images/                      # 相关图片
│
├── requirements/                    # 需求工作区（AI自动生成）
│   └── REQ-{编号}-{需求名称}/
│       ├── input/                   # 复制的原始文档
│       ├── extracted/               # 提取的结构化数据
│       │   ├── prd.md               # Word → Markdown
│       │   ├── prd.json             # 结构化数据
│       │   ├── api-schema.yaml      # API定义
│       │   └── images/              # 提取的图片
│       └── output/                  # 生成的测试用例
│           ├── test-cases/          # 始终指向最新版本
│           ├── images/              # 符号链接
│           ├── version-report.md    # 版本差异报告
│           └── versions/            # 版本历史
│
└── test-case-writer-pro/            # Skill目录
    ├── references/                  # 参考文档
    └── assets/                      # 模板资源
```

### Data Flow Workflow

```
用户拖放文件到 input/
         ↓
创建/识别 requirements/REQ-XXX-需求名称/
         ↓
Step 0: 数据提取
  - Word → Markdown (prd.md)
  - Word → JSON (prd.json)
  - 图片提取到 extracted/images/
         ↓
Step 1-5: 测试用例生成（SKILL.md 5步流程）
         ↓
Step 6: 覆盖验证（4项强制校验）
Step 7: 版本归档
         ↓
输出到 output/test-cases/（始终最新）
```

### Input Source Priority

When reading requirements, select input source in this order:

1. **`extracted/prd.json`** — Preferred (structured data)
2. **`extracted/prd.md`** — Secondary (full text with images)
3. **`input/prd/*.docx`** — Fallback (raw Word, needs extraction)

## Common File Operations

Since this is a documentation/knowledge base project:

- **No build process** - Pure Markdown documentation
- **No tests to run** - Knowledge base is consumed by Claude Code
- **Edit SKILL.md** when updating core workflows
- **Add templates** to `test-case-writer-pro/assets/templates/` for new scenario types
- **Add platform docs** to `test-case-writer-pro/references/platforms/{platform}/` for new platforms

### Working with Requirements

**Create new requirement:**
```bash
# User places file in input/
cp "PRD.docx" input/prd/

# Or create manually
mkdir -p "requirements/REQ-XXX-需求名称"/{input/{prd,tech-design},extracted,output/{test-cases,images}}
```

**Check requirement status:**
```bash
ls requirements/                          # List all requirements
ls requirements/REQ-001-*/extracted/      # Check extracted data
ls requirements/REQ-001-*/output/         # Check generated test cases
```

**View version history:**
```bash
cat requirements/REQ-XXX-*/output/version-report.md
ls requirements/REQ-XXX-*/output/versions/
```

## Version Control

### Version Detection

Compare input/ files with last version hash:
- Change detected → Trigger new version creation
- No change → Continue with existing version

### Version Naming

Format: `v{major}.{minor}_{YYYYMMDD}`

| Change Type | Version Bump | Example |
|-------------|--------------|---------|
| Major change | Major +1 | v1.0 → v2.0 |
| Feature enhancement | Minor +1 | v1.0 → v1.1 |

### Version Directory Structure

```
output/versions/v1.1_20240415/
├── test-cases/              # Archived test cases
├── extracted/               # Archived extracted data
└── version-meta.yaml        # Version metadata
```

### Version Report

`output/version-report.md` contains:
- Change summary (added/modified/removed)
- Test case impact analysis
- Statistics comparison between versions
- Recommended actions

### Workflow: PRD Update

```
1. User: "Regenerate test cases for updated PRD"
2. AI detects existing version v1.0
3. AI compares input/ with v1.0
4. AI creates v1.1_YYYYMMDD
5. AI regenerates test cases
6. AI generates version-report.md
7. output/test-cases/ points to latest
```

## Working with UpSeller Platform

When keywords indicate UpSeller context, reference these files:
- `test-case-writer-pro/references/platforms/upseller/platform-rules.md` - Business rules & invariants
- `test-case-writer-pro/references/platforms/upseller/business-scenarios.md` - Platform scenarios
- `test-case-writer-pro/references/platforms/upseller/vip-subscription.md` - VIP tier testing
- `test-case-writer-pro/references/platforms/upseller/procurement.md` - Purchase order testing
- `test-case-writer-pro/references/platforms/upseller/tax-compliance.md` - NF-e/CFDI tax testing
- `test-case-writer-pro/assets/templates/upseller-*.md` - Platform-specific test case templates

## Quality Checklist

After generating test cases, verify:
- [ ] Case ID format correct and unique (TC-{MODULE}-{NNN})
- [ ] P0 cases cover all invariants (uniqueness, state legality, concurrency)
- [ ] 20-60 cases per interface with ≥30% P0
- [ ] Steps are specific and executable
- [ ] Expected results are verifiable (HTTP codes, DB states, events)
- [ ] Format matches user request
