# Step 2 of plan_before_batch2.md: the trial's 98 codings under the new rules (2026-12-20)

The curator said go. Order of the work:
1. Facts: one reviser per batch (plan.json, 22 batches), rules 5-9 and the data check of item 2. Inputs: input/
   (the eight moved traits already dropped by prepare.py). Check: check_revision.py. Act numbers never change;
   an added act takes the next free number and `placed_after`.
2. Derive with the revised facts (derive_store.py --revised .; on the untouched store it reproduces all 98
   derived.json) and revise the judgements the new acts need, with the data checks of item 3.
3. Settle into works/codings (nothing there changes before this).
4. Warnings of the 98 works on the settled facts: two coders and an adjudicator per batch.

The plot readers' marks are not used as pointers: step 3 of the plan tests the plot script against them.

## Launches
- rev_b01 to rev_b10 launched
- b07 reported; b11 launched
- b05 done. b07: sent back for the enhanced strain of tt2122656 (rule 6). Prompt made clearer on rules 6 (changed strains)
  and 8 (the warning is about the act) for b12 on; b01-b11 are checked for both by the session.
- b08 done; b13 launched
- Session's ruling on tt0108783 action 52: Hudson warns the clan, the act's patients, not the agent: not a defied
  warning; `defies` put back to none.
- b06 done; b14 launched
- For the curator: Sexmission (tt0088083), a man forced through a sex-change operation: coded `altered`; or surgery,
  which the rule leaves out?
- b10 done; b15 launched
- b09 sent back (tt0866432: Jane and other Neuros are altered, not engineered); b16 launched
- b07 corrected; b03 done; b17 launched
- Session's ruling on tt0374455 action 118: McKay, who had a gene therapy, kills on Sheppard's order as an ordinary
  team member, not because of his change: no co-agent (S1 (b) asks that the act come from the making).
- b02 done; b09 corrected; b18, b19 launched. Checker loosened: a co-agent may gain its unit (rule 7); a `create` whose
  "product" existed before may become a `modify` (rule 5). b02 and b09 sent back for one such edit each.
- For the curator: Dark Angel (tt0204993), the Red Series soldiers' neural implants: coded `altered` (the body is
  changed, not the genes).
- b04 done (implant of Khalil also coded altered, same question as the Red Series); b20 launched
- b01 done; b21 launched
- For the curator: Heroes (tt0813715), Sylar, born with powers, who takes others' abilities into his own DNA by
  killing them: coded natural, then `altered`.
- When all are in: one agent reads every rule 8 record (marks vary: 14 acts in Heroes, 8 in Black Lightning) and
  every rule 5 record against one standard; the session sweeps for existing beings still `engineered`.
- b02, b09 corrected; b22 launched (all batches out)
- b11, b12, b14, b15 done
- b13, b16-b22 done: all 22 batches in, check_revision.py 0 errors on 98 works
- Session's standard: offspring that inherit and show a change people made are `altered` (the curator's ruling for the plots: an
  inherited change counts as a creation). A change undone stays `altered` (to confirm with the curator).
- consistency_lists.py writes list_rule5.md (with a sweep for beings still engineered, natural beings a modify affects)
  and list_rule8.md; consistency revisers E5 and E8 launched with consistency_5_prompt.md, consistency_8_prompt.md
- E5 and E8 reported; verdicts applied by apply_verdicts.py (verdicts_applied.txt). Not applied: 8 moves of `altered` to the
  start for beings whose other traits change after the same act. Nemesis "Salmon" stays `not_stated`: the father dies in that quarrel.
- Derivation: Facts.origin_at (a being altered in the story counts as a product from then on; test_derive_common.py)
- Judge reported: acts 43 (tt0866432) and 47 (tt13634792) judged; Thompson, Kaito, Angela added in tt0813715; nothing else of item 3 changed
- Settled into works/codings (settle.py), tables rebuilt. No overall portrayal, view of what makes us, identity stance or tag moves.
- For the curator: Gargoyles (tt0108783), Jackal and Hyena made cyborgs: same question as the implants.
- Warnings step: runs/codification/warnings_trial/ (prepare.py, 20 batches, two coders each)
- Curator: only altered genetics is altered; curator_genetic_only.py puts six back
- Warnings: all 40 coders (b01-b20, c1 and c2) launched. Curator: no more agents until these finish (tokens are short).
  Next: `uv run code/warning_coding.py agree runs/codification/warnings_trial` (no agent), then the adjudicators, as few as possible.
- Curator agreed: weighted (1/p) percentages with the plain counts beside them in step 3; not a big matter, the pilot analyses are preliminary.
- Curator: launch 10 more. Agreement 314 of 380 entries. adjudicate.py: cases for ten adjudicators (adj_01-10), merge into settled/
- Ten adjudicators done; 356 entries settled into works/codings/<id>/warnings.json, tables rebuilt. Step 2 finished; not committed.
