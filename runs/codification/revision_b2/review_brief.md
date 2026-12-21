# Brief for the four reviewers, 2026-12-20

Scope (uncommitted; `git diff` shows the changes):
1. `code/analysis/plot_moves.py` + `code/tests/test_plot_moves.py`: the rules that find plot moves in the
   coded facts, changed today.
2. `code/analysis/weighted_shares.py` + `code/tests/test_weighted_shares.py`: new.
3. `Facts.story_place` and `Facts.origin_at` in `code/codification/derive_common.py`, their use in
   `derive_portrayal.py`, and `code/tests/test_derive_common.py`.

The decisions:
- The moves are defined in `runs/plots/reading/definitions.md` (authoritative; `results/plots/plot_moves.md` is
  an out-of-date draft). The readers' marks of 120 stories are `results/plots/story_moves.csv`. The rules are a
  cross-check of the readers, for analysis only; they need not agree on every story.
- The fields of the codings: `docs/agent_docs/sheets/facts.md` and `facts_format.md` (`placed_after`: the act
  an act added in a revision follows; `origin` `altered`, also as a `changes` record from an act on).
- Human creations and beings born different are never merged: a being altered by accident through human
  action, or that inherits a change people made, is a creation; a natural mutant is not, and has only the move
  `persecuted_for_genes`.
- The rules were tuned on half of the works (odd md5 of the id) and scored on the other half with
  `runs/codification/revision_b2/score_plot_rules.py CODINGS [SCRIPT] [dev|test|all]`
  (run from the root with `uv run`): held out, recall 0.69 and precision 0.90 (before: 0.58, 0.90).
- `truth_out` counts any knowledge found or told, although the definition asks for something hidden: the
  coders often leave the hiding out, and 103 of 120 stories have the move. A known, stated looseness.
- Weighted shares: "percentages weighted by 1/p with the plain counts beside them, kept simple since these
  analyses are preliminary" (`runs/codification/plan_before_batch2.md`). `p` is in the table of
  `runs/archive/codification_trial100/works.md`. Works of the questions not asked are left out of the
  denominator, as in `code/analysis/pilot_pies.py`.

Known, not to report: `any(...)` typed `Mapping[str, Any]` for the JSON of facts; the README of `results/plots`
is updated after this review; `code/codification/*` is old code excluded from ruff and ty.

Checks: `uv lock --check`, ruff format, ruff check and ty clean; pytest 374 passed.
