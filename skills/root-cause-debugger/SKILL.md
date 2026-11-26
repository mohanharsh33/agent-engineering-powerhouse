---
name: root-cause-debugger
description: Isolate a minimal reproducible failure, trace its causal root cause, and verify a single-hypothesis fix before editing production code. Use when diagnosing bugs, test failures, regressions, or runtime exceptions. Do NOT use for greenfield feature development.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "06-debug"
---

# Root Cause Debugger

Execute stage `06-debug` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/root-cause-debugger/scripts/isolate_repro_check.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `isolate_repro_check.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
