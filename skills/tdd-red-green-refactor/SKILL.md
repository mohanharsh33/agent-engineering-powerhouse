---
name: tdd-red-green-refactor
description: Enforce strict Red-Green-Refactor test-driven development by recording a failing test first, writing minimal passing code, and refactoring without breaking assertions. Use when implementing any planned feature or behavioral change from artifacts/03_plan.json. Do NOT use for documentation-only edits or non-behavioral formatting.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "05-tdd"
---

# TDD Red-Green-Refactor

Execute stage `05-tdd` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/tdd-red-green-refactor/scripts/verify_tdd_sequence.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `verify_tdd_sequence.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
