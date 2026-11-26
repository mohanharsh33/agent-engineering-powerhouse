---
name: parallel-task-dispatcher
description: Partition independent plan tasks into concurrent worker waves with strictly disjoint file ownership so parallel agents never overwrite each other. Use when artifacts/03_plan.json has 2+ independent tasks ready to execute in parallel. Do NOT use for sequential single-threaded edits.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "04-dispatch"
---

# Parallel Task Dispatcher

Execute stage `04-dispatch` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/parallel-task-dispatcher/scripts/check_file_locks.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `check_file_locks.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
