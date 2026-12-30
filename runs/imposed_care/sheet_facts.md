# Sheet: what happens in each act of care of the mind

Care of the mind here is what psychiatrists, psychologists, psychoanalysts, counsellors, therapists and their institutions do to people for their mind, or what is done in its name. "Patient" means whoever is treated, assessed, advised, held or studied.

`acts.json` lists in `activity_acts` the acts to code. Code **each of them, and no others**. The rest of the acts tell the story around them. You record facts only: never whether the work approves.

## For each act

**`stance`**: how the patient stands to this act when it is done. A list: usually one value; more only when several patients of the same act, or one patient at different moments of it, differ. Put first the one that holds for most of the act.

| Value | When |
|---|---|
| `agreed` | asks for it, accepts it or takes part willingly |
| `reluctant` | goes along with complaint, mockery or doubt, or because friends or family insist, and could leave |
| `pressed` | goes along because somebody with power over them (a court, an employer, a school, a parent of a minor, an institution) makes them, or under a threat |
| `refused` | refuses, resists or tries to leave, and it is done all the same |
| `tricked_in` | does not know, or is deceived about, the fact that they are being treated, assessed or held |
| `deceived_within` | knows and accepts that they are treated, but whoever treats them hides or falsifies something that matters to it |
| `not_told` | it is done or decided behind their back: an opinion, a plan or a measure they do not know of |
| `cannot_decide` | unconscious, a small child or otherwise unable to take a stand, and shows none |
| `declined` | it is offered, they refuse, and it is not done |
| `not_stated` | the files do not show how they stand to it. Silence is `not_stated`, never `agreed`; being in a locked ward is not by itself a refusal |
| `no_patient` | the act is not done to a patient (gossip, a quarrel between colleagues) |

When two fit one patient at one moment, take the first of: `refused`, `tricked_in`, `pressed`, `deceived_within`, `not_told`, `reluctant`, `agreed`.

**`imposed_by`**: who makes the patient undergo it, when the stance is `pressed`, `refused`, `tricked_in`, `deceived_within` or `not_told`: `practitioner` · `institution` (hospital, clinic) · `court_or_police` · `family` · `employer_or_school` · `other`. A list. Otherwise `["nobody"]`.

**`serves`**: whose good the act is done for, as the work shows the end of whoever does it. A list: `patient` · `safety_of_others` · `knowledge` · `other_end` (gain, silence, punishment, sex, information, a court's or a family's interest) · `not_told`. Judge the end, not the result.

**`confined`**: is the patient locked up or held during the act? `yes` · `no` · `not_told`.

**`by_whom`**: `practitioner` (of any of these professions, or an institution) · `impostor_means_to_help` · `impostor_other` (an impostor who does not mean to help, or whose end is doubtful) · `other_person` · `not_told`. An impostor passes for a practitioner and is not one.

**`patient_outcome`**: what the act does to the patient's mind, health or life: `benefit` · `harm` · `both` · `none` · `not_told`. The illness it does not stop is not its harm.

**`others_harmed`**: does the act itself harm somebody who is not the patient? `yes` · `no`.

**`evidence`**: one sentence with the scene or line that decides the stance; for `not_stated`, what the files do tell.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "acts": [
    {"order": 3, "stance": ["…"], "imposed_by": ["…"], "serves": ["…"], "confined": "…", "by_whom": "…", "patient_outcome": "…", "others_harmed": "…", "evidence": "…"}
  ],
  "missing": ["one line for each act of care of the mind that the files tell and the list lacks"],
  "doubts": ["one line each, with the alternative"]
}
```

One record per order in `activity_acts`. No null; empty lists are `[]`.
