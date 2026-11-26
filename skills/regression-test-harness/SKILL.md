---
name: regression-test-harness
description: Verify boundary, error-path, and regression test coverage using real test runner output rather than mock-only assertions. Use after tdd-red-green-refactor or root-cause-debugger completes. Do NOT use before implementation exists.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "07-regression"
---

# Regression Test Harness

Execute stage `07-regression` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/regression-test-harness/scripts/verify_test_suite.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `verify_test_suite.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
