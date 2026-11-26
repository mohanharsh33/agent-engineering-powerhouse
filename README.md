# Agent Engineering Powerhouse

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Spec: agentskills.io](https://img.shields.io/badge/Spec-agentskills.io-green.svg)](https://agentskills.io)
[![CI: Validate Skills](https://github.com/mohanharsh33/agent-engineering-powerhouse/actions/workflows/validate.yml/badge.svg)](./.github/workflows/validate.yml)

A clean-room, 12-skill software engineering workflow built on the open `agentskills.io` standard, pairing disciplined multi-stage development with deterministic Python 3.12+ validation gates.

## Quickstart & Validation

```bash
git clone https://github.com/mohanharsh33/agent-engineering-powerhouse.git
cd agent-engineering-powerhouse
python scripts/validate_skills.py
python -m compileall -q skills scripts
```

## Cross-Agent Installation

| AI Agent / Client | Project-Level Skill Path | User-Global Skill Path | How to Invoke |
| :--- | :--- | :--- | :--- |
| **Gemini Skills** | Upload `.zip` or `SKILL.md` via Customize -> Skills | Active across all chats | Type `/` or `@skill-name` (or auto-trigger) |
| **Claude Code** | `.claude/skills/<skill-name>/` | `~/.claude/skills/<skill-name>/` | Type `/skill-name` (or auto-trigger) |
| **Claude.ai** | Upload `.zip` via Customize -> Skills | Account library | Auto-trigger or mention skill |
| **OpenAI Codex** | `.agents/skills/<skill-name>/` | `~/.agents/skills/<skill-name>/` | Type `$skill-name` or `/skills` (or auto-trigger) |
| **Cursor** | `.cursor/skills/<skill-name>/` or `.agents/skills/` | `~/.cursor/skills/` | Auto-trigger or mention skill |
| **GitHub Copilot / VS Code** | `.github/skills/<skill-name>/` | User profile skills | Auto-trigger in agent mode |
| **Gemini CLI** | `.gemini/skills/<skill-name>/` | `~/.gemini/skills/<skill-name>/` | Auto-trigger or explicit invoke |

See [`CATALOG.md`](./CATALOG.md) for the full 12-skill index and [`RELEASE.md`](./RELEASE.md) for v1.0.0 release notes.

## License

Released under the [MIT License](./LICENSE).

---

Maintained by **[Harsh Mohan (@mohanharsh33)](https://github.com/mohanharsh33)**
