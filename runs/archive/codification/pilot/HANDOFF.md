# Handoff: the codebook pilot (written 2026-12-10; status updated 2026-12-11)

## Status (2026-12-11): pilot run, results recorded, revisions applied

- **Run** 2026-12-10: six agents (A1, A2, B1, B2, T1, T2), all files valid, blindness checked in
  the transcripts. Results: `results.md` (interpretation), `comparison_tables.md` and `.json`
  (made by `compare.py`). Frozen-rule output: `computed/`.
- **Curator decisions** (2026-12-11), all applied and listed in `rulings.md` ("After the pilot"):
  - the coding fixes in `2_facts.md` (draft 9) and the evidence rule in `1_foundations.md`;
  - the portrayal fixes, `fate_just` and `identity_stance` in `3_judgements.md` (draft 6);
  - `6_tensions.md` draft 9: 5.6, 2.8, class 7 (2.2.1 is now 7.2), 2.3 widened, 2.4 poles, answers
    for every class;
  - the method in `4_analysis.md` §3: **the analysts' direct reading (two analysts plus an
    adjudicator) is the measurement; the computed rules are a check**.
- **Revised artefacts:**
  - `tension_sheet.md` was rebuilt from draft 9, with **no examples from the validation set** (the
    old sheet cited several validation works);
  - `tension_format.md` has the new answers;
  - `compute_tensions.py` and `tension_rules.md` hold the revised rules (output on the pilot
    codings: `computed_revised/`; in sample, precision 0.52 and recall 0.65 against the union of
    the analysts, 7.0 tensions per coding);
  - `compare.py` has the new slots and numbering.

## Next: the validation run

**Prepared on 2026-12-11 as stage 1 of the 100-work study: see `../study/HANDOFF.md`, which
supersedes the steps below.**


1. List the 24 validation works with their IMDb ids (from `1_foundations.md`). Check that each has
   a dossier, and note thin ones. CSI tests the anthology rule.
2. Write the validation prompts. They can be copies of `prompts/coder.md` and
   `prompts/tension_analyst.md`, with the new work lists and an output folder such as
   `validation/<agent>/`. Also write a new **adjudicator** prompt. The adjudicator reads T1's and
   T2's analyses and the dossier, never the codings, and decides each disagreement with a reason.
3. Run the agents. Then run the revised rules **unchanged** and compare, as on the pilot, against
   the adjudicated tensions.
4. Open points to watch:
   - whether the evidence change fills the portrayal traits and `method`;
   - whether `affiliation`, `patients`, `instigator`, `known_at_start` and `practice_at_end` agree
     better;
   - whether the derived portrayal still matches the site;
   - whether judgements look anchored on the coder's own facts (if so, separate the judgement
     analyst from the coder).
