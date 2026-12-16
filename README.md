# AI Skills

<!-- badges:start -->
[![license](https://img.shields.io/github/license/caboose-ai/ai-skills)](https://github.com/caboose-ai/ai-skills/blob/main/LICENSE)
<!-- badges:end -->

Reusable Claude/Codex skills published from `caboose-ai/ai-skills`.

Each top-level directory is both a standalone skill bundle and a Claude Code plugin source. Skill-specific documentation lives inside the skill folder.

## Claude Code Marketplace

This repo hosts the `caboose-ai-skills` Claude Code plugin marketplace from `.claude-plugin/marketplace.json`.

Add the marketplace from GitHub:

```bash
claude plugin marketplace add caboose-ai/ai-skills
```

Then install individual plugins:

```bash
claude plugin install maximum-effort-statusline@caboose-ai-skills
claude plugin install homelab-architecture-auditor@caboose-ai-skills
claude plugin install repo-agent-guidance-generator@caboose-ai-skills
claude plugin install session-start-git-triage@caboose-ai-skills
claude plugin install code-pattern-analysis@caboose-ai-skills
claude plugin install pre-pr-review-loop@caboose-ai-skills
claude plugin install go-htmx-feature@caboose-ai-skills
claude plugin install phone-width-verify@caboose-ai-skills
claude plugin install k3s-local-release@caboose-ai-skills
claude plugin install op-secrets-flow@caboose-ai-skills
claude plugin install llm-lanes@caboose-ai-skills
claude plugin install homelab-health@caboose-ai-skills
```

Plugin skills are namespaced by plugin, so `repo-agent-guidance-generator` exposes `/repo-agent-guidance-generator:repo-agent-guidance-generator`.

## Available Skills

### Maximum Effort Status Line

Powerline-style status bar for Claude Code with dynamic segments and a rotating quips easter egg when effort is set to max.

![Maximum Effort Status Line](https://raw.githubusercontent.com/caboose-ai/ai-skills/main/maximum-effort-statusline/assets/statusline-preview.png)

```bash
claude plugin install maximum-effort-statusline@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@maximum-effort-statusline -g
```

See [maximum-effort-statusline/README.md](maximum-effort-statusline/README.md) for details.

### Homelab Architecture Auditor

Audits `caboose-ai.io` homelab architecture consistency across service manifests, Docker Compose, Authentik SSO providers, dashboard inclusion, smoke tests, docs, and automation guardrails.

```bash
claude plugin install homelab-architecture-auditor@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@homelab-architecture-auditor -g
```

See [homelab-architecture-auditor/README.md](homelab-architecture-auditor/README.md) for details.

### Repo Agent Guidance Generator

Crawls a repository read-only, coordinates focused specialist reviews, and synthesizes agentic coding guidance proposals such as `AGENTS.md`, nested guidance candidates, and compatibility pointer files.

```bash
claude plugin install repo-agent-guidance-generator@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@repo-agent-guidance-generator -g
```

See [repo-agent-guidance-generator/README.md](repo-agent-guidance-generator/README.md) for details.

### Code Pattern Analysis

Analyze code patterns and conventions in a repository, then produce actionable do/don't guidance for developers and AI agents. Dispatches parallel specialist agents for naming, structure, imports, error handling, API design, and state/data patterns.

```bash
claude plugin install code-pattern-analysis@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@code-pattern-analysis -g
```

See [code-pattern-analysis/README.md](code-pattern-analysis/README.md) for details.

### Session Start Git Triage

Inspect Git branch state, dirty work, untracked files, stashes, upstream state, and PR status at session start or resume, then identify the next safe action without taking ownership of unrelated changes.

```bash
claude plugin install session-start-git-triage@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@session-start-git-triage -g
```

See [session-start-git-triage/README.md](session-start-git-triage/README.md) for details.

### Pre PR Review Loop

Run local review before publishing, fix actionable findings, verify, open or update the PR, request Codex review, loop through automated feedback, and leave the human as final reviewer.

```bash
claude plugin install pre-pr-review-loop@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@pre-pr-review-loop -g
```

See [pre-pr-review-loop/README.md](pre-pr-review-loop/README.md) for details.

### Go + HTMX Feature

Build features in stdlib-only Go + HTMX apps that persist to a single JSON state file: schema version bump and migration, phone-safe handlers and templates, tests, and Go pre-push checks.

```bash
claude plugin install go-htmx-feature@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@go-htmx-feature -g
```

See [go-htmx-feature/README.md](go-htmx-feature/README.md) for details.

### Phone Width Verify

Run a web app locally and check a change in a real browser at phone width, in light and dark mode, with a horizontal-overflow check.

```bash
claude plugin install phone-width-verify@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@phone-width-verify -g
```

See [phone-width-verify/README.md](phone-width-verify/README.md) for details.

### k3s Local-Registry Release

Release single-binary apps to a single-node k3s cluster through a node-local registry: versioning, manifest bump, state backup, build, apply, verify, and rollback.

```bash
claude plugin install k3s-local-release@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@k3s-local-release -g
```

See [k3s-local-release/README.md](k3s-local-release/README.md) for details.

### 1Password Secrets Flow

Move secrets from 1Password into commands, Kubernetes Secrets and systemd timers through the `op` CLI, using `.env.op` reference files and `op run`, without the agent ever reading a value. Covers the mistakes that silently create empty secrets.

```bash
claude plugin install op-secrets-flow@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@op-secrets-flow -g
```

See [op-secrets-flow/README.md](op-secrets-flow/README.md) for details.

### LLM Lanes

Hand cheap chores (summarise, classify, extract to JSON) to a cheaper model than the one the agent runs on, on a machine with a 9Router gateway and LM Studio. Names three lanes (your own model, the local GPU model, hosted combos), says which work belongs on which, and ships a `lanes` helper that checks both services, sizes a prompt against the loaded context, and refuses credentials and unconfirmed hosted sends.

```bash
claude plugin install llm-lanes@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@llm-lanes -g
```

See [llm-lanes/README.md](llm-lanes/README.md) for details.

### Homelab Health

Read-only health check for the caboose-ai homelab through the caboose MCP. Reads dash, the systemd services, Prometheus, Loki, Paperclip and the org brain, sorts findings into Down, Needs attention and Info, and publishes one Claude artifact page with a one-line verdict first. Built for on-demand checks and a scheduled workday report.

```bash
claude plugin install homelab-health@caboose-ai-skills
```

Standalone skill install:

```bash
npx skills add caboose-ai/ai-skills@homelab-health -g
```

See [homelab-health/README.md](homelab-health/README.md) for details.

## Repository Layout

- `.claude-plugin/marketplace.json`: Claude Code plugin marketplace catalog.
- `maximum-effort-statusline/`: Claude Code status line skill.
- `homelab-architecture-auditor/`: read-only caboose-ai.io homelab architecture consistency auditor.
- `repo-agent-guidance-generator/`: read-only repository guidance generation skill.
- `code-pattern-analysis/`: read-only repository code pattern and convention analyzer.
- `session-start-git-triage/`: Git branch and dirty-work triage at session start or resume.
- `pre-pr-review-loop/`: local review, Codex review, and PR handoff workflow.
- `go-htmx-feature/`: feature workflow for stdlib Go + HTMX single-state-file apps.
- `phone-width-verify/`: local run and phone-width screenshot verification.
- `k3s-local-release/`: release workflow for k3s apps on a node-local registry.
- `op-secrets-flow/`: 1Password `op` CLI flow for secrets the agent never sees.
- `llm-lanes/`: lanes for cheaper models behind 9Router and LM Studio, with the `lanes` helper and its tests.
- `homelab-health/`: read-only homelab health check and report page through the caboose MCP.

Each skill folder has a `SKILL.md`, a `README.md` and a `.claude-plugin/plugin.json`. Some also have `scripts/`, `tests/`, `references/`, `agents/` or `assets/`.

## Adding a skill

1. Create `<name>/SKILL.md` with `name` and `description` front matter, plus a `README.md`.
2. Add `<name>/.claude-plugin/plugin.json`.
3. Add the plugin to `.claude-plugin/marketplace.json` and a section and layout line to this README.
4. Check it with `claude plugin marketplace add ./` and `claude plugin install <name>@caboose-ai-skills`. If you already added the GitHub marketplace, remove it first with `claude plugin marketplace remove caboose-ai-skills`, since the local one has the same name.

## License

MIT
