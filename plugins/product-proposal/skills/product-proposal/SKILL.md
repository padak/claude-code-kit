---
name: product-proposal
description: Use when Petr says "udělej mi produktový artefakt", "product proposal", "produktový návrh", "PRD", asks to propose, argue and document a product change for Agnes before it is built, or asks to update, reconcile or hand over an existing PRD during the build, acceptance or later ("aktualizuj PRD", "stav do PRD", "převzetí", "retro"). One Agnes Artifact per feature on agnes.keboola.dev, the single entry point for its whole life: a short bilingual (CZ/EN) top layer Petr reads in five minutes (summary, status, decision cards with forms, plan) over an English reference layer for agents (problem, goals, options, proposal, second opinion, sources), member #1 of the feature's Agnes Space with Deník and Retro Pages, linked to a Linear TEAG feature.
---

# Product proposal artifact

Petr reviews a feature as an Agnes Artifact before anything is built; the same artifact carries it through build, acceptance and later changes, so anyone arriving cold finds where it stands, what waits for whom and what was decided. The feature lives in an Agnes **Space**: the PRD is member #1, its Pages hold the history (Deník, Retro), E2E and design satellites are further members. Report to Petr in Czech. Files on disk are English; the artifact's top layer and the Czech titles in `slices.json` are Czech + English.

Fixed references (agnes.keboola.dev, CLI `agnes`):

| What | Value |
|---|---|
| Content system | `ef74c6ed49c241f490b6fb95ad65f84e@6` (Product proposal 3.0; private Store item). Variant `building` once the first PR is open |
| Design system | `ds_C-_CIyerl8dQ1ZzkXFE9zwrn@2` (slug `product-proposal`) |
| Skeletons | `assets/template.md` and `assets/template.html`; once building also `assets/building-sections.md` and `.html` |
| Space | switches `artifact_knowledge_spaces` + `artifact_space_reader`; groups: PRD at position 0, "Návrh" (designs, polls), "Převzetí" (E2E), "Podklady" (research, data, notes) |
| PRD Pages | "Deník" (Log) and "Retro": `agnes artifact page reserve-ids ID --count 2`, `agnes artifact page create ID --title "Deník" --markdown diary.md --page-id ap_...`; append via `page outline` / `page section` / `page section-update ID PAGE SECTION --markdown s.md --expected-sha256 H --base-version N` |
| Write budget | Page revisions and Home Page versions share 200 publishes per day per artifact: batch diary entries |
| Plan and progress | `assets/progress.py` `refresh`, `render`, `extract` |
| Design system rebuild | `python3 assets/build_design_system.py` (keeps bundle and template CSS in sync) |
| Linear | team TEAG, `https://linear.app/keboola/issue/TEAG-<n>` |

Read `agnes content-system show ef74c6ed49c241f490b6fb95ad65f84e@6` before writing (section order, presence rules, voice, banned phrases) and `assets/template.html` before building a page.

## The document

Two layers, one order for every stage: 11 sections before the build, 14 once building.

**Top layer** (for Petr; bilingual `<!-- lang:cs -->` / `<!-- lang:en -->` blocks, Czech first, short):

- **Summary** (`summary`). What, for whom, why, in 3-6 bullets. From v2 the first bullet is "Nové ve vN / New in vN: ..." (there is no separate What changed section). At most 150 words per language.
- **Status now** (`status`). Focus or stage line; waiting for you; waiting for others; next check as `<span data-next-check="<UTC ISO>">` (the page flags "update overdue" once past); a links row (Space, Deník and Retro Pages, Linear, PRs, satellites, user docs). Before the build one line "Stage: proposal, nothing built". Building: the four-states table (merged, deployed where, enabled which switches where, accepted by whom), each with how it was verified, plus last work and last reconciled times. At most 150 words per language, tables excluded.
- Building only, right after Status: **Continue here** (`handoff`, English only: active slice, branch, PR state as gh reports it, last verified result, next action, blockers, where the work lives, responsible), **What it does today** (`howto`, bilingual steps and limits), **Acceptance and feedback** (`acceptance`, bilingual verdict, English tables: what was verified, feedback register, known issues).
- **Decisions** (`decisions`). Open cards first, in full, bilingual, each with the page form. Then `### Register` (English table: ID, question, decision, when, who, state, source; every decision, also small ones). Then decided and superseded cards, collapsed.
- **Plan** (`plan`). Bilingual phase table (phase, when, done when) and the switch line; the generated `<!-- gen:slices -->` table; English only: dependencies, rollback, risks, before production, given/when/then acceptance examples.

