# Pipeline spec: the coding passes, their sheets and outputs

Draft 1 (2026-12-15). A proposal for the curator. It says what each pass of the coding does, who
does it, what it reads and writes, and how its sheet is made. The design documents
(`1_foundations.md`, `2_facts.md`, `docs/theory/6_tensions_and_violations.md`,
`3_judgements.md`, `layers_design.md`) stay the source of every rule. The coder sheets are compiled
from them and add no rule of their own.

## 1. Aims

- **Reliable:** two coders give the same values. Required above all for conflicts, judgements and
  tags; facts are segmented differently by different coders, so their reliability is measured at
  the level the later passes use (§6).
- **Valid:** the values record the creators' view and the right tags.
- **Small:** each pass loads only its own sheet, and writes codes and ids, not prose.

## 2. The passes

| Pass | What it records | Reads | Writes | Who |
|---|---|---|---|---|
| 0. Scope | groups, prominence: what enters the corpus, and which titles are coded | dossier | the entry's `scope` | `0_scope.md`, applied by the scope tagging (`runs/archive/scope_tagging/brief.md`) |
| 1. Facts | `central_conflict` first (blind), then participants, actions, relations, context, coding notes | dossier | `<id>.facts.json` | one coder per work; two in calibration |
| 2. Conflicts | MV, NV, MT, WK, AC entries, with bearers and evidence | dossier, facts | `<id>.conflicts.json` | two analysts per work, and an adjudicator where they differ |
| 3. Judgements | element judgements (carried, overridden, judged), fates, changes, directions, `analyst_reading` | dossier, facts, adjudicated conflicts | `<id>.judgements.json` | one analyst per work; two in calibration and trial |
| 4. Tags | the work-level tags no other pass records (§4) | dossier | `<id>.tags.json` | a cheap model; two in calibration; a spot-check by Claude |
| 5. Derived (a script) | stances, derived tags, the portrayal count (a check on the judged portrayal), agreement statistics | all the above | `<id>.derived.json`; reports | `code/`, no model |

Order: 1 → 2 → 3, each after the one before for the same work. Pass 4 is independent and can run at
any time, in parallel. Pass 5 runs last, and again whenever a rule of derivation changes; it needs
no re-coding.

## 3. One sheet per pass

Each pass has one **sheet** (the instructions) and one **format** (the output schema with one short
example). Together they are the only documents its agent loads, apart from the dossier and the
earlier outputs of the same work.

| Sheet | Compiled from | Target size |
|---|---|---|
| `docs/agent_docs/sheets/facts.md` + `formats/facts.json` | `2_facts.md`, `1_foundations.md` (principles, evidence, units), `central_conflict` | ≤ 300 lines |
| `docs/agent_docs/sheets/conflicts.md` + `formats/conflicts.json` | `6_tensions_and_violations.md` Part II, the creators' view | ≤ 250 lines |
| `docs/agent_docs/sheets/judgements.md` + `formats/judgements.json` | `3_judgements.md` Part II, the creators' view | ≤ 250 lines |
| `docs/agent_docs/sheets/tags.md` + `formats/tags.json` | the tag vocabulary (§4) | ≤ 100 lines |

**How a sheet is written:**
- **A decision key first:** ordered yes/no questions, the most reliable question first.
- **Closed lists with defaults;** every slot has its sentinel.
- **Tables over prose.** One line per rule; no reasons, history or sources (they stay in the design
  documents).
