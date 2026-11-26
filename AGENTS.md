# AGENTS.md

Operating contract for human contributors and AI coding agents (Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Gemini CLI) working in this repository.

## Core Rules

- Follow the open `agentskills.io` specification for every skill under `skills/<skill-name>/`.
- Use ONLY the 6 portable frontmatter keys (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`).
- Include optional `agents/openai.yaml` when Codex display metadata or implicit-invocation rules are needed.
- Keep every `SKILL.md` strictly under 500 lines; place deep rubrics in `references/` and schemas in `assets/`.
- Move math, validation, parsing, and formatting into deterministic Python 3.12+ scripts under `scripts/`.
- Write cross-platform code (`pathlib.Path`, UTF-8 I/O) that executes identically on Windows 11, macOS, and Linux.
- Never commit API keys, secrets, or copyleft third-party prompt text.

## Required Checks Before Every Commit

```bash
python scripts/validate_skills.py
python -m compileall -q skills scripts
```

## Commit Style

Use Conventional Commits:
- `feat(skills): add <skill-name> with schema and validator`
- `fix(scripts): handle missing input artifact cleanly`
- `docs(readme): update skill catalog index`
