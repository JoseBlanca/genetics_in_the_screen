# Two coding sessions at once: who has what

Both sessions read this before they draw or claim a batch. Coders must not read it. Each session edits only its own rows.

| Batch | Session / account | State (2026-12-23) |
|---|---|---|
| 3 (the test) | first session, project `.claude` account | settled 2026-12-24 (99 works); hold-out, not to be analysed |
| 4 | second session, other account | settled (24 Dec): 98 works, 2 out; the curator's spot-check is pending |
| 5 | second session | settled (24 Dec): 98 works, one of them recoded in `batch5/fresh`; 1 out, 1 on hold |
| 6 | first session | settled (25 Dec): 97 works, 3 out |
| 7 | second session, since 27 Dec (the curator) | drawn 27 Dec (`batch7/`, seed 20261228; none left before 1990), coded with the **shared** rules in `runs/shared/run_l` and settled 28 Dec in `runs/shared/codings/`: 99 works, 97 of them rated for genetics; not yet in `works/codings/` nor in the analyses; and tt0167832 keeps its coding of `run_h` |
| medicine, 100 works | both | after batch 6: rules and sheets, second session; the trial, first session (the curator, 24 Dec; state in `runs/shared/trial/handoff.md`); draw and reading, first session; coding, 50 works each. Decisions: `runs/medical/decisions.md`. Trial works chosen 24 Dec (`runs/medical/trial_works.json`), 36 new works since six on the mind were added; trial evidence done 25 Dec (56 works), scope settled, coding running (`runs/shared/trial/run_chain.sh`), first session; shared program reviewed and fixed (`runs/shared/trial/review_2026-12-25.md`). Evidence for the 199 assisted reproduction works done 24 Dec, second session (`runs/shared/run_c`; its coding waits for the frozen rules); notes for the draw in `runs/medical/notes_for_the_draw.md`; the draw was made 25 Dec (seed 20270101, `runs/medical/draw/`), and the 100 works are selected, 61 central and 39 relevant (decision 7, 25 Dec; `runs/medical/draw/selected.json`; `selected_one_layer.json` is the replaced list, not to be used), first session; not split in halves yet, waits for the frozen rules |
| medical scientists and practitioners, 100 works each | first session | both lists final 26 Dec, `runs/medical/research/lists.json` (198 different works; it replaces `runs/medical/draw/selected.json`); rules corrected (decision 13), checked on six works (`runs/shared/run_g`) and frozen 26 Dec; split in two random halves of 99 (`runs/medical/coding/`): `runs/shared/run_h` first session, coded and settled 26 Dec, 96 works; `runs/shared/run_i` second session, coded and settled 26 Dec, 99 works, steps in `runs/medical/coding/handoff.md`; the list above becomes the practitioners' (decisions 8 and 9) |
| naturalists, 100 works | second session, since 27 Dec (the curator) | list final 26 Dec, `runs/nature/lists.json`; rules written into the shared sheets 27 Dec (`runs/shared/sheets/CHANGES.md` §8), in trial on eight works outside the list (`runs/shared/run_j`, `runs/nature/coding/`); rules corrected and frozen 27 Dec (§9, decision 16); coded in `runs/shared/run_k` and settled 27 Dec, 99 works, 1 out |
| psychiatrists and psychologists, 100 works each | second session until 28 Dec; the curator goes on in another session | both lists made 28 Dec, `runs/mind/lists.json` (seed 20270501; 189 different works); **psychiatrists: coded and settled on 29 Dec**, 99 works (97 from `runs/shared/run_r`, 2 from `run_s`; set up in `runs/mind/coding/`); not committed. **`run_r` no longer needs the freeze.** The warnings sheet gained the curator's rule of 28 Dec before the run (`sheets/CHANGES.md` §11). Open points: `runs/shared/run_r/doubts.md`. Psychologists: not coded, the curator decides first whether that list is only for psychologists. Start from `runs/mind/handoff.md` |
| research and application judged apart, 291 genetics works (recoding, no new works) | second account, the session on research against application | started 28 Dec, `runs/activity/` (sheet, prompt, `run.sh`); 118 coders, then 10 more for the pilot works again, on the same 5-hour window as `run_m` and with the same 70% limit |
| applied knowledge of nature, a batch of 100 works | first session | the curator agreed on 28 Dec and left the works and the start to the session (`runs/nature_applied/`, readings in `runs/shared/run_n`); trial of 8 works in `runs/shared/run_o`, the batch will be `runs/shared/run_p`. **`runs/shared/sheets`, `prompts` and `code` gained the field `nature_practice` on 28 Dec** (`sheets/CHANGES.md` §10; not committed); frozen since 28 Dec, 22:28. **Coded and settled on 29 Dec**: 95 works from `run_p` and one from `run_q` (six of them coded before, now replaced; the old codings are in git); not committed. The shared sheets and code changed again on 29 Dec, after `run_r` ended (`sheets/CHANGES.md` §12, decision 19: warnings F3 and F4, poachers, `one_plant`). Nine works coded again in `run_t` and settled 29 Dec: 7 stay, 2 out (94 works in all). **No longer frozen by this session.** Open points: `runs/shared/run_p/doubts.md` |
| hand-picked set, 33 works | second session | planned 25 Dec, not approved or started; after the medical works, folder `batch_h`. The reserved works below without tt4986098 |

- To claim a batch: create its folder, then add its row here. Odd numbers from 5 on: second session. Even numbers from 6 on:
  first session. A draw excludes every work and series in all existing `batch*/works.json`.
- **Reserved, not to be drawn (the curator, 2026-12-24):** tt0369610, tt1318514, tt1189073, tt1270798, tt20225374, tt0119116. They are in no
  `batch*/works.json`, so a draw script must exclude them by hand, from batch 7 on. They will be coded later as a separate, hand-picked set.
  **27 more reserved the same day**, under the same rule: tt2078744, tt4154916, tt4986098, tt2231461, tt7488288, tt14549466, tt0452694, tt0387808, tt0145487, tt8042500, tt7600716,
  tt9204204, tt2884206, tt8976696, tt2543472, tt10239320, tt13879466, tt1229367, tt8902990, tt0120392, tt1182345, tt0119675,
  tt1847746, tt0926764, tt12299608, tt9873892, tt9849210.
  Also tt1194173, which replaces tt4986098 in the study (no creators' statements found); both stay reserved.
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

**Sheets changed on 24 Dec at the curator's request:** the ruling that a germ used as a weapon counts as genetic now stands in `facts.md` §2 (storylines) and `B/conflicts.md` §3. `B/judgements.md` §9 has it since 25 Dec, after batch 6 was settled, and the shared sheets were built again (first session).
