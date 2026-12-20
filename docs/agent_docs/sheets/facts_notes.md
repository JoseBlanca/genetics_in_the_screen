# Facts sheet: writer's notes

Sheet: `docs/agent_docs/sheets/facts.md` (220 lines), `docs/agent_docs/sheets/facts_format.md`, `docs/agent_docs/sheets/facts_appendix_examples.md`
(87 lines). Compiled 2026-12-16 from `2_facts.md` draft 13 and the rulings to that date.

## 1. Sources

| Sheet part | Compiled from |
|---|---|
| §0 ground rules | `1_foundations.md` principles 4 and 6, Evidence; rulings "Structure", "After the pilot" (evidence) |
| §1 order of work | `pipeline_spec.md` §2 (pass 1), §8 step 5; `3_judgements.md` §6; rulings 2026-12-10 |
| §2 central_conflict, units | `3_judgements.md` §6 (moved in); `1_foundations.md` Units; rulings after stage 2 (units); reports judgements rounds 1–2 §3 (units not visible) |
| §3 thread, segmentation | `2_facts.md` §3 S1–S11; rulings trial round 2 (made beings, conception), stopped stage 2 C12, 2026-12-11 (S8) |
| §4.1 traits, changes | `2_facts.md` §1, §1.1; rulings "Participants", stage 1 and 1b (portrayal traits, labels) |
| §4.2 abstract participants | `2_facts.md` §1.2; rulings stopped stage 2 C6, C8, C19; pilot `format.md` (`built_to_test`) |
| §4.3 `story_end` | new (§4, F1); `2_facts.md` §1 last paragraph and S9; `3_judgements.md` §12 |
| §5.1–5.2 act | `2_facts.md` §2.3 and its key; rulings after the pilot, stage 1, 1b, stopped stage 2 (C9, C11) |
| §5.3 agent | `2_facts.md` §2.2 |
| §5.4 genetic, technique, trait | `2_facts.md` §2.4–2.5; rulings after stage 2 (biological agents) |
| §5.5 further slots | `2_facts.md` §2.4–2.5 (`by_heredity`, `by_omission`, `defies`, `expression`, `stance`); `experimental` new (F6) |
| §5.6–5.8 | `2_facts.md` §2.6–2.10 |
| §6 relations | `2_facts.md` §4; rulings after the pilot (`known_at_start`), stopped stage 2 C10 |
| §7 context | `2_facts.md` §5; rulings stage 1 (regime, practice_at_end) |
| §8 coding notes | `2_facts.md` §6 |
| format | pilot `format.md` (facts part), `pipeline_spec.md` §5 |
| appendix | `2_facts.md` §7 (both examples, updated to the new slots); near misses from the rules' own examples and well-known films |

## 2. Dropped or merged rules

Dropped (not needed by a coder, or belonging to another pass):
- Design discussion, history and justification throughout (dates, "stage 1b", why a slot exists,
  the "created-being tree is recovered from…" note, "this is how nature-nurture stories enter the
  thread", "the factual core of determinism").
- `2_facts.md` §2.2: "its judgement is `endorsed`" for a statement by `the_work`: a judgement rule,
  for the judgements pass (it is in `3_judgements.md`).
- `1_foundations.md` Evidence: critics' labels "are evidence for the value judgement analysis":
  not addressed to coders.
- `1_foundations.md` Units, pooling of units, and work sets: the scripts and the analysis do them,
  not the coder.
- Several illustrations, to save lines: Caesar's mind, the Jem'Hadar life stage, *Defending Jacob*
  (`contested` agent), *Contagion*'s fraudster (S1 e), the Daleks (moral hesitation; the incubators
  remain as an example of technique `none`), *Godsend* (`secret_to_others`), "as presented and
  raised" for `gender`.
- The map of terms and the glossary.

Merged:
- Declining a test or intervention, leaving someone in peril, and the doctor who decides not to
  treat (`2_facts.md` §2.3, three paragraphs) → one row of §5.2, extended by F4.
- S4 and S5 → one row. The scientist traits `life_outside_work` and `method` → one row. The five
  portrayal traits, their basis and label rules → one row.
- The "who is listed" rules (pilot ruling) and roles → one table with consent (§5.6).

## 3. Changes to fields and values (for the scripts)

| Change | Where | Detail |
|---|---|---|
| **moved in** `central_conflict` | top level | a string; it was in `<id>.judgements.json` in the pilot |
| **added** `units` | top level | `[]`, or `{"label", "kind": "arc"·"episode", "central_conflict"}` per unit (the judgements formats ask for `kind`, which the facts did not record: A notes 15) |
| **added** `amendments` | top level | in `2_facts.md` §6 but missing from the pilot format |
| **added** `story_end` | concrete participants | list of `{"action": order, "fate"}`; `fate`: `death` · `transformation` · `captivity` · `freedom` · `gain` · `loss`; `[]` default |
| **added** `units` | every participant | unit labels; `["not_applicable"]` outside units |
| **type change** `narrative_role` | participants, works in units only | a list of `{"unit", "value"}`; a plain value elsewhere |
| **added** `experimental` | actions | `yes` · `no` |
| **always present** `unit` | actions | `not_applicable` outside units (the pilot format wrote it only in units) |
| **added key** `unit` | `practice_at_end` entries, works in units | |
| no value renamed or removed | | all names and values of draft 13 kept |

