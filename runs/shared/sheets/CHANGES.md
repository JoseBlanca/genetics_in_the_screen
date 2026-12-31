# Shared sheets: what changed, what is open, how the scripts read them

The sheets and prompts here were written from `runs/medical/rules/shared_rules.md` (approved
2026-12-24) and the curator's later rulings (§3). The originals in `docs/agent_docs/` are untouched.
Coders do not read this file.

Each copy is built from its original by the scripts in `runs/shared/sheets_build/` (`facts.py`,
`facts2.py`, `conflicts.py`, `judg.py`, `judg2.py`, `rest.py`, `prompts.py`). The scope sheet and the
enrichment brief are built by `new.py` from `scope_check.source.md` and `enrich_dossiers.source.md`.
`rulings.py` holds the wording of the rulings that several sheets repeat; `rest.py` also builds `B/tag_list.json`. Run them from `runs/shared`,
in this order: `for s in facts facts2 conflicts judg judg2 rest new prompts; do uv run python
sheets_build/$s.py; done`. To change a sheet, edit
the script and run it again: a change made directly in the sheet is lost at the next build.

Left out of the copy: the `A/` sheets, `B/notes.md` and `facts_notes.md`, which no prompt uses.
Copied unchanged: `B/conflicts_format.md`, `B/conflicts_appendix_mt.md`,
`B/conflicts_appendix_wk_ac.md`, `B/tags_format.md`,
`practitioners/practitioners_format.md`.

## 1. Changes to slots and values

Field ids, everywhere: `genetic` · `reproductive` · `medical` · `medical_research` (since §6) · `psychiatric` · `psychological` ·
`mind_not_stated` · `veterinary` · `nature_study` (since §8), and `none`.

### Facts

| Where | Slot | Values |
|---|---|---|
| top level | `fields`, new, required | list of `{"field", "unit", "relevance": central · relevant · mention, "identification": yes · no}` |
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
| derived file | new `by_field`; `practitioners[]` gets `field`, one row per person and field; the values at the top stay those of `genetic` |

### Warnings

New `field` (list) in each entry. `framing` gains `not_applicable`, for entries not about genetics.
No code was added, removed or renumbered. B5, B8, B9, B10, C4, C5 and the three headings are worded
for all fields; dangers that fit none go under `other` with a free sentence.

### No change of slots or values

Conflicts (only which conflicts belong to the story's thread), practitioners (only "the genetic
work" → "the work of the field") and tags (only the introduction, one heading and the wording of
`human_experimentation` and `real_science`).

## 2. Points the approved rules leave open

Each is already written in the sheets as recommended, or as the curator ruled; changing one means
editing its build script.

1. **Profession of those who treat.** The rules need psychiatrists, psychologists, doctors and vets
   told apart, and the facts only had `clinician`. *Recommended:* the new `profession` slot.
2. **Ideas about a practice.** The list of claims covered heredity only; "minds can be cured by force"
   had no place. *Recommended:* the new claim `practice`. The alternative, `natural_order`, would mix
   two different ideas.
3. **A treatment that harms.** *Recommended:* `care` with a harm as its outcome when it was meant to
   help; `damage` or `confine` when it was done to punish or subdue. Whether the work blames the
   practice is settled later, in the judgements. *Confirmed.*
4. **Harm by neglect or arrogance.** The rules say violations do not change, but the table that says
   where to find a wrong against welfare in the facts did not list a `care` that harms. *Recommended:*
   one added line, for the fields other than genetics only.
5. **A new drug developed.** *Recommended:* `create`, as for a vaccine, never genetic because of that.
6. **The dead brought back.** *Ruled by the curator:* see §3.1.
7. **Donors.** *Recommended:* `use` of the donor, with their consent coded; the conception is a
   separate `create`. Surrogates: *ruled*, §3.4.
8. **Arguments.** An `argue` has never been genetic. *Recommended:* `field: none` for every argument;
   the idea it voices carries the field.
