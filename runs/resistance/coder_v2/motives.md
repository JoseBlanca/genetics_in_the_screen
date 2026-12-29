# Sheet: for whom and why somebody goes against those with power over them

For each participant listed, an act is named. Say whether it goes against somebody who has power over them, what had been done before it, whom and what it is for, and how it is done. The participants are
of every sort: people, animals, made beings, heads of firms. **Resisting** is refusing, disobeying, deceiving, leaving, exposing, fighting or destroying the plans of whoever employs, commands, owns,
keeps or holds them.

**Who has power over whom: ask it in this order.**
1. Whoever holds, keeps or commands the participant has power over the participant.
2. The other way round there is none: when the participant holds, keeps or commands somebody, it is the participant who has the power. What they do **against** that captive or subordinate is not resisting. Example: a guard who
   beats a prisoner does not resist; a prisoner who strikes the guard does.
3. A guard who lets the prisoner out against orders resists, but against **whoever gives the guard orders**, not against the prisoner. The person against whom the act goes is never the one it frees.
4. An enemy, a rival or an equal who has no hold on the participant has no power over them: fighting them is not resisting.
5. Power is judged over the story up to the act, not at that instant: somebody who has just got out of the cage still goes against whoever kept them there.

**General rules**
- Judge only from the files. Do not say whether the participant is good or bad, nor whether the act is right: nobody asks it.
- **Go by what comes before the act and by the act itself:** what has been done, what they know, what they say they want. What comes of it afterwards is no evidence of why they did it.
- The four parts are independent. Somebody wronged can act for gain; somebody who acts for others can use cruel means; an act for oneself can be of use to others.
- A bad person can act for somebody else, and a good one for themselves. Acting for oneself is no fault: take care to tell the ways of it apart.
- An animal, or a being without speech, can act to be free or to save its life when the files show what drives it. If they only tell that it broke out, was hungry or wanted to get out, the motive is `not_shown`; whether it was held or hurt is asked apart, in B.
- Several motives when each has its own evidence. `not_shown` is a good answer. Two answers equally good: choose, and say so in `doubts`.

## A. The act
| Field | Values |
|---|---|
| `resists` | the act goes against whoever has power over them: `yes` · `attempted` · `objects_only` (they protest or argue, and obey) · `no` · `not_shown`. If `objects_only`, `no` or `not_shown`, answer nothing else |
| `against` | list, what power the other has over them: `employs` · `commands` · `owns_or_keeps` · `holds_captive` · `rules` (a state, a law) · `other` |

## B. What came before (`yes` · `no` · `not_shown`)
| Field | Yes when, before the act |
|---|---|
| `mistreated_before` | whoever has power over them hurts, deceives, humiliates or uses **them** |
| `forced_before` | they do what they do, or stay where they are, because whoever has power over them compels them: by captivity, threat, blackmail or an order they cannot refuse. A job they could leave is not force |
| `in_danger_before` | their own life or body is in danger from whoever has power over them, or from the work |
| `others_wronged_before` | whoever has power over them mistreats, uses or endangers **somebody else**, and they know it. Say whom in `others_wronged`: list of `made_being` · `other_people` · `none` |

## C. For whom and why
| Field | Values |
|---|---|
| `beneficiary` | list, whom the act is meant to help: `made_being` (somebody else, made or changed by people) · `other_people` · `self` · `nobody` (**the files tell why** they do it, and it is for no one: only against somebody, or a bare impulse) · `not_shown` (the files do not let you say for whom) |
| `beneficiary_said` | how the files tell it: `said` (they say it, or somebody they side with says it) · `shown` (what they do makes it plain) · `not_shown` |
| `main_beneficiary` | one of them, or `equal` |
| `motives` | list, see below |
| `main_motive` | one of them, or `equal` |

| Motive | It is this when | It is not |
|---|---|---|
| `protect_being` | to keep a made or changed being (not themselves) from death, use, captivity or harm | keeping it so as to go on using it: `gain` |
| `protect_people` | to keep other people from harm, or to make a danger or a wrong done to others known | sparing one's own group at the cost of others: `own_group` |
| `own_group` | to save or favour their own family, people or kind, others paying for it | |
| `own_freedom` | to stop being used, forced, confined, deceived or denied a say; to be free or to decide about themselves; to make a wrong done to themselves known | wanting more than release: power over others, a reward: `gain` |
| `own_safety` | to save their own life or body | fearing only the loss of post or money: `gain` |
| `profession` | to keep the work honest, open, or free of orders; to refuse what a scientist or doctor should not do | the wish to go on with their own project at others' cost: `gain` |
| `gain` | for money, position, credit, power, or to keep a project or a being for themselves | |
| `revenge` | to hurt whoever hurt or slighted them or theirs | stopping them from doing more harm: one of the protections |
| `other` | another motive: say which in `doubts` | |
| `none` | the files show that there was no motive: an accident, a reflex, an act under somebody else's control. Give the evidence | the files are silent: `not_shown` |
| `not_shown` | the files do not say why. This says something about the files, not about the participant | |

## D. How
| Field | Values |
|---|---|
| `means` | list: `refuses` · `leaves` · `deceives` · `exposes` (tells others) · `frees` (somebody else) · `takes` (something or somebody) · `destroys_things` · `threatens` · `violence` · `other` |
| `violence_against` | list, whom the act itself hurts or is meant to hurt: `power_holder` · `their_people` · `bystanders` · `made_being` · `nobody` · `not_shown` |
| `other_way` | do the files show that a less harmful way was open to them? `yes` · `no` · `not_shown` · `not_applicable` (the act hurts nobody) |
| `after_told` | do the files you were given tell what comes of the act? `yes` · `no` |

## Output: one `<case>.motives.json` per case
```json
{"case": "c01", "resists": "yes", "against": ["employs"], "mistreated_before": "no", "forced_before": "no", "in_danger_before": "not_shown", "others_wronged_before": "yes", "others_wronged": ["made_being"],
 "beneficiary": ["made_being"], "main_beneficiary": "made_being", "beneficiary_said": "shown", "motives": ["protect_being"], "main_motive": "protect_being",
 "means": ["deceives", "frees"], "violence_against": ["nobody"], "other_way": "not_applicable", "after_told": "no",
 "evidence": {"resists": "...", "others_wronged_before": "...", "main_beneficiary": "...", "main_motive": "..."}, "doubts": []}
```
If `resists` is `objects_only`, `no` or `not_shown`: `{"case": "c02", "resists": "no", "evidence": {"resists": "..."}, "doubts": []}`. `evidence`: one short fact or quotation for `resists`; for the four fields of B when `yes`;
for `main_beneficiary` and `main_motive` unless `not_shown`; for `violence_against` unless `nobody` or `not_shown`. `doubts`: a list of texts. No null.