Meaning changes with no new name: technique `cloning` and `evolution` (F3, F5), the declined help
keeps its technique (F4), the `access` key (F7), `audience` `family` narrowed (P1).

**Script updates needed:**
1. `derive_common.py` `Facts.narrative_roles` puts `narrative_role` into a set: a per-unit list of
   dicts raises an error. Read the unit's value; `minimum_set(unit)` should use it.
2. `derive_tags.py`: `human_experimentation` / `animal_experimentation` can read `experimental`
   (F6 and P7). The `mutants` rule's `unexplained` clause stays valid.
3. Validator: `story_end.action` exists and the participant is a patient or agent of it; a
   participant's `units` match its actions' units.
4. The judgements sheets' "the action that ends a participant's story" can now point to
   `story_end`; their fates' `ending_action` should equal it.

## 4. The item-4 fixes, case by case

| # | Work (plot) | What the coding had | Rule that failed | New rule |
|---|---|---|---|---|
| F3 | *Annihilation* (tt2798920): a biologist enters the Shimmer, an alien zone that "refracts DNA"; her husband returns from it as a double, and a humanoid forms from a drop of her blood | the doubles made by `create`{`unexplained`}, though coded `genetic_status: clone` | §2.5: `unexplained` = "genetics is named, no mechanism given"; `cloning` read as a laboratory method | technique names the kind of operation by its result, whoever performs it: a `create` whose product is a genetic copy takes `cloning` (+ `unexplained` if no mechanism) (§5.4) |
| F4 | *The Good Fight* "The End of a Saturday" (tt21209692): a boy with sickle cell is refused a CRISPR trial (too young), the FDA will not fund it, and the NIH appeals a ruling to pay | the refused funding coded `care`{`none`} stopped (genetic only `by_heredity`); the refused trial place a `reject` | §2.3: the declined help says nothing of technique; step 3 makes "refusing a place" a `reject` | a declined act keeps the technique, trait and purpose of what is declined: `care`{`engineering`; `disease`}, `heal`, stopped; a treatment refused in any form (the treatment, its funding, its trial place) is a declined help, never `reject` (§5.2) |
| F7 | *Never Let Me Go* (tt1334260): in an alternative England, cloned children are raised at a boarding school to give their organs and die young; everyone else receives the transplants | `access: universal` | §5 `access` asks only "who can get the technology" | key: done to people who cannot refuse it → `imposed`, even when the benefits reach all; then `unequal`; then `universal` (§7). With `regime: normalised` the derived `dystopia` follows |
| F5 | *Eureka* "What About Bob?" (tt1232285): a contaminated water supply turns a sealed biosphere's residents into snake-men; the scientists diagnose "atavism, evolution in reverse" and reverse it with a DNA-coated bullet | `modify`{`mutagenesis`} only | §2.5 defines `evolution` as selection over generations | `evolution` also for change the work frames as evolution, accelerated or reversed in a body; several techniques may hold (§5.4) |
| F6a | *Okja* (tt3967856): a company engineers "super pigs" for meat; in its lab Okja is forcibly bred and flesh is cut from her for a taste test | one `use` with purpose `reproduce`, `food`; nothing marks research | the experiment rule (§2.3 step 5) covers "testing an intervention", not tests of a product on an animal; purpose "the immediate use" led to `food` | new slot `experimental` (a being used as a research subject or given an untested intervention); purpose `know` added when knowing is an aim (a taste test) (§5.5) |
| F6b | *Looking for Eternity* (tt0098107): a fertility doctor secretly clones a dead couple's frozen embryos, against the grandfather's wish, to test a theory of immortality; the clinic also gives couples unapproved drugs | the cloning has purpose `know`, the embryos `source`, `proxy_deceived`; the IVF has none | the facts were nearly right; the tag's derivation requires an MV-dignity or MV-welfare entry, and the conflicts coded MT-C1 answered `open`. The IVF with unapproved drugs is not marked as research | `experimental: yes` on both acts (§5.5 names "unapproved drugs given to IVF patients" and research within a making); the derivation needs a facts route (P7) |

## 5. Proposals for the curator