9. **A person working in two fields.** *Recommended:* one description of the person per storyline, with
   both fields listed, not one per field. Someone who is a different person in each field cannot
   be shown; the trial will tell whether that happens.
10. **Patients.** Someone who only seeks or accepts care does not count as doing the field's work;
    someone who has another person committed, or commissions a child by technical means, does.
    *Recommended:* so, in the fields other than genetics; genetics keeps its present rule.
11. **A patient's refusal.** The rules say when it counts against the field. *Recommended:* direction
    `-1` when the work faults the treatment or those who press it, else `0`. *Confirmed*, with the
    default readings of §3.3.
12. **DNA identification.** It counts as the subject in one sample only, and coders must not know the
    sample. *Recommended:* the settled scope sets `identification: yes` and the prompt lists it with the
    fields. Coders will see the flag, but nothing says why it is there.
13. **Tags.** The 24 themes are nearly all about genetics, so many works of the other fields will have
    few. *Recommended:* leave the list alone and collect missing themes in the trial, as with the dangers.
14. **Length.** The facts sheet grew from 6,418 to 8,020 words and judgements from 5,124 to 5,853.
    *Recommended:* keep both for the trial, then cut the rows nobody needed.

## 3. The curator's rulings after the first draft (2026-12-24)

All are in the sheets.

1. **Making a being from corpses, or raising the dead, is not medical**, unless the person is trying to
   cure a patient: reviving someone who has just died, as a doctor does, stays medical. Frankenstein
   stories stay genetic, as they are coded now. Their scientist has no `profession: doctor` unless the
   story shows them treating patients.
2. **A treatment that harms:** point 3 of §2, confirmed.
3. **A patient's refusal:** point 11 of §2, confirmed. When the work has no clear view: a death with
   dignity that was asked for is favourable, one against the person's wishes is not; treating a patient
   against their wishes for their own good is not by itself unfavourable. The work's own view, when it
   has one, decides.
4. **Surrogacy belongs to no field.** `technique_reproduction: surrogacy` only marks that a surrogate
   appears, on any act. IVF or another technique that drives the story still counts beside it.
5. **Cloning is genetic only**, never `reproductive`, also with a pregnancy or an artificial womb.
   Impregnation by an alien or a supernatural being belongs to no field, unless a human doctor or
   laboratory uses the technique.
6. **The technique decides, never its purpose or outcome:** insemination in a cruel experiment is
   `reproductive`. Artificial wombs and hatcheries without cloning are `reproductive`.

Later the same day (`runs/medical/decisions.md`):

7. **Relevance for every field**, with the genetics definitions reworded for any field (scope sheet §3).
   It is given once, in each `fields` record; there is no separate "drives". A field drives the story
   when it is `central` or `relevant`. The work's genetic `relevance` in the settled scope is derived
   from the genetic record: the same value as before, and `not_applicable` outside the genetics and
   eugenics groups. One case could differ: a nature-versus-nurture work whose genetics is only a
   mention, since heredity then drives it. No work checked so far is one.
8. **A series by one episode.** Only the episode is coded. Its enrichment has a section "The series",
   marked as context; the prompts say so beside the work.
9. **Works with no dossier.** The enrichment agent finds the sources, reads the dialogue in full and
   writes the dossier first. The run then starts with the enrichment (`--first-stage enrich`).
10. **A series coded for its stories on one field** (`stories` in the works file): the agent looks for
    those episodes, starting from the `leads`, and only episodes with a dossier are coded.

## 4. The scripts, in `runs/shared/code/`

Copies of those in `code/`, which are untouched. Settled codings go to `runs/shared/codings/`; nothing
is written to `works/`.

**Done**
- `validate_coding.py`: the new slots, their values, defaults and the rules that tie them together.
  `medical` beside `reproductive` or a field of the mind on one act is a warning, not an error.
- `warning_coding.py`, `warning_adjudication.py`: `field`, limited to the driving fields of the unit;
  `framing: not_applicable` exactly when `field` lacks `genetic`.
