---
name: blueprint-architecture
description: Decompose a framed task into an acyclic, atomic execution plan with explicit file targets, verification commands, and rollback notes. Use after artifacts/01_frame.json is validated for full-pipeline work. Do NOT use before scoping or for 1-line fast-path edits.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "03-plan"
---

# Blueprint Architecture

Execute stage `03-plan` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/blueprint-architecture/scripts/check_plan_tasks.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `check_plan_tasks.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
