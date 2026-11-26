---
name: branch-and-pr-finisher
description: Verify clean git working tree, Conventional Commit formatting, and diff hygiene before merging or opening a pull request. Use after evidence-verified-release passes. Do NOT use on uncommitted work-in-progress branches.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "10-finish"
---

# Branch and PR Finisher

Execute stage `10-finish` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/branch-and-pr-finisher/scripts/check_git_cleanliness.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `check_git_cleanliness.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
