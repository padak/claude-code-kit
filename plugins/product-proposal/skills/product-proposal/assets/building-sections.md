<!-- Once the first PR is open (content system variant "building"): replace the template's status section with the building form below, insert handoff, howto and acceptance right after it, and keep gen:log and gen:data in the appendix. -->

<!-- cs:status -->
## Stav teď · Status now

<!-- Max 150 words per language, tables excluded. Every state re-read from its source for this version. -->

<!-- lang:cs -->

**Zaměření:** dokončit W02 a spustit E2E scénář 2.

| Stav | Kde | Ověřeno |
|---|---|---|
| Kód sloučen | W01 [PR 1234](https://github.com/keboola/agnes-the-ai-analyst/pull/1234) MERGED | GitHub, 2026-11-03 10:00 |
| Nasazeno | dev | `/api/version`, 2026-11-03 10:00 |
| Zapnuto | `saved_report_filters` na dev | export konfigurace, 2026-11-03 10:00 |
| Převzato | – | – |

**Čas:** poslední práce 2026-11-03 10:00 · ověřeno proti zdrojům 2026-11-03 10:00 · příští kontrola <span data-next-check="2026-11-04T09:00:00Z">4. 11. 10:00</span>

**Čeká na tebe:** nic. **Čeká na jiné:** Devin na [PR 1239](https://github.com/keboola/agnes-the-ai-analyst/pull/1239).

**Odkazy:** Prostor · Deník · Retro · [Linear TEAG-123](https://linear.app/keboola/issue/TEAG-123) · E2E plán

<!-- lang:en -->

**Focus:** finish W02 and run E2E scenario 2.

| State | Where | Verified |
|---|---|---|
| Code merged | W01 [PR 1234](https://github.com/keboola/agnes-the-ai-analyst/pull/1234) MERGED | GitHub, 2026-11-03 10:00 |
| Deployed | dev | `/api/version`, 2026-11-03 10:00 |
| Enabled | `saved_report_filters` on dev | config export, 2026-11-03 10:00 |
| Accepted | – | – |

**Time:** last work 2026-11-03 10:00 · reconciled 2026-11-03 10:00 · next check <span data-next-check="2026-11-04T09:00:00Z">4 Nov 10:00</span>

**Waiting for you:** nothing. **Waiting for others:** Devin on [PR 1239](https://github.com/keboola/agnes-the-ai-analyst/pull/1239).

**Links:** Space · Deník · Retro · [Linear TEAG-123](https://linear.app/keboola/issue/TEAG-123) · E2E plan

<!-- /lang -->

<!-- cs:handoff -->
## Continue here

<!-- English only. Rewritten whenever work stops or is handed over. -->

| | |
|---|---|
| Active slices | W02 pinned default, [PR 1239](https://github.com/keboola/agnes-the-ai-analyst/pull/1239), branch `claude/pinned-default`: OPEN, REVIEW_REQUIRED, AUTO-MERGE ENABLED (read 2026-11-03 10:00) |
| Last verified result | W01 save and reapply verified on dev (E2E scenario 1) |
| Next action | Land W02, then run E2E scenario 2 |
| Blockers | none |
| Where the work lives | Session "Saved report filters" (worktree `saved-filters-1a2b3c`) |
| Responsible | Jan Ukázka, built with Claude |

<!-- cs:howto -->
## Co to umí teď · What it does today

<!-- lang:cs -->

**Stav na agnes.keboola.dev k 3. 11.**

1. **Ulož sadu.** V hlavičce reportu *Uložit filtry*, zadej jméno.
2. **Použij sadu.** Rozbal menu sad a vyber ji.

**Omezení:** sdílení se skupinou zatím není (D1); nejvýš 20 sad na report.

<!-- lang:en -->

**State on agnes.keboola.dev as of 3 Nov.**

1. **Save a set.** In the report header *Save filters*, enter a name.
2. **Apply a set.** Open the sets menu and pick it.

**Limits:** no sharing with a group yet (D1); at most 20 sets per report.

<!-- /lang -->

<!-- cs:acceptance -->
## Převzetí a připomínky · Acceptance and feedback

<!-- lang:cs -->

**Verdikt:** zatím žádný. E2E plán převzetí: [odkaz na artefakt](https://artifacts.agnes.keboola.dev/p/EXAMPLE).

<!-- lang:en -->

**Verdict:** none yet. E2E acceptance plan: [link to the artifact](https://artifacts.agnes.keboola.dev/p/EXAMPLE).

<!-- /lang -->

| Check | Result | When | Source |
|---|---|---|---|
| Save and reapply a set on dev | passed | 2026-11-03 | E2E plan, scenario 1 |
| The 21st set is refused | not tried | – | – |

| Feedback | From | When | State | Link |
|---|---|---|---|---|
| The sets menu hides the default marker on a phone | Petr Šimeček | 2026-11-03 | fixed | [PR 1240](https://github.com/keboola/agnes-the-ai-analyst/pull/1240) |

**Known issues:** a set that refers to a removed column is skipped; the user sees a notice.
