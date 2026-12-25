# Shared sheets: what changed, what is open, what the scripts need

The sheets and prompts here were written from `runs/medical/rules/shared_rules.md` (approved
2026-12-24). The originals in `docs/agent_docs/` are untouched. Coders do not read this file.

Each copy is built from its original by the scripts in `runs/medical/sheets_build/` (`facts.py`,
`facts2.py`, `conflicts.py`, `judg.py`, `judg2.py`, `rest.py`, `prompts.py`). To change a sheet, edit
the script and run it again: a change made directly in the sheet is lost at the next build.

Left out of the copy: the `A/` sheets, `B/notes.md` and `facts_notes.md`, which no prompt uses.
Copied unchanged: `B/conflicts_format.md`, `B/conflicts_appendix_mt.md`,
`B/conflicts_appendix_wk_ac.md`, `B/tags_format.md`, `B/tag_list.json`,
`practitioners/practitioners_format.md`.

## 1. Changes to slots and values

Field ids, everywhere: `genetic` · `reproductive` · `medical` · `psychiatric` · `psychological` ·
`mind_not_stated` · `veterinary`, and `none`.

### Facts

| Where | Slot | Values |
|---|---|---|
| top level | `fields`, new, required | list of `{"field", "unit", "place": drives · background, "identification": yes · no}` |
| person or group | `profession`, new list | `doctor` · `nurse_midwife` · `psychiatrist` · `psychologist` · `therapist_not_stated` · `vet` · `healer` · `other`; `not_applicable` unless `expertise` has `clinician` (the default) |
| abstract participant | `field`, new list | field ids, or `none` |
| idea | `claim`, one new value | `practice`: a field's practice does what it claims, or may be used so |
| action | `field`, new list, required | field ids, or `none` |
| action | `technique_reproduction`, new list | `ivf` · `insemination` · `donation` · `surrogacy` · `freezing` · `embryo_choice` · `artificial_womb` · `none` · `not_stated`; default `not_applicable` |
| action | `technique_care`, new list | `surgery` · `transplant` · `drug` · `vaccine` · `examination` · `nursing` · `device` · `reanimation` · `putting_down` · `other` · `none` · `not_stated`; default `not_applicable` |
| action | `technique_mind`, new list | `talking_therapy` · `hypnosis` · `drug` · `shock` · `brain_surgery` · `confinement` · `assessment` · `experiment` · `other` · `none` · `not_stated`; default `not_applicable` |
| action | `practice_status`, new | `established` · `new` · `unheard_of` · `not_stated`; default `not_applicable` |
| action | `animal_experiment`, new | `yes` · `no` (default) |
| context | `regime`, `access`, `realism` | one value as before, or a list of `{"field", "value"}` when several fields drive the story (with `society` where societies differ) |

Unchanged: `technique` is still the genetic technique and still what marks an action as genetic;
`trait` is still genetic only.

### Judgements

| Slot | Change |
|---|---|
| `directions[]` | new `field`; one direction per judged element **and driving field** |
| `scientists[]` | new `fields` (list, or `["none"]`) |
| `intervention_outcome` | was one object, now a list of `{"field", "value", "reason"}` |
| `portrayal[]` | new `field`; one per driving field (and unit); `field: none` with `not_applicable` only when no field drives |
| derived file | new `by_field`; `practitioners[]` gets `fields`; the values at the top stay those of `genetic` |

### Warnings

New `field` (list) in each entry. `framing` gains `not_applicable`, for entries not about genetics.
No code was added, removed or renumbered. B5, B8, B9, B10, C4, C5 and the three headings are worded
for all fields; dangers that fit none go under `other` with a free sentence.

### No change of slots or values

Conflicts (only which conflicts belong to the story's thread), practitioners (only "the genetic
work" → "the work of the field") and tags (only the introduction, one heading and the wording of
`human_experimentation` and `real_science`).

## 2. Points the approved rules leave open

Each is already written in the sheets as recommended; changing one means editing its build script.

1. **Profession of those who treat.** The rules need psychiatrists, psychologists, doctors and vets
   told apart, and the facts only had `clinician`. *Recommended:* the new `profession` slot.
2. **Ideas about a practice.** The list of claims covered heredity only; "minds can be cured by force"
   had no place. *Recommended:* the new claim `practice`. The alternative, `natural_order`, would mix
   two different ideas.
3. **A treatment that harms.** *Recommended:* `care` with a harm as its outcome when it was meant to
   help; `damage` or `confine` when it was done to punish or subdue. Whether the work blames the
   practice is settled later, in the judgements.
4. **Harm by neglect or arrogance.** The rules say violations do not change, but the table that says
   where to find a wrong against welfare in the facts did not list a `care` that harms. *Recommended:*
   one added line, for the fields other than genetics only.
5. **A new drug developed.** *Recommended:* `create`, as for a vaccine, never genetic because of that.
6. **The dead brought back.** *Recommended:* `care` when the person returns as themselves; `create` when
   a new being is put together from bodies. The second stays genetic, as it is coded now (technique
   `none`), and is `medical` too. So a Frankenstein story has both fields.
