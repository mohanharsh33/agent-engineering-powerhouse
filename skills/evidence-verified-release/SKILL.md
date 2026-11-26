---
name: evidence-verified-release
description: Block completion or release claims unless fresh, passing command outputs and exit codes are recorded in artifacts/09_release.json after the final edit. Use right before declaring a task done or opening a pull request. Do NOT use mid-implementation before tests and security audits finish.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "09-release"
---

# Evidence Verified Release

Execute stage `09-release` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/evidence-verified-release/scripts/verify_release_evidence.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `verify_release_evidence.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