**Reference layer** (for agents and readers who want depth; English only, no language blocks, so the same text shows in both language views; on the page one collapsed group "Podklady · Background" that a TOC link opens):

- **Problem and today** (`problem`): who, cost in numbers, one real example with its source, how it works today for users, a code map with file:line. Once building, the baseline with its commit and date.
- **Goals and measures** (`goals`): goals, non-goals, 3-6 named principles, a metrics table (baseline, target, date, measured or "not measured"), guardrails.
- **Options** (`options`): competitors with sources, the independent designers' comparison (adopted / rejected / deferred, with reason), an alternatives table including doing nothing, why this one.
- **Proposal** (`proposal`): user journey, behaviour, limits, errors, security; architecture impact with the C4 note and the surfaces matrix (Tests, Docs, Frontend, API, CLI, MCP, external services).
- **Second opinion** (`second-opinion`): each Astra round, each finding changed (where) or rebutted (why).
- **Terms and sources** (`reference`): glossary matching `GLOSSARY.md`, numbered sources actually read.
- **Appendix** (`appendix`, optional): technical detail, a short retro summary with a link to the Retro Page, the collapsed `<!-- gen:log -->` and `<!-- gen:data -->` regions.

Rules that hold across sections:

- **Write the top layer last** and keep it short: it points to the reference layer, never repeats it. The checker counts Summary and Status words per language.
- **One slice table** in `slices.json` is the single source of plan and progress: permanent IDs (W01...), aliases, phase, Czech and English title, PR, state, delivery, note. `progress.py render` writes the slice table, the page timeline (`gen:timeline`), the log and the data region; never edit them by hand. A slice without a PR keeps its state (planned, not started, postponed, dropped); later ideas are "not started" with the note "not committed".
- **One decision register.** Decided cards and baselines are frozen records: collapsed, only annotated. A later decision that changes an earlier one is a new row, and every current statement of the old behaviour is updated in the same version.
- **Decision cards are meeting briefs**, titled as a plain question: what it is about (today, what changes, why now; no file paths), what it looks like (one example carried through every option), an options table (Pros, Cons, Change later, Who does this, with sources), the recommendation with the one reason that decides it, and the form. Petr decides from the card alone.
- **The Space.** One per feature, created with the first publish, with a Czech homepage artifact (what it is, one line per state, waiting for whom, links). Membership shares nothing: share each member before adding it. Refresh the homepage when the stage, states or members change.
- **Satellites** only for their own audience or interaction (a poll, the E2E plan, a design variant): separate artifacts, because form responses work only on a Home Page. Add each to its Space group, link both ways (`agnes artifact link add`) and from Status, record its outcome here; never the only copy of a decision.
- **Deník and Retro are Pages**, so diary writes create Page revisions, not PRD versions. Deník: newest first, times with timezone, one `##` section per month, failures linked to fixes, repeats counted. Retro: what worked, what did not (stalls, review loops, usage limits, manual rescues), each backed by the Deník, then changes to skills, hooks, checks or templates with state and link. The PRD keeps only the appendix summary and `gen:log`.

### Migrating a v5 PRD

A PRD written against content system `@5` (18-23 sections) moves to `@6` in its next version. Map the markers: `changes` → the "New in vN" bullet of `summary`; `current-state` → `problem`; `principles`, `metrics` → `goals`; `research`, `alternatives` → `options`; `architecture` → `proposal`; `glossary`, `sources` → `reference`; `log`, `retro` → the Deník and Retro Pages, with `gen:log`, `gen:data` and a short retro summary in `appendix`. Reference sections keep only their English text. Open cards move above the register. Then cut Summary and Status to 150 words per language, render, check and publish with `--content-system ef74c6ed49c241f490b6fb95ad65f84e@6`.

