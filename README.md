# Claude Code Kit

Personal [Claude Code](https://docs.anthropic.com/en/docs/claude-code) setup used by petr@keboola.com. Use at your own risk.

A plugin marketplace with twelve skills, plus the permission ruleset and global instructions I actually work with daily.

## Install

Add the marketplace once:

```bash
/plugin marketplace add padak/claude-code-kit
```

Then install only the plugins you want:

```bash
/plugin install trip-master-plan@claude-code-kit
```

Each skill is its own plugin, so nothing arrives that you did not ask for. Browse and install interactively with `/plugin`, and update everything later with `/plugin marketplace update claude-code-kit`.

## Plugins

| Plugin | Trigger | What it does |
|--------|---------|--------------|
| `claude-agent-sdk` | `/claude-agent-sdk` | Reference for building apps with the Claude Agent SDK (TypeScript/Python): `query()`, `ClaudeSDKClient`, custom MCP tools, subagents, sessions, permissions, hooks, structured outputs, cost tracking, hosting |
| `e2b` | `/e2b` | Execute code in secure isolated E2B cloud sandboxes: lifecycle, code interpreters, running coding agents inside sandboxes, MCP gateway, storage mounting, metrics |
| `keboola-data-app` | `/keboola-data-app` | Streamlit data apps for the Keboola platform: Storage Files API, OIDC auth via proxy headers, multi-step wizard patterns |
| `polymarket` | `/polymarket` | Trading bots on Polymarket prediction markets: py-clob-client SDK, WebSocket streaming, order placement, whale tracking, arbitrage detection |
| `post-merge` | `/post-merge` | After merging a PR: sync main, remove the merged worktree and branch, watch CI/CD. Works from a plain checkout or from a `.claude/worktrees` session |
| `product-e2e` | `/product-e2e` | Hands-on E2E acceptance page as an Agnes Artifact for a feature with a `/product-proposal` PRD: header with PRD link and progress, what is tested and what not, environment preparation with copyable commands, test cards (do this, correct when, watch out, OK / Bug / Unclear / Skipped with notes), cleanup, results sent back as form responses Claude reads with the `agnes` CLI. Needs the `agnes` CLI |
| `product-proposal` | `/product-proposal` | Bilingual (CZ/EN) living PRD as an Agnes Artifact, one per feature for its whole life: status now, continue here, current behaviour, a slice table with generated timeline and log, acceptance and feedback, a decision register with meeting-brief cards and forms, the full product design, agentic retro, GPT Astra second opinion, linked to a Linear feature. Needs the `agnes` CLI and Agnes content and design systems |
| `remote-test` | `/remote-test` | Run a project's pytest suite (Agnes, kbagent, CRM API with a throwaway MySQL in rootless Docker) for a pushed branch or PR on a remote Linux box over SSH. The box clones from GitHub, pins the run to the CPU range the box admin gave your Linux user in `/etc/remote-test.conf`, and returns only the summary. Includes the steps to add a user to a box |
| `second-opinion` | `/second-opinion` | External review via the Codex, Antigravity (`agy`) or Claude Code CLIs — one-shot question, multi-round consultation, diff review, or multi-model consensus when a decision is worth the extra round trip |
| `ship-with-astra` | `/ship-with-astra` | Ship a change end to end with GPT Astra (Codex CLI) as reviewer: short design brief, Astra design consultation, sub-agent build with TDD, PR, Astra PR review, then auto-fix and auto-merge until MERGED |
| `swarm` | `/swarm` | Multi-agent implementation of a phased plan: a Tech Lead spawns Developer agents in isolated git worktrees per phase, reviews their PRs, handles retries and escalation |
| `trip-master-plan` | `/trip-master-plan` | End-to-end trip planner. Interviews you, date-verifies attractions and local events, then compiles a versioned HTML artifact: route alternatives, SVG maps built from Natural Earth geodata whose routes follow real roads, day cards with drive times, Wikimedia photos with license credits, a weather widget, and copy-to-clipboard research prompts. Ships a `trip-fact-checker` subagent that audits the result adversarially |

`trip-master-plan` is the only plugin with runtime dependencies: `python3` (stdlib only) and `curl`. On first use it downloads ~85 MB of Natural Earth GeoJSON into a `geo/` directory in your working folder; the geodata is not vendored here.

### Subagents

`trip-master-plan` ships `trip-fact-checker` — a read-only adversarial verifier (`Read`, `Grep`, `WebSearch`, `WebFetch`) spawned one instance per section, in parallel. It reports only problems, each with an exact quote, what is wrong, a drop-in correction and a source URL. Running it as a subagent rather than inline keeps a long audit out of the main session's context.

## Configuration

Plugins cannot install user-level configuration, so `.claude/settings.json`, `.claude/hooks/`, `CLAUDE.md` and `.claude/rules/` are copied by hand:

```bash
git clone https://github.com/padak/claude-code-kit.git
cd claude-code-kit
cp .claude/settings.json ~/.claude/settings.json
cp CLAUDE.md ~/.claude/CLAUDE.md
mkdir -p ~/.claude/rules && cp .claude/rules/*.md ~/.claude/rules/
mkdir -p ~/.claude/hooks && cp .claude/hooks/*.py ~/.claude/hooks/
```

Read them before overwriting yours — they are opinionated.

### Why this `settings.json`

Permissions are split by **how reversible an action is**, not by how dangerous it sounds:

- **allow** — things that cannot break anything: `git status`, `ls`, `grep`, reading files, running tests, `python`, build tools. Auto-approving these is where the time saving actually comes from; they are also the calls Claude makes most often.
- **ask** — things that destroy work or are hard to undo: `rm`, `git push --force`, `git reset --hard`, `git clean`, package installs, `docker`, `kubectl`, and edits to lockfiles and `package.json`. Not blocked, just deliberate.
- **deny** — reading or writing secrets: `.env` files, SSH keys, `.aws/credentials`, certificates, keystores, anything matching `*token*`, `*password*`, `*credentials*`. This is the rule set worth copying even if you take nothing else. It is not about trust; it removes an entire class of accident where a secret gets pulled into the transcript and from there into a commit, a bug report or a PR description.

`attribution` is empty, so Claude Code adds no AI lines to commits and PR descriptions.

Three hooks:

- **PreToolUse** refuses to run test suites on macOS (`.claude/hooks/block-local-tests.py`). A written rule did not stop parallel agents from overloading the laptop. Commands sent over `ssh` pass through, and `LOCAL_TESTS_APPROVED=1` in front of a command overrides the block. It catches accidents, not tests hidden inside another script. Leave it out if you want to run tests locally.
- **PostToolUse** runs `py_compile` on edited Python and `tsc --noEmit` on edited TypeScript. Catching a syntax error at the moment of the edit beats discovering it ten steps later, when the fix means unwinding everything in between.
- **Notification** fires a macOS notification when Claude needs you — worth it once tasks run long enough that you switch windows.

### Why this `CLAUDE.md`

`CLAUDE.md` is loaded into every session, so it holds only what applies everywhere and what Claude cannot find out by itself: decisions, preferences and corrections that had to be repeated in more than one project. General advice that current models follow anyway was removed. Language-specific rules live in `.claude/rules/` with a `paths:` front matter, so the Python rules load only when Claude touches a `.py` file and cost nothing otherwise. Private or company-specific rules belong in your own `~/.claude/rules/*.md`, not in this repo.

What the global file does:

- **Sets the audience.** I am a product manager. Claude reports outcomes and user impact, and writes only what I have to read: a result, a decision, something to try, or a blocker.
- **Draws the line between deciding and asking.** Reversible work and routine PR work go ahead without approval. Destructive steps, unplanned spending, messages to people and direct production changes do not.
- **Keeps the scope.** The whole request, the smallest change that solves it, and no invented process.
- **Builds in parallel across two vendors.** Independent parts run at the same time under a contract agreed up front. Claude and GPT Astra both build, and each reviews the other's work.
- **Keeps tests off the laptop.** Parallel agents running test suites made the machine unusable, so tests run on a remote box or in CI.
- **Owns a PR until it is merged.** Hostile self-review and one independent review before opening, every thread answered, no handing the merge back.
- **Nothing fake.** No stubs or sample data where the real thing is expected, and a missing required setting fails at startup instead of falling back to an invented default.
- **Czech in conversation, English in files.** The repository stays readable to everyone else.
- **Clean, safe commits.** No AI attribution, including in squash messages, and no secrets in tracked files.

A rule that must hold every time belongs in a hook, a deny rule or a setting. `CLAUDE.md` is guidance, not enforcement.

`.claude/rules/python.md` adds the Python conventions: `uv` for environments and dependencies, `httpx`, `pathlib`, `pytest`, `python-dotenv`, specific exceptions.

### `.zshrc`

```bash
alias cc="claude --allow-dangerously-skip-permissions --chrome"
```

I run Claude as `cc` in full YOLO mode — all permissions bypassed, Chrome MCP included. That is how I work daily; if you want the guardrails above, use `claude` directly. Also included: auto-activation of `.venv` if present, and a `gtimeout` alias for macOS.

## Customization

- **Personal overrides** go in `~/.claude/settings.local.json`, which git ignores
- **Language** — set `"language": "Czech"` (or yours) in `settings.local.json`
- **Add a skill to a plugin** — create a directory with a `SKILL.md` under `plugins/<plugin>/skills/`
- **Add a subagent** — drop a Markdown file with `name` / `description` / `tools` front matter into `plugins/<plugin>/agents/`
- **Add a new plugin** — create `plugins/<name>/.claude-plugin/plugin.json` and list it in `.claude-plugin/marketplace.json`
- **Develop against a local checkout** — `/plugin marketplace add ./claude-code-kit` points at your working copy instead of GitHub

## License

MIT
