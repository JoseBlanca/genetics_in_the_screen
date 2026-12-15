# Sheet A, round 1 → round 2: what changed and why

Round 1 version: `trials/round1/sheets_used/A/`. Revised in place: `sheets/A/`. Feedback refs: A1 n
= `A1/feedback.md` item n; A2 n = `A2/feedback.md` item n; D = `disagreements_A.md`. Line counts:
`conflicts.md` 201 → 214; format 110 → 121; appendices MT 149 → 151, MV_NV 63 → 64, WK_AC 68 → 69.
The core grew by 13 lines: the grouped test table needs group rows, and the `whose` table is new.

## Trial works removed from examples

- MT appendix, MT-C1: *Never Let Me Go* dropped; *Boston Legal* kept and an invented case added (a society that raises clones for organs). (A1 1, A2 1)
- MT appendix, MT-B3: *Hawaii Five-O* dropped; "Genesis of the Daleks" kept and an invented case added. (A1 1, A2 1)
- MT appendix, MT-D2: *TMNT* dropped; *My Sister's Keeper* kept and an invented case added.
- MT appendix, MT-D4: *Womb* dropped; *Code 46* kept.
- No other trial work was named in the sheet. The format's example (*Jurassic Park*) is not a trial work (*The Lost World* is).

## Layout and order

- Near-miss tests (§6) put in one table grouped into five families (goods; violations and tension or violation; kind A; kinds B to E; WK and AC), so they can be scanned. (A1 "§6 has 34 rows", A2 "Length in use")
- Traces moved to section headings where a whole section comes from one source ([6 §11], [6 §10], [6 §2.1], [6 §12]), and the header tells coders to skip them. Row traces kept only where a row's source differs. (A2 "traces add clutter"; traceability kept for pipeline_spec §3)
- §7 cut to the meaning of each field; every value list now lives only in the format. The overlapping rows (`violator`, `facets`, `authority`, `cited`, the `whose` lists) were moved. (A1 "§7 and the format overlap")
- Key Q7 and Q8 and threshold P9 merged into one rule, P9 "One entry or two", so the merge rule and the repeat rule are read together. (A2 4; D tt0751137 MV-welfare 2 against 1)
- Header line added: use the key, then the thresholds, the tests, the fields; "examples illustrate, the tests decide" (source 6 §8.1, "the lists in Part I are references"). Repeated at the top of each appendix. (A1 1, A2 1)

## Defaults for thin dossiers

- New "Defaults" table in the format: which sentinel each field takes when the dossier does not show it (`whose`/`facets`/`user_relation` `not_stated`; `authority none`; `framing_disputed`/`torn`/`by_omission` `no`; `claimed_good`/`vice` `none`; lists `[]`; `outcome`/`answer` `no_ending` when no ending). From F principle 6 and the existing value definitions. (task point 2; A2 10)
- Core §7: "a field the dossier does not show takes its default; do not infer it".
- `situation` for AC-H1 is now listed as `not_applicable` (format and WK_AC appendix). (A1 11, A2 8; both coders already wrote it)
- NV `acts` is `[]` when the fact coding has no harming act, and the dossier quote shows the harm (format; core E2). Read from E1/E2; listed for the curator to confirm (proposal 8). (A1 4, A2 11)
- "No value fits: code the closest and name the missing value in `doubts`" (F principle 4). This gives one route for the missing vices, `authority` values and `whose` values. (A1 6, 7, 17; A2 2, 5, 6, "authority values")
- E4: a thin unit is noted in `doubts`. (A1 15, A2 10)

## Clarifications read from the sources (each listed for checking in proposals.md, part B)

- `whose` table in core §5: MT-B3 pole 1 is `one_person` and pole 2 is `many` (from the 6 §4 pair "one person's, or the fewer's · many people's"); MT-A2 knowledge pole and MT-C1 pole 2 from their own lists, with glosses for `self` and `a_people` taken from 6 §4 MT-A2's situations; other kind B and D poles by the circles. (D tt0598217, tt3967856, tt1334260; A1 7)
- Key Q3 and test "Will or force?": harm done in fits the work gives to heredity (agency `instinctive`/`nonvolitional`) is NV (6 §12, NV facts). (task point 3, "a person acting as the instrument of heredity"; both coders' doubts on tt0029957)
- Key Q2: an account "tested" may be tested by the story world, meaning an idea in the fact coding and its `borne_out` (6 §12, AC-H1 facts). (A1 11, A2 7)
- Test "Tension or violation?" added to §6.2. It states C6 as a test, and the MT-C1 row now points to C6 for "some weight". (A1 2; D tt21209692)
- "Waiting" row: when MT-B3 and MT-D1 both fit, choose one and write a doubt. The rule itself is proposal 2. (A1 3, A2 5)

## Unchanged on purpose

- Every rule, value and threshold of round 1. None removed. Informativeness (entries per work) should not fall: no presence test was tightened.
- Example in the format (*Jurassic Park*, ids invented).