- `practitioners.py`: each person's `fields`. The rule for who is listed is unchanged.
- `derive_portrayal.py`: one direction per element and field, outcomes by field, `by_field`. The top
  values are those of `genetic`, and `not_applicable` when genetics does not drive the story: read that
  as "not asked", never as neutral.
- `codify.py`: folders as settings of the run (`works.json`, see `run_settings.py`); works from a file,
  with no entry needed; enrichment or scope check first; scope settled with `fields`, inside the run only; the settled fields listed in
  the prompts; the facts checked against them.
- `enrich_context.py --run RUN ID`: title, year, type and dossiers from the run.
- `check_old_codings.py RUN`: derives the genetics-only codings of a batch again, with the new slots at
  their defaults, and reports every difference.

Prompts have two new placeholders, `{SHEETS}` and `{DOSSIERS}`, filled from the settings.

**The session's part, for each run:** a works file with `imdb_id`, `title`, `type`, `year` and
`stories`, `leads` and `double_coded` (any other key is dropped, so why a work was chosen never reaches a coder); and the
dossiers copied to `<run>/dossiers/`, with those of episodes in `episodes/`. A copied enrichment made
with the genetic brief is reported as unfinished until its new section is written. No run or folder
name may say why a work was chosen.

**Not done**
- `codings_tables.py` and the agreement scripts read `portrayal` and `intervention_outcome` without
  their field. It also writes `scientists.csv` and `practitioners.csv` without the field: a person with two
  records (§6) would give two rows that cannot be told apart. To mend before the analysis.
- Works already coded lack the new slots. They can be read as `field: genetic` for genetic actions
  (`widen_coding.py`); the other new questions come from the extra pass of shared rules §7.

## 5. "Genetic" where it remains

- The field's own id, its definition, and the rules that define a genetic action, technique, trait and
  practitioner: their meaning must not change.
- Rows marked as holding for genetics only: the thread row in conflicts, near misses and section C1 of
  the directions, `framing`, and the top values of the derived file.
- Names and definitions of tags (`genetic_engineering`, `genetic_discrimination`), and warnings that are
  about genetics.
- Values and examples about genetic stories in the unchanged appendices and the worked films.

## 6. The correction after the trial (2026-12-26)

The curator's answers are decision 13 of `runs/medical/decisions.md`; the coders' doubts are in
`runs/shared/trial/feedback/`. Tried on six trial works again (`runs/shared/run_g`) before freezing.

- **New field `medical_research`** beside `medical`, which now means treating. Portrayal, outcome,
  directions and warnings, being per field, are so given apart. An act that does both has both fields; a
  person who does both has two `scientists` records in the judgements, only for this pair, each with how
  the work presents them in it (`presented`); ethics and `framing` are derived from each. The traits of the
  practitioners step are of the person as a whole: never compare them between treating and research.
- **For the analysis:** blameless harm and treatment against someone's wishes are judged more mildly in
  `medical` than in genetics, and lay people count as practitioners in genetics only; `medical_research`
  keeps the genetics rule on harm.
- Harm of proper care with nobody at fault, good care without comment, and treatment against
  someone's wishes for their own good: rows in judgements §6 and §10; the last one is a tension (MT-D2).
- Lay people are not practitioners of medicine, medical research, the mind or the care of animals.
  Genetics and assisted reproduction keep their rule (parents who commission a child).
- Warnings E1-E5; eight themes (tags), coded by hand, not derived. Works coded before have neither.
- `profession` gains `paramedic`, `student`; `technique_care` gains `emergency`, `isolation`; a gene therapy
  given to a patient makes its author a `deployer`.
- Tag rules shown as guidance: unequal access makes a dystopia only for genetics; an untested treatment is
  an experiment on people, outside genetics, only when learning is an aim.
- **Not changed:** what counts as genetic, the group `genetics` for a mere mention, the germ held in a laboratory.
- The genetics codings derive the same as before (`check_old_codings.py`, same output on all runs).
- The 56 trial codings in `runs/shared/codings/` were made before this correction: their `medical` joins
  treating and research.

## 7. Beings made from dead bodies (2026-12-26)

