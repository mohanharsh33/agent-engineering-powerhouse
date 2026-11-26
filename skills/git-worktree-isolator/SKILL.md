---
name: git-worktree-isolator
description: Create and verify an isolated git worktree and feature branch before risky, multi-file, or parallel edits. Use when artifacts/01_frame.json sets needs_worktree to true or when isolating work from main. Do NOT use for trivial fast-path edits on an already clean feature branch.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "02-worktree"
---

# Git Worktree Isolator

Execute stage `02-worktree` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/git-worktree-isolator/scripts/worktree_check.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `worktree_check.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
