# [UKÁZKA] Návrh: Uložené filtry v reportech · [SAMPLE] Proposal: Saved report filters

<!-- Two layers. Top layer (summary, status, building sections, decisions, plan): bilingual, short, for the owner. Reference layer (problem to appendix): English only, no language blocks, collapsed on the page. -->

<!-- lang:cs -->

Linear: [TEAG-123](https://linear.app/keboola/issue/TEAG-123) · Stav: Návrh ke kontrole · v1 · Autor: Jan Ukázka · Rozhoduje: Petr Šimeček · Aktualizováno: 2026-10-23 · Data k: 2026-10-20

Analytici si v reportu uloží sadu filtrů a znovu ji použijí jedním kliknutím. Týká se 120 aktivních analytiků. Potřebujeme rozhodnout D1 a D2 do 6. 11. 2026.

<!-- lang:en -->

Linear: [TEAG-123](https://linear.app/keboola/issue/TEAG-123) · Status: Proposal in review · v1 · Owner: Jan Ukázka · Decides: Petr Šimeček · Updated: 2026-10-23 · Evidence as of: 2026-10-20

Analysts save a set of report filters and reapply it with one click. It affects 120 active analysts. We need decisions D1 and D2 by 6 Nov 2026.

<!-- /lang -->

<!-- cs:summary -->
## Shrnutí · Summary

<!-- 3-6 bullets, max 150 words per language. From v2 the first bullet is "Nové ve vN / New in vN: what changed and why". Link decisions, never repeat them. -->

<!-- lang:cs -->

- Tlačítko *Uložit filtry* uloží aktuální filtry reportu pod jménem; výchozí sadu lze připnout.
- Fáze 1 jen osobní sady, fáze 2 sdílení se skupinou ([D1](#d1)).
- Za přepínačem `saved_report_filters`, výchozí stav vypnuto.
- Ušetří analytikům asi 25 hodin týdně (odvozeno, viz Problém).

<!-- lang:en -->

- A *Save filters* button saves the report's current filters under a name; one set can be pinned as the default.
- Phase 1 is personal sets only, phase 2 adds sharing with a group ([D1](#d1)).
- Behind the `saved_report_filters` switch, off by default.
- Saves analysts about 25 hours a week (inferred, see Problem).

<!-- /lang -->

<!-- cs:status -->
## Stav teď · Status now

<!-- Max 150 words per language, tables excluded. Before the build one stage line; once building, the four-states table (see building-sections.md). -->

<!-- lang:cs -->

**Fáze:** návrh, nic se nestaví.

**Čeká na tebe:** rozhodnutí [D1](#d1) a [D2](#d2) do 6. 11.

**Čeká na jiné:** nic.

**Příští kontrola:** <span data-next-check="2026-11-06T09:00:00Z">6. 11. 10:00</span>

**Odkazy:** [Linear TEAG-123](https://linear.app/keboola/issue/TEAG-123) · Prostor · Deník · Retro · PR (zatím žádné)

<!-- lang:en -->

**Stage:** proposal, nothing built.

**Waiting for you:** decisions [D1](#d1) and [D2](#d2) by 6 Nov.

**Waiting for others:** nothing.

**Next check:** <span data-next-check="2026-11-06T09:00:00Z">6 Nov 10:00</span>

**Links:** [Linear TEAG-123](https://linear.app/keboola/issue/TEAG-123) · Space · Deník · Retro · PRs (none yet)

<!-- /lang -->

<!-- cs:decisions -->
## Rozhodnutí · Decisions

<!-- Open cards first, in full, bilingual, each with the page form. Then the register (English). Decided cards collapsed, never rewritten. -->

<!-- lang:cs -->

### D1: Sdílet uložené sady se skupinou už ve fázi 1?

**O co jde.** Dnes si každý analytik nastavuje filtry sám. Rozhodujeme, jestli si sady mohou kolegové předávat hned, nebo až později; určuje to termín fáze 1.

**Jak to vypadá.** Jana uloží sadu „Pondělí“. *A:* Petr ji hned vidí v menu svého reportu. *B:* Petr ji uvidí až po fázi 2.

| | A: ano, hned | B: až ve fázi 2 |
|---|---|---|
| Pro | Tým sdílí stejný pohled od prvního dne. | Fáze 1 vyjde v prosinci. |
| Proti | +2 týdny; nutná kontrola oprávnění skupin. | Sdílení čeká 2 měsíce. |
| Změnit později | Sdílení nejde vzít zpět. | Přidat sdílení je snadné. |
| Kdo to tak dělá | Konkurent B [5]. | Konkurent A [4]. |

**Doporučení: B.** 80 % otevření dělá autor reportu sám (odvozeno); sdílení přinese méně, než kolik stojí zpoždění.

### D2: Kde uložené sady ukládat?

**O co jde.** Sady musí najít web, CLI i agent. Rozhodujeme, kam je uložit.

**Jak to vypadá.** Jana uloží sadu na webu a agent ji použije v MCP. *A:* funguje. *B:* funguje, ale bez sdílení. *C:* agent ji nevidí.

| | A: Postgres, nová tabulka | B: nastavení uživatele | C: jen prohlížeč |
|---|---|---|---|
| Pro | Jedno místo pro všechny plochy. | Bez migrace. | Nejlevnější. |
| Proti | Migrace. | Bez sdílení. | Nefunguje pro agenty. |
| Změnit později | – | Další migrace. | Další migrace. |
| Kdo to tak dělá | Konkurent B [5]. | Konkurent A [4]. | – |

**Doporučení: A.** Fáze 2 potřebuje sdílení; B by se musela znovu migrovat.

<!-- lang:en -->

### D1: Share saved sets with a group already in phase 1?

**What it is about.** Today each analyst sets filters alone. We decide whether colleagues can share sets at once or later; this sets the phase 1 date.

**What it looks like.** Jana saves the set "Monday". *A:* Petr sees it in his report menu at once. *B:* Petr sees it only after phase 2.

| | A: yes, now | B: in phase 2 |
|---|---|---|
| Pros | The team shares one view from day one. | Phase 1 ships in December. |
| Cons | +2 weeks; needs a group permission check. | Sharing waits 2 months. |
| Change later | Sharing cannot be taken back. | Adding sharing is easy. |
| Who does this | Competitor B [5]. | Competitor A [4]. |

**Recommendation: B.** 80% of opens are by the report's own author (inferred); sharing adds less than the delay costs.

### D2: Where do saved sets live?

**What it is about.** The web, the CLI and agents must all find the sets. We decide where they are stored.

**What it looks like.** Jana saves a set on the web and an agent uses it over MCP. *A:* works. *B:* works, but without sharing. *C:* the agent cannot see it.

| | A: Postgres, new table | B: user settings | C: browser only |
|---|---|---|---|
| Pros | One place for every surface. | No migration. | Cheapest. |
| Cons | A migration. | No sharing. | Does not work for agents. |
| Change later | – | Another migration. | Another migration. |
| Who does this | Competitor B [5]. | Competitor A [4]. | – |

**Recommendation: A.** Phase 2 needs sharing; B would have to be migrated again.

<!-- /lang -->

### Register

| ID | Question | Decision | When | Who | State | Source |
|---|---|---|---|---|---|---|
| D1 | Share sets in phase 1? | recommended B: in phase 2 | – | Petr Šimeček | open | card D1 |
| D2 | Where to store sets? | recommended A: Postgres, new table | – | Petr Šimeček | open | card D2 |
| S1 | Name length limit | decided: 60 characters | 2026-10-22 | Petr Šimeček | decided | chat 2026-10-22 |

<!-- cs:plan -->
## Plán · Plan

<!-- Bilingual phase table and switch. The slice table is generated by progress.py. Dependencies, risks, before production and acceptance examples in English only. -->

<!-- lang:cs -->

| Fáze | Kdy | Hotovo když |
|---|---|---|
| 1: osobní sady | 2026-11-09 → 2026-11-11 | 10 analytiků na dev používá sady 2 týdny. |
| 2: sdílení | 2026-11-16 → 2026-11-18 | Sada sdílená se skupinou respektuje její oprávnění. |

**Přepínač:** `saved_report_filters`, výchozí vypnuto.

<!-- lang:en -->

| Phase | When | Done when |
|---|---|---|
| 1: personal sets | 2026-11-09 → 2026-11-11 | 10 analysts on dev use sets for 2 weeks. |
| 2: sharing | 2026-11-16 → 2026-11-18 | A set shared with a group respects its permissions. |

**Switch:** `saved_report_filters`, off by default.

<!-- /lang -->

<!-- gen:slices -->
Snapshot 2026-10-23 10:00 CEST, read from GitHub (keboola/agnes-the-ai-analyst).

| ID | Alias | Phase | What a user gets | State | Delivery | PR | PR opened | PR merged | Note |
|---|---|---|---|---|---|---|---|---|---|
| W01 | 1a | 1 | Save and reapply a personal filter set | planned | – | – | – | – | |
| W02 | 1b | 1 | A pinned default set | planned | – | – | – | – | |
| W03 | 2a | 2 | Share a set with a group | planned | – | – | – | – | after D1 |
<!-- /gen:slices -->

**Dependencies:** none. **Before production:** E2E acceptance, Astra and Devin on every PR.

**Risks:** a column disappears from the source → the filter is skipped and the user sees a notice.

**Acceptance examples:**

- **The default set applies on its own.** Given: set "Monday" is the default. When: the analyst opens the report. Then: the report shows data with the "Monday" filters within 2 s.
- **The 20-set limit.** Given: the user has 20 sets on the report. When: they save a 21st. Then: they see an error linking to set management and nothing is saved.

<!-- cs:problem -->
## Problem and today

<!-- Reference layer from here on: English only, no language blocks. -->

**Who:** analysts who open the same report several times a week. **Cost:** they set 4 to 6 filters again on every open, median 47 s, 1,900 opens a week, about 25 hours a week (inferred) [1].

**Example:** "Every Monday I click region, currency and three products." (ticket TEAG-000, 2026-10-02) [2]

**Today for users:** filters live only in the URL and are gone once the tab closes (verified).

**Code map:** `web/src/example/ReportFilters.tsx:40` holds the filter state; `app/api/example_reports.py:112` does not store filters.

<!-- cs:goals -->
## Goals and measures

**Goals:** an analyst restores a saved set with one click; a default set applies on its own. **Non-goals:** filters across reports; scheduled delivery.

**Principles:** *Narrow only* (a saved set never widens data access [3]); *Same everywhere* (web, CLI and MCP behave alike); *Switch first* (behind a switch, off by default).

| Metric | Before the build | Target | By | Measured (when, evidence) |
|---|---:|---:|---|---|
| Median time from open to first chart | 47 s | ≤ 10 s | 2027-02-28 | not measured |
| Share of opens with a saved set | 0% | ≥ 40% | 2027-02-28 | not measured |

**Guardrails:** report load p95 stays under 2.0 s (today 1.6 s); no rise in 4xx/5xx on the report API.

<!-- cs:options -->
## Options

**Competitors:** A and B both save filters per user; only B shares them with a group [4] [5].

**Independent designers:** Fable proposed per-report sets in Postgres (adopted); GPT Astra proposed URL presets (rejected: agents cannot use them).

| Option | Analyst time | Effort | Risk |
|---|---|---|---|
| Do nothing | 47 s | 0 | Analysts move to tool A |
| Browser bookmarks (URL) | 15 s | 2 days | Does not work in CLI or MCP |
| **Saved sets (proposal)** | ≤ 10 s | 3 days | A new table and a migration |

**Why the proposal:** only it meets *Same everywhere*; bookmarks are cheaper, but an agent cannot use them.

<!-- cs:proposal -->
## Proposal

**User journey:** 1. The analyst sets filters and clicks *Save filters*. 2. Enters a name (max 60 characters), optionally ticks *Default*. 3. On the next open the default set applies on its own.

**Limits and errors:** max 20 sets per user and report; a filter on a removed column is skipped with a notice.

**Security:** a set stores filter values only; access is checked on every query as today.

**Architecture:** the web app and API change, one Postgres table `report_filter_sets` is added (C4 per `docs/c4/MODEL.md`).

| Surface | Changes? | Why |
|---|---|---|
| Tests | Yes | New endpoint and the 20-set limit. |
| Docs | Yes | The reports user page. |
| Frontend | Yes | Button and menu in the report header. |
| API | Yes | CRUD for sets. |
| CLI | Yes | Same everywhere. |
| MCP | Yes | Same everywhere. |
| External services | No | Nothing outside Agnes. |

<!-- cs:second-opinion -->
## Second opinion

**v1 (2026-10-22):** GPT Astra, 2 findings: (1) behaviour for a deleted column was missing: changed, added to Proposal; (2) store in localStorage: rebutted, breaks *Same everywhere*.

<!-- cs:reference -->
## Terms and sources

**Terms:** *saved filter set*: a named combination of one report's filters that can be reapplied; *default set*: the set applied on its own when the report opens.

1. Sample report-open telemetry, 2026-10-01 to 2026-10-14. <https://example.com/telemetry>
2. Sample ticket TEAG-000, 2026-10-02. <https://example.com/teag-000>
3. `docs/table-access-policies.md`, commit `0000000`.
4. Competitor A, "Saved views" docs, read 2026-10-20. <https://example.com/competitor-a>
5. Competitor B, "Shared filters" docs, read 2026-10-20. <https://example.com/competitor-b>

<!-- cs:appendix -->
## Appendix

**Data model:**

```sql
report_filter_sets(id uuid primary key, report_id text not null, owner_user_id uuid not null,
  name varchar(60) not null, filters jsonb not null, is_default boolean not null default false)
```

**Retro:** none yet; the Retro Page holds the full retro of each phase.

<details class="pp-appendix"><summary>Log · Deník</summary>

<!-- gen:log -->
not recorded
<!-- /gen:log -->

</details>

<details class="pp-appendix"><summary>Data behind the plan and the log</summary>

<!-- gen:data -->
<!-- /gen:data -->

</details>