Decision 15 of `runs/medical/decisions.md`, made after `run_h` was settled and before the facts of `run_i`. Making a being out of dead bodies is no longer genetic: it is
`medical_research` when somebody experiments to do it, else no field, and genetic only in the story's own terms. Changed in the scope sheet (§2), the enrichment brief, `facts.md` (§2.1, §5.4:
`genetic action`, `technique`, `technique_care`), its examples, and one example in the judgements appendix. A `create` of this kind has technique `not_applicable`; the origin stays
`assembled`, and the being's acts that come from its making stay on the thread. No program changed. It replaces what §1 to §6 say of it. The genetics sheets keep the old rule.

## 8. The study of nature (2026-12-27, for its trial; corrected and frozen in §9)

Decisions 10 to 12 of `runs/medical/decisions.md`, from `runs/nature/rules_draft.md`. The medical works were coded and settled before it, so nothing here touched them.

- **New field `nature_study`**, last in the list; its definition, what is not in it and its border with research are written once in `rulings.py`.
- **Acts:** `plant_experiment` (default `no`) and `cost_to_animal` (`none` · `disturbance` · `injury_or_death` · `not_stated`; `not_applicable` where no animal is studied), asked of
  the acts of the field and of every experiment on an animal. `animal_experiment` has more examples, the same meaning.
- **Work:** `defends_nature` (`yes` · `no`; `not_applicable` without the field).
- **People:** nine professions of those who study nature, for clinicians or not; whoever does a coded study must have one. Amateurs are practitioners.
- **Thread:** facts S1 (f), attacks by the animal that is studied or explained. Consent is not asked of animals or plants in this field.
- **Judgements:** two rows in the portrayal table, five in the appendix C2. Whether an animal that kills people counts against those who study it is left to how the work shows it.
- **No technique slot** for the field: the kind of study is read from the act, the experiment and the cost.
- **A contradiction mended:** judgements §2 and §3 said that the relations and ideas a WK entry cites carry its value, §4 and the program that they do not. The text now follows §4 (found in
  batch 6, `run_h` and `run_i`; the revisers had solved every case so, with no value changed).

**For the analysis:** the medical and genetics works were not asked `cost_to_animal`, `plant_experiment`, nor whether they have `nature_study`: a finished run checked again
with this program would report the first as missing on its experiments on animals.

## 9. After the naturalists' trial (2026-12-27; frozen)

Decision 16 of `runs/medical/decisions.md`. Every change is in rows of `nature_study`, except F2 and `animals`, which hold for every field.

- **Warnings:** F1, F2; `sufferers` gains `animals`; how F1 and A1, and F2, B5 and B4, are told apart. In `warning_coding.py`, with its tests. Five settled medical entries
  moved from `other` to F2.
- **Decided by the curator:** `defends_nature` is `no` for one captive or tame animal; when the private story of someone who studies nature is on the conflicts' thread.
- **Settled by the session, from the coders' notes:** studying animals to control them, and examining a victim to know the animal, are the field; killing pests and giving animals to
  please somebody are not; teaching a finding is a `reveal`; what follows directly from an attack of the studied animal is on the facts' thread; captivity counts as
  `disturbance` whoever keeps the animal; `regime` takes the study as the intervention; who takes part once for another job is no practitioner; a bad practitioner's act has direction `1`.
- **Left for a general revision:** the doubts on shared rules in `runs/shared/run_j/doubts.md`; changing them now would set these works apart from the medical ones.

## 10. A ninth field: applied knowledge of nature (`nature_practice`, 2026-12-28)

- **Decided by the curator:** what the field is (`runs/nature_applied/rules_draft.md`): biological knowledge applied to animals, plants or a place, whoever does it and however it turns
  out; vets apart; breeding and genes out; one animal's rescue only when knowledge of it is applied; protest without that knowledge out; aliens who invade or change the Earth for themselves
  out; a herd's disease in. Harm nobody meant counts against the field, but it depends on the context, and the coder decides.
