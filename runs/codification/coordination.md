# Two coding sessions at once: who has what

Both sessions read this before they draw or claim a batch. Coders must not read it. Each session edits only its own rows.

| Batch | Session / account | State (2026-12-23) |
|---|---|---|
| 3 (the test) | first session, project `.claude` account | settled 2026-12-24 (99 works); hold-out, not to be analysed |
| 4 | second session, other account | settled (24 Dec): 98 works, 2 out; the curator's spot-check is pending |
| 5 | second session | facts done, conflicts running (24 Dec) |
| 6 | first session | scope settled (97 works), enrichment running (24 Dec) |
| 7 | second session, if it needs one | free; exclude 1 to 6 |

- To claim a batch: create its folder, then add its row here. Odd numbers from 5 on: second session. Even numbers from 6 on:
  first session. A draw excludes every work and series in all existing `batch*/works.json`.
- Finish the works already started before starting new ones.
- Limits: each account has its own. First session: `batch3/run_waves.sh`, no new wave above 92% of the 5-hour window, usage in
  `cache/usage/batch3.json`. Second session: `batch4/run_waves.sh`, `cache/usage/batch4.json`.
- `code/`, `docs/`, sheets and prompts stay frozen for both. One git index: check that nothing is staged, add explicit paths, commit at once.
- **Special reset of the weekly limit on 2026-12-24 at 09:00** (the curator, 2026-12-23): until then only the 5-hour window matters, so
  leave no window unused. A launcher that finds the week full sleeps until the date the server gives, which may still be Monday the
  28th: if one is sleeping for that reason at 09:00, stop it and start it again.
- **Batch 3 is the hold-out, and its codings are in `works/codings/` since 2026-12-24.** Do not rebuild `results/codings/`, and run no
  analysis over the whole of `works/codings/`, until the curator says so. Its works are those whose `meta.json` has `run` =
  `runs/codification/batch3/main`.