- **Contrastive examples:** near-miss pairs ("this is MT-D1; this nearly identical case is
  MV-freedom, because …"), at most one or two per hard boundary.
- **The creators' view** in about 20 lines (the cues and the five rules), in the conflicts and
  judgements sheets.
- **Appendices read on demand:** the core sheet holds the key, the table of all entries and the
  tests; the detail of a family (an entry's typical situations) sits in an appendix the agent reads
  only when the key sends it there.
- **Traceability:** each rule of a sheet carries the section of the design document it comes from
  (e.g. `[6 §10]`), so a disagreement can be traced to its rule and a rule changed in one place.

**Keeping them in step:** a rule is changed in the design document, recorded in
`docs/rulings.md`, and then the sheet is recompiled. Sheets are frozen during a run.

## 4. Tags

The tag vocabulary was reviewed by the curator on 2026-12-16 (`tags_review.md`, the full list): one
vocabulary in four groups, **genetics themes** (23), **content** (22: creatures, people and
institutions, settings and plot devices), **audience and format** (7) and **genre** (Wikidata,
joined, not coded). Each tag sits in one group; a content tag applies only when the element is
central; tags below about 30 titles are dropped or merged (`nazi` and `real_science` are kept for
their importance). Tags are needed in full only for the fully coded titles.

**Rule: derive a tag when another pass, or the site's metadata, already records it; code only the
rest.** A derived tag costs no tokens and is as reliable as what it comes from. Deriving from facts
is robust even though facts are segmented differently: a tag asks whether *any* action of the work
has a feature, which does not depend on how the actions were split.

| Derived from | Tags |
|---|---|
| facts, `technique` | `cloning`, `genetic_engineering`, `mutants` (mutagenesis, spontaneous), `predictive_testing` (molecular test in a selection or prediction), `dna_identification`, `gene_therapy` (biologic or engineering on a patient to treat), `evolution`, `engineered_pathogens` |
| facts, `trait`, `purpose`, `social_axis`, kinship | `hereditary_disease` (trait disease), `eugenics` (selection for a population, eugenic `by_heredity` acts), `genetic_discrimination` (social axis, or acts barring by heredity), `human_enhancement`, `donor_conception` |
| facts, context | `based_on_true_story` (`based_on_real_events`), `dystopia` (a regime normalised, with access unequal or imposed, in any period), `anthology` (`coding_basis`) |
| conflicts | `nature_nurture` (an AC-H1 entry) |
| facts, `experimental` | `human_experimentation` (a research act on a person without valid consent, or harming them); `animal_experimentation` (the same, with animals) |
| site metadata | `silent`, `short`, `tv_film`, `miniseries` (year and sound, runtime, title type); `animated`, `anime` (Wikidata genre `animation`; `anime` when Japanese) |
| coded in pass 4 | `nazi`, `engineered_creatures`, `heredity`, `bioweapon`, `pandemic`, `gmo`, `real_science`; the content tags (creatures, people and institutions, `outer_space`, `post_apocalyptic`, `courtroom`, `escape`) |

Each derived tag is checked once, in calibration, against the same tag coded by hand; a mapping
that disagrees is fixed or the tag moves to pass 4.

### What the rubric held, and where it is now

Everything the site's rubric (`docs/agent_docs/evaluate_titles.md`, v6) produced is produced by the
pipeline, so that the rubric is no longer needed by any pass:

| Rubric | In the pipeline |
|---|---|
| What counts as genetic; groups; prominence and their rulings | pass 0, `0_scope.md` |
| Which titles are evaluated (genetics plot themes and eugenics) | pass 0 decides which titles are coded in full: genetics plot themes, eugenics and nature against nurture (`0_scope.md` §3) |
| Practitioners: who counts, `role`, `research_purpose`, `purpose_valence`, `framing`, `affiliation`, `rationale` | derived in pass 5 from facts and judgements (`3_judgements.md` §15.4) |
| `intervention_outcome` | derived from the facts' outcomes (`3_judgements.md` §15.4) |
| `overall_portrayal` and its rulings (what the genetics leads to and the ending's tone, the main topic, good against bad genetics, good people tempted, hollow happy endings, happiness built on deception, sympathy for products, prejudice without genetics) | judged by the analyst (`3_judgements.md` §14.6); the rulings are worked readings of §14.4 |
| Nature against nurture's answer | derived from AC-H1 (`3_judgements.md` §15.4) |
| `themes` | tags, derived or coded (above) |
| `confidence` | derived from `coding_basis` |
| `sources` (pages fetched by the evaluator) | the dossier, which already cites its sources (`1_foundations.md`, Evidence) |
| `amendments` to the plot and genetics summary | `amendments` in the facts (`2_facts.md` §6) |
| Blindness: never open `works/entries/` or other evaluators' output | `1_foundations.md`, Evidence |
| Series rated as a whole | each entry is a work valued on its own; a series entry coded in units pools them (`1_foundations.md`, Units) |

Once the trial has validated the derived values, they replace the rubric's on the site; the change
of the site's fields goes through the session that manages the site. Open points of the
derivations were settled on 2026-12-15 (`docs/rulings.md`).

## 5. Outputs

One JSON file per work and pass, no `null` (sentinels instead), lists for every slot that takes
several values, every reference an id (participant id, action `order`, entry code with its
`conflict` label). Schemas in `formats/`. A script, `code/validate_coding.py`, checks every file
against its schema, the vocabularies and the cross-references (an entry citing an action that does
not exist; a carried judgement whose entry is missing) before any agreement is computed, so that
format errors never count as disagreements.

| File | Top-level fields |
|---|---|
| `<id>.facts.json` | `central_conflict`, `participants`, `actions`, `relations`, `context`, `coding_notes`, `proposals` |
| `<id>.conflicts.json` | `entries`: each with `code`, `conflict`, the poles (good or duty or way, whose, `at_stake`), `bearers` per pole (or violator and victims), `evidence` (actions, relations, dossier lines), the answer, `borne_out` where it applies, `mode`, `centrality`, the family's own fields; `doubts` |
| `<id>.judgements.json` | `judgements` (element, value, `source`, entry or evidence, reason), `fates`, `changes`, `directions`, `analyst_reading`, `doubts` |
| `<id>.tags.json` | `tags` (each with one line of evidence), `proposals` |
| `<id>.derived.json` | `science_valence`, `overall_portrayal`, `what_makes_us`, `identity_stance`, `scientist_ethics`, derived tags |

## 6. Reliability and validity

**Measured** (Krippendorff's α):
- **conflicts:** per entry code (presence), at the kind level too (a hesitation between MT-D1 and
  MT-D3 still agrees on D), and per answer;
- **judgements:** per judged element that both analysts judged, and on the derived values;
- **tags:** per tag;
- **facts:** at the level the later passes use (per participant role and per work-level feature,
  such as "any cloning act"), not per action, since segmentation differs.

**Thresholds:** α ≥ 0.67 to keep a field as it is; below that the key is sharpened or the field
merged up a level (`1_foundations.md`). Aim at 0.8 for conflicts and tags.

**Validity:** the curator reads every disagreement and override in calibration; tags are checked
against a small reference set the curator marks (tags are low-inference, so a reference set does not
bias what the analysts may find, unlike tensions, for which there is no gold set); the derived
portrayal (the analysts' judgement, `3_judgements.md` §14.6) is compared with the site, with the count of §14.5 and with the curator's readings (`runs/codification/trials/judgements/curator_readings.md`); `central_conflict` is compared with
the entries.

## 7. Cost

- **Batches:** each agent run codes several works with the sheet as a fixed first part of its
  context, so the sheet is read once and cached; only the dossiers and outputs change.
- **Compact output:** codes and ids; a reason line only where required (overrides, doubts, tag
  evidence).
- **The right model for each pass:** the strongest for conflicts and judgements; a cheaper one for
  tags; facts to be tried with both in calibration.
- **Measured:** tokens per work and pass are logged in calibration, to size the full run.

## 8. Steps

1. **The curator approves this spec** (§9).
2. **Conflicts sheet and format** (the core; the judgements read them).
3. **Judgements sheet and format.**
4. **Tag sheet and mapping** (with the review of `runs/archive/tags_vocabulary_draft.md`).
5. **Facts sheet revised** from `runs/archive/codification/pilot/format.md` and `runs/archive/codification/pilot/prompts/coder.md`: `central_conflict`
   moved in; anything the derived tags need.
6. **`code/validate_coding.py` and the derivation script.**
7. **Calibration:** about 10 works from the validation set, two coders per pass; α per field;
   every disagreement read; keys fixed, not coders.
8. **The trial** (decision 15 of the conflicts document): the 23 works of stage 3, blind, with the
   revised sheets; it also revalidates the portrayal.
9. **Freeze** the sheets for the full run.

The old pilot sheets (`runs/archive/codification/pilot/tension_sheet.md`, `runs/archive/codification/pilot/tension_format.md`, `runs/archive/codification/pilot/format.md`,
`runs/archive/codification/pilot/prompts/`) stay for the record and are replaced by `docs/agent_docs/sheets/` and `formats/`.

## 9. Decisions for the curator

1. The six passes and their order (§2), with two analysts per work for conflicts always, and for
   judgements and tags only in calibration and the trial.
2. One sheet and one format per pass, compiled from the design documents, with the size targets of
   §3.
3. Tags derived where another pass records them, and the rest coded in a pass of their own (§4).
4. The tag vocabulary: the rubric's themes and the draft content and audience tags reviewed together
   as one list, with the derived ones marked.
5. Everything the rubric produced is now produced by the pipeline (§4, "What the rubric held"):
   scope in `0_scope.md`, the evaluation fields derived (`3_judgements.md` §15.4), the portrayal
   rulings in `3_judgements.md` §14.4; the derived values replace the rubric's on the site after
   the trial.
6. Facts' reliability measured at the level the later passes use, not per action (§6).
7. A small curator-marked reference set for tags (§6).
