---
name: skill-schema-auditor
description: Audit every skill folder in a repository for portable agentskills.io frontmatter keys, description length budgets, openai.yaml presence, and runnable --help Python scripts. Use when adding or modifying skills in skills/ before pushing. Do NOT use for non-skill application source code.
license: MIT
compatibility: Portable across Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI. Requires Python 3.12+.
metadata:
  author: mohanharsh33
  version: "1.0.0"
  stage: "meta-spec"
---

# Skill Schema Auditor

Execute stage `meta-spec` deterministically and validate outputs before advancing.

## Workflow

1. Gather required upstream artifacts and repository context.
2. Produce the stage output artifact.
3. Run the deterministic validator:

```bash
python skills/skill-schema-auditor/scripts/audit_skill_frontmatter.py --help
```

4. Resolve all non-zero validation errors before moving to the next stage.

## Fail-Closed Rule

Do not proceed to downstream stages if `audit_skill_frontmatter.py` returns a non-zero exit code.

## Gotchas

- Keep all paths relative and UTF-8 encoded for Windows 11, macOS, and Linux portability.
- Never bypass deterministic validation checks with manual overrides.
