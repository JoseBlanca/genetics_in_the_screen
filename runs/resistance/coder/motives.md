# Sheet: for whom and why somebody goes against those with power over them

For each participant listed, an act is named. Say whether it goes against somebody who has power over them, what had been done before it, whom and what it is for, and how it is done. The participants are
of every sort: people, animals, made beings, heads of firms. **Resisting** is refusing, disobeying, deceiving, leaving, exposing, fighting or destroying the plans of whoever employs, commands, owns,
keeps or holds them.

**General rules**
- Judge only from the files. Do not say whether the participant is good or bad, nor whether the act is right: nobody asks it.
- **Go by what comes before the act and by the act itself:** what has been done, what they know, what they say they want. What comes of it afterwards is no evidence of why they did it.
- The four parts are independent. Somebody wronged can act for gain; somebody who acts for others can use cruel means; an act for oneself can be of use to others.
- A bad person can act for somebody else, and a good one for themselves. Acting for oneself is no fault: take care to tell the ways of it apart.
- An animal, or a being without speech, can act to be free or to save its life when the files show what drives it. If they only tell that it broke out, the motive is `not_shown`.
- Several motives when each has its own evidence. `not_shown` is a good answer. Two answers equally good: choose, and say so in `doubts`.

## A. The act
| Field | Values |
|---|---|
| `resists` | the act goes against whoever has power over them: `yes` · `attempted` · `no` · `not_shown`. If `no` or `not_shown`, answer nothing else |
| `against` | list, what power the other has over them: `employs` · `commands` · `owns_or_keeps` · `holds_captive` · `rules` (a state, a law) · `other` |

## B. What came before (`yes` · `no` · `not_shown`)
| Field | Yes when, before the act |
|---|---|
| `wronged_before` | whoever has power over them mistreats, uses, deceives, confines or forces **them** |
| `in_danger_before` | their own life or body is in danger from whoever has power over them, or from the work |
| `others_wronged_before` | whoever has power over them mistreats, uses or endangers **somebody else**, and they know it. Say whom in `others_wronged`: list of `made_being` · `other_people` · `none` |

## C. For whom and why
| Field | Values |
|---|---|
| `beneficiary` | list, whom the act is meant to help: `made_being` (somebody else, made or changed by people) · `other_people` · `self` · `nobody` (it is against somebody, not for anyone) · `not_shown` |
| `main_beneficiary` | one of them, or `equal` |
| `motives` | list, see below |
| `main_motive` | one of them, or `equal` |

| Motive | It is this when | It is not |
|---|---|---|
| `protect_being` | to keep a made or changed being (not themselves) from death, use, captivity or harm | keeping it so as to go on using it: `gain` |
| `protect_people` | to keep other people from harm, or to make a danger or a wrong known | |
| `own_freedom` | to stop being used, forced, confined, deceived or denied a say; to be free or to decide about themselves | wanting more than release: power over others, a reward: `gain` |
| `own_safety` | to save their own life or body | fearing only the loss of post or money: `gain` |
| `profession` | to keep the work honest, open, or free of orders; to refuse what a scientist or doctor should not do | the wish to go on with their own project at others' cost: `gain` |
| `gain` | for money, position, credit, power, or to keep a project or a being for themselves | |
| `revenge` | to hurt whoever hurt or slighted them or theirs | stopping them from doing more harm: one of the protections |
| `other` | another motive: say which in `doubts` | |
| `not_shown` | the files do not say why | |

## D. How
| Field | Values |
|---|---|
| `means` | list: `refuses` · `leaves` · `deceives` · `exposes` (tells others) · `frees` (somebody else) · `takes` (something or somebody) · `destroys_things` · `threatens` · `violence` · `other` |
| `violence_against` | list, whom the act itself hurts or is meant to hurt: `power_holder` · `their_people` · `bystanders` · `made_being` · `nobody` · `not_shown` |
| `other_way` | do the files show that a less harmful way was open to them? `yes` · `no` · `not_shown` · `not_applicable` (the act hurts nobody) |
| `after_told` | do the files you were given tell what comes of the act? `yes` · `no` |

## Output: one `<case>.motives.json` per case
```json
{"case": "c01", "resists": "yes", "against": ["employs"], "wronged_before": "no", "in_danger_before": "not_shown", "others_wronged_before": "yes", "others_wronged": ["made_being"],
 "beneficiary": ["made_being"], "main_beneficiary": "made_being", "motives": ["protect_being"], "main_motive": "protect_being",
 "means": ["deceives", "frees"], "violence_against": ["nobody"], "other_way": "not_applicable", "after_told": "no",
 "evidence": {"resists": "...", "others_wronged_before": "...", "main_beneficiary": "...", "main_motive": "..."}, "doubts": []}
```
If `resists` is `no` or `not_shown`: `{"case": "c02", "resists": "no", "evidence": {"resists": "..."}, "doubts": []}`. `evidence`: one short fact or quotation for `resists`; for the three fields of B when `yes`;
for `main_beneficiary` and `main_motive` unless `not_shown`; for `violence_against` unless `nobody` or `not_shown`. `doubts`: a list of texts. No null.
