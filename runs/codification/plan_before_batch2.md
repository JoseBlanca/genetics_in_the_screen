# Plan: fix the coding, then the second batch

Agreed with the curator on 2026-12-20. **Nothing here starts until the curator says so.**

1. **Apply the pending list.** Write every item of `runs/codification/pending_problems.md` (9 on
   2026-12-20, among them the warnings step and five changes from the plot analysis) into the sheets,
   prompts, validators and tables.
2. **Bring the trial into line.** Revisers bring the 100 trial codings into line with the new rules,
   changing only what each rule requires (`docs/codification_pipeline.md`, "Rule changes during a
   run"). Code the warnings step on the 98 trial works (two coders, an adjudicator).
3. **Re-run the pilot analyses on the revised codings** and compare them with the results of
   2026-12-20: the descriptive pies (`code/analysis/pilot_pies.py`), the practitioner counts and kinds
   (`code/practitioner_counts.py`, `code/practitioner_groups.py`), the plot groups
   (`code/plot_marks.py`, `code/plot_groups.py`) and `code/analysis/kinds_by_plot.py`. Say which results
   moved and why. Then fix and test the plot rule script (`code/analysis/plot_moves.py`) against the
   readers' marks of the same 120 stories (`results/plots/README.md`, "Open").
4. **Choose the next 100 works.** A random draw, as the trial's (`runs/archive/codification_trial100/
   draw_works.py`, seed 20261216; works.md gives each work's inclusion probability); the curator decides
   the design (strata, over-sampling, long series), so that its results can be weighted to the corpus.
5. **Code the batch blind to the pilot results, and use it as a replication.** Check whether the
   three kinds of scientist (ruthless, caring, haunted) and the four plots (the creature, breeding
   people, bad blood, the germ) come back on the new works by themselves.

Open for the curator before step 3: the pilot analyses count every trial work once, but the trial
over-sampled eugenics and nature-nurture works (three times) and early decades, so their shares
describe the sample, not the corpus; weighting by 1/p would make them describe the corpus.
