# Two coding sessions at once: who has what

Both sessions read this before they draw or claim a batch. Coders must not read it. Each session edits only its own rows.

| Batch | Session / account | State (2026-12-23) |
|---|---|---|
| 3 (the test) | first session, project `.claude` account | settled 2026-12-24 (99 works); hold-out, not to be analysed |
| 4 | second session, other account | settled (24 Dec): 98 works, 2 out; the curator's spot-check is pending |
| 5 | second session | settled (24 Dec): 97 works; one series being recoded in `batch5/fresh`, 1 out, 1 on hold |
| 6 | first session | enrichment done (97 works), storylines and tags running (24 Dec) |
| 7 | second session, if it needs one | not started: the curator put the medical works first (24 Dec); exclude 1 to 6 |

- To claim a batch: create its folder, then add its row here. Odd numbers from 5 on: second session. Even numbers from 6 on:
  first session. A draw excludes every work and series in all existing `batch*/works.json`.
- **Reserved, not to be drawn (the curator, 2026-12-24):** tt0369610, tt1318514, tt1189073, tt1270798, tt20225374, tt0119116. They are in no
  `batch*/works.json`, so a draw script must exclude them by hand, from batch 7 on. They will be coded later as a separate, hand-picked set.
  **27 more reserved the same day**, under the same rule: tt2078744, tt4154916, tt4986098, tt2231461, tt7488288, tt14549466, tt0452694, tt0387808, tt0145487, tt8042500, tt7600716,
  tt9204204, tt2884206, tt8976696, tt2543472, tt10239320, tt13879466, tt1229367, tt8902990, tt0120392, tt1182345, tt0119675,
  tt1847746, tt0926764, tt12299608, tt9873892, tt9849210.
  This concerns the draws of genetics works; the medical and reproduction sets are selected by their own rules.
- Finish the works already started before starting new ones.
- Limits: each account has its own. First session: `batch3/run_waves.sh`, no new wave above 92% of the 5-hour window, usage in
  `cache/usage/batch3.json`. Second session: `batch4/run_waves.sh`, no new wave above 70% of the 5-hour window (the curator, 2026-12-24), `cache/usage/batch4.json`.
- `code/`, `docs/`, sheets and prompts stay frozen for both. One git index: check that nothing is staged, add explicit paths, commit at once.
- **Weekly limit:** the curator resets it by hand when it runs out (2026-12-24). `batch3/run_waves.sh` waits at 97% and asks again every
  10 minutes, so it goes on by itself after the reset.
- **Batch 3 is the hold-out, and its codings are in `works/codings/` since 2026-12-24.** Do not rebuild `results/codings/`, and run no
  analysis over the whole of `works/codings/`, until the curator says so. Its works are those whose `meta.json` has `run` =
  `runs/codification/batch3/main`.