- **Settled by the session, while the curator slept** (to be confirmed): the id; the slot `practice_kind`; `cost_to_animal` asked of these acts too; seven professions; the harm of the pest or of what is
  released on the facts' thread (S1 f) and the conflicts' thread; the acts table; who is a practitioner, from the curator's rule for the study of nature; `capacity` `other` for farmers,
  exterminators and amateurs; killing pests not against the field by itself; directions. These rows say "session" in the sheets, not "curator".
- **Border with `nature_study`:** its definition did not change, so the works coded before stay comparable. An act may take both fields.
- **No new warning yet:** candidates are collected in the trial (`runs/shared/run_o`).
- **Checked:** the 447 settled codings give the same errors and warnings before and after; `practice_kind` may be missing in them.
- **Corrected after the trial's scope check** (session; the two checkers gave `nature_practice` the same relevance in all 8 works, and asked for these): the water of the fields counts when the story turns
  on it; a stated project to make a planet live is enough; a pest used as a weapon counts; pairing the last animals of a species is practice, not `genetic`, as in the settled coding of *Rio*.
- **Corrected after the whole trial, and frozen** (session, 2026-12-28 at night): acts for water, changed places, animals caught and pests set on crops; poisons on crops are the practice and
  their harm its outcome; `species_introduction` for whatever end; who only orders or sells: `other`; a misused practice and able work with no result (portrayal); directions of disputes over water and
  land, of one way of working against another, and between the two fields of nature. Dangers of the new field go under `other` with three shared sentences: whether they become warnings, and whether F1
  covers this field, is the curator's to decide; they can then be moved without coding again, as F2 was. The doubts on rules shared by all fields are in `runs/shared/run_o/doubts.md`, unchanged here.

## 11. Weapon, property and appropriation (warnings, 2026-12-29)

The curator's rule of 28 December (`runs/codification/pending_problems.md`, "From the pilot on made beings"), to be applied before the next batch: `warnings.md` §3, pairs "B4, B5" (rewritten), "B3, B4"
and "B4, B6" (new), and the mention of B4 in "F2, B5, B4". Applied after the warnings of `run_p` were settled and before the scope and the coding of `run_r`. Works coded before were not coded
with it. The genetics sheet in `docs/agent_docs/sheets/` still waits. Nothing else changed.

## 12. After the batch on applied knowledge of nature (2026-12-29)

Decision 19 of `runs/medical/decisions.md`, made when no run was using these sheets. Rows marked "session, 2026-12-28" now say "curator, 2026-12-29".
- **Warnings:** F3 and F4, how F3, F1 and A1 are told apart, and what F4 covers; the sentence on who controls the land or the water stays under `other`. 26 settled entries moved.
- **Facts, scope and enrichment:** poachers with no knowledge of nature named are not `nature_practice`. **Facts:** `practice_kind` gains `one_plant`.
- **Checked:** all 635 settled codings of warnings give the same result as before; 491 shared tests pass. Works coded before do not have the last two rules.

## 13. Assisted reproduction (2026-12-29; merged here on 30 December)

Decision 20 of `runs/medical/decisions.md`. Tried in `runs/shared/run_v`, used in `run_w` and `run_x` from their own copies (`rules/`), and merged when the psychologists' session released these sheets.
Sheets and prompts are the same as in `run_w/rules/`.
- **Decided by the curator** (`REPRODUCTION_LIMITS` in `rulings.py`): rare techniques in people count, on animals not; a technique planned, refused or faked counts when the plot turns on it, called off or refused
  as a stopped or declined act, faked as a deception (`conceal`); a story that exists because of a technique used before counts; infertility without a technique is `medical`; a surrogate whose IVF is only implied is out.
- **Settled by the session, to be confirmed by the curator:** the seven points of `runs/shared/run_v/doubts.md` (`AROUND_REPRODUCTION` in `rulings.py`, and rows of facts, scope and judgements).
- **Enrichment and scope:** one story of a series, with its file `<id>.story.md`.
- **Checked:** no code, slot or value changed; 491 shared tests pass; the 93 works of batch 5 give the same derivation. Works coded before do not have these rules.
