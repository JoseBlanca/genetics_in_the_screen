# Heroes (tt0813715) redone by storyline

Curator decision (question 25, 2026-12-18): a series with more than about 30 episode dossiers is split by
storyline, so that every episode dossier is read. Heroes has 77; the first coding's analysts read about 15.

Groups (units keep the first coding's labels):
- A: "Chandra's list" (22 episode dossiers)
- B: "Shanti virus", "The formula" (25)
- C: "Coyote Sands", "Fugitives", "Redemption" (30)

Pipeline, all Opus, each agent in its own folder, blind rules as in the driver:
1. facts: one coder per group (`facts/heroes-facts-{A,B,C}`; shared ids for recurring participants,
   new ids prefixed X/Y/Z), then a joiner (`facts/heroes-facts-join`): 189 actions, 105 participants;
   validator clean.
2. conflicts: two analysts and an adjudicator per group on the joined facts
   (`conflicts/heroes-conf-{A,B,C}-{c1,c2,adj}`), concatenated by `join_conflicts.py` into
   `conflicts/joined/` (55 entries, 81 adjudication records). Current sheet B (after the revision), so
   no reviser pass.
3. judgements: two analysts and an adjudicator per group (`judgements/heroes-judg-{A,B,C}-*`), then a
   joiner (`judgements/heroes-judg-join`) for the series' portrayal and intervention outcome.
   Derivation checks: 0 errors. I removed three `unmarked` elements the joiner added to satisfy a check
   bug (a role change in one unit was applied to every unit; fixed in `derive_common.py`).

Prompts: `prompts/` (facts and joiners written here; conflicts and judgements rendered from the driver's
b19 prompts by `render_split.py`).

Result: portrayal Chandra's list mixed, Shanti virus mixed, The formula negative, Coyote Sands negative,
Fugitives negative, Redemption neutral; series negative; intervention outcome negative. (First coding:
Shanti virus negative, Redemption not_applicable; the rest the same.)

**These files replace the driver's b19 Heroes files** for the derivations and the final results.
Open points: whether "Redemption" (genetics as setting only) is on the genetic thread; how to weigh a
future the heroes avert (S1E20); facts coder C coded acts against people with abilities as `by_heredity`.

## Decision 26 applied (`r26/`)

Curator decision 26 (genetics as only the background) applied by one Opus reviser: Redemption lost 17
actions, 7 participants, its 8 conflict entries and most of its judgements; one act stays on the
thread (179, from Sylar's being made into Nathan), so the unit stays, neutral. Action 7 `by_heredity`
yes → no. Series portrayal and intervention outcome unchanged (negative). Derivation check 0 errors.
**`r26/` is now the current Heroes coding** (facts, conflicts, judgements); the files above are its
history. See `r26/report.md`.