## Modes

### Propose (new feature)

1. **Frame and Linear.** Restate the ask in one sentence and name the decision Petr has to make. Find the TEAG feature (`list_issues`, team TEAG); if several match ask which; if none, ask whether to create it, then `save_issue` with a short description.
2. **Evidence** (parallel sub-agents, facts with sources): current state (user flow, code map file:line, docs, switches; Explore agent on fresh `origin/main`); architecture (`docs/c4/MODEL.md`, surfaces matrix, sync-map rows); 3-5 competitors via Perplexity (`perplexity_ask`; `perplexity_reason` for comparisons), each with source and date; screenshots via Claude in Chrome as data: URIs with SVG callouts; concepts via Nano Banana only with the "Concept" badge.
3. **Independent designers** before our own proposal, on a goal-only brief (`designer-brief.md`: problem, real cases, goals, constraints such as on-prem parity, rollout switch, Postgres app-state, single process; "one idea the owner has not thought of"; no solution of ours). Run Fable (`Agent`, `model: fable`) and GPT Astra in parallel (`codex exec -m gpt-6.3-astra -c model_reasoning_effort="medium" -s read-only --skip-git-repo-check -o "$S/astra-design.md" "$(cat "$S/designer-brief.md")" < /dev/null` from the Agnes repo root at fresh `origin/main`). Build the proposal from their comparison and record it in Options.
4. **Write the reference layer** (problem, goals, options, proposal) from the evidence, then **Decisions** (one card per open choice), then **Plan**: phases at AI-agent build speed (days; a core phase is about 3 days), none waiting for decisions, owner Petr unless he names someone, rollout switch (`purpose="rollout"`, default off unless Petr decides otherwise), planned slices in `slices.json`.
5. **Write the top layer last:** Summary, Status now ("Stage: proposal, nothing built", decisions needed by when, next check).
6. **Second opinion, build, publish, Space** (shared steps). The first publish also creates the Space, the homepage and the Deník and Retro Pages; the first Deník entry is the proposal itself.

### Update (during the build and after)

Run at the start and end of every work session, after every merge, decision, incident or re-plan, and on request. Events go to the Deník; the PRD gets a new version only when the status, a decision, the plan or the design changes.

1. Read the head (`agnes artifact read <id> --source --raw --all`), its comments and the Deník entries since the last PRD version (`page outline`, `page section`); never update from memory.
2. Recover the inputs if needed: `python3 assets/progress.py extract draft.md --out .`; add Deník events newer than that version to `events.json`.
3. **Reconcile with sources:** `progress.py refresh slices.json`; the release on main (`gh run list --workflow release.yml --branch main`); switches per instance (`agnes admin config export`, switch lines only, delete the file); deploy and test state; metrics; owed reviews. Only now move "last reconciled".
4. **Write the events to the Deník:** new entries on top of the month's section via `page section-update` with its sha256 and base version (a new month: `page update`); a stale hash means someone wrote in between, so re-read, merge, retry. One publish per session. Mirror them in `events.json` (`id`, `resolved_by`, `count`).
5. **Stop here unless the PRD changes.** Otherwise: when the first PR opens, switch to the building variant (insert the building sections, replace Status with its building form); update Status, Continue here, What it does today, the register and everything a new decision invalidates, Acceptance, and the "New in vN" bullet.
6. `progress.py render slices.json --page page.html --md draft.md --artifact <id> --events events.json`, then check and publish; refresh the Space homepage if the stage, states or members changed. After a phase, write the Retro Page and its summary in the appendix.

### Accept (handover to Petr)

