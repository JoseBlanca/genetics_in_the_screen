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

Decided by the curator (2026-12-20): percentages weighted by 1/p with the plain counts beside them, kept
simple since these analyses are preliminary; the groupings stay unweighted. The reason: the pilot analyses count every trial work once, but the trial
over-sampled eugenics and nature-nurture works (three times) and early decades, so their shares
describe the sample, not the corpus; weighting by 1/p would make them describe the corpus.

**State, 2026-12-20:** steps 1 to 3 are done. The pies and the groupings did not change, nor did any motive count;
the plot rules are a cross-check, not a replacement for the readers (`results/plots/README.md`). Step 4 waits for
the curator.

**2026-12-21:** step 4 done. The curator kept the trial's design and approved the draw
(`runs/codification/batch2/works.md`, seed 20261221, from the entries committed at 901dcf78; the uncommitted new
titles left out). No work before 1960 is left to draw, so their places went to 1960-1989. Step 5, the coding,
waits for the curator's go.

**2026-12-21, the curator:** the storyline becomes the unit of the analyses (analysis phase; each storyline takes its
work's weight 1/p, the work-based figure beside it where they differ, uncertainty by resampling whole works). Every
storyline of every drawn work is coded. The split of each series into storylines is agreed before the rest of the
coding (`pending_problems.md`, "Storylines").
