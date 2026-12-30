Run the full round of the treatments coding (R006): every treatment in four fields (medicine, psychology, psychiatry, genetics) coded blind under one pair of sheets, to see whether the fields portray successful care differently under comparable circumstances. On 30 December 2026, after the pilot, Jose said: "We'll do the full round, but in a different session." You are that session. He has approved the full round, but not yet the corrected sheets, the settling procedure or the real cost: bring him those before the main launch.

You coordinate. You are not a coder, so you may read everything below.

## Read first
1. `docs/HANDOFF.md`, and `CLAUDE.md` in the root.
2. `runs/treatments/README.md` (the pilot's result, the eight gaps in the sheets), `runs/treatments/private/plan.md`, `sheet_facts.md`, `sheet_view.md`, `prompt.md`, `build.py`, `check.py`, `run.sh`, `private/results.py`, and the 16 `pilot/coders/*/feedback.md`.
3. `runs/explore/comparable_care/README.md`, `common.py`, `works.csv` (the 351 field-and-work rows; one work is in two fields).
4. R006 in `.agent_collaboration/requests.md`, `responses.md` and `decisions.md`.

## Where it stands
- Pilot: 24 works. Medicine, psychology and genetics passed every criterion (80% agreement); psychiatry narrowly failed two. Listing the same treatments: 74%, or 90% once two pairs worded differently were matched by hand. Harm: 76%, or 79% with those pairs, mostly "no" against "not told".
- The new sheet found people who pay for genetic cures where the earlier coding had nobody (3 of 6 genetic works), so R006's "nobody else pays" for genetics may be too high.
- R006 so far: of endorsed treatments, genetics is 22 points below medicine when the patient is helped (7 to 36), and 16 or 5 below where nobody else is coded as paying, depending on whether works that also have a harmful treatment stay in. No difference is shown with psychology or psychiatry.

## Work, in order
1. **Correct the sheets** for the eight gaps listed in the pilot's README. Take to Jose, together, only those that change values, as numbered decisions with a recommendation, in plain language and with the plot of each example. At least these change values: how slight a mention counts as a treatment; "no harm" against "not told"; harm done by the carer rather than the treatment; crimes around a treatment as a cost to others; a treatment that fails without harming; whether medical care inside a psychiatric or psychological work counts for that field.
2. **Correct the procedure.**
   - Give fixed codes to recipients who are not in the participant list, and fix a rule for ties in the pairing.
   - Settle the list of treatments before the portrayal pass. In the pilot, a treatment listed only by the coder whose list was not used was never judged for its portrayal.
   - Decide how disagreements are settled. The pilot had no third reader; the full round needs settled values.
   - `run.sh` counts a coder whose cost is unknown as 0 in its budget check: make it stop instead.
3. **Decide the works with Jose.** The pilot left out packets above 100 kB, so long series are untested. My estimate from packet sizes, for two coders on each sheet and no third reader:
   - without those above 100 kB: about 24 million tokens;
   - the 32 genetic series above 100 kB (up to about 770 kB): about 14 million more.
   `build.py` looks for genetic packets only in `runs/therapy/main/packets`; ten works have theirs in `runs/therapy/pilot/packets` (all below 100 kB, counted above). Make it look in both. Jose was told "about 25 million, probably more" before this was worked out, so give him the new figure and ask about the long series.
4. **Write the plan before any coding:** question, works, the main comparison and the others, how several treatments make one value per work, what counts as comparable circumstances (patient helped and not harmed, nobody else paying, with and without works that also have a harmful treatment), intervals that resample whole works, sensitivity without series, and the agreement needed. Aim at differences with their uncertainty; Jose has set no equivalence margin, and R006 recommends no equivalence test.
5. **Try the corrected sheets** on a small new sample: mostly psychiatry, plus a few long genetic series if they stay in. Do not reuse the pilot's works. Report the result to Jose. If it passes and he has agreed to points 1 to 3, launch the main round.
6. **Run it** in waves with the existing runner (`runs/codification/batch4/run_waves.sh`), which stops new waves at 70% of the 5-hour window and 92% of the week. Freeze sheets, prompt, code and plan by checksum. Add your row to `runs/codification/coordination.md` and see there what other sessions are running. Track the cost and tell Jose if it is heading past what he agreed.
7. **Analyse, review, report.** The scripts go through the `reviewing-code` skill before any figure is reported. Write the report in your folder and add a dated update to R006 in `responses.md`. Compare with R006's earlier figures and say what changed and why.

## Rules
- Use a new folder, `runs/treatments/main/` for the round and `runs/treatments/trial2/` for the new trial. Leave the pilot's folder as it is, except for shared sheets and scripts, whose pilot versions are in git.
- Coders are blind: they are not told the field, that fields are compared, how works were chosen, or any earlier value. As in the pilot, packets hold no earlier consent, outcome, success, novelty, beneficiary or fate. Facts and portrayal are coded by different agents. Launch coders only as separate headless sessions through the runner, never as subagents.
- Until the human reading of R002 is done, never name a work of R002's main round (`runs/portrayals/private/sample.csv`) together with its portrayal, in reports or in `.agent_collaboration/`. About 41 of these works are in it.
- While coders run, put no work titles or rulings in commit subjects, and do not discuss single works in `.agent_collaboration/`.
- Do not change the manuscript, v1, the settled codings, the rubric or the curator's rulings. Agents never commit. Commit when Jose asks.
- Say plainly in every report that no person has checked the coding and that all coders are the same language model.

## Done when
The main round is coded and settled, the scripts are reviewed, and the report states, for each pair of fields, the difference under comparable circumstances with its interval, how much the choices move it, and what cannot be concluded.
