---
name: artifact-contract-checker
description: Validate the stage-to-stage JSON artifact chain under artifacts/ to confirm required upstream files exist, parse cleanly, and follow pipeline order. Use before release or when resuming an interrupted multi-stage workflow. Do NOT use for single-file fast-path edits that skip artifacts.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "meta-chain"
---

# Artifact Contract Checker

Execute stage `meta-chain` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/artifact-contract-checker/scripts/verify_artifact_chain.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `verify_artifact_chain.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