7. **Donors and surrogates.** *Recommended:* `use` of the donor or surrogate, with their consent coded;
   the conception is a separate `create`.
8. **Arguments.** An `argue` has never been genetic. *Recommended:* `field: none` for every argument;
   the idea it voices carries the field.
9. **A person working in two fields.** *Recommended:* one description of the person per storyline, with
   both fields listed, not one per field. Someone who is a different person in each field cannot
   be shown; the trial will tell whether that happens.
10. **Patients.** Someone who only seeks or accepts care does not count as doing the field's work;
    someone who has another person committed, or commissions a child by technical means, does.
    *Recommended:* so, in the fields other than genetics; genetics keeps its present rule.
11. **A patient's refusal.** The rules say when it counts against the field. *Recommended:* direction
    `-1` when the work faults the treatment or those who press it, else `0`.
12. **DNA identification.** It counts as the subject in one sample only, and coders must not know the
    sample. *Recommended:* the settled scope sets `identification: yes` and the prompt lists it with the
    fields. Coders will see the flag, but nothing says why it is there.
13. **Tags.** The 24 themes are nearly all about genetics, so many works of the other fields will have
    few. *Recommended:* leave the list alone and collect missing themes in the trial, as with the dangers.
14. **Length.** The facts sheet grew from 6,418 to 8,020 words and judgements from 5,124 to 5,853.
    *Recommended:* keep both for the trial, then cut the rows nobody needed.

## 3. Still to be written

- **Scope sheet**, `sheets/scope_check.md`: `prompts/scope.md` points to it. It must settle, per work
  (and storyline), which fields the story has, which drive it, and `identification`. It rests on the
  scope section of `docs/agent_docs/evaluate_titles.md`, which covers genetics only and changes
  only with the curator's approval; the prompt still sends the checker to that section.
- **Enrichment brief**, `sheets/enrich_dossiers.md`: `prompts/enrich.md` points to it. Against the
  present brief it needs: a table of stories per field; how each person doing the field's work is
  presented, with their profession as stated; what characters say about the practice; what the story
  shows about how usual or new the practice is; and search words for the other fields.

Neither was in the folder to be copied. Both are needed before the trial.

## 4. What the scripts will need

**Validator** (`code/validate_coding.py`)
- The new slots, their values and defaults, `claim: practice`, and lists by field in `regime`, `access`
  and `realism`. Today it accepts lists by society only, and `realism` never as a list.
- `field` contains `genetic` exactly when `is_genetic` says so; an `argue` has `field: none`.
- Each technique slot is other than `not_applicable` exactly when the act has a field of its group.
- `medical` never stands beside `reproductive`, `psychiatric`, `psychological` or `mind_not_stated`
  for the same treatment: a warning, not an error, since a story can join two acts in one.
- `practice_status` is `not_applicable` on `reveal`, `conceal`, `argue`, `transmit`, acts with no human
  agent and acts of no field.
- `profession` is other than `not_applicable` exactly when `expertise` has `clinician`.
- Every field used in an action is in `fields`; `identification: yes` only on `genetic`.
- The facts coders are told to run this script, so it must be ready before they start.

**Warnings check** (`code/warning_coding.py`): `field`, limited to the driving fields;
`framing: not_applicable` exactly when `field` lacks `genetic`.

**Practitioners** (`code/practitioners.py`, `find_people`): list each person's `fields`. The rule for
who is listed stays: the scientist rows of the judgements.

**Deriver** (`code/codification/derive_portrayal.py`, `derive_common.py`)
- Accept one direction per element and field (today a second one is an error) and
  `intervention_outcome` as a list.
- Run the count, the practitioners and their roles once per driving field, using the action's `field`
  where the rule now asks whether it is genetic; write `by_field`.
- The top values stay those of `genetic`, and are `not_applicable` when genetics does not drive the
  story. Anything that reads them must treat that as "not asked", not as neutral.

**Driver** (`code/codify.py`)
- The sheet and prompt folders as a setting of the run (now fixed to `docs/agent_docs`).
- The scope check and `scope-settle`: fields, place and `identification`, beside the present groups.
- The settled fields listed with each work in the facts, conflicts, judgements, practitioners, warnings
  and split prompts; in series, per storyline.
- Nothing in a prompt, a folder name or a run name may say which sample a work is from. The folder is
  called `medical`, and coders of genetics works will see it in the sheet paths: a neutral name
  (`shared`) before the trial would be safer.

**Tables** (`code/codings_tables.py`) and the agreement scripts: read `portrayal` and
`intervention_outcome` by field.

**Works already coded** lack the new slots. They can be read as `field: genetic` for genetic actions;
the other new questions come from the extra pass of shared rules §7.

## 5. "Genetic" where it remains

- The field's own id, its definition, and the rules that define a genetic action, technique, trait and
  practitioner: their meaning must not change.
- Rows marked as holding for genetics only: the thread row in conflicts, near misses and section C1 of
  the directions, `framing`, and the top values of the derived file.
- Names and definitions of tags (`genetic_engineering`, `genetic_discrimination`), and warnings that are
  about genetics.
- Values and examples about genetic stories in the unchanged appendices and the worked films.