| # | Proposal | Grounds |
|---|---|---|
| P1 | **Drop `audience`.** | No tag reads it (`children_family` and `teen` dropped, `tags_review.md`); no sheet or script reads it. It misfired in the tags trial: `family` for *Stargate SG-1*, *Hawaii Five-O*, *The Lost World*. Until you decide, the sheet narrows `family` to works the dossier says were made for children and adults together, and sends general audiences to `adult` |
| P2 | **Drop the five portrayal traits (`manner`, `practical_sense`, `warmth`, `fixation`, `mental_state`) with `trait_basis`, and `method` and `life_outside_work`.** | Filled for 0.3–0.7% of participants with a person's mind in stage 3 (`method` 0 of 415, `life_outside_work` 3 of 415); their α of 0.9 is agreement on absence. No sheet or script reads them; only `4_analysis.md` §2.4 (an early draft, agent types) names them. The 2026-12-11 label ruling did not raise the fill rate. Keep `attitude_to_own_work` (filled 27 times, read by the MT appendices) |
| P3 | **Drop `prominence` from the facts**; join it from pass 0. | Pass 0 (`0_scope.md`) records it; α 0.48 in stage 3; nothing downstream reads the facts' value (S11 uses `coding_basis: minor`) |
| P4 | **Drop `gender` and `close_to`.** Lower priority: `twin_of`, `rival_of`, `real_person`. | Nothing reads `gender` or `close_to`. `twin_of` and `rival_of` were read only by the retired `6_tensions.md`; `real_person` only by the agent-types note of `4_analysis.md` |
| P5 | **`practice_at_end`: keep or drop.** | α 0.39–0.40 in stage 3, the least reliable context slot. Read as a cue of framing by both judgements sheets and listed among `4_analysis.md`'s clustering indicators; the conflicts now record each violation's outcome. If kept, the sheet's definitions are the clearest rule I could give |
| P6 | **`known_at_start`** (α 0.47) stays: the MT and AC appendices point to it. Watch it in calibration | |
| P7 | **Derive the experimentation tags from the facts**: an `experimental: yes` act with a person (or animal) patient whose consent is not `agreed` or `proxy`, or with a harm outcome; or the current MV route. | *Looking for Eternity* (F6b) is a tension in the conflicts (MT-C1, open), so the MV route misses it, though the tag reads "without valid consent or ethically questioned". Whether the tag needs the work's condemnation is for you |
| P8 | **Declined acts and practitioners.** | With F4, an agent who refuses a gene therapy is the agent of a genetic `care` (as before, through `by_heredity`): the script makes it a `deployer`. Proposal for the script: an agent whose only genetic acts are its own refusals (`success: stopped`, the agent declining) is not a practitioner. (*The Good Fight*: the FDA and the NIH refuse to fund the therapy) |

### Decisions (curator, 2026-12-16)

P1 dropped. P2 kept: the curator wants the scientist portrayed as far as possible; a better way to
obtain it is to be designed. P3 dropped. P4: `gender` kept; `close_to`, `twin_of` and
`real_person` dropped (`rival_of` kept). P5 dropped. P6 kept. P7 yes, no condemnation needed. P8
yes (the script leaves out helps declined, `derive_common.declined_help`).

### Applied before the second batch (2026-12-20)

P2 settled the other way: the curator moved the five portrayal traits, `trait_basis`, `method`,
`life_outside_work` and `attitude_to_own_work` to the practitioners sheet, which codes them for every
scientist and clinician (`runs/codification/pending_problems.md`, item 1). The MT appendix now points
to the dossier for regret about the work. Items 5–9 of the same list (`origin: altered`, a germ's
making as its own `create`, a made being on orders as co-agent, a warning after the work began,
`trait: kinship`) are in the sheet, traced `[new: pending N]`.

## 6. Doubts

1. `caused_by` with no cause: `2_facts.md` §2.1 says `none`, the pilot format uses `[]`; the sheet
   uses `[]`. `instigator` with no one: `["none"]` (format) for `none` (§2.10).
2. `defies`, `beneficiary` on non-intentional agents: draft 13 codes them only for intentional
   agents and gives no value otherwise; the format gives `not_applicable`.
3. `trait` on non-genetic actions: §2.5 restricts `trait` to genetic actions; the pilot format writes
   `["none"]`; the sheet follows the format.
4. `pipeline_spec.md` §5 lists a top-level `coding_notes`; the scripts read `coding_basis` at the top
   level, so the format keeps `coding_basis` and `amendments` at the top level.
5. `pipeline_spec.md` §3 names `formats/facts.json`; the writer's brief asks for
   `docs/agent_docs/sheets/facts_format.md`, which I followed.
6. `regime` and `access` per unit are not provided for: in a series whose arcs have different
   regimes only one value (or one per society) can be given. Relations carry no unit (a relation's
   unit follows its participants).
7. S9 and `3_judgements.md` §12 list "a reward" as an ending; the sheet's `fate` says `gain`, since
   "reward" presumes desert, a judgement. `loss` is added for ruin, exile and disgrace, which no
   listed ending covered.
8. `access` when `regime` is `natural_only`: draft 13 does not say; the sheet gives `not_applicable`.
9. The conflicts sheets' pointer `defies: norm` (MT-D4) is not a facts value; not added.
10. *Okja*: breeding a made animal to continue its line (a `use` with technique
    `natural_reproduction`) has no clause in §2.4; left to the coder (closest value, doubt).
