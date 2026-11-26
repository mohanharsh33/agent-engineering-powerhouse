---
name: diff-and-security-auditor
description: Deterministically scan git diffs and changed files for hardcoded secrets, TODO/stub leftovers, unsafe shell patterns, and out-of-scope edits before release. Use after tests pass and before claiming completion. Do NOT use on clean repositories with no changes.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "08-audit"
---

# Diff and Security Auditor

Execute stage `08-audit` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/diff-and-security-auditor/scripts/audit_diff_guard.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `audit_diff_guard.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