5. The coding documents (`2_facts.md`, `1_foundations.md`) still use some validation works as
   examples (*GATTACA*, *Lorenzo's Oil*, *The Island* and others). Only the tension sheet was
   cleaned. Decide whether that matters for the fact coders.

---

# The original handoff (2026-12-10), for the record

For a fresh session that will launch the pilot, compute the tensions and compare the results.
Read this, then `pilot/README.md`. The project's general handoff is `docs/HANDOFF.md`; the
project rules are in `CLAUDE.md` (uv; agents never commit; each agent its own folder; the curator
decides methodology; never read or commit `source_data/`, which holds copyrighted books).

## Where the work stands

The codebook for "Genetics on Screen" (fiction films and TV about genetics) is in
`agents/codification/`:

| Document | What it is |
|---|---|
| `1_foundations.md` | objectives, principles (7: three layers of rising inference; a slot must be answerable without knowing any tension), the coding and the analyses, glossary (coder · analyst) |
| `2_facts.md` (draft 9 since 2026-12-11) | the fact coding: participants, actions (agent → act → patient, consent, purpose, motive, success, outcomes, beneficiary, defies), relations, context |
| `3_judgements.md` (draft 6 since 2026-12-11) | the value judgement analysis: endorsed · condemned · contested · unmarked · not_judged, a minimum set always judged, fate_earned, scientist ethics, `central_conflict` (§3.5), portrayal rule (§4) |
| `4_analysis.md` | what is computed; §3 is the method for elemental tensions (computed, found directly, compared; no gold set; checks against bias) |
| `5_prototypes.md` | prototypical stories (references; compounds of tensions) |
| `6_tensions.md` (draft 9 since 2026-12-11) | the elemental tensions, formerly "atoms": seven classes, modes, answers, "In the coding" indicators |

Reviews and curator decisions are in `round2/` (`reviewer_atoms/`, `reviewer_coverage/`,
`reviewer_types/`) and `atom_ideas.md` (the curator's own notes).

## Curator decisions that shape the pilot

- **Three layers:** facts (coders), value judgements and tensions (analysts, part of the analysis
  pipeline). Tensions and prototypes are results, never coded labels.
- **Blindness:** fact coders and judgement analysts never read the tensions, the prototypes, the
  sheet, the rules or the tension analysts' work; tension analysts never see the codings.
- **`central_conflict`:** one sentence written by the fact coder on first reading the dossier,
  before any coding, never changed.
- **No gold set:** the curator does not label works, so as not to bias the result; the analysts
  must be free to find tensions nobody listed; the curator judges the results.
- **In the pilot, each fact coder is also the judgement analyst of its own works** (cheaper; to be
  separated later if the judgements look anchored on the coder's own facts).
- **The tension rules are frozen** at the commit that contains this file. Compare them unchanged
  with the tension analysts first and record the comparison; revise only after that, then test on
  the validation set (the 24 works listed in `1_foundations.md`).

## Launching (six agents, in parallel, background)

Use the Agent tool, `general-purpose`, `run_in_background: true`. Prompts are in
`pilot/prompts/`; substitute the placeholders. The works are in `pilot/format.md` ("The 20 works").

| Agent | Prompt | Works |
|---|---|---|
| A1, B1 | `coder.md`, `{AG}` = A1 / B1 | tt0017621, tt0220107, tt0076210, tt0083658, tt0093815, tt0708806, tt0751116, tt0110216, tt0114508, tt0117108 |
| A2, B2 | `coder.md`, `{AG}` = A2 / B2 | tt0130423, tt0190641, tt0345061, tt0335121, tt1244659, tt1216520, tt1598778, tt1756750, tt2798920, tt2758950 |
| T1, T2 | `tension_analyst.md`, `{TA}` = T1 / T2 | all 20 |

Pass only the prompt text below the `---` line of each prompt file. The agents write into
`pilot/<agent>/`. In earlier rounds, subagents could write JSON into their folders, but some could
not write report files (the harness refused); the prompts tell them to put `feedback.md` in their
final message if so: save it yourself. Note that `.gitignore` ignores any folder named `review`.

## After the run

1. Validate every JSON (parse; vocabulary spot checks; minimum set present).
2. Computed tensions: `uv run agents/codification/pilot/compute_tensions.py agents/codification/pilot/A1 agents/codification/pilot/A2 agents/codification/pilot/B1 agents/codification/pilot/B2 --out agents/codification/pilot/computed`.
   A smoke test on `prototype_test/` found about 8 tensions per coding: probably too liberal.
3. Write `pilot/results.md`:
   - agreement between coders A and B per slot (Krippendorff's α; units: participants and
     relations matched by name, actions aligned by order and act), and per judgement;
   - T1 against T2: tensions present, mode, answer (agreement per tension);
   - computed (per coder) against T1/T2: precision and recall per tension, mode, answer;
   - `central_conflict` sentences (A and B) grouped and mapped to tensions; those that fit none;
   - new tensions proposed by T1/T2;
   - the coders' and analysts' feedback, summarised and ranked.
4. Report to the curator; propose revisions; change nothing in the rules or the rubric without
   the curator's decision.

## Open items for the curator (not blocking the pilot)

- A value `norm` for `defies` (a custom or social expectation defied, e.g. gender roles, 5.5).
- `4_analysis.md` needs its rewrite (population, axes, the scientist types: see
  `round2/reviewer_types/report.md`).
- Makers' intent: postponed.
