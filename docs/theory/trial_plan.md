# Trial plan: improving the coder sheets in rounds

Draft 1 (2026-12-15). A proposal for the curator. It says how the coder sheets of
`pipeline_spec.md` are written, tested and improved in rounds until they are reliable and valid,
and how the result is validated. It replaces decision 15 of `6_tensions_and_violations.md` ("re-run
stage 3's 23 works blind").

## 1. The idea

Two independent sheets are written for a pass. Each is used by two coders on the same works. The
coders of each sheet then improve it, in the light of the objectives and of where they disagreed.
The improved sheets are used in a new round on fresh works, and so on, while the outcomes keep
improving.

Four safeguards keep the loop honest (§3–§6): validity is measured beside agreement; reliability is
measured within a sheet, and the sheets compared with each other; fresh works each round, with
anchors and a held-out set; one layer at a time.

## 2. A round

```
sheet A ──► coders A1, A2 ──┐                ┌──► editor A ──► sheet A′
                            ├──► comparison ─┤
sheet B ──► coders B1, B2 ──┘   (script)     └──► editor B ──► sheet B′
                                    │
                                    └──► report to the curator ──► rule changes decided
```

1. **Code.** Coders A1 and A2 code the round's works with sheet A; B1 and B2 with sheet B. Each
   coder works alone, in its own folder, and never sees another coder's output or the other
   sheet.
2. **Validate and compare.** A script checks every output against its format (format errors are
   returned to the coder, never counted as disagreements), then computes the measures of §3.
3. **Improve.** One editor per sheet reads its own two coders' outputs, their `doubts`, the
   disagreements between them and the design documents, and writes the improved sheet and a list
   of proposed rule changes (§5). Editor A never sees team B's work, and the reverse, so the two
   lineages stay independent.
4. **Review.** I check each improved sheet against the design documents (no rule added, changed or
   lost silently) and report to the curator: the measures, a sample of disagreements, and the
   proposed rule changes. The curator decides the rule changes; accepted ones go into the design
   documents and `docs/rulings.md`, and into both sheets.
5. **Next round** on fresh works with sheets A′ and B′.

## 3. Measures

**Reliability, within each sheet** (Krippendorff's α between its two coders):
- conflicts: presence per entry code; presence per kind (a hesitation between MT-D1 and MT-D3
  still agrees on D) and per family; the answer and `borne_out` of the entries both found; the
  bearers of each pole;
- judgements: per element both judged; per derived value (portrayal, stances);
- tags: per tag.

**Convergence, across the sheets:** the same measures between team A and team B (each team's two
coders pooled). Two independently written sheets that converge measure what the design documents
mean, not an accident of wording; sheets that diverge show which rules the documents leave open.

**Informativeness**, so that agreement is not bought by saying less:
- entries per work, and their spread over families and kinds;
- the spread of answers (the share of `open`, `contested`, `unmarked`, `none`);
- recall of `central_conflict`: how many of the sentences written blind are found among the entries;
- new entries proposed in free text.

A sheet whose α rises while its informativeness falls has not improved.

**Validity:** the curator reads a sample each round (about three works, chosen where the teams
disagree most) against the dossier; tags are checked against a small reference set the curator
marks (`pipeline_spec.md` §6); the derived portrayal is compared with the site and with
`analyst_reading`.

**Cost:** tokens per work and pass, logged for sizing the full run.

## 4. Works

| Set | Size | Use | Drawn from |
|---|---|---|---|
| **anchors** | 4 | coded in every round, so that rounds can be compared | stage 3's control group (works where everything agreed) |
| **round works** | about 8 per round, never reused | the works each round is coded and improved on | the 100-work study (`runs/archive/codification/study/works.md`), works not named in any design document or sheet |
| **held-out** | 6 | the final test only, never seen by any coder, editor or sheet | the study's works not named anywhere, drawn first and set aside |

The draw is made by a script with a fixed seed, stratified so that each set mixes films and
episodes, decades, and the scope groups (genetics plot themes, eugenics, nature against nurture),
and includes at least one series coded in units. The curator reviews the draw before round 1.
Works that a design document cites as an example (marked **ex** in the study plans) are never round
works or held-out works: the sheets may cite them.

## 5. What an editor may change

| May change freely | Proposes to the curator |
|---|---|
| wording, order, layout; the decision key's questions and their order; examples and near-miss pairs; what goes in the core sheet and what in an appendix; field names and the shape of the format, if the content is the same | any change of rule: a new or removed value, a changed definition, a new test that changes what is coded, a changed threshold, a changed carry-over |

Each improved sheet keeps the traceability of `pipeline_spec.md` §3: every rule carries the
section of the design document it comes from. A rule with no source is a proposed rule change.

**Triage of proposals.** An editor may propose a rule only if the problem appears in at least two
works, or in both teams' feedback, **and** the rule would change an entry's code or kind.
Everything else goes to the coder's judgement with a `doubts` line, or at most a clarifying line.
Dropping an unreliable field the analysis does not need is preferred to writing rules to rescue
it. Residual disagreement on edge cases is accepted: the target is α 0.8 (§8), not 1.0.

## 6. One layer at a time

Conflicts are read from the facts, and judgements from the conflicts, so a disagreement could start
in an earlier layer. In the improvement rounds each layer is isolated:

| Loop | Coders read | Starts |
|---|---|---|
| **conflicts** | dossier + one shared fact coding per work | round 1 |
| **judgements** | dossier + the shared facts + one adjudicated set of conflicts per work | when the conflicts loop has run at least one round |
| **tags** | dossier (+ the shared facts, for the derived tags) | any time, in parallel |

**The shared fact coding.** The round works and anchors were all coded in stage 2 or 3 under
`2_facts.md` draft 13, which is still current: the existing fact coding of one coder per work is
used, and not re-coded. The facts sheet itself is tested in the final run (§8), where reliability
is measured at the level the later passes use (`pipeline_spec.md` §6).

**The adjudicated conflicts** for the judgements loop: an adjudicator reads the four conflict
codings of a work and the dossier, and settles one set of entries, recording why. The adjudicator
works from the design documents, not from either sheet.

## 7. Coders and models

- Every coder, editor and adjudicator is a separate agent, with its own folder, never committing
  (`CLAUDE.md`).
- **Coders load only their sheet, its format, the dossier and the shared inputs**, never the design
  documents. Sheet writers, editors and the adjudicator read the design documents.
- **Model diversity:** two coders of the same model share its biases, which inflates α. From round
  2, in one team per round, the second coder is a different model; if α drops sharply, the
  agreement was partly the model's.

## 8. Stopping, and the final run

**Stop the rounds** for a pass when any of these holds:
- the targets are met: conflicts α ≥ 0.8 at the kind level and ≥ 0.67 per entry code, with
  informativeness not below round 1's; judgements α ≥ 0.67 per element and ≥ 0.8 on the derived
  portrayal; tags α ≥ 0.8;
- α and informativeness have not improved for two rounds;
- four rounds have run.

**The final run**, on the held-out works, end to end: facts with the revised facts sheet (two
coders), then conflicts, judgements and tags, each with both final sheets and two coders. It
measures the reliability of the whole pipeline, compares the derived portrayal with the site and
the analysts' readings, and gives the curator the choice: sheet A, sheet B, or a merge of the two.
The chosen sheets are frozen for the full run (`pipeline_spec.md` §8).

## 9. Round 0: preparation

1. **Draw the work sets** (§4); the curator reviews them.
2. **Write sheets A and B for conflicts**, by two agents working apart from the same design
   documents and `pipeline_spec.md` §3, each with its format.
3. **Write sheets A and B for tags**, after the tag vocabulary is reviewed (`pipeline_spec.md` §4).
   The judgement sheets are written when the judgements loop starts.
4. **Scripts:** `code/validate_coding.py` (formats, vocabularies, cross-references) and a
   comparison script for the measures of §3, adapted from `runs/archive/codification/study/compare.py`.
5. **Check the sheets** against the design documents; then round 1.

Files: everything under `runs/codification/trials/round<N>/<agent>/`, the sheets under
`docs/agent_docs/sheets/A/` and `docs/agent_docs/sheets/B/`, each round's report in
`runs/codification/trials/round<N>/report.md`.

## 10. Decisions for the curator

1. The round structure: two sheets, two coders each, an editor per sheet, the curator deciding rule
   changes (§2, §5).
2. The measures, with informativeness and the curator's sample beside α (§3).
3. The work sets: 4 anchors, about 8 fresh works per round, 6 held out (§4).
4. One layer at a time, starting with conflicts, on the existing fact codings (§6).
5. A different model for one coder from round 2 (§7).
6. The stopping rule and its targets (§8).
7. This plan replaces decision 15 of `6_tensions_and_violations.md`.