1. Create the E2E plan with `/product-e2e` (content system `agnes/e2e-test-plan@1`, exit criteria fixed before the run); add it to the Space group "Převzetí", link it both ways and in the Status links row.
2. After each run: the summary to the Deník; the verified table, feedback register, known issues and verdict (who, when, which deployment, which reservations) to Acceptance as a new PRD version; the accepted state to Status and the Space homepage.
3. Write the retro of the whole build to the Retro Page and its lessons to the appendix.

## Shared steps

### Second opinion (before every publish that changes the design or a decision, and on every larger update)
Use the `second-opinion` skill: GPT Astra (`gpt-6.3-astra`, effort medium) on the draft from the Agnes repo root at fresh `origin/main`, so it checks claims against the code. Ask for contradictions between layers, stale or unsupported top-layer statements, information lost in collapsed records, and retro claims without evidence. Address or rebut every finding in Second opinion.

### Build
- Markdown from `assets/template.md` (+ `building-sections.md` once building): one marker per section; language blocks only in the top layer; tables of record (slices, register, verified, feedback) are English, outside the blocks.
- HTML from `assets/template.html` (+ `building-sections.html`): replace all sample content, keep the components, scripts and the "Podklady · Background" group; reference sections carry no `lang` spans; inline SVG diagrams; no external hosts or storage APIs.
- Version label `vN` (head + 1) in the draft's metadata line and the page header.
- `python3 assets/check_proposal.py draft.md --page page.html --version vN` until both languages and the local checks report 0 findings (Summary and Status length, version label, PR links, generated regions, next check in the future, every card in the register).
- Self-review against the content system checklist.

### Publish
- New: `agnes artifact create --html page.html --markdown-source draft.md --title "<title>" --visibility instance --audience everyone --design-system ds_C-_CIyerl8dQ1ZzkXFE9zwrn@2 --content-system ef74c6ed49c241f490b6fb95ad65f84e@6 --summary "<1-2 sentences>" --keywords teag-<n>,<topic words>`.
- Update: `agnes artifact update <id> --base-version <head> --require-head --html ... --markdown-source ... --content-system ef74c6ed49c241f490b6fb95ad65f84e@6 --note "<what changed>" --summary ... --keywords ...` (the content system flag every time: an update without it keeps the previous version's binding). Never drop `--require-head`; on `409 base_not_head` read the new head, merge, rebuild, retry.
- **Space and Pages** (first publish, or once for an older PRD): check the two Space switches in `agnes admin config export` (delete the file; if off, publish the PRD alone and tell Petr). Reserve the Page ids first so everything links in one pass. Create the homepage (`agnes artifact create --markdown space-home.md --title "<feature> · Prostor" --visibility instance --audience everyone ...`), `agnes artifact space enable <space>`, `space add <space> <prd> --position 0`, satellites with `--group-label` (several at once: `space curation --json`, `space curate --file`); create the "Deník" and "Retro" Pages; check with `space map <space>`.
- `agnes artifact settings <id> --form-responses`. Keywords: `teag-<n>` plus 2-5 topic words; Petr's private label via `agnes artifact tag <id> --add <topic>`.
- Link back: Space and PRD URLs on the Linear issue (`save_issue` with `links`); satellites with `agnes artifact link add` both ways.
- Open the page in Claude in Chrome: no CSP errors, language toggle, TOC opens the Background group, timeline, forms, overdue badge, dark mode, phone width; then the Space and Pages.

### Report to Petr
In Czech, outcome first: Space and PRD links, version, where the feature stands, what waits for him, what the designers proposed and what was adopted, what Astra changed, what is unverified. Re-read every PR or CI state you mention right before answering.

## Rules
- Facts before claims: verify numbers, paths and states at the source and report them literally (OPEN, MERGED) with the time read; label anything unverified; missing history is "not recorded".
- One feature, one PRD artifact, one Space: a revision or status change is a new PRD version, an event is a Deník entry, never a new artifact.
- Never publish secrets, customer-specific data or anything with visibility `public`. Config exports may hold secrets: read only the lines you need and delete the file.
- Do not edit `assets/` during a normal run; template, script or system changes are a separate, explicit change (republish the content or design system version and update the table above).
