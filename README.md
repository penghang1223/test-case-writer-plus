# Test Case Generator

> AI-powered test case generator: transform PRDs, API specs, and technical designs into high-coverage, executable test suites.

---

## Why This Project Exists

This project demonstrates a **production-grade approach to AI-assisted QA**. Rather than manually writing test cases from requirements documents, this system:

- Parses PRDs from Word/PDF/Feishu into structured data
- Applies a pattern-matching engine (19 risk patterns, 8 API patterns, 7 business patterns, 10 error patterns)
- Generates test cases with mandatory quality gates (5 checks)
- Supports 5 output formats (XMind, Markdown, Excel, JSON, CSV)
- Maintains version history with diff reports

**Designed as a portfolio piece** — shows how to build an automated, pattern-driven test generation pipeline using AI agents.

---

## Architecture

```
PRD/Word/PDF/Images  ──►  Extractors  ──►  Structured Data  ──►  Pattern Engine  ──►  Test Cases
                           (docx.py,        (prd.json,           (46 patterns        (XMind/
                            feishu.py,       api-schema.yaml)     across 4 levels)     Markdown/
                            tech_design.py)                                                              Excel/JSON/CSV)
```

**15-Step Pipeline:**
```
Step 1: Knowledge Context  → Step 2: Data Extraction  → Step 3: Requirement Validation  → Step 4: Image Analysis Gate
     → Step 5: Input Classification  → Step 6: Tech Design Analysis  → Step 7: Pattern Routing  → Step 8: Risk Overlay  → Step 9: Expansion
     → Step 10: Deduplication  → Step 11: Priority Assignment  → Step 12: Coverage Validation  → Step 13: Output Formatting
     → Step 14: Knowledge Distillation  → Step 15: Auto Archive & Push
```

---

## Core Capabilities

| Capability | Description |
|---|---|
| **Smart Document Extraction** | Word/Feishu/PDF/images → Markdown/JSON |
| **AI Visual Analysis** | Auto-identify UI elements, flowcharts, tables from screenshots |
| **Pattern-Driven Generation** | 19 risk + 8 API + 7 business + 10 error patterns = 46 pattern rules |
| **Mandatory Quality Gates** | 5 automatic checks (priority/risk/parameter/assertion/image coverage) |
| **Multi-Format Output** | Markdown, XMind, Excel, JSON, CSV |
| **Version Isolation** | Auto-generate new versions on PRD changes with diff reports |
| **Deep Mode by Default** | No upper limit on test cases — full coverage of normal + abnormal + boundary + state transitions |

---

## Quick Start

### 1. Prepare Dependencies

```bash
pip install python-docx pyyaml pytesseract pillow requests pandas openpyxl pdfplumber
# Optional: pandoc (document conversion)
```

### 2. Place Your PRD

```bash
cp "your-prd.docx" input/prd/
```

### 3. Generate Test Cases

In Claude Code:
```
为 "input/prd/your-prd.docx" 生成测试用例
```

AI automatically completes:
1. Data extraction (Word → Markdown + JSON)
2. Image analysis (AI vision identifies UI elements, flow steps)
3. Case generation (15-step execution pipeline)
4. Quality validation (5 mandatory checks)
5. Multi-format output (default: XMind Markdown)

---

## Project Structure

```
test-case-generator/
├── input/                               # Raw documents (PRD, tech design, images) [git-ignored]
│   ├── prd/
│   ├── tech-design/
│   └── images/
├── requirements/                        # Requirement workspaces (AI-generated) [git-ignored]
├── knowledge/                           # Knowledge base (AI-maintained) [git-ignored]
├── raw-knowledge/                       # Raw knowledge (manually added) [git-ignored]
│   └── 99-common/
│       └── _kb-XX-*/
├── scripts/                             # Utility scripts
│   ├── extractors/
│   │   ├── docx.py                      # Word → Markdown/JSON/YAML
│   │   ├── feishu.py                    # Feishu doc → Markdown/JSON
│   │   ├── tech_design.py               # Tech design → API/SQL extraction
│   │   └── _image_gate.py               # Image analysis completeness check
│   └── output/
│       └── xmind.py                     # Generate .xmind mindmap files
│
└── test-case-writer-skill/              # Skill core
    ├── SKILL.md                         # AI execution entry point
    ├── QUICKSTART.md                    # Quick start guide
    ├── OPERATIONS.md                    # Operation guide
    ├── assets/
    │   ├── template.xmind               # Blank XMind template
    │   └── templates/                   # Test case templates
    │       ├── xmind-template.md        # XMind importable Markdown
    │       ├── multi-platform-scenarios.md
    │       ├── test-plan-template.md
    │       └── test-report-template.md
    └── references/                      # Reference documentation
        ├── system/                      # Execution engine, pattern registry
        ├── patterns/                    # Risk/API/Business/Error patterns
        ├── rules/                       # Generation/coverage/priority engines
        ├── schemas/                     # Input/output format specs
        ├── quality/                     # Quality checks, dedup, normalize
        ├── platforms/
        │   └── example/                 # Example: how to add platform rules
        ├── guides/                      # Image extraction guide
        └── [specialized-domains]/       # Performance, security, finance, etc.
```

---

## Work Modes

| Mode | Cases | Coverage | Use Case |
|------|-------|----------|----------|
| Quick | ≤ 30 | Core features + critical anomalies | Urgent release, smoke test |
| Standard | 30-80 | All features + main anomalies | Version iteration, regression |
| **Deep (default)** | No limit | Normal + abnormal + boundary + state transitions + platform diffs | Major release, new feature |

---

## Extending with Your Own Platform Rules

This system supports **platform-specific extensions**. To add rules for your own platform:

1. Create a directory under `test-case-writer-skill/references/platforms/<your-platform>/`
2. Add rule files (e.g., `platform-rules.md`, `business-scenarios.md`)
3. The pattern registry will auto-load them when keywords match

See `test-case-writer-skill/references/platforms/example/` for a worked example.

---

## Key Design Decisions

### Why Patterns Instead of Prompt Templates?

Prompt-based approaches are brittle and hard to maintain. A pattern registry:
- Makes each rule independently testable
- Allows conflict resolution (when patterns overlap)
- Supports composability (risk + API + business patterns combine)
- Is auditable — reviewers can see exactly which rules apply

### Why 5 Output Formats?

Different teams need different formats: test leads review Markdown, QA management uses Excel, CI/CD pipelines consume JSON, and data analysts prefer CSV.

### Why No Test Case Limit?

In deep mode, there's no upper limit. Better to generate 200 cases and delete irrelevant ones than to miss a critical edge case.

---

## Documentation

| Document | Description |
|---|---|
| [TUTORIAL.md](TUTORIAL.md) | Standard operating manual |
| [OPERATIONS.md](OPERATIONS.md) | Quick operation guide |
| [SKILL.md](test-case-writer-skill/SKILL.md) | AI execution entry point |
| [CLAUDE.md](CLAUDE.md) | AI development reference |
