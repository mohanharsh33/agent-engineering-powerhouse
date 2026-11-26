# Release v1.0.0 — Agent Engineering Powerhouse

**Release Date:** 2026-11-26  
**License:** MIT  
**Maintainer:** [Harsh Mohan (@mohanharsh33)](https://github.com/mohanharsh33)

## Highlights

- **12 Clean-Room Agent Skills** organized across 3 modular packs (`core-engineering-workflow`, `execution-and-isolation`, `quality-and-release`).
- **Deterministic Python 3.12+ Gates** in every single skill (`pathlib.Path`, UTF-8, `argparse --help`, exit code `0`/`1`) so agents cannot skip tests, leave stubs/secrets, or claim unverified completion.
- **Fast-Path vs. Full-Pipeline Routing** in `scope-and-frame` to avoid heavy upfront ceremony on trivial single-file fixes.
- **Cross-Agent Portability** built strictly on the 6 official `agentskills.io` frontmatter keys plus `agents/openai.yaml` metadata for Gemini Skills, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, and Gemini CLI.
- **Automated CI Validation** via `.github/workflows/validate.yml` and zero-dependency `scripts/validate_skills.py`.

## Included Skill Packs

1. **Core Engineering Workflow (5 skills):** `scope-and-frame`, `blueprint-architecture`, `tdd-red-green-refactor`, `root-cause-debugger`, `artifact-contract-checker`
2. **Execution and Isolation (3 skills):** `git-worktree-isolator`, `parallel-task-dispatcher`, `branch-and-pr-finisher`
3. **Quality and Release (4 skills):** `regression-test-harness`, `diff-and-security-auditor`, `evidence-verified-release`, `skill-schema-auditor`

## Verification

```bash
python scripts/validate_skills.py
python -m compileall -q skills scripts
```

## Quick Install

Unzip `agent-engineering-powerhouse.zip`, initialize git if creating a new repo, and copy any desired folder from `skills/<skill-name>/` into your AI agent's skills directory (`.agents/skills/`, `.claude/skills/`, `.cursor/skills/`, `.gemini/skills/`, or upload to Gemini Skills).
