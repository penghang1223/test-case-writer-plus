# Contributing to Test Case Generator

## Adding New Patterns

1. Add your pattern definition to `references/patterns/`
2. Register it in `references/system/pattern-registry.md`
3. Add tests or examples demonstrating the pattern

## Adding Platform Rules

1. Create `references/platforms/<your-platform>/`
2. Add rule files (e.g., `platform-rules.md`)
3. Update the registry if needed

## Adding Templates

1. Place your template in `assets/templates/`
2. Update the template index in `SKILL.md`

## Code Style

- Python scripts follow PEP 8
- Markdown files use Chinese for test case content
- File names use kebab-case
