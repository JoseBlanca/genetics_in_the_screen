# Handoff: running the codebook pilot (written 2026-12-10)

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
| `2_facts.md` (draft 8) | the fact coding: participants, actions (agent → act → patient, consent, purpose, motive, success, outcomes, beneficiary, defies), relations, context |
| `3_judgements.md` (draft 5) | the value judgement analysis: endorsed · condemned · contested · unmarked · not_judged, a minimum set always judged, fate_earned, scientist ethics, `central_conflict` (§3.5), portrayal rule (§4) |
| `4_analysis.md` | what is computed; §3 is the method for elemental tensions (computed, found directly, compared; no gold set; checks against bias) |
| `5_prototypes.md` | prototypical stories (references; compounds of tensions) |
| `6_tensions.md` (draft 8) | the elemental tensions, formerly "atoms": six classes, modes, answers, "In the coding" indicators |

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
